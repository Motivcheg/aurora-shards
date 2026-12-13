export type Side = "hero" | "enemy";
export type SkillKind = "burst" | "buffAtk" | "summon";

export interface SkillDef {
  id: string;
  name: string;
  desc: string;
  kind: SkillKind;
  power: number;
  cdMs: number;
  uses: number;
  buffMul?: number;
  buffAttacks?: number;
  ally?: UnitSpec;
}

export interface UnitSpec {
  id: string;
  name: string;
  hp: number;
  atk: number;
  def: number;
  atkCdMs: number;
  skill?: SkillDef;
  ult?: SkillDef;
}

export interface CombatUnit {
  ult?: SkillDef;
  ultReadyAt: number;
  ultUsesLeft: number;
  uid: number;
  spec: UnitSpec;
  side: Side;
  hp: number;
  maxHp: number;
  atk: number;
  def: number;
  atkCdMs: number;
  nextAtk: number;
  skill?: SkillDef;
  skillReadyAt: number;
  skillUsesLeft: number;
  buffMul: number;
  buffAttacksLeft: number;
  alive: boolean;
}

export interface CombatEvent {
  kind: "damage" | "skill" | "summon" | "buff" | "death" | "end" | "potion" | "mech";
  from?: string;
  to?: string;
  amount?: number;
  skill?: string;
  crit?: boolean;
  win?: boolean;
}
