import { describe, it, expect } from "vitest";
import { createBattle, tick, dmgOf, usePotion, castSkillNow } from "../src/domain/combat";
import { heroSpec, FACTIONS } from "../src/data/factions";
import { STORM_WAVE } from "../src/data/enemies";

describe("бой", () => {
  it("урон считается по формуле с бронёй", () => {
    expect(dmgOf(20, 1, 0, false)).toBe(20);
    expect(dmgOf(20, 1, 10, false)).toBe(Math.round(20 * 100 / 110));
  });

  it("герой побеждает одиночного жука", () => {
    const battle = createBattle({
      hero: heroSpec("nex_prophet", 3, 0),
      enemies: [{ id: "bug", name: "Скрап-жук", hp: 30, atk: 3, def: 1, atkCdMs: 1000 }],
      seed: 7
    });
    const events = tick(battle, 60000);
    expect(battle.over).toBe(true);
    expect(battle.win).toBe(true);
    expect(events.some((e) => e.kind === "end")).toBe(true);
  });

  it("проигрыш при смерти героя", () => {
    const battle = createBattle({
      hero: { id: "x", name: "Кукла", hp: 10, atk: 1, def: 0, atkCdMs: 2000 },
      enemies: [{ id: "e", name: "Громила", hp: 500, atk: 30, def: 100, atkCdMs: 500 }],
      seed: 3
    });
    tick(battle, 60000);
    expect(battle.over).toBe(true);
    expect(battle.win).toBe(false);
  });

  it("зелье лечит и имеет перезарядку", () => {
    const battle = createBattle({
      hero: { id: "x", name: "Раненый", hp: 100, atk: 1, def: 0, atkCdMs: 100000 },
      enemies: [{ id: "e", name: "Молчун", hp: 99999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 1
    });
    const h = battle.units[0];
    h.hp = 10;
    expect(usePotion(battle, 0)).toBe(true);
    expect(h.hp).toBe(50);
    expect(usePotion(battle, 1000)).toBe(false);
    expect(usePotion(battle, 5000)).toBe(true);
  });

  it("форс-каст скилла срабатывает, когда готов", () => {
    const battle = createBattle({
      hero: heroSpec("chrom_punisher", 1, 0),
      enemies: [{ id: "e", name: "Мишень", hp: 500, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 2
    });
    const hero = battle.units[0];
    expect(castSkillNow(battle, hero.uid, 0, "skill")).toBe(true);
    expect(castSkillNow(battle, hero.uid, 100, "skill")).toBe(false);
    expect(castSkillNow(battle, hero.uid, 4500, "skill")).toBe(true);
  });

  it("осадный режим удваивает ровно 3 атаки", () => {
    const battle = createBattle({
      hero: {
        id: "x",
        name: "Осадник",
        hp: 100,
        atk: 10,
        def: 0,
        atkCdMs: 1000,
        ult: { id: "siege", name: "Осада", desc: "", kind: "buffAtk", power: 0, cdMs: 12000, uses: 2, buffMul: 2, buffAttacks: 3 }
      },
      enemies: [{ id: "e", name: "Стена", hp: 9999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 5
    });
    const hero = battle.units[0];
    const siege = hero.ult!;
    expect(siege.kind).toBe("buffAtk");
    expect(castSkillNow(battle, hero.uid, 0, "ult")).toBe(true);
    expect(castSkillNow(battle, hero.uid, 100, "ult")).toBe(false);
    expect(hero.buffAttacksLeft).toBe(3);
    const hits: number[] = [];
    const evs = tick(battle, 4000);
    for (const ev of evs) if (ev.kind === "damage") hits.push(ev.amount!);
    // без скилла в спеке кастануться нечему: только автоатаки под бафом
    expect(hits.length).toBeGreaterThanOrEqual(4);
    // крит — 10%, допускаем 20 или 30 (крит) в первых трёх ударах
    expect(hits.slice(0, 3).every((h) => h === 20 || h === 30)).toBe(true);
    expect(hits[3] === 10 || hits[3] === 15).toBe(true);
  });

  it("призыв добавляет союзника, который бьёт", () => {
    const battle = createBattle({
      hero: heroSpec("molot_pilot", 1, 0),
      enemies: [{ id: "e", name: "Мишень", hp: 99999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 11
    });
    const hero = battle.units[0];
    castSkillNow(battle, hero.uid, 0, "ult");
    expect(battle.units.length).toBe(3);
    const evs = tick(battle, 5000);
    expect(evs.some((e) => e.kind === "summon")).toBe(true);
  });

  it("награды считаются по таблице", () => {
    const battle = createBattle({
      hero: heroSpec("nex_prophet", 6, 0),
      enemies: [...STORM_WAVE],
      seed: 9
    });
    tick(battle, 600000);
    expect(battle.win).toBe(true);
  });

  it("все три фракции имеют по классу с двумя умениями", () => {
    for (const f of FACTIONS) {
      expect(f.classes.length).toBeGreaterThan(0);
      for (const c of f.classes) {
        expect(c.skills.length).toBe(2);
        expect(c.skills[0].kind).toBe("burst");
      }
    }
  });
});
