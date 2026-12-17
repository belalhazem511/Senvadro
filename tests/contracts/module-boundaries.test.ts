import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, resolve } from "node:path";
import { describe, expect, it } from "vitest";

const root = resolve(__dirname, "../..");
const srcRoot = join(root, "src");
const sourceExtensions = new Set([".ts", ".tsx", ".js", ".jsx", ".mjs"]);

interface SourceFile {
  path: string;
  imports: string[];
}

function walk(dir: string): string[] {
  const entries = readdirSync(dir);
  const files: string[] = [];
  for (const entry of entries) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) {
      files.push(...walk(full));
    } else if (sourceExtensions.has(entry.slice(entry.lastIndexOf(".")))) {
      files.push(full);
    }
  }
  return files;
}

function normalize(path: string): string {
  return path.split("\\").join("/");
}

function moduleName(relPath: string): string {
  const parts = normalize(relPath).split("/");
  if (parts[0] === "features" && parts[1]) return `features/${parts[1]}`;
  if (parts[0] === "experience") return "experience";
  return parts[0] ?? "";
}

function resolveImport(fileRel: string, specifier: string): string | null {
  let target: string;
  if (specifier.startsWith("@/")) {
    target = specifier.slice(2);
  } else if (specifier.startsWith(".")) {
    target = normalize(join(normalize(fileRel), "..", specifier));
  } else {
    return null;
  }
  return normalize(target);
}

function scanSources(): SourceFile[] {
  return walk(srcRoot).map((full) => {
    const rel = normalize(relative(srcRoot, full));
    const text = readFileSync(full, "utf8");
    const imports: string[] = [];
    const importPattern = /(?:import|export)\s+(?:[^"']*?\s+from\s+)?["']([^"']+)["']/g;
    let match: RegExpExecArray | null;
    while ((match = importPattern.exec(text)) !== null) {
      imports.push(match[1]);
    }
    return { path: rel, imports };
  });
}

const forbidden: Record<string, (target: string) => boolean> = {
  domain: (target) =>
    target.startsWith("react") ||
    target.startsWith("next") ||
    target.startsWith("features/") ||
    target === "experience" ||
    target === "design-system" ||
    target === "infra" ||
    target === "app",
  experience: (target) =>
    target === "domain" ||
    target.startsWith("domain/") ||
    target === "infra" ||
    target.startsWith("infra/") ||
    target.startsWith("features/") ||
    target === "app" ||
    target === "auth",
  "design-system": (target) => target.startsWith("features/") || target === "admin" || target === "app",
  shared: (target) => target.startsWith("features/") || target === "admin" || target === "experience",
};

function stripExtension(target: string): string {
  return target.replace(/\.(ts|tsx|js|jsx|mjs)$/, "").replace(/\/index$/, "");
}

describe("module boundary contracts (MODULE-BOUNDARIES Rev 0.2)", () => {
  it("enforces directional import rules on all current source modules", () => {
    const violations: string[] = [];
    for (const file of scanSources()) {
      const sourceModule = moduleName(file.path);
      for (const specifier of file.imports) {
        const resolved = resolveImport(file.path, specifier);
        if (!resolved) {
          if ((sourceModule === "domain" || sourceModule.startsWith("domain/")) &&
              (specifier.startsWith("react") || specifier.startsWith("next"))) {
            violations.push(`${file.path}: domain imports ${specifier}`);
          }
          continue;
        }
        const target = stripExtension(resolved);
        const targetModule = moduleName(target);

        // Cross-feature private imports are forbidden.
        if (sourceModule.startsWith("features/") && targetModule.startsWith("features/") &&
            sourceModule !== targetModule) {
          violations.push(`${file.path}: cross-feature import ${specifier}`);
        }
        // Public route composition must not import admin code.
        if (file.path.startsWith("app/(public)") && (target === "admin" || target.startsWith("admin/"))) {
          violations.push(`${file.path}: public route imports admin ${specifier}`);
        }
        // Admin route composition must not import public feature internals.
        if (file.path.startsWith("app/(admin)") && targetModule.startsWith("features/")) {
          violations.push(`${file.path}: admin route imports feature ${specifier}`);
        }
        const rule = forbidden[sourceModule];
        if (rule?.(target)) {
          violations.push(`${file.path}: ${sourceModule} may not import ${specifier}`);
        }
      }
    }
    expect(violations).toEqual([]);
  });

  it("has no import cycles in source modules", () => {
    const files = scanSources();
    const graph = new Map<string, string[]>();
    for (const file of files) {
      const edges: string[] = [];
      for (const specifier of file.imports) {
        const resolved = resolveImport(file.path, specifier);
        if (resolved) {
          const target = stripExtension(resolved);
          edges.push(files.some((f) => stripExtension(f.path) === target) ? target : target);
        }
      }
      graph.set(stripExtension(file.path), edges);
    }
    const visiting = new Set<string>();
    const visited = new Set<string>();
    const cycles: string[] = [];
    const visit = (node: string, trail: string[]) => {
      if (visiting.has(node)) {
        cycles.push([...trail, node].join(" -> "));
        return;
      }
      if (visited.has(node)) return;
      visiting.add(node);
      for (const next of graph.get(node) ?? []) {
        if (graph.has(next)) visit(next, [...trail, node]);
      }
      visiting.delete(node);
      visited.add(node);
    };
    for (const node of graph.keys()) visit(node, []);
    expect(cycles).toEqual([]);
  });
});
