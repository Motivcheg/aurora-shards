export const ORE_QUEST_GOAL = 20;
export const ORE_QUEST_REWARD = 25;

export interface OreQuestState {
  questDone: boolean;
  quest2Done?: boolean;
  questOre?: number;
}

export function advanceOreQuest(s: OreQuestState, ore: number): number {
  if (!s.questDone || s.quest2Done) return s.questOre ?? 0;
  return (s.questOre ?? 0) + ore;
}

export function oreQuestReady(questOre: number | undefined): boolean {
  return (questOre ?? 0) >= ORE_QUEST_GOAL;
}
