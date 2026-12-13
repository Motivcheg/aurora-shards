export const MINE_TIME_MS = 2000;
export const VEIN_START = 5;
export const GUARD_CHANCE = 0.25;

export interface MineRoll {
  ore: number;
  guard: boolean;
}

export function rollMine(rng: () => number, veinAmount: number): MineRoll {
  const rich = rng() < 0.35 ? 1 : 0;
  const ore = Math.min(veinAmount, 1 + rich);
  return { ore, guard: rng() < GUARD_CHANCE && ore > 0 };
}

export const RARE_VEIN_START = 12;
export const RARE_MINE_TIME_MS = 3500;
export const RARE_GUARD_CHANCE = 0.5;

export function rollMineRare(rng: () => number, veinAmount: number): MineRoll {
  const rich = rng() < 0.35 ? 2 : 0;
  const ore = Math.min(veinAmount, 4 + rich);
  return { ore, guard: rng() < RARE_GUARD_CHANCE && ore > 0 };
}
