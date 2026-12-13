export function xpForLevel(level: number): number {
  return 50 + 30 * (level - 1);
}

export interface StatBase { hp: number; atk: number; def: number }
export interface StatGrowth { hp: number; atk: number; def: number }

export function statAt(base: StatBase, growth: StatGrowth, level: number): StatBase {
  const k = level - 1;
  return {
    hp: Math.round(base.hp + growth.hp * k),
    atk: Math.round((base.atk + growth.atk * k) * 10) / 10,
    def: Math.round((base.def + growth.def * k) * 10) / 10
  };
}
