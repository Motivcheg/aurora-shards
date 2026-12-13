import { describe, it, expect } from "vitest";
import { rollMine, VEIN_START, GUARD_CHANCE } from "../src/domain/mining";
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
