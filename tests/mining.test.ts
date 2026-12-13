import { describe, it, expect } from "vitest";
import { rollMine, generateVeins, VEIN_START, GUARD_CHANCE } from "../src/domain/mining";
import { mulberry32 } from "../src/domain/rng";

describe("добыча", () => {
  it("детерминирована по сиду", () => {
    const a = rollMine(mulberry32(7), VEIN_START);
    const b = rollMine(mulberry32(7), VEIN_START);
    expect(a).toEqual(b);
  });

  it("руда не превышает запас жилы", () => {
    const r = rollMine(mulberry32(1), 1);
    expect(r.ore).toBeLessThanOrEqual(1);
    expect(r.ore).toBeGreaterThanOrEqual(0);
  });

  it("руда выдаётся только из непустой жилы", () => {
    const r = rollMine(mulberry32(1), 0);
    expect(r.ore).toBe(0);
  });

  it("доля стражей примерно равна шансу", () => {
    let guards = 0;
    for (let seed = 0; seed < 1000; seed++) {
      if (rollMine(mulberry32(seed), VEIN_START).guard) guards++;
    }
    const rate = guards / 1000;
    expect(rate).toBeGreaterThan(GUARD_CHANCE - 0.05);
    expect(rate).toBeLessThan(GUARD_CHANCE + 0.05);
  });
});

describe("богатые жилы", () => {
  it("богатая жила даёт больше базовой руды", () => {
    const rich = rollMine(mulberry32(7), VEIN_START, true);
    const plain = rollMine(mulberry32(7), VEIN_START);
    expect(rich.ore).toBeGreaterThan(plain.ore);
  });

  it("богатая добыча клампится запасом", () => {
    const r = rollMine(mulberry32(1), 1, true);
    expect(r.ore).toBeLessThanOrEqual(1);
  });

  it("стражи в богатых жилах чаще", () => {
    let g = 0;
    for (let seed = 0; seed < 1000; seed++) if (rollMine(mulberry32(seed), VEIN_START, true).guard) g++;
    const rate = g / 1000;
    expect(rate).toBeGreaterThan(0.30);
    expect(rate).toBeLessThan(0.40);
  });

  it("generateVeins детерминирован по сиду", () => {
    const a = generateVeins(mulberry32(777));
    const b = generateVeins(mulberry32(777));
    expect(a).toEqual(b);
    expect(a.length).toBe(8);
  });

  it("доля богатых жил около 15%", () => {
    let rich = 0;
    for (let seed = 0; seed < 1000; seed++) rich += generateVeins(mulberry32(seed)).filter(Boolean).length;
    const rate = rich / 8000;
    expect(rate).toBeGreaterThan(0.10);
    expect(rate).toBeLessThan(0.20);
  });
});
