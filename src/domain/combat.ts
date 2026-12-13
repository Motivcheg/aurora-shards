import { CombatEvent, CombatUnit, Side, SkillDef, UnitSpec } from "./types";
import { mulberry32 } from "./rng";

const CRIT_CHANCE = 0.1;
const CRIT_MUL = 1.5;
const TICK = 100;

export const MECH_DURATION_MS = 20000;
const MECH_ATK_MUL = 1.6;
const MECH_DEF_ADD = 10;

export interface CombatState {
  units: CombatUnit[];
  time: number;
  rng: () => number;
  over: boolean;
  win: boolean;
  potions: number;
  potionReadyAt: number;
  events: CombatEvent[];
  heroUid: number;
  mechAvailable: boolean;
  mechActive: boolean;
  mechUsed: boolean;
  mechEndsAt: number;
  mechBaseAtk: number;
  mechBaseDef: number;
}

let uidCounter = 1;
export function resetUids(): void {
  uidCounter = 1;
}

export function makeUnit(spec: UnitSpec, side: Side, at: number): CombatUnit {
  return {
    uid: uidCounter++,
    spec,
    side,
    hp: spec.hp,
    maxHp: spec.hp,
    atk: spec.atk,
    def: spec.def,
    atkCdMs: spec.atkCdMs,
    nextAtk: at + spec.atkCdMs,
    skill: spec.skill,
    skillReadyAt: at,
    skillUsesLeft: spec.skill ? spec.skill.uses : 0,
    ult: spec.ult,
    ultReadyAt: at,
    ultUsesLeft: spec.ult ? spec.ult.uses : 0,
    buffMul: 1,
    buffAttacksLeft: 0,
    alive: true
  };
}

export function createBattle(cfg: {
  hero: UnitSpec;
  ally?: UnitSpec;
  enemies: UnitSpec[];
  seed: number;
  mech?: boolean;
}): CombatState {
  const units: CombatUnit[] = [];
  const hero = makeUnit(cfg.hero, "hero", 0);
  units.push(hero);
  if (cfg.ally) units.push(makeUnit(cfg.ally, "hero", 0));
  for (const e of cfg.enemies) units.push(makeUnit(e, "enemy", 0));
  return {
    units,
    time: 0,
    rng: mulberry32(cfg.seed),
    over: false,
    win: false,
    potions: 3,
    potionReadyAt: 0,
    events: [],
    heroUid: hero.uid,
    mechAvailable: !!cfg.mech,
    mechActive: false,
    mechUsed: false,
    mechEndsAt: 0,
    mechBaseAtk: 0,
    mechBaseDef: 0
  };
}

function heroOf(s: CombatState): CombatUnit {
  return s.units.find((u) => u.uid === s.heroUid)!;
}

function targetOf(s: CombatState, unit: CombatUnit): CombatUnit | undefined {
  return s.units.find((u) => u.side !== unit.side && u.alive);
}

export function dmgOf(atk: number, power: number, def: number, crit: boolean): number {
  const base = Math.round((atk * power * 100) / (100 + def));
  return crit ? Math.round(base * CRIT_MUL) : base;
}

function doAttack(s: CombatState, a: CombatUnit, power: number, skillName?: string): void {
  const t = targetOf(s, a);
  if (!t) return;
  const crit = a.side === "hero" && s.rng() < CRIT_CHANCE;
  const mul = a.buffAttacksLeft > 0 ? a.buffMul : 1;
  const amount = dmgOf(a.atk, power * mul, t.def, crit);
  if (a.buffAttacksLeft > 0) a.buffAttacksLeft--;
  t.hp = Math.max(0, t.hp - amount);
  s.events.push({ kind: "damage", from: a.spec.name, to: t.spec.name, amount, crit, skill: skillName });
  if (t.hp === 0) {
    t.alive = false;
    s.events.push({ kind: "death", to: t.spec.name });
  }
}

function applySkill(s: CombatState, u: CombatUnit, sk: SkillDef, now: number): void {
  u.skillReadyAt = now + sk.cdMs;
  u.skillUsesLeft--;
  if (sk.kind === "burst") {
    doAttack(s, u, sk.power, sk.name);
  } else if (sk.kind === "buffAtk") {
    u.buffMul = sk.buffMul ?? 2;
    u.buffAttacksLeft = sk.buffAttacks ?? 3;
    s.events.push({ kind: "buff", from: u.spec.name, skill: sk.name });
  } else if (sk.kind === "summon" && sk.ally) {
    const ally = makeUnit(sk.ally, "hero", now);
    s.units.push(ally);
    s.events.push({ kind: "summon", skill: sk.name, from: ally.spec.name });
  }
}

