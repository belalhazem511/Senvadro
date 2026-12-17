#!/usr/bin/env python3
"""Owner-run, one-time upstream skill fetch. No upstream code is executed."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / '.opencode/native-skills.manifest.json'
LOCK = ROOT / 'skills-lock.json'
SKILLS = ROOT / '.opencode/skills'
REFS = ROOT / 'docs/upstream-references'
ENV = {**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GIT_LFS_SKIP_SMUDGE': '1'}


def git(*args, cwd=None):
    return subprocess.check_output(['git', *args], cwd=cwd, env=ENV)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes(path):
    return {x.relative_to(path).as_posix(): digest(x) for x in sorted(path.rglob('*')) if x.is_file()}


def safe_relative(value):
    path = PurePosixPath(value)
    if path.is_absolute() or '..' in path.parts or '\\' in value or ':' in value or not path.parts:
        raise ValueError(f'Unsafe relative path: {value}')
    return path.as_posix()


class Checkout:
    def __init__(self, repo, path, commit=None):
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
            raise ValueError('Invalid repository')
        self.root = path
        url = 'https://github.com/' + repo + '.git'
        print('Fetching', url, flush=True)
        if commit:
            if not re.fullmatch(r'[a-f0-9]{40}', commit):
                raise ValueError('Invalid pinned commit')
            git('init', str(path))
            git('remote', 'add', 'origin', url, cwd=path)
            git('config', 'core.autocrlf', 'false', cwd=path)
            git('fetch', '--depth=1', 'origin', commit, cwd=path)
            git('-c', 'core.symlinks=false', 'checkout', '--detach', 'FETCH_HEAD', cwd=path)
        else:
            git('-c', 'core.symlinks=false', '-c', 'core.autocrlf=false', 'clone', '--depth=1', '--', url, str(path))
        self.commit = git('rev-parse', 'HEAD', cwd=path).decode().strip()
        self.links = {}
        for record in git('ls-files', '-s', '-z', cwd=path).split(b'\0'):
            if not record:
                continue
            meta, raw_path = record.split(b'\t', 1)
            mode, blob, stage = meta.decode().split()
            if mode == '120000':
                self.links[raw_path.decode()] = git('cat-file', 'blob', blob, cwd=path).decode()

    def resolve(self, rel, seen=()):
        # Git symlinks are represented as text files on Windows. Resolve only
        # within the checked-out repository, including symlinked parent dirs.
        parts = PurePosixPath(rel).parts
        for n in range(1, len(parts)+1):
            prefix = '/'.join(parts[:n])
            if prefix not in self.links:
                continue
            if prefix in seen:
                raise ValueError(f'Symlink cycle: {prefix}')
            target = self.links[prefix]
            if target.startswith('/') or '\\' in target or ':' in target:
                raise ValueError(f'Unsafe symlink: {prefix}')
            normalized = list(parts[:n-1])
            for part in PurePosixPath(target).parts + parts[n:]:
                if part == '..':
                    if not normalized:
                        raise ValueError(f'Escaping symlink: {prefix}')
                    normalized.pop()
                elif part != '.':
                    normalized.append(part)
            return self.resolve('/'.join(normalized), seen+(prefix,))
        return self.root / safe_relative(rel)

    def copy(self, rel, dest, ancestors=()):
        src = self.resolve(rel)
        if not src.exists():
            raise FileNotFoundError(rel)
        if src.is_symlink() or not src.resolve().is_relative_to(self.root.resolve()):
            raise ValueError(f'Unexpected external symlink: {rel}')
        if src.is_dir():
            canonical = src.resolve()
            if canonical in ancestors:
                raise ValueError(f'Directory cycle: {rel}')
            dest.mkdir(parents=True, exist_ok=True)
            for item in sorted(src.iterdir()):
                if item.name == '.git':
                    continue
                self.copy(item.relative_to(self.root).as_posix(), dest/item.name, ancestors+(canonical,))
        elif src.is_file():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        else:
            raise ValueError(f'Unsupported file: {rel}')


def skill_name(path):
    text = path.read_text(encoding='utf-8-sig')
    m = re.match(r'^---\s*\n(.*?)\n---\s*(?:\n|$)', text, re.S)
    if not m:
        raise ValueError(f'Missing frontmatter: {path}')
    n = re.search(r'^name:\s*["\']?([a-z0-9-]+)["\']?\s*$', m.group(1), re.M)
    if not n:
        raise ValueError(f'Invalid skill name: {path}')
    return n.group(1)


def verify(lock):
    if lock.get('status') != 'installed':
        raise ValueError('Native skills have not been installed.')
    for source in lock['sources']:
        for package in source['packages']:
            folder = ROOT / safe_relative(package['destination'])
            if not folder.is_dir() or hashes(folder) != package['sha256']:
                raise ValueError(f'Missing or changed package: {folder}')
    print('Verified all locked upstream files (offline).')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    old = json.loads(LOCK.read_text())
    if args.verify:
        verify(old)
        return
    if old.get('status') == 'installed' and all((ROOT / p['destination']).is_dir() for s in old['sources'] for p in s['packages']):
        verify(old)
        print('Already installed. No automatic updates.')
        return
    pinned = {s['repo']: s['commit'] for s in old.get('sources', [])}
    pending = []
    source_records = []
    names = {skill_name(x) for x in SKILLS.rglob('SKILL.md')}
    with tempfile.TemporaryDirectory(prefix='senvadro-skills-') as temp:
        base = Path(temp)
        for i, spec in enumerate(manifest['sources']):
            repo = spec['repo']
            repo_key = repo.replace('/', '--')
            checkout = Checkout(repo, base/f'checkout-{i}', pinned.get(repo))
            staged = base/f'packages-{i}'
            record = {'repo':repo, 'commit':checkout.commit,'packages':[]}
            for entry in spec.get('skills', []):
                name = entry['name']
                path = next((safe_relative(x) for x in entry['paths'] if checkout.resolve(x+'/SKILL.md').is_file()), None)
                if path is None:
                    raise FileNotFoundError(f'{repo}: skill {name} not found at expected paths')
                dest = staged/name
                checkout.copy(path, dest)
                # UI/UX Pro Max has historically shipped shared data as links.
                # Supplement only absent folders from explicitly named upstream locations.
                for folder in entry.get('supplement', []):
                    if (dest/folder).exists():
                        continue
                    for upstream in entry.get('supplement_from', []):
                        candidate = upstream+'/'+folder
                        if checkout.resolve(candidate).exists():
                            checkout.copy(candidate, dest/folder)
                            break
                for required in entry.get('required', []):
                    if not (dest/required).exists():
                        raise FileNotFoundError(f'{repo}: {name} missing {required}')
                actual = skill_name(dest/'SKILL.md')
                if actual != name or actual in names:
                    raise ValueError(f'Unexpected skill name or collision: expected {name}, got {actual}')
                names.add(actual)
                final = SKILLS/name
                record['packages'].append({'source_path':path,'destination':final.relative_to(ROOT).as_posix(),'sha256':hashes(dest)})
                pending.append((dest, final))
            # Keep original repo-level notices and requested reference artifacts
            # outside the skill discovery directory; per-skill notices are already copied.
            refdest = staged/'repository-references'
            for file in checkout.root.iterdir():
                if file.is_file() and file.name.upper().startswith(('LICENSE','LICENCE','COPYING','NOTICE')):
                    checkout.copy(file.name, refdest/file.name)
            for rel in spec.get('references', []):
                checkout.copy(safe_relative(rel), refdest/rel)
            if refdest.exists():
                final = REFS/repo_key
                record['packages'].append({'source_path':'repository notices/references','destination':final.relative_to(ROOT).as_posix(),'sha256':hashes(refdest)})
                pending.append((refdest, final))
            source_records.append(record)
        new = {'schema':1,'status':'installed','sources':source_records}
        if pinned and new != old:
            raise ValueError('Fetched files differ from the pinned lock; refusing installation.')
        if any(final.exists() for _, final in pending):
            raise FileExistsError('Destination exists; will not overwrite any existing package.')
        copied = []
        try:
            for staged, final in pending:
                final.parent.mkdir(parents=True, exist_ok=True)
                copied.append(final)
                shutil.copytree(staged, final)
            verify(new)
            tmp = LOCK.with_suffix('.tmp')
            tmp.write_text(json.dumps(new, indent=2)+'\n', encoding='utf-8')
            tmp.replace(LOCK)
        except Exception:
            for final in reversed(copied):
                shutil.rmtree(final, ignore_errors=True)
            raise
    print(f'Installed {len(names)} total local skill names (including existing SENVADRO skills).')
    print('Review the downloaded instructions, scripts and licenses before approving them for OpenCode.')


if __name__ == '__main__':
    main()
