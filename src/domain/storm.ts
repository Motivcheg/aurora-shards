export const STORM_BUFF_PCT = 5;

export function buffAfter(win: boolean, current: number): number {
  return win ? Math.min(15, current + STORM_BUFF_PCT) : 0;
}
