import { describe, it, expect } from "vitest";

const raw = import.meta.glob(["/index.html", "/src/**/*.ts"], { query: "?raw", import: "default", eager: true }) as Record<string, string>;

const elRe = /\bel\("([a-z-]+)"\)/g;
const idRe = /id="([a-z-]+)"/g;
const used = new Set<string>();
const defined = new Set<string>();
for (const [path, text] of Object.entries(raw)) {
  if (path.endsWith(".ts")) {
    for (const m of text.matchAll(elRe)) used.add(m[1]);
  }
  for (const m of text.matchAll(idRe)) defined.add(m[1]);
}

describe("DOM", () => {
  it("все id, используемые в el(), существуют в разметке", () => {
    for (const id of used) {
      expect(defined.has(id), "нет #" + id).toBe(true);
    }
  });
});
