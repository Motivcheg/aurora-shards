import { CombatState, livingEnemies, tick, usePotion, castSkillNow, activateMech } from "../domain/combat";
import { CombatEvent, UnitSpec } from "../domain/types";
import { el, show } from "./screens";

export interface BattleFinish { win: boolean }

let timer: number | null = null;
let state: CombatState | null = null;
let onFinish: ((r: BattleFinish) => void) | null = null;

function unitRow(u: { spec: UnitSpec; hp: number; maxHp: number; alive: boolean }, cls: string): string {
  const pct = (u.hp / u.maxHp) * 100;
  return `<div class="unit ${cls} ${u.alive ? "" : "dead"}"><div class="uname">${u.spec.name}</div><div class="hbar"><div style="width:${pct}%"></div></div><div class="uhp">${u.hp}/${u.maxHp}</div></div>`;
}

function render(): void {
  const s = state;
  if (!s) return;
  const hero = s.units.find((u) => u.uid === s.heroUid)!;
  const enemies = livingEnemies(s);
  const ally = s.units.find((u) => u.side === "hero" && u.uid !== s.heroUid && u.alive);
  const now = s.time;
  let html = '<div class="battle-side">' + unitRow(hero, "hero");
  if (ally) html += unitRow(ally, "ally");
  html += "</div>";
  html += '<div class="battle-side">' + enemies.map((e) => unitRow(e, "enemy")).join("") + "</div>";
  if (s.over) {
    html += `<div class="battle-result">${s.win ? "ПОБЕДА" : "ПОРАЖЕНИЕ"}</div>`;
    html += `<button class="btn" data-action="battleLeave">${s.win ? "Забрать добычу" : "Отступить"}</button>`;
  } else {
    html += '<div class="skills">';
    for (const u of s.units) {
      if (u.side !== "hero" || !u.alive) continue;
      if (u.skill) {
        const ready = now >= u.skillReadyAt && u.skillUsesLeft > 0;
        html += `<button class="btn skillbtn" data-action="castSkill" data-uid="${u.uid}" data-utype="skill" ${ready ? "" : "disabled"}>${u.skill.name}${u.skillUsesLeft > 0 ? "" : " (×)"}</button>`;
      }
      if (u.ult) {
        const ready = now >= u.ultReadyAt && u.ultUsesLeft > 0;
        html += `<button class="btn skillbtn ult" data-action="castSkill" data-uid="${u.uid}" data-utype="ult" ${ready ? "" : "disabled"}>★ ${u.ult.name}${u.ultUsesLeft > 0 ? "" : " (×)"}</button>`;
      }
    }
    if (s.mechAvailable) {
      if (s.mechActive) {
        const left = Math.max(0, Math.ceil((s.mechEndsAt - now) / 1000));
        html += `<button class="btn skillbtn mech" disabled>🤖 Мех активен ${left}с</button>`;
      } else if (!s.mechUsed) {
        html += '<button class="btn skillbtn mech" data-action="activateMech">🤖 Мех</button>';
      } else {
        html += '<button class="btn skillbtn mech" disabled>🤖 Мех исчерпан</button>';
      }
    }
    const potReady = now >= s.potionReadyAt && s.potions > 0;
    html += `<button class="btn skillbtn pot" data-action="usePotion" ${potReady ? "" : "disabled"}>🧪 ×${s.potions}</button>`;
    html += "</div>";
  }
  el("battle-panel").innerHTML = html;
}

function log(events: CombatEvent[]): void {
  const box = el("battle-log");
  for (const ev of events) {
    const line = document.createElement("div");
    if (ev.kind === "damage") {
      line.textContent = `${ev.crit ? "КРИТ! " : ""}${ev.skill ? ev.skill + ": " : ""}${ev.from} → ${ev.to}: −${ev.amount}`;
      if (ev.crit) line.classList.add("crit");
      const float = document.createElement("div");
      float.className = "floaty" + (ev.crit ? " crit" : "");
      float.textContent = "−" + ev.amount;
      el("battle-panel").appendChild(float);
      window.setTimeout(() => float.remove(), 900);
    } else if (ev.kind === "death") {
      line.textContent = `✖ ${ev.to} повержен`;
    } else if (ev.kind === "summon") {
      line.textContent = `✦ ${ev.skill}: ${ev.from} вступает в бой!`;
    } else if (ev.kind === "buff") {
      line.textContent = `▲ ${ev.from}: ${ev.skill}!`;
    } else if (ev.kind === "potion") {
      line.textContent = `🧪 ${ev.from} восстанавливает силы`;
    } else if (ev.kind === "mech") {
      line.textContent = `🤖 ${ev.from}: ${ev.skill}`;
    } else if (ev.kind === "end") {
      line.textContent = ev.win ? "— Противник разбит! —" : "— Вы павший. —";
    } else if (ev.kind === "skill") {
      continue;
    }
    box.appendChild(line);
  }
  while (box.children.length > 12) box.removeChild(box.firstChild!);
}

export function openBattleScreen(battle: CombatState, finish: (r: BattleFinish) => void): void {
  state = battle;
  onFinish = finish;
  if (timer !== null) window.clearInterval(timer);
  render();
  show("screen-battle");
  timer = window.setInterval(() => {
    if (!state) return;
    const events = tick(state, state.time + 100);
    render();
    log(events);
  }, 100);
}

export function handleCastSkill(uid: string, which: string | undefined): void {
  const s = state;
  if (!s) return;
  castSkillNow(s, Number(uid), s.time, which === "skill" ? "skill" : "ult");
  render();
}

export function handleActivateMech(): void {
  const s = state;
  if (!s) return;
  activateMech(s, s.time);
  render();
}

export function handlePotion(): void {
  const s = state;
  if (!s) return;
  usePotion(s, s.time);
  render();
}

export function leaveBattle(): BattleFinish | null {
  if (timer !== null) window.clearInterval(timer);
  timer = null;
  const s = state;
  if (!s) return null;
  const win = s.win;
  const finish = onFinish;
  state = null;
  onFinish = null;
  if (finish) finish({ win });
  return { win };
}
