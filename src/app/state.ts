import { persist, load, wipe } from "../services/save";
import type { Quest2 } from "../domain/quests";

export const SAVE_KEY = "aurora_shards_save_v1";

export interface GameState {
  faction?: string;
  classId?: string;
  level: number;
  xp: number;
  ore: number;
  skillTiers: Record<string, number>;
  questKilled: number;
  questDone: boolean;
  factionBuff: number;
  totalWins: number;
  pbDefeatedAt?: number;
  mechOwned?: boolean;
  quest2?: Quest2;
}

export function freshState(): GameState {
  return {
    level: 1,
    xp: 0,
    ore: 0,
    skillTiers: {},
    questKilled: 0,
    questDone: false,
    factionBuff: 0,
    totalWins: 0
  };
}

export function loadState(): GameState {
  const s = load<GameState>(SAVE_KEY);
  return s ? { ...freshState(), ...s } : freshState();
}

export function persistState(s: GameState): void {
  persist(SAVE_KEY, s);
}

export function resetState(): void {
  wipe(SAVE_KEY);
}
