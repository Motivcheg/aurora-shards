import "./styles.css";
import { WorldConfig, MineConfig, launchWorld, launchMine } from "./game/world";
import { createBattle, resetUids } from "./domain/combat";
import { heroSpec, factionOf } from "./data/factions";
import { ENEMY_TABLE, PATROL_MOBS, STORM_WAVE, MINE_GUARD, PIT_BOSS } from "./data/enemies";
import { GameState, loadState, persistState, resetState } from "./app/state";
import { xpForLevel } from "./domain/progression";
import { ORE_QUEST_GOAL, ORE_QUEST_REWARD, advanceOreQuest, oreQuestReady } from "./domain/quests";
import { buffAfter } from "./domain/storm";
import { openFaction, openClass, renderHero, el, show } from "./ui/screens";
import { openBattleScreen, handleCastSkill, handlePotion, leaveBattle, handleActivateMech } from "./ui/battle";

let state: GameState = loadState();

let currentPlace: "world" | "mine" = "world";
const PB_COOLDOWN_MS = 15 * 60 * 1000;

const MECH_COST = 60;

function canMech(): boolean {
  return state.mechOwned === true && state.classId === "molot_pilot";
}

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
  onNpc: () => openNpcDialog(),
  onMineDoor: () => openMine()
});

const mineCfg = (): MineConfig => ({
  heroColor: heroColor(),
  showPB: !state.pbDefeatedAt || Date.now() - state.pbDefeatedAt > PB_COOLDOWN_MS,
  onOre: (ore, guard) => {
    if (ore > 0) {
      state.ore += ore;
      if (state.questDone && !state.quest2Done) {
        state.questOre = advanceOreQuest(state, ore);
      }
      persistState(state);
      renderHud();
      floatyGain(`+${ore} руды`);
    }
    if (guard) startMobFight(MINE_GUARD);
  },
  onProgress: (pct) => {
    const bar = el("mine-progress");
    bar.classList.toggle("hidden", pct === 0);
    bar.textContent = `Добыча ${Math.round(pct * 100)}%`;
  },
  onPB: () => startPBFight(),
  onExit: () => openWorld()
});

function openWorld(): void {
  currentPlace = "world";
  show("game-root");
  el("mine-progress").classList.add("hidden");
  launchWorld(el("world-canvas"), worldCfg());
  renderHud();
  renderMenu("world");
}

function openMine(): void {
  currentPlace = "mine";
  show("game-root");
  launchMine(el("world-canvas"), mineCfg());
  renderHud();
  renderMenu("mine");
}

function floatyGain(text: string): void {
  const f = document.createElement("div");
  f.className = "floaty gain";
  f.textContent = text;
  el("game-root").appendChild(f);
  setTimeout(() => f.remove(), 1100);
}

function renderHud(): void {
  el("hud-bar").innerHTML =
    `<span>⛏ ${state.ore}</span><span>Ур.${state.level}</span><span>${state.xp}/${xpForLevel(state.level)} XP</span>` +
    (state.factionBuff > 0 ? `<span class="buff">+${state.factionBuff}%</span>` : "");
}

function renderMenu(place: "world" | "mine" = "world"): void {
  el("world-menu").innerHTML =
    '<button class="icn" data-action="openHero" title="Персонаж">👤</button>' +
    (place === "world"
      ? '<button class="icn" data-action="startStorm" title="Штурм Ядра">🔥</button>' +
        '<button class="icn" data-action="openMine" title="Рудник">⛏</button>'
      : '<button class="icn" data-action="openWorld" title="Поверхность">⬆</button>') +
    '<button class="icn" data-action="openMenu" title="Меню">☰</button>';
}

function startMobFight(extra?: typeof MINE_GUARD): void {
  const enemies = extra ? [extra] : [...PATROL_MOBS];
  resetUids();
  const hero = heroSpec(state.classId!, state.level, state.factionBuff);
  const battle = createBattle({ hero, enemies, seed: 20261213 + state.totalWins * 7 + 1, mech: canMech() });
  openBattleScreen(battle, ({ win }) => {
    if (win) {
      grantRewards(enemies.map((m) => m.id), true);
      renderHud();
    }
    if (currentPlace === "mine") openMine();
    else openWorld();
  });
}

function startStormFight(): void {
  resetUids();
  const hero = heroSpec(state.classId!, state.level, state.factionBuff);
  const battle = createBattle({ hero, enemies: [...STORM_WAVE], seed: 4242 + state.totalWins * 13, mech: canMech() });
  openBattleScreen(battle, ({ win }) => {
    if (win) {
      grantRewards(STORM_WAVE.map((m) => m.id), true);
      state.factionBuff = buffAfter(true, state.factionBuff);
      persistState(state);
      renderHud();
    }
    if (currentPlace === "mine") openMine();
    else openWorld();
  });
}

function startPBFight(): void {
  resetUids();
  const hero = heroSpec(state.classId!, state.level, state.factionBuff);
  const battle = createBattle({ hero, enemies: [PIT_BOSS], seed: 9091 + state.totalWins * 17, mech: canMech() });
  openBattleScreen(battle, ({ win }) => {
    if (win) {
      grantRewards(["void_drill"], true);
      state.pbDefeatedAt = Date.now();
      persistState(state);
      renderHud();
      floatyGain("Пустотный Бур повержен!");
    }
    if (currentPlace === "mine") openMine();
    else openWorld();
  });
}

function openNpcDialog(): void {
  const dlg = el("npc-dialog");
  if (!state.questDone) {
    const need = 3 - Math.min(3, state.questKilled);
    dlg.innerHTML = `<p>Куратор: «Скрап-жуки роют наши пустоши. Разбей троих — получишь 10 руды.» (осталось ${need})</p><button class="btn" data-action="closeDialog">Закрыть</button>`;
  } else if (!state.quest2Done && !oreQuestReady(state.questOre)) {
    dlg.innerHTML = `<p>Куратор: «Рудный заказ: добудь 20 руды в Руднике.» (добыто ${state.questOre ?? 0}/${ORE_QUEST_GOAL})</p><button class="btn" data-action="closeDialog">Закрыть</button>`;
  } else if (!state.quest2Done) {
    dlg.innerHTML = `<p>Куратор: «Заказ выполнен! Забирай награду — ${ORE_QUEST_REWARD} руды.»</p><button class="btn" data-action="turnInQuest2">Сдать заказ</button><button class="btn" data-action="closeDialog">Закрыть</button>`;
  } else {
    dlg.innerHTML = `<p>Куратор: «Руда идёт, лидер. Штурм Ядра у портала — верни нам баф фракции.»</p><button class="btn" data-action="closeDialog">Закрыть</button>`;
  }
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
  openMine: () => openMine(),
  buildMech: () => {
    if (state.classId !== "molot_pilot" || state.mechOwned) return;
    if (state.ore < MECH_COST) {
      floatyGain("Не хватает руды на меха");
      return;
    }
    state.ore -= MECH_COST;
    state.mechOwned = true;
    persistState(state);
    renderHero(state);
    renderHud();
  },
  turnInQuest2: () => {
    if (!state.questDone || state.quest2Done || !oreQuestReady(state.questOre)) return;
    state.ore += ORE_QUEST_REWARD;
    state.quest2Done = true;
    persistState(state);
    renderHud();
    el("npc-dialog").classList.add("hidden");
    floatyGain(`+${ORE_QUEST_REWARD} руды (заказ)`);
  },
  activateMech: () => handleActivateMech(),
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
