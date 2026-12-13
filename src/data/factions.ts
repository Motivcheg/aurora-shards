import { SkillDef, UnitSpec } from "../domain/types";
import { StatBase, StatGrowth } from "../domain/progression";

export interface ClassDef {
  id: string;
  name: string;
  role: string;
  desc: string;
  base: StatBase;
  growth: StatGrowth;
  atkCdMs: number;
  skills: SkillDef[];
}

export interface FactionDef {
  id: string;
  name: string;
  motto: string;
  desc: string;
  perk: string;
  color: string;
  classes: ClassDef[];
}

export function classById(id: string): ClassDef {
  for (const f of FACTIONS) {
    const c = f.classes.find((x) => x.id === id);
    if (c) return c;
  }
  throw new Error("class not found: " + id);
}

export function factionOf(classId: string): FactionDef {
  const f = FACTIONS.find((f) => f.classes.some((c) => c.id === classId));
  if (!f) throw new Error("faction not found for " + classId);
  return f;
}

export function heroSpec(classId: string, level: number, buffPct: number): UnitSpec {
  const c = classById(classId);
  const hp = Math.round(c.base.hp + c.growth.hp * (level - 1));
  const atk = Math.round((c.base.atk + c.growth.atk * (level - 1)) * (1 + buffPct / 100) * 10) / 10;
  const def = Math.round((c.base.def + c.growth.def * (level - 1)) * (1 + buffPct / 100) * 10) / 10;
  return {
    id: c.id,
    name: c.name,
    hp,
    atk,
    def,
    atkCdMs: c.atkCdMs,
    skill: c.skills[0],
    ult: c.skills[1]
  };
}

const NEX_SATELLITE: UnitSpec = { id: "nex_satellite", name: "Спутник Нексуса", hp: 160, atk: 13, def: 4, atkCdMs: 1400 };
const MOLOT_DRONE: UnitSpec = { id: "molot_drone", name: "Молот-дрон", hp: 220, atk: 11, def: 9, atkCdMs: 1500 };

export const FACTIONS: FactionDef[] = [
  {
    id: "nex",
    name: "Дети Нексуса",
    motto: "Искра не гаснет",
    desc: "Духовная цивилизация, черпающая силу из Кристалла Искры. Маги Нексуса призывают летающих Спутников — сущностей, способных переломить бой.",
    perk: "Призыв Спутника и чистая магия Искры",
    color: "#c9a2ff",
    classes: [
      {
        id: "nex_prophet",
        name: "Проповедник",
        role: "Маг-призыватель",
        desc: "Жжёт цель разрядами Искры и в решающий момент призывает Спутника Нексуса.",
        base: { hp: 90, atk: 14, def: 6 },
        growth: { hp: 8, atk: 2.4, def: 0.8 },
        atkCdMs: 1100,
        skills: [
          { id: "spark_hand", name: "Длань Искры", desc: "Мощный разряд по цели.", kind: "burst", power: 2.0, cdMs: 4000, uses: 8 },
          { id: "summon_satellite", name: "Спутник Нексуса", desc: "Призывает Спутника — он сражается до конца боя.", kind: "summon", power: 0, cdMs: 15000, uses: 1, ally: NEX_SATELLITE }
        ]
      }
    ]
  },
  {
    id: "chrom",
    name: "Хром-Легион",
    motto: "Плоть — слабость",
    desc: "Империя киборгов, заменивших плоть сталью. Никакой магии — только железо, дисциплина и осадный огонь.",
    perk: "Осадный режим: кратковременный двойной урон",
    color: "#ff8a6a",
    classes: [
      {
        id: "chrom_punisher",
        name: "Каратель",
        role: "Штурмовой киборг",
        desc: "Кромсает цель резаком, а затем раскладывается в осадную пушку, удваивая урон.",
        base: { hp: 140, atk: 15, def: 9 },
        growth: { hp: 12, atk: 2.2, def: 1.2 },
        atkCdMs: 1200,
        skills: [
          { id: "impulse_cut", name: "Импульсный разрез", desc: "Тяжёлый удар резаком.", kind: "burst", power: 1.8, cdMs: 4500, uses: 8 },
          { id: "siege_mode", name: "Осадный режим", desc: "Следующие 3 атаки наносят двойной урон.", kind: "buffAtk", power: 0, cdMs: 12000, uses: 2, buffMul: 2.0, buffAttacks: 3 }
        ]
      }
    ]
  },
  {
    id: "molot",
    name: "Гильдия Молотов",
    motto: "Сталь, порядок, руда",
    desc: "Союз низкорослых инженеров: половина технологий, половина упрямства. Их мечта — шагающий мех, пока же — боевые дроны.",
    perk: "Танк-пилот: дрон-щит и живучесть",
    color: "#6ad2ff",
    classes: [
      {
        id: "molot_pilot",
        name: "Пилот",
        role: "Танк-инженер",
        desc: "Пробивает любую оборону молотом и вызывает дежурный дрон на подмогу.",
        base: { hp: 170, atk: 12, def: 11 },
        growth: { hp: 14, atk: 1.8, def: 1.4 },
        atkCdMs: 1250,
        skills: [
          { id: "shield_break", name: "Пробой щита", desc: "Удар, ломающий броню.", kind: "burst", power: 1.6, cdMs: 4000, uses: 8 },
          { id: "call_drone", name: "Молот-дрон", desc: "Призывает дежурный дрон с крепкой бронёй.", kind: "summon", power: 0, cdMs: 15000, uses: 1, ally: MOLOT_DRONE }
        ]
      }
    ]
  }
];
