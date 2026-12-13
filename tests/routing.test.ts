import { describe, it, expect } from "vitest";

const raw = import.meta.glob(["/index.html", "/src/**/*.ts"], { query: "?raw", import: "default", eager: true }) as Record<string, string>;

const actionRe = /data-action="([a-zA-Z]+)"/g;
const datasetRe = /dataset\.action = "([a-zA-Z]+)"/g;
const used = new Set<string>();
for (const text of Object.values(raw)) {
  for (const m of text.matchAll(actionRe)) used.add(m[1]);
  for (const m of text.matchAll(datasetRe)) used.add(m[1]);
}

const mainTs = raw["/src/main.ts"];
expect(mainTs).toBeTruthy();
const regMatch = mainTs.match(/const actions: Record<string, \(dataset: DOMStringMap\) => void> = \{([\s\S]*?)\n\};/);
expect(regMatch).toBeTruthy();
const defined = new Set<string>();
if (regMatch) {
  for (const m of regMatch[1].matchAll(/\n\s{2}([a-zA-Z]+):/g)) defined.add(m[1]);
}

describe("роутинг", () => {
  it("каждый data-action имеет обработчик в реестре", () => {
    for (const a of used) {
      expect(defined.has(a), "нет обработчика для " + a).toBe(true);
    }
  });

  it("нет мёртвых обработчиков", () => {
    for (const a of defined) {
      expect(used.has(a), "обработчик без использования: " + a).toBe(true);
    }
  });
});
