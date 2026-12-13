import Phaser from "phaser";
import { PATROL_MOBS } from "../data/enemies";
import { MINE_TIME_MS, VEIN_START, rollMine, rollMineRare, RARE_MINE_TIME_MS, RARE_VEIN_START } from "../domain/mining";

export interface WorldConfig {
  heroName: string;
  heroColor: number;
  onMob: () => void;
  onPortal: () => void;
  onNpc: () => void;
  onMineDoor: () => void;
}

export interface MineConfig {
  heroColor: number;
  showPB: boolean;
  onOre: (ore: number, guard: boolean) => void;
  onProgress: (pct: number) => void;
  onPB: () => void;
  onExit: () => void;
}

export interface WorldHandle { destroy(): void }

let game: Phaser.Game | null = null;
const W = 40;
const TILE = 24;
const SPEED = 95;
const SEED = 20261213;
const MINE_H = 26;
const MINE_SEED = 777;
const VEIN_POS: [number, number][] = [
  [6, 4], [10, 8], [14, 12], [20, 16], [26, 20], [31, 14], [16, 18], [35, 22]
];
const RARE_VEIN_POS: [number, number][] = [[24, 6], [12, 22]];

function tex(scene: Phaser.Scene, name: string, color: number, w = TILE, h = TILE): void {
  if (scene.textures.exists(name)) return;
  const c = scene.textures.createCanvas(name, w, h);
  if (!c) return;
  const ctx = c.getContext();
  ctx.fillStyle = "#" + color.toString(16).padStart(6, "0");
  ctx.fillRect(0, 0, w, h);
  c.refresh();
}

function fillTiles(scene: Phaser.Scene, w: number, h: number, ground: string, rock: string, seed: number): void {
  for (let x = 0; x < w; x++) {
    for (let y = 0; y < h; y++) {
      const edge = x === 0 || y === 0 || x === w - 1 || y === h - 1;
      const key = edge ? rock : (x * 7 + y * 13 + seed) % 11 === 0 ? rock : ground;
      scene.add.image(x * TILE + TILE / 2, y * TILE + TILE / 2, key);
    }
  }
}

function clampHero(hero: Phaser.GameObjects.Image, tx: number, ty: number, dt: number, h: number): boolean {
  const d = Phaser.Math.Distance.Between(hero.x, hero.y, tx, ty);
  if (d < 4) return true;
  const step = (SPEED * dt) / 1000;
  hero.x = Phaser.Math.Clamp(hero.x + (tx - hero.x) / d * step, TILE, (W - 1) * TILE);
  hero.y = Phaser.Math.Clamp(hero.y + (ty - hero.y) / d * step, TILE, (h - 1) * TILE);
  return false;
}

class WorldScene extends Phaser.Scene {
  private cfg!: WorldConfig;
  private hero!: Phaser.GameObjects.Image;
  private target?: Phaser.Math.Vector2;
  private mobs: { sprite: Phaser.GameObjects.Image; label: Phaser.GameObjects.Text }[] = [];
  private portal!: Phaser.GameObjects.Image;
  private npc!: Phaser.GameObjects.Image;
  private mineDoor!: Phaser.GameObjects.Image;

  constructor() {
    super("world");
  }

  init(cfg: WorldConfig): void {
    this.cfg = cfg;
  }

  preload(): void {
    tex(this, "ground", 0x23272e);
    tex(this, "rock", 0x363c46);
    tex(this, "hero", this.cfg.heroColor, 18, 18);
    tex(this, "mob", 0xff5f5f, 16, 16);
    tex(this, "portal", 0xd8b04a, 30, 30);
    tex(this, "npc", 0x8fe38f, 18, 22);
    tex(this, "mine_door", 0xb87b4a, 24, 28);
  }

