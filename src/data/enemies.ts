import { UnitSpec } from "../domain/types";

export interface Reward { xp: number; ore: number }

export const ENEMY_TABLE: Record<string, Reward> = {
  scrap_bug: { xp: 14, ore: 1 },
  burix_ranger: { xp: 20, ore: 2 },
  core_keeper: { xp: 100, ore: 12 }
};

const BUG: UnitSpec = { id: "scrap_bug", name: "Скрап-жук", hp: 42, atk: 5, def: 2, atkCdMs: 1300 };
const RANGER: UnitSpec = { id: "burix_ranger", name: "Бурикс-рейнджер", hp: 58, atk: 7, def: 3, atkCdMs: 1500 };
const KEEPER: UnitSpec = { id: "core_keeper", name: "Хранитель Ядра", hp: 260, atk: 9, def: 6, atkCdMs: 1300 };

export const PATROL_MOBS: UnitSpec[] = [BUG, BUG, BUG, RANGER];
export const STORM_WAVE: UnitSpec[] = [BUG, RANGER, KEEPER];
