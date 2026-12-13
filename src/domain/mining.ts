export const MINE_TIME_MS = 2000;
export const VEIN_START = 5;
export const GUARD_CHANCE = 0.25;
export const RICH_VEIN_CHANCE = 0.15;
export const RICH_GUARD_CHANCE = 0.35;

export interface MineRoll {
  ore: number;
  guard: boolean;
}

export function rollMine(rng: () => number, veinAmount: number, rich = false): MineRoll {
  const bonus = rng() < 0.35 ? 1 : 0;
  const ore = Math.min(veinAmount, (rich ? 2 : 1) + bonus);
  return { ore, guard: ore > 0 && rng() < (rich ? RICH_GUARD_CHANCE : GUARD_CHANCE) };
}

export function generateVeins(rng: () => number, count = 8): boolean[] {
  const flags: boolean[] = [];
  for (let i = 0; i < count; i++) flags.push(rng() < RICH_VEIN_CHANCE);
  return flags;
}