  create(): void {
    const H = 26;
    fillTiles(this, W, H, "ground", "rock", SEED);
    this.hero = this.add.image(3 * TILE, 4 * TILE, "hero");
    this.cameras.main.startFollow(this.hero);
    this.cameras.main.setBounds(0, 0, W * TILE, H * TILE);
    this.cameras.main.setBackgroundColor("#15171b");
    PATROL_MOBS.forEach((spec, i) => {
      const pos = [
        [10, 6],
        [22, 8],
        [16, 15],
        [26, 18]
      ][i];
      const sprite = this.add.image(pos[0] * TILE, pos[1] * TILE, "mob");
      const label = this.add.text(pos[0] * TILE - 20, pos[1] * TILE - 20, spec.name, { fontSize: "9px", color: "#ffb3b3" });
      this.mobs.push({ sprite, label });
    });
    this.portal = this.add.image(33 * TILE, 5 * TILE, "portal");
    this.add.text(33 * TILE - 34, 5 * TILE - 24, "Штурм Ядра", { fontSize: "10px", color: "#ffe29a" });
    this.npc = this.add.image(5 * TILE, 20 * TILE, "npc");
    this.add.text(5 * TILE - 18, 20 * TILE - 24, "Куратор", { fontSize: "10px", color: "#b8f0b8" });
    this.mineDoor = this.add.image(9 * TILE, 9 * TILE, "mine_door");
    this.add.text(9 * TILE - 22, 9 * TILE - 26, "Штольня", { fontSize: "10px", color: "#e8c49a" });
    this.input.on("pointerdown", (p: Phaser.Input.Pointer) => {
      const wp = this.cameras.main.getWorldPoint(p.x, p.y);
      for (const m of this.mobs) {
        if (Phaser.Math.Distance.Between(wp.x, wp.y, m.sprite.x, m.sprite.y) < 22) {
          this.target = undefined;
          this.cfg.onMob();
          return;
        }
      }
      if (Phaser.Math.Distance.Between(wp.x, wp.y, this.portal.x, this.portal.y) < 24) {
        this.target = undefined;
        this.cfg.onPortal();
        return;
      }
      if (Phaser.Math.Distance.Between(wp.x, wp.y, this.npc.x, this.npc.y) < 24) {
        this.target = undefined;
        this.cfg.onNpc();
        return;
      }
      if (Phaser.Math.Distance.Between(wp.x, wp.y, this.mineDoor.x, this.mineDoor.y) < 26) {
        this.target = undefined;
        this.cfg.onMineDoor();
        return;
      }
      this.target = new Phaser.Math.Vector2(wp.x, wp.y);
    });
  }

  update(_t: number, dt: number): void {
    if (!this.target) return;
    if (clampHero(this.hero, this.target.x, this.target.y, dt, 26)) this.target = undefined;
  }
}

interface Vein {
  x: number;
  y: number;
  amount: number;
  sprite: Phaser.GameObjects.Image;
  rare: boolean;
}

class MineScene extends Phaser.Scene {
  private cfg!: MineConfig;
  private hero!: Phaser.GameObjects.Image;
  private target?: Phaser.Math.Vector2;
  private veins: Vein[] = [];
  private pb?: Phaser.GameObjects.Image;
  private miningIndex = -1;
  private miningProgress = 0;

  constructor() {
    super("mine");
  }

  init(cfg: MineConfig): void {
    this.cfg = cfg;
  }

  preload(): void {
    tex(this, "mground", 0x1b1a20);
    tex(this, "mrock", 0x2b2731);
    tex(this, "hero", this.cfg.heroColor, 18, 18);
    tex(this, "vein", 0xd8b04a, 18, 18);
    tex(this, "rvein", 0xfff1c4, 20, 20);
    tex(this, "pb", 0x8b5cf6, 26, 26);
    tex(this, "mexit", 0x8fe38f, 22, 22);
  }

