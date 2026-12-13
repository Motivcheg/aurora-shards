import { describe, it, expect } from "vitest";
import { createBattle, activateMech, tick, MECH_DURATION_MS } from "../src/domain/combat";
import { UnitSpec } from "../src/domain/types";

const hero: UnitSpec = { id: "t_hero", name: "Танк", hp: 200, atk: 10, def: 5, atkCdMs: 1000 };
const enemy: UnitSpec = { id: "t_enemy", name: "Моб", hp: 30, atk: 3, def: 2, atkCdMs: 1200 };

describe("мех", () => {
  it("баффает героя и не активируется дважды", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 1, mech: true });
    expect(activateMech(s, 0)).toBe(true);
    const h = s.units.find((u) => u.uid === s.heroUid)!;
    expect(h.atk).toBeCloseTo(16, 5);
    expect(h.def).toBe(15);
    expect(s.mechUsed).toBe(true);
    expect(s.mechActive).toBe(true);
    expect(activateMech(s, 100)).toBe(false);
    const events = tick(s, 100);
    expect(events.some((e) => e.kind === "mech")).toBe(true);
  });

  it("бафф снимается через 20 секунд", () => {
    const s = createBattle({ hero, enemies: [{ ...enemy, hp: 10000 }], seed: 2, mech: true });
    expect(activateMech(s, 0)).toBe(true);
    tick(s, MECH_DURATION_MS + 100);
    const h = s.units.find((u) => u.uid === s.heroUid)!;
    expect(h.atk).toBe(10);
    expect(h.def).toBe(5);
    expect(s.mechActive).toBe(false);
  });

  it("без собранного меха активация невозможна", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 3 });
    expect(activateMech(s, 0)).toBe(false);
  });

  it("активация невозможна в завершённом бою", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 4, mech: true });
    tick(s, 100000);
    expect(s.over).toBe(true);
    expect(activateMech(s, s.time)).toBe(false);
  });
});