function castSkill(s: CombatState, u: CombatUnit, now: number): void {
  const sk = u.skill;
  if (sk && u.skillUsesLeft > 0 && now >= u.skillReadyAt) {
    applySkill(s, u, sk, now);
    return;
  }
  const ult = u.ult;
  if (ult && u.ultUsesLeft > 0 && now >= u.ultReadyAt) {
    u.ultReadyAt = now + ult.cdMs;
    u.ultUsesLeft--;
    applySkill(s, u, ult, now);
  }
}

export type SkillSlot = "skill" | "ult";

export function castSkillNow(s: CombatState, uid: number, now: number, which: SkillSlot = "ult"): boolean {
  const u = s.units.find((x) => x.uid === uid);
  if (!u || !u.alive || s.over) return false;
  if (which === "ult") {
    const ult = u.ult;
    if (!ult || u.ultUsesLeft <= 0 || now < u.ultReadyAt) return false;
    u.ultReadyAt = now + ult.cdMs;
    u.ultUsesLeft--;
    applySkill(s, u, ult, now);
    return true;
  }
  const sk = u.skill;
  if (!sk || u.skillUsesLeft <= 0 || now < u.skillReadyAt) return false;
  applySkill(s, u, sk, now);
  return true;
}

export function activateMech(s: CombatState, now: number): boolean {
  if (!s.mechAvailable || s.mechUsed || s.over) return false;
  const h = heroOf(s);
  if (!h.alive) return false;
  s.mechUsed = true;
  s.mechActive = true;
  s.mechEndsAt = now + MECH_DURATION_MS;
  s.mechBaseAtk = h.atk;
  s.mechBaseDef = h.def;
  h.atk = Math.round(h.atk * MECH_ATK_MUL * 10) / 10;
  h.def = h.def + MECH_DEF_ADD;
  s.events.push({ kind: "mech", from: h.spec.name, skill: "Мех развёрнут!" });
  return true;
}

export function usePotion(s: CombatState, now: number): boolean {
  if (s.over || s.potions <= 0 || now < s.potionReadyAt) return false;
  const h = heroOf(s);
  if (h.hp >= h.maxHp) return false;
  s.potions--;
  s.potionReadyAt = now + 5000;
  h.hp = Math.min(h.maxHp, h.hp + Math.round(h.maxHp * 0.4));
  s.events.push({ kind: "potion", from: h.spec.name });
  return true;
}

export function stepUnit(s: CombatState, u: CombatUnit, now: number): void {
  if (!u.alive || s.over) return;
  while (u.nextAtk <= now && u.alive && !s.over) {
    castSkill(s, u, now);
    if (s.over) return;
    if (!targetOf(s, u)) return;
    doAttack(s, u, 1);
    u.nextAtk += u.atkCdMs;
    if (now - u.nextAtk > 10000) u.nextAtk = now + u.atkCdMs;
  }
}

export function tick(s: CombatState, until: number): CombatEvent[] {
  const out: CombatEvent[] = [];
  if (s.over) return out;
  while (s.time < until) {
    s.time += TICK;
    for (const u of [...s.units]) stepUnit(s, u, s.time);
    const h = heroOf(s);
    if (s.mechActive && s.time >= s.mechEndsAt) {
      s.mechActive = false;
      h.atk = s.mechBaseAtk;
      h.def = s.mechBaseDef;
      s.events.push({ kind: "mech", from: h.spec.name, skill: "Мех отошёл на базу" });
    }
    if (!h.alive) {
      s.over = true;
      s.win = false;
      s.events.push({ kind: "end", win: false });
    } else if (!s.units.some((u) => u.side === "enemy" && u.alive)) {
      s.over = true;
      s.win = true;
      s.events.push({ kind: "end", win: true });
    }
  }
  out.push(...s.events);
  s.events = [];
  return out;
}

export function livingEnemies(s: CombatState): CombatUnit[] {
  return s.units.filter((u) => u.side === "enemy" && u.alive);
}

export interface Reward { xp: number; ore: number }
export function rewardsOf(specs: UnitSpec[], table: Record<string, Reward>): Reward {
  const r: Reward = { xp: 0, ore: 0 };
  for (const sp of specs) {
    const t = table[sp.id];
    if (t) { r.xp += t.xp; r.ore += t.ore; }
  }
  return r;
}
