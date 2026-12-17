import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

const root = resolve(__dirname, "../..");

function readJson(file: string): Record<string, unknown> {
  return JSON.parse(readFileSync(resolve(root, file), "utf8")) as Record<string, unknown>;
}

describe("T001 foundation pins", () => {
  it("uses the pinned framework and tooling versions from TDR-003", () => {
    const pkg = readJson("package.json") as {
      dependencies: Record<string, string>;
      devDependencies: Record<string, string>;
    };

    expect(pkg.dependencies.next).toBe("16.5.3");
    expect(pkg.dependencies.react).toBe("19.3.1");
    expect(pkg.dependencies["react-dom"]).toBe("19.3.1");
    expect(pkg.devDependencies.typescript).toBe("5.9.3");
    expect(pkg.devDependencies.eslint).toBe("10.17.0");
    expect(pkg.devDependencies["eslint-config-next"]).toBe("16.5.3");
    expect(pkg.devDependencies.vitest).toBe("5.1.2");
    expect(pkg.devDependencies["@testing-library/react"]).toBe("16.3.3");
    expect(pkg.devDependencies["@playwright/test"]).toBe("1.66.0");
  });

  it("keeps TypeScript strict and maps the @ alias to src", () => {
    const tsconfig = readJson("tsconfig.json") as {
      compilerOptions: { strict?: boolean; noEmit?: boolean; paths?: Record<string, string[]> };
    };

    expect(tsconfig.compilerOptions.strict).toBe(true);
    expect(tsconfig.compilerOptions.noEmit).toBe(true);
    expect(tsconfig.compilerOptions.paths?.["@/*"]).toEqual(["./src/*"]);
  });

  it("does not install animation or 3D frameworks in T001", () => {
    const pkg = readJson("package.json") as {
      dependencies: Record<string, string>;
      devDependencies: Record<string, string>;
    };
    const all = { ...pkg.dependencies, ...pkg.devDependencies };

    for (const deferred of ["gsap", "three", "@react-three/fiber", "@react-three/drei", "lenis"]) {
      expect(all[deferred]).toBeUndefined();
    }
  });
});
