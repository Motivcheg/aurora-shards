import { describe, it, expect } from "vitest";
import { quest2Fresh, quest2Accept, quest2Mine, quest2Ready, Q2_GOAL, Q2_REWARD_ORE } from "../src/domain/quests";

describe("квест Куратора «Рудная лихорадка»", () => {
  it("руда считается только после принятия", () => {
    let q = quest2Fresh();
    q = quest2Mine(q, 10);
    expect(q.mined).toBe(0);
    q = quest2Accept(q);
    q = quest2Mine(q, 10);
    expect(q.mined).toBe(10);
  });

  it("считается до цели и клампится", () => {
    let q = quest2Accept(quest2Fresh());
    q = quest2Mine(q, Q2_GOAL);
    expect(quest2Ready(q)).toBe(true);
    q = quest2Mine(q, 50);
    expect(q.mined).toBe(Q2_GOAL);
  });

  it("сданный квест не меняется", () => {
    let q = quest2Accept(quest2Fresh());
    q = quest2Mine(q, Q2_GOAL);
    q = { ...q, done: true };
    expect(quest2Ready(q)).toBe(false);
    expect(quest2Mine(q, 5)).toEqual(q);
  });

  it("награда положительная", () => {
    expect(Q2_REWARD_ORE).toBeGreaterThan(0);
  });
});
