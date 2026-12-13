import { describe, it, expect } from "vitest";
import { rollMine, rollMineRare, VEIN_START, GUARD_CHANCE, RARE_VEIN_START, RARE_GUARD_CHANCE } from "../src/domain/mining";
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

describe("редкая жила", () => {
  it("даёт 4–6 руды при большом запасе", () => {
    for (let seed = 0; seed < 200; seed++) {
      const r = rollMineRare(mulberry32(seed), RARE_VEIN_START);
      expect(r.ore).toBeGreaterThanOrEqual(4);
      expect(r.ore).toBeLessThanOrEqual(6);
    }
  });

  it("не превышает запас жилы", () => {
    const r = rollMineRare(mulberry32(1), 3);
    expect(r.ore).toBe(3);
  });

  it("детерминирована по сиду", () => {
    const a = rollMineRare(mulberry32(9), RARE_VEIN_START);
    const b = rollMineRare(mulberry32(9), RARE_VEIN_START);
    expect(a).toEqual(b);
  });

  it("страж у редкой жилы встречается примерно в два раза чаще", () => {
    let guards = 0;
    for (let seed = 0; seed < 1000; seed++) {
      if (rollMineRare(mulberry32(seed), RARE_VEIN_START).guard) guards++;
    }
    const rate = guards / 1000;
    expect(rate).toBeGreaterThan(RARE_GUARD_CHANCE - 0.05);
    expect(rate).toBeLessThan(RARE_GUARD_CHANCE + 0.05);
  });
});
