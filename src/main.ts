import "./styles.css";
import { WorldConfig, launchWorld } from "./game/world";
import { createBattle, resetUids } from "./domain/combat";
import { heroSpec, factionOf } from "./data/factions";
import { ENEMY_TABLE, PATROL_MOBS, STORM_WAVE } from "./data/enemies";
import { GameState, loadState, persistState, resetState } from "./app/state";
import { xpForLevel } from "./domain/progression";
import { buffAfter } from "./domain/storm";
import { openFaction, openClass, renderHero, el, show } from "./ui/screens";
import { openBattleScreen, handleCastSkill, handlePotion, leaveBattle } from "./ui/battle";

let state: GameState = loadState();

function heroColor(): number {
  if (!state.faction) return 0x6ad2ff;
  const f = factionOf(state.classId!);
  return parseInt(f.color.slice(1), 16);
}

function grantRewards(ids: string[], win: boolean): void {
  if (!win) return;
  for (const id of ids) {
    const t = ENEMY_TABLE[id];
    if (t) {
      state.xp += t.xp;
      state.ore += t.ore;
    }
  }
  state.totalWins += 1;
  while (state.xp >= xpForLevel(state.level)) {
    state.xp -= xpForLevel(state.level);
    state.level += 1;
  }
  if (!state.questDone && ids.length > 0) {
    state.questKilled += ids.length;
    if (state.questKilled >= 3) {
      state.questDone = true;
      state.ore += 10;
    }
  }
  persistState(state);
}

const worldCfg = (): WorldConfig => ({
  heroName: state.classId ?? "Герой",
  heroColor: heroColor(),
  onMob: () => startMobFight(),
  onPortal: () => startStormFight(),
  onNpc: () => openNpcDialog()
});

function openWorld(): void {
  show("game-root");
  launchWorld(el("world-canvas"), worldCfg());
  renderHud();
  renderMenu();
}

function renderHud(): void {
  el("hud-bar").innerHTML =
    `<span>⛏ ${state.ore}</span><span>Ур.${state.level}</span><span>${state.xp}/${xpForLevel(state.level)} XP</span>` +
    (state.factionBuff > 0 ? `<span class="buff">+${state.factionBuff}%</span>` : "");
}

function renderMenu(): void {
  el("world-menu").innerHTML =
    '<button class="icn" data-action="openHero" title="Персонаж">👤</button>' +
    '<button class="icn" data-action="startStorm" title="Штурм Ядра">🔥</button>' +
    '<button class="icn" data-action="openMenu" title="Меню">☰</button>';
}

function startMobFight(): void {
  resetUids();
  const hero = heroSpec(state.classId!, state.level, state.factionBuff);
  const battle = createBattle({ hero, enemies: [...PATROL_MOBS], seed: 20261213 + state.totalWins * 7 + 1 });
  openBattleScreen(battle, ({ win }) => {
    if (win) {
      grantRewards(PATROL_MOBS.map((m) => m.id), true);
      renderHud();
    }
    openWorld();
  });
}

function startStormFight(): void {
  resetUids();
  const hero = heroSpec(state.classId!, state.level, state.factionBuff);
  const battle = createBattle({ hero, enemies: [...STORM_WAVE], seed: 4242 + state.totalWins * 13 });
  openBattleScreen(battle, ({ win }) => {
    if (win) {
      grantRewards(STORM_WAVE.map((m) => m.id), true);
      state.factionBuff = buffAfter(true, state.factionBuff);
      persistState(state);
      renderHud();
    }
    openWorld();
  });
}

function openNpcDialog(): void {
  const dlg = el("npc-dialog");
  const need = 3 - Math.min(3, state.questKilled);
  dlg.innerHTML = state.questDone
    ? `<p>Куратор: «Руда идёт, лидер. Штурм Ядра у портала — верни нам баф фракции.»</p><button class="btn" data-action="closeDialog">Закрыть</button>`
    : `<p>Куратор: «Скрап-жуки роют наши пустоши. Разбей троих — получишь 10 руды.» (осталось ${need})</p><button class="btn" data-action="closeDialog">Закрыть</button>`;
  dlg.classList.remove("hidden");
}

function openMenuScreen(): void {
  show("screen-menu");
}

function boot(): void {
  if (state.classId) {
    openWorld();
  } else if (state.faction) {
    openClass(state.faction);
  } else {
    openFaction();
  }
}

const actions: Record<string, (dataset: DOMStringMap) => void> = {
  pickFaction: (d) => openClass(String(d.faction)),
  pickClass: (d) => {
    state = { ...state, faction: undefined, classId: String(d.classId) };
    state.faction = factionOf(state.classId!).id;
    persistState(state);
    openWorld();
  },
  openHero: () => renderHero(state),
  startStorm: () => startStormFight(),
  upgradeSkill: (d) => {
    const sk = String(d.skill);
    const tier = state.skillTiers[sk] ?? 0;
    const cost = 5 + tier * 5;
    if (state.ore < cost) return;
    state.ore -= cost;
    state.skillTiers[sk] = tier + 1;
    persistState(state);
    renderHero(state);
    renderHud();
  },
  openMenu: () => openMenuScreen(),
  resetGame: () => {
    resetState();
    state = loadState();
    if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("sw.js").catch(() => {
      /* оффлайн-кэш недоступен — не критично */
    });
  });
}

boot();
  },
  openWorld: () => openWorld(),
  castSkill: (d) => handleCastSkill(String(d.uid), d.utype),
  usePotion: () => handlePotion(),
  battleLeave: () => leaveBattle(),
  closeDialog: () => el("npc-dialog").classList.add("hidden"),
  backToFaction: () => openFaction()
};

document.addEventListener("click", (e) => {
  const btn = (e.target as HTMLElement).closest<HTMLElement>("[data-action]");
  if (!btn) return;
  const fn = actions[btn.dataset.action!];
  if (fn) fn(btn.dataset);
});

if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("sw.js").catch(() => {
      /* оффлайн-кэш недоступен — не критично */
    });
  });
}

boot();
