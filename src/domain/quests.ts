export const Q2_GOAL = 15;
export const Q2_REWARD_ORE = 30;
export const Q2_REWARD_XP = 100;

export interface Quest2 {
  taken: boolean;
  mined: number;
  done: boolean;
}

export function quest2Fresh(): Quest2 {
  return { taken: false, mined: 0, done: false };
}

export function quest2Accept(q: Quest2): Quest2 {
  return q.done ? q : { ...q, taken: true };
}

export function quest2Mine(q: Quest2, ore: number): Quest2 {
  if (!q.taken || q.done || ore <= 0) return q;
  return { ...q, mined: Math.min(Q2_GOAL, q.mined + ore) };
}

export function quest2Ready(q: Quest2): boolean {
  return q.taken && !q.done && q.mined >= Q2_GOAL;
}
