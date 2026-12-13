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
