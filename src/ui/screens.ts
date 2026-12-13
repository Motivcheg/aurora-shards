import { FACTIONS, factionOf, heroSpec } from "../data/factions";
import { GameState } from "../app/state";
import { xpForLevel } from "../domain/progression";

export const el = (id: string): HTMLElement => {
  const n = document.getElementById(id);
  if (!n) throw new Error("missing #" + id);
  return n;
};

export function show(screen: string): void {
  for (const s of document.querySelectorAll<HTMLElement>(".screen")) s.classList.remove("active");
  el(screen).classList.add("active");
}

export function openFaction(): void {
  const list = el("faction-list");
  list.innerHTML = "";
  for (const f of FACTIONS) {
    const card = document.createElement("button");
    card.className = "card";
    card.style.borderColor = f.color;
    card.innerHTML = `<h3 style="color:${f.color}">${f.name}</h3><p class="motto">«${f.motto}»</p><p>${f.desc}</p><p class="perk">⚡ ${f.perk}</p>`;
    card.dataset.action = "pickFaction";
    card.dataset.faction = f.id;
    list.appendChild(card);
  }
  show("screen-faction");
}

export function openClass(factionId: string): void {
  const f = FACTIONS.find((x) => x.id === factionId);
  if (!f) return openFaction();
  el("class-title").textContent = f.name;
  const list = el("class-list");
  list.innerHTML = "";
  for (const c of f.classes) {
    const card = document.createElement("button");
    card.className = "card";
    card.innerHTML = `<h3 style="color:${f.color}">${c.name}</h3><p class="motto">${c.role}</p><p>${c.desc}</p>`;
    card.dataset.action = "pickClass";
    card.dataset.classId = c.id;
    list.appendChild(card);
  }
  show("screen-class");
}

export function renderHero(s: GameState): void {
  if (!s.classId) return;
  const f = factionOf(s.classId);
  const c = f.classes.find((x) => x.id === s.classId)!;
  const spec = heroSpec(s.classId, s.level, s.factionBuff);
  const need = xpForLevel(s.level);
  const rows: string[] = [];
  rows.push(`<h3 style="color:${f.color}">${c.name} · ${f.name}</h3>`);
  rows.push(`<p>Уровень ${s.level} · опыт ${s.xp}/${need} · побед: ${s.totalWins}</p>`);
  rows.push(`<p>Живучесть ${spec.hp} · Атака ${spec.atk} · Броня ${spec.def}</p>`);
  rows.push(`<p>Баф фракции: +${s.factionBuff}% к урону и броне</p>`);
  rows.push(`<div class="xpbar"><div style="width:${Math.min(100, (s.xp / need) * 100)}%"></div></div>`);
  if (s.classId === "molot_pilot") {
    rows.push(s.mechOwned
      ? `<div class="skrow"><b>🤖 Шагающий мех</b><br><span class="dim">Собран. В бою — кнопка «Мех»: +60% урона и +10 брони на 20 секунд, один раз за бой.</span></div>`
      : `<div class="skrow"><b>🤖 Шагающий мех</b><br><span class="dim">Собери шагающий мех: в бою даст +60% урона и +10 брони на 20 секунд, один раз за бой.</span><br><button class="btn small" data-action="buildMech">Собрать меха — 60 руды</button></div>`);
  }
  c.skills.forEach((sk) => {
    const tier = s.skillTiers[sk.id] ?? 0;
    const power = sk.power > 0 ? (sk.power + tier * 0.1).toFixed(1) : "—";
    const cost = 5 + tier * 5;
    rows.push(
      `<div class="skrow"><b>${sk.name}</b> <span class="tier">ур.${tier}</span><br><span class="dim">${sk.desc}</span><br>` +
      `<span class="dim">Мощь: ×${power} · перезарядка ${sk.cdMs / 1000}с · ${sk.uses} раз за бой</span>` +
      (sk.power > 0
        ? `<br><button class="btn small" data-action="upgradeSkill" data-skill="${sk.id}">Заточить — ${cost} руды</button>`
        : "") +
      `</div>`
    );
  });
  el("hero-panel").innerHTML = rows.join("");
  show("screen-hero");
}
