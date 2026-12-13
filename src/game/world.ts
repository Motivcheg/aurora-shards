import Phaser from "phaser";
import { PATROL_MOBS } from "../data/enemies";

export interface WorldConfig {
  heroName: string;
  heroColor: number;
  onMob: () => void;
  onPortal: () => void;
  onNpc: () => void;
}

export interface WorldHandle { destroy(): void }

let game: Phaser.Game | null = null;

const W = 40;
const H = 26;
const TILE = 24;
const SPEED = 95;
const SEED = 20261213;

interface MobRef {
  specIndex: number;
  sprite: Phaser.GameObjects.Image;
  label: Phaser.GameObjects.Text;
}

class WorldScene extends Phaser.Scene {
  private cfg!: WorldConfig;
  private hero!: Phaser.GameObjects.Image;
  private target?: Phaser.Math.Vector2;
  private mobs: MobRef[] = [];
  private portal!: Phaser.GameObjects.Image;
  private npc!: Phaser.GameObjects.Image;

  constructor() {
    super("world");
  }

  init(cfg: WorldConfig): void {
    this.cfg = cfg;
  }

  preload(): void {
    const mk = (name: string, color: number, w = TILE, h = TILE): void => {
      if (this.textures.exists(name)) return;
      const c = this.textures.createCanvas(name, w, h);
      if (!c) return;
      const ctx = c.getContext();
      ctx.fillStyle = "#" + color.toString(16).padStart(6, "0");
      ctx.fillRect(0, 0, w, h);
      c.refresh();
    };
    mk("ground", 0x23272e);
    mk("rock", 0x363c46);
    mk("hero", 0x6ad2ff, 18, 18);
    mk("mob", 0xff5f5f, 16, 16);
    mk("portal", 0xd8b04a, 30, 30);
    mk("npc", 0x8fe38f, 18, 22);
  }

  create(): void {
    for (let x = 0; x < W; x++) {
      for (let y = 0; y < H; y++) {
        const edge = x === 0 || y === 0 || x === W - 1 || y === H - 1;
        const key = edge ? "rock" : (x * 7 + y * 13 + SEED) % 11 === 0 ? "rock" : "ground";
        this.add.image(x * TILE + TILE / 2, y * TILE + TILE / 2, key);
      }
    }
    this.physics.world.setBounds(0, 0, W * TILE, H * TILE);
    this.hero = this.add.image(3 * TILE, 4 * TILE, "hero");
    this.cameras.main.startFollow(this.hero);
    this.cameras.main.setBounds(0, 0, W * TILE, H * TILE);
    this.cameras.main.setBackgroundColor("#15171b");
    PATROL_MOBS.forEach((_, i) => {
      const pos = [
        [10, 6],
        [22, 8],
        [16, 15],
        [26, 18]
      ][i];
      const sprite = this.add.image(pos[0] * TILE, pos[1] * TILE, "mob");
      const label = this.add.text(pos[0] * TILE - 20, pos[1] * TILE - 20, PATROL_MOBS[i].name, { fontSize: "9px", color: "#ffb3b3" });
      this.mobs.push({ specIndex: i, sprite, label });
    });
    this.portal = this.add.image(33 * TILE, 5 * TILE, "portal");
    this.add.text(33 * TILE - 34, 5 * TILE - 24, "Штурм Ядра", { fontSize: "10px", color: "#ffe29a" });
    this.npc = this.add.image(5 * TILE, 20 * TILE, "npc");
    this.add.text(5 * TILE - 18, 20 * TILE - 24, "Куратор", { fontSize: "10px", color: "#b8f0b8" });
    this.input.on("pointerdown", (p: Phaser.Input.Pointer) => {
      const wp = this.cameras.main.getWorldPoint(p.x, p.y);
      for (const m of this.mobs) {
        const d = Phaser.Math.Distance.Between(wp.x, wp.y, m.sprite.x, m.sprite.y);
        if (d < 22) {
          this.target = undefined;
          this.cfg.onMob();
          return;
        }
      }
      const dp = Phaser.Math.Distance.Between(wp.x, wp.y, this.portal.x, this.portal.y);
      if (dp < 24) {
        this.target = undefined;
        this.cfg.onPortal();
        return;
      }
      const dn = Phaser.Math.Distance.Between(wp.x, wp.y, this.npc.x, this.npc.y);
      if (dn < 24) {
        this.target = undefined;
        this.cfg.onNpc();
        return;
      }
      this.target = new Phaser.Math.Vector2(wp.x, wp.y);
    });
  }

  update(_t: number, dt: number): void {
    if (!this.target) return;
    const d = Phaser.Math.Distance.Between(this.hero.x, this.hero.y, this.target.x, this.target.y);
    if (d < 4) {
      this.target = undefined;
      return;
    }
    const step = (SPEED * dt) / 1000;
    const nx = this.hero.x + (this.target.x - this.hero.x) / d * step;
    const ny = this.hero.y + (this.target.y - this.hero.y) / d * step;
    this.hero.x = Phaser.Math.Clamp(nx, TILE, (W - 1) * TILE);
    this.hero.y = Phaser.Math.Clamp(ny, TILE, (H - 1) * TILE);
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

export function destroyWorld(): void {
  if (game) {
    game.destroy(true);
    game = null;
  }
}

export function reLaunchWorld(cfg: WorldConfig): void {
  if (!game) return;
  const scene = game.scene.getScene("world") as WorldScene;
  scene.scene.restart(cfg);
}