  create(): void {
    fillTiles(this, W, MINE_H, "mground", "mrock", MINE_SEED);
    this.hero = this.add.image(3 * TILE, 4 * TILE, "hero");
    this.cameras.main.startFollow(this.hero);
    this.cameras.main.setBounds(0, 0, W * TILE, MINE_H * TILE);
    this.cameras.main.setBackgroundColor("#100e13");
    for (const [vx, vy] of VEIN_POS) {
      const sprite = this.add.image(vx * TILE, vy * TILE, "vein");
      this.veins.push({ x: vx * TILE, y: vy * TILE, amount: VEIN_START, sprite, rare: false });
    }
    for (const [vx, vy] of RARE_VEIN_POS) {
      const sprite = this.add.image(vx * TILE, vy * TILE, "rvein");
      this.veins.push({ x: vx * TILE, y: vy * TILE, amount: RARE_VEIN_START, sprite, rare: true });
    }
    this.add.text(4 * TILE - 20, 3 * TILE - 10, "Рудные жилы", { fontSize: "9px", color: "#e8c49a" });
    if (this.cfg.showPB) {
      this.pb = this.add.image(20 * TILE, 8 * TILE, "pb");
      this.add.text(20 * TILE - 34, 8 * TILE - 22, "Пустотный Бур", { fontSize: "10px", color: "#c9a2ff" });
    }
    const exit = this.add.image(3 * TILE, 20 * TILE, "mexit");
    this.add.text(3 * TILE - 26, 20 * TILE - 22, "Поверхность", { fontSize: "10px", color: "#b8f0b8" });
    this.input.on("pointerdown", (p: Phaser.Input.Pointer) => {
      const wp = this.cameras.main.getWorldPoint(p.x, p.y);
      if (this.pb && Phaser.Math.Distance.Between(wp.x, wp.y, this.pb.x, this.pb.y) < 26) {
        this.target = undefined;
        this.miningIndex = -1;
        this.cfg.onPB();
        return;
      }
      for (let i = 0; i < this.veins.length; i++) {
        const v = this.veins[i];
        if (Phaser.Math.Distance.Between(wp.x, wp.y, v.x, v.y) < 20) {
          this.target = new Phaser.Math.Vector2(v.x, v.y);
          this.miningIndex = i;
          return;
        }
      }
      if (Phaser.Math.Distance.Between(wp.x, wp.y, exit.x, exit.y) < 24) {
        this.target = undefined;
        this.miningIndex = -1;
        this.cfg.onExit();
        return;
      }
      this.target = new Phaser.Math.Vector2(wp.x, wp.y);
      this.miningIndex = -1;
    });
  }

  update(_t: number, dt: number): void {
    if (this.miningIndex >= 0) {
      const v = this.veins[this.miningIndex];
      if (!v || v.amount <= 0) {
        this.miningIndex = -1;
        this.cfg.onProgress(0);
        return;
      }
      const near = Phaser.Math.Distance.Between(this.hero.x, this.hero.y, v.x, v.y) < 30;
      if (!near) {
        if (this.target && clampHero(this.hero, this.target.x, this.target.y, dt, MINE_H)) this.target = undefined;
        return;
      }
      this.target = undefined;
      this.miningProgress += dt;
      const need = v.rare ? RARE_MINE_TIME_MS : MINE_TIME_MS;
      this.cfg.onProgress(Math.min(1, this.miningProgress / need));
      if (this.miningProgress >= need) {
        this.miningProgress = 0;
        v.amount--;
        const roll = v.rare ? rollMineRare(Math.random, v.amount) : rollMine(Math.random, v.amount);
        if (v.amount <= 0) {
          v.sprite.destroy();
          this.veins.splice(this.miningIndex, 1);
        }
        this.miningIndex = -1;
        this.cfg.onProgress(0);
        this.cfg.onOre(roll.ore, roll.guard);
      }
      return;
    }
    if (this.target) {
      if (clampHero(this.hero, this.target.x, this.target.y, dt, MINE_H)) this.target = undefined;
    }
  }
}

export function launchWorld(container: HTMLElement, cfg: WorldConfig): void {
  destroyWorld();
  game = new Phaser.Game({
    type: Phaser.AUTO,
    parent: container,
    width: 480,
    height: 620,
    scale: { mode: Phaser.Scale.FIT, autoCenter: Phaser.Scale.CENTER_BOTH },
    scene: [WorldScene]
  });
  game.scene.start("world", cfg);
}

export function launchMine(container: HTMLElement, cfg: MineConfig): void {
  destroyWorld();
  game = new Phaser.Game({
    type: Phaser.AUTO,
    parent: container,
    width: 480,
    height: 620,
    scale: { mode: Phaser.Scale.FIT, autoCenter: Phaser.Scale.CENTER_BOTH },
    scene: [MineScene]
  });
  game.scene.start("mine", cfg);
}

export function destroyWorld(): void {
  if (game) {
    game.destroy(true);
    game = null;
  }
}
