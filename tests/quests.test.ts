import { describe, it, expect } from "vitest";
import { advanceOreQuest, oreQuestReady, ORE_QUEST_GOAL, ORE_QUEST_REWARD } from "../src/domain/quests";

describe("рудный заказ", () => {
  it("считает добычу только после первого квеста", () => {
    expect(advanceOreQuest({ questDone: false }, 5)).toBe(0);
    expect(advanceOreQuest({ questDone: true }, 5)).toBe(5);
    expect(advanceOreQuest({ questDone: true, questOre: 10 }, 4)).toBe(14);
  });

  it("после сдачи прогресс не растёт", () => {
    expect(advanceOreQuest({ questDone: true, quest2Done: true, questOre: 20 }, 5)).toBe(20);
  });

  it("готов к сдаче только при достижении цели", () => {
    expect(oreQuestReady(19)).toBe(false);
    expect(oreQuestReady(20)).toBe(true);
    expect(oreQuestReady(undefined)).toBe(false);
  });

  it("цель и награда заданы константами", () => {
    expect(ORE_QUEST_GOAL).toBe(20);
    expect(ORE_QUEST_REWARD).toBe(25);
  });
});
