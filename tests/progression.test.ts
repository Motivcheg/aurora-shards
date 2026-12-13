import { describe, it, expect } from "vitest";
import { xpForLevel, statAt } from "../src/domain/progression";
import { buffAfter } from "../src/domain/storm";

describe("прогрессия", () => {
  it("порог опыта растёт линейно", () => {
    expect(xpForLevel(1)).toBe(50);
    expect(xpForLevel(2)).toBe(80);
    expect(xpForLevel(5)).toBe(170);
  });

  it("статы растут по уровню", () => {
    const s1 = statAt({ hp: 90, atk: 14, def: 6 }, { hp: 8, atk: 2.4, def: 0.8 }, 1);
    const s3 = statAt({ hp: 90, atk: 14, def: 6 }, { hp: 8, atk: 2.4, def: 0.8 }, 3);
    expect(s1.hp).toBe(90);
    expect(s3.hp).toBe(106);
    expect(s3.atk).toBeCloseTo(18.8, 5);
  });

  it("баф фракции копится до 15% и сбрасывается при поражении", () => {
    expect(buffAfter(true, 0)).toBe(5);
    expect(buffAfter(true, 10)).toBe(15);
    expect(buffAfter(true, 15)).toBe(15);
    expect(buffAfter(false, 10)).toBe(0);
  });
});
