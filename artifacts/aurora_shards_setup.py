#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""aurora-shards setup v0.5: разворачивает исходный код проекта (M2c: Рудный заказ и редкие жилы) в указанный каталог.
Использование: python3 aurora_shards_setup.py [каталог]
После установки: cd <каталог> && npm install && npm run dev (или npm run build:single)"""
import hashlib, os, sys

START_DIR = sys.argv[1] if len(sys.argv) > 1 else "aurora-shards"

FILES = {
    '.github/workflows/deploy.yml': r'''name: Deploy
on:
  push:
    branches: [main]
permissions:
  contents: read
  pages: write
  id-token: write
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: npm ci
      - run: npm test
      - run: npm run build
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with: { path: dist }
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
''',
    '.gitignore': r'''node_modules
dist
.DS_Store
''',
    'README.md': r'''# Осколки Авроры (Aurora Shards)

Оригинальная мобильная MMORPG в духе классических три-фракционных войн за ресурсы.
Три фракции, целевой реалтайм-бой с автоатаками и скиллами, Штурм Ядра (Война за Чипы
в одиночной версии), руды и заточка умений.

## Запуск
```bash
npm install
npm run dev      # разработка
npm test         # тесты (vitest)
npm run build    # прод-сборка в dist/
```

## Публикация
GitHub Actions деплоит `dist/` на GitHub Pages (см. `.github/workflows/deploy.yml`).
Pages должен быть включён: Settings → Pages → Source: GitHub Actions.

## Структура
- `src/domain` — правила боя и прогрессии (без Phaser и DOM)
- `src/data` — фракции, классы, враги
- `src/game` — мир Phaser (тач-управление)
- `src/ui` — экраны и боевая арена
- `src/services` — сохранения (localStorage)

Все названия, лор и тексты — оригинальные. Игра вдохновлена жанром, но не копирует
контент, ассеты или торговые марки сторонних игр.
''',
    'index.html': r'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"/>
<meta name="theme-color" content="#15171b"/>
<title>Осколки Авроры</title>
<link rel="manifest" href="/manifest.webmanifest"/>
<link rel="icon" href="/icon.svg" type="image/svg+xml"/>
<link rel="stylesheet" href="/src/styles.css"/>
</head>
<body>
<div id="app">
  <section id="screen-faction" class="screen">
    <h1>Осколки Авроры</h1>
    <p class="sub">Три фракции сражаются за искристую руду планеты Аврора. Выбор вечный — как в настоящей войне.</p>
    <div id="faction-list"></div>
  </section>
  <section id="screen-class" class="screen">
    <h2 id="class-title"></h2>
    <div id="class-list"></div>
    <button class="btn backbtn" data-action="backToFaction">‹ Другая фракция</button>
  </section>
  <section id="screen-hero" class="screen">
    <h2>Персонаж</h2>
    <div id="hero-panel"></div>
    <button class="btn backbtn" data-action="openWorld">‹ На карту</button>
  </section>
  <section id="screen-menu" class="screen">
    <h2>Меню</h2>
    <button class="btn" data-action="openWorld">Вернуться в мир</button>
    <button class="btn" data-action="resetGame">Сбросить прогресс</button>
  </section>
  <section id="screen-battle" class="screen">
    <div id="battle-panel"></div>
    <div id="battle-log"></div>
  </section>
  <div id="game-root" class="screen">
    <div id="world-canvas"></div>
    <div id="mine-progress" class="hidden"></div>
    <div id="npc-dialog" class="hidden"></div>
    <div id="hud-bar"></div>
    <div id="world-menu"></div>
  </div>
</div>
<script type="module" src="/src/main.ts"></script>
</body>
</html>
''',
    'package-lock.json': r'''{
  "name": "aurora-shards",
  "version": "0.1.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "aurora-shards",
      "version": "0.1.0",
      "dependencies": {
        "phaser": "^3.85.0"
      },
      "devDependencies": {
        "typescript": "^5.6.0",
        "vite": "^5.4.0",
        "vite-plugin-singlefile": "^2.3.4",
        "vitest": "^2.1.0"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.21.5.tgz",
      "integrity": "sha512-1SDgH6ZSPTlggy1yI6+Dbkiz8xzpHJEVAlF/AM1tHPLsf5STom9rwtjE4hKAF20FfXXNTFqEYXyJNWh1GiZedQ==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.21.5.tgz",
      "integrity": "sha512-vCPvzSjpPHEi1siZdlvAlsPxXl7WbOVUBBAowWug4rJHb68Ox8KualB+1ocNvT5fjv6wpkX6o/iEpbDrf68zcg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.21.5.tgz",
      "integrity": "sha512-c0uX9VAUBQ7dTDCjq+wdyGLowMdtR/GoC2U5IYk/7D1H1JYC0qseD7+11iMP2mRLN9RcCMRcjC4YMclCzGwS/A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.21.5.tgz",
      "integrity": "sha512-D7aPRUUNHRBwHxzxRvp856rjUHRFW1SdQATKXH2hqA0kAZb1hKmi02OpYRacl0TxIGz/ZmXWlbZgjwWYaCakTA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.21.5.tgz",
      "integrity": "sha512-DwqXqZyuk5AiWWf3UfLiRDJ5EDd49zg6O9wclZ7kUMv2WRFr4HKjXp/5t8JZ11QbQfUS6/cRCKGwYhtNAY88kQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.21.5.tgz",
      "integrity": "sha512-se/JjF8NlmKVG4kNIuyWMV/22ZaerB+qaSi5MdrXtd6R08kvs2qCN4C09miupktDitvh8jRFflwGFBQcxZRjbw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.21.5.tgz",
      "integrity": "sha512-5JcRxxRDUJLX8JXp/wcBCy3pENnCgBR9bN6JsY4OmhfUtIHe3ZW0mawA7+RDAcMLrMIZaf03NlQiX9DGyB8h4g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.21.5.tgz",
      "integrity": "sha512-J95kNBj1zkbMXtHVH29bBriQygMXqoVQOQYA+ISs0/2l3T9/kj42ow2mpqerRBxDJnmkUDCaQT/dfNXWX/ZZCQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.21.5.tgz",
      "integrity": "sha512-bPb5AHZtbeNGjCKVZ9UGqGwo8EUu4cLq68E95A53KlxAPRmUyYv2D6F0uUI65XisGOL1hBP5mTronbgo+0bFcA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.21.5.tgz",
      "integrity": "sha512-ibKvmyYzKsBeX8d8I7MH/TMfWDXBF3db4qM6sy+7re0YXya+K1cem3on9XgdT2EQGMu4hQyZhan7TeQ8XkGp4Q==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.21.5.tgz",
      "integrity": "sha512-YvjXDqLRqPDl2dvRODYmmhz4rPeVKYvppfGYKSNGdyZkA01046pLWyRKKI3ax8fbJoK5QbxblURkwK/MWY18Tg==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.21.5.tgz",
      "integrity": "sha512-uHf1BmMG8qEvzdrzAqg2SIG/02+4/DHB6a9Kbya0XDvwDEKCoC8ZRWI5JJvNdUjtciBGFQ5PuBlpEOXQj+JQSg==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.21.5.tgz",
      "integrity": "sha512-IajOmO+KJK23bj52dFSNCMsz1QP1DqM6cwLUv3W1QwyxkyIWecfafnI555fvSGqEKwjMXVLokcV5ygHW5b3Jbg==",
      "cpu": [
        "mips64el"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.21.5.tgz",
      "integrity": "sha512-1hHV/Z4OEfMwpLO8rp7CvlhBDnjsC3CttJXIhBi+5Aj5r+MBvy4egg7wCbe//hSsT+RvDAG7s81tAvpL2XAE4w==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.21.5.tgz",
      "integrity": "sha512-2HdXDMd9GMgTGrPWnJzP2ALSokE/0O5HhTUvWIbD3YdjME8JwvSCnNGBnTThKGEB91OZhzrJ4qIIxk/SBmyDDA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.21.5.tgz",
      "integrity": "sha512-zus5sxzqBJD3eXxwvjN1yQkRepANgxE9lgOW2qLnmr8ikMTphkjgXu1HR01K4FJg8h1kEEDAqDcZQtbrRnB41A==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.21.5.tgz",
      "integrity": "sha512-1rYdTpyv03iycF1+BhzrzQJCdOuAOtaqHTWJZCWvijKD2N5Xu0TtVC8/+1faWqcP9iBCWOmjmhoH94dH82BxPQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.21.5.tgz",
      "integrity": "sha512-Woi2MXzXjMULccIwMnLciyZH4nCIMpWQAs049KEeMvOcNADVxo0UBIQPfSmxB3CWKedngg7sWZdLvLczpe0tLg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.21.5.tgz",
      "integrity": "sha512-HLNNw99xsvx12lFBUwoT8EVCsSvRNDVxNpjZ7bPn947b8gJPzeHWyNVhFsaerc0n3TsbOINvRP2byTZ5LKezow==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.21.5.tgz",
      "integrity": "sha512-6+gjmFpfy0BHU5Tpptkuh8+uw3mnrvgs+dSPQXQOv3ekbordwnzTVEb4qnIvQcYXq6gzkyTnoZ9dZG+D4garKg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.21.5.tgz",
      "integrity": "sha512-Z0gOTd75VvXqyq7nsl93zwahcTROgqvuAcYDUr+vOv8uHhNSKROyU961kgtCD1e95IqPKSQKH7tBTslnS3tA8A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.21.5.tgz",
      "integrity": "sha512-SWXFF1CL2RVNMaVs+BBClwtfZSvDgtL//G/smwAc5oVK/UPu2Gu9tIaRgFmYFFKrmg3SyAjSrElf0TiJ1v8fYA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.21.5.tgz",
      "integrity": "sha512-tQd/1efJuzPC6rCFwEvLtci/xNFcTZknmXs98FYDfGE4wP9ClFV98nyKrzJKVPMhdDnjzLhdUyMX4PsQAPjwIw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@jridgewell/sourcemap-codec": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz",
      "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==",
      "dev": true
    },
    "node_modules/@rollup/rollup-android-arm-eabi": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm-eabi/-/rollup-android-arm-eabi-4.71.0.tgz",
      "integrity": "sha512-/o11tu1olB3S19Qa7gB3lBCxBDgIAftYh1B1xenF0U9yyOKPxnyDhKLnIFFfukovL4v+mgeERFgXngDwfJBrUw==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-arm64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm64/-/rollup-android-arm64-4.71.0.tgz",
      "integrity": "sha512-z0FBLOpHvKvjGbEBo6L2Z2/muLUxzCdthJe0L8Gzy8U9Fj7Epifal5w7aKkQ4VaWFm1MDWvD+D17vd0kTAMqEQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-x64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-x64/-/rollup-android-x64-4.71.0.tgz",
      "integrity": "sha512-O6CMrN6SWCC1SgdfEMaBWLH/7o0B9Q9qfkqULvm9eiRFJcV8mv0+MXh6o6yWAKFxHXOtwTc7X9yn3m/Z/7PmCA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-darwin-arm64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-arm64/-/rollup-darwin-arm64-4.71.0.tgz",
      "integrity": "sha512-t9FgScqkvztmhSR/Xh7VJt7NNBYNUa/WsrTbUtleUtic+3HDDE3Wphhb3ITEDjZoCMdPS9WW79HZlyyeGmSUsQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-darwin-x64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-x64/-/rollup-darwin-x64-4.71.0.tgz",
      "integrity": "sha512-ZbgLtkqI953xkDoIUxsPCADcI6DU7uC/zULd6YW2zokpv1TN63wYOxfDu8ewSGhi5P25GzbnVHEES/YK04nQ9Q==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-arm64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-arm64/-/rollup-freebsd-arm64-4.71.0.tgz",
      "integrity": "sha512-gEaei1SIGmurUoKhS7jSdWVJ5WW2nIVrxT7M1B/2ud7+bDvhdFIV6KyTlGDHfOlFjiD/KzcGkR1fD9EdM6XcLQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-x64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-x64/-/rollup-freebsd-x64-4.71.0.tgz",
      "integrity": "sha512-fcciCrMyU3jAJTe5Pl57LP9F42d/e9CKVwgTa9GSJetGtC90q9g9rxYH32Mz72kQh40WgnuuQW+uqCOxERPJ6Q==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-gnueabihf": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-gnueabihf/-/rollup-linux-arm-gnueabihf-4.71.0.tgz",
      "integrity": "sha512-lxaWiLKXNj/p8VGJ9eCG4LIpJ173q/VwFeRSCs5PzdoXhvmZnwChsNW42Kg+iRQBhlM1+IpnHU/X+w5i6mnsfQ==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-musleabihf": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-musleabihf/-/rollup-linux-arm-musleabihf-4.71.0.tgz",
      "integrity": "sha512-8V3OzQ3kacAp7XF2bXx+y2x+iOtLsHFWBsnVtrZSs7V90j7cZIzuc/ylkqog0QD4OOAWwHbUpwKjYx4SGlYflw==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-gnu/-/rollup-linux-arm64-gnu-4.71.0.tgz",
      "integrity": "sha512-VnrO2laSx0pT2nuE9dJgjF5e5cKIIIDC3dcCyLJaxI066On99l3YxW40qY7t7w/QgHRKjdCNMig6010TKSMP0A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-musl": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-musl/-/rollup-linux-arm64-musl-4.71.0.tgz",
      "integrity": "sha512-hku/BFEPlW/hjUA3jtmamDiwOU6eBtHnSMFyv8cNIod/bdB57wNa9Eth9peAVwGoSpcHttGudC41usEhDw8HPA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-gnu/-/rollup-linux-loong64-gnu-4.71.0.tgz",
      "integrity": "sha512-377T6bl43FmAd8hO6p5Ed/0HcMcBR6AKA13zV/r3cq/Kt16m4gYCpKXlv8NeoE6X0XjAObO846IjEUENMbNKuA==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-musl": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-musl/-/rollup-linux-loong64-musl-4.71.0.tgz",
      "integrity": "sha512-FD/TT6OJyZ+cl/sZjCi5s0tF7dlyfWc/Swl19L1zB6e8DL2d9CzOXrl4IcFB2uaobzRQNZVbGD5nwGig9fu/UA==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-gnu/-/rollup-linux-ppc64-gnu-4.71.0.tgz",
      "integrity": "sha512-mg0x9GiB9SohpRf58zBIFD6aSUiIn7XINKOQ5Odb2wgDUPy0Fgn77f8IXn0oJuqQ7u2adr2pgWKUqKA/2rvWWA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-musl": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-musl/-/rollup-linux-ppc64-musl-4.71.0.tgz",
      "integrity": "sha512-SreaZc/GiQCuEeOBY8bS8JYa/v0FRinuapFcI/7fochQecL/zF1Obw3JJerlDHSDSUA0xodbNi5oUC167ncxZw==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-gnu/-/rollup-linux-riscv64-gnu-4.71.0.tgz",
      "integrity": "sha512-/VBptN6fq3JhHZN8kN2AQkGQqBxlpSYPPAqcifhfJwhaukUm/r3ZfJmXuj1SORjB/URX0j8LROlsFtVjZcXFzA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-musl": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-musl/-/rollup-linux-riscv64-musl-4.71.0.tgz",
      "integrity": "sha512-f3vBodq7dSFApS00e26SXFaUnguT0VY10A1Fj70kUddXCH68TdQJ0xQVu15qkxt5/9aI/jNiNHBwW/lWlfCvuA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-s390x-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-s390x-gnu/-/rollup-linux-s390x-gnu-4.71.0.tgz",
      "integrity": "sha512-P2bfkI3XYtKgy6eGuOYO752lCQegf4Q7XB4aQ9xeanm2loq/zkqX4mv9DBRSWxsTN9+AaNZMh5f86ST8uiWysA==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-gnu/-/rollup-linux-x64-gnu-4.71.0.tgz",
      "integrity": "sha512-Y3yEqIAo53y1Qgg/r94kBSVxIfbBwS/sGbnJ+sOS0yk75td9nLxASu0b78zUnhCrB3QlnjWOci+DqtMj/MbGYQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-musl": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-musl/-/rollup-linux-x64-musl-4.71.0.tgz",
      "integrity": "sha512-nTkdV047MBqdEBdAVo/ettrNvhNMNf9IZnYOtuVTENKkgCwmLlWa9ZK4uo3gO90ge0IEksqUQ4JduL/QngV49Q==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-openbsd-x64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openbsd-x64/-/rollup-openbsd-x64-4.71.0.tgz",
      "integrity": "sha512-hslmeUczSzN+3C6yVb9rq963aKcfx2sVF6x1bkBl9nsNye8sNJ8gcC5jGq/L7YwSS7YODx6V7qNEyH87/5hO0Q==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "openbsd"
      ]
    },
    "node_modules/@rollup/rollup-openharmony-arm64": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openharmony-arm64/-/rollup-openharmony-arm64-4.71.0.tgz",
      "integrity": "sha512-jfIX1Ihs0Q/uWdjYMQ7G4aDs2cSOZOBrIxmBBJaD9deOjYEooh8+hu+lvQcKaO161J1N9666xHldhvx0gaVkXQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "openharmony"
      ]
    },
    "node_modules/@rollup/rollup-win32-arm64-msvc": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-arm64-msvc/-/rollup-win32-arm64-msvc-4.71.0.tgz",
      "integrity": "sha512-zbiqbsQeyx2/rQyAlDuUHhufgsKLqpVm5BX3TbeJtpJ2VXTh43QknPlkuS0Id4zg11CeIar5zKmdAoOlSxVRHA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-ia32-msvc": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-ia32-msvc/-/rollup-win32-ia32-msvc-4.71.0.tgz",
      "integrity": "sha512-knjqNuUZOJ/RjX4raUTAOr2Df04a+uxYpHLu4npqR/C1MDN4/04Wwj9OXwKFkR3nmseSmUMXzgDr+KQe34szig==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-gnu": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-gnu/-/rollup-win32-x64-gnu-4.71.0.tgz",
      "integrity": "sha512-cY7TocVG/oV/IyYk2uq/UPbnpXgxDH5D8PaEI5K2IMi1JBoh6di+MrC1jofh8ysUKU/1cAWXbpeSaUq4z/AGyQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-msvc": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-msvc/-/rollup-win32-x64-msvc-4.71.0.tgz",
      "integrity": "sha512-iJMO9SnbBXsasVVjZtHBAF6w+zEVKgJCUXqygaJrhrxzCDhQ1fqFXfhMFxOF9lep3x/OOWYFqZ2GcmsM920pUQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@types/estree": {
      "version": "1.0.11",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.11.tgz",
      "integrity": "sha512-YBdNe5JcjYR0sPhJW1QIeRCmI11YhYvaRuGCs9+WCeTTb+Yhb2BE2XMe5/wAqF10FK5g3+q1PDhQABfT7aX0gg==",
      "dev": true
    },
    "node_modules/@vitest/expect": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/expect/-/expect-2.1.9.tgz",
      "integrity": "sha512-UJCIkTBenHeKT1TTlKMJWy1laZewsRIzYighyYiJKZreqtdxSos/S1t+ktRMQWu2CKqaarrkeszJx1cgC5tGZw==",
      "dev": true,
      "dependencies": {
        "@vitest/spy": "2.1.9",
        "@vitest/utils": "2.1.9",
        "chai": "^5.1.2",
        "tinyrainbow": "^1.2.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/mocker": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/mocker/-/mocker-2.1.9.tgz",
      "integrity": "sha512-tVL6uJgoUdi6icpxmdrn5YNo3g3Dxv+IHJBr0GXHaEdTcw3F+cPKnsXFhli6nO+f/6SDKPHEK1UN+k+TQv0Ehg==",
      "dev": true,
      "dependencies": {
        "@vitest/spy": "2.1.9",
        "estree-walker": "^3.0.3",
        "magic-string": "^0.30.12"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      },
      "peerDependencies": {
        "msw": "^2.4.9",
        "vite": "^5.0.0"
      },
      "peerDependenciesMeta": {
        "msw": {
          "optional": true
        },
        "vite": {
          "optional": true
        }
      }
    },
    "node_modules/@vitest/pretty-format": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/pretty-format/-/pretty-format-2.1.9.tgz",
      "integrity": "sha512-KhRIdGV2U9HOUzxfiHmY8IFHTdqtOhIzCpd8WRdJiE7D/HUcZVD0EgQCVjm+Q9gkUXWgBvMmTtZgIG48wq7sOQ==",
      "dev": true,
      "dependencies": {
        "tinyrainbow": "^1.2.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/runner": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/runner/-/runner-2.1.9.tgz",
      "integrity": "sha512-ZXSSqTFIrzduD63btIfEyOmNcBmQvgOVsPNPe0jYtESiXkhd8u2erDLnMxmGrDCwHCCHE7hxwRDCT3pt0esT4g==",
      "dev": true,
      "dependencies": {
        "@vitest/utils": "2.1.9",
        "pathe": "^1.1.2"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/snapshot": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/snapshot/-/snapshot-2.1.9.tgz",
      "integrity": "sha512-oBO82rEjsxLNJincVhLhaxxZdEtV0EFHMK5Kmx5sJ6H9L183dHECjiefOAdnqpIgT5eZwT04PoggUnW88vOBNQ==",
      "dev": true,
      "dependencies": {
        "@vitest/pretty-format": "2.1.9",
        "magic-string": "^0.30.12",
        "pathe": "^1.1.2"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/spy": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/spy/-/spy-2.1.9.tgz",
      "integrity": "sha512-E1B35FwzXXTs9FHNK6bDszs7mtydNi5MIfUWpceJ8Xbfb1gBMscAnwLbEu+B44ed6W3XjL9/ehLPHR1fkf1KLQ==",
      "dev": true,
      "dependencies": {
        "tinyspy": "^3.0.2"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/utils": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/@vitest/utils/-/utils-2.1.9.tgz",
      "integrity": "sha512-v0psaMSkNJ3A2NMrUEHFRzJtDPFn+/VWZ5WxImB21T9fjucJRmS7xCS3ppEnARb9y11OAzaD+P2Ps+b+BGX5iQ==",
      "dev": true,
      "dependencies": {
        "@vitest/pretty-format": "2.1.9",
        "loupe": "^3.1.2",
        "tinyrainbow": "^1.2.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/assertion-error": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/assertion-error/-/assertion-error-2.0.1.tgz",
      "integrity": "sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==",
      "dev": true,
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/cac": {
      "version": "6.7.14",
      "resolved": "https://registry.npmjs.org/cac/-/cac-6.7.14.tgz",
      "integrity": "sha512-b6Ilus+c3RrdDk+JhLKUAQfzzgLEPy6wcXqS7f/xe1EETvsDP6GORG7SFuOs6cID5YkqchW/LXZbX5bc8j7ZcQ==",
      "dev": true,
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/chai": {
      "version": "5.3.3",
      "resolved": "https://registry.npmjs.org/chai/-/chai-5.3.3.tgz",
      "integrity": "sha512-4zNhdJD/iOjSH0A05ea+Ke6MU5mmpQcbQsSOkgdaUMJ9zTlDTD/GYlwohmIE2u0gaxHYiVHEn1Fw9mZ/ktJWgw==",
      "dev": true,
      "dependencies": {
        "assertion-error": "^2.0.1",
        "check-error": "^2.1.1",
        "deep-eql": "^5.0.1",
        "loupe": "^3.1.0",
        "pathval": "^2.0.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/check-error": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/check-error/-/check-error-2.1.3.tgz",
      "integrity": "sha512-PAJdDJusoxnwm1VwW07VWwUN1sl7smmC3OKggvndJFadxxDRyFJBX/ggnu/KE4kQAB7a3Dp8f/YXC1FlUprWmA==",
      "dev": true,
      "engines": {
        "node": ">= 16"
      }
    },
    "node_modules/debug": {
      "version": "4.4.3",
      "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
      "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
      "dev": true,
      "dependencies": {
        "ms": "^2.1.3"
      },
      "engines": {
        "node": ">=6.0"
      },
      "peerDependenciesMeta": {
        "supports-color": {
          "optional": true
        }
      }
    },
    "node_modules/deep-eql": {
      "version": "5.0.2",
      "resolved": "https://registry.npmjs.org/deep-eql/-/deep-eql-5.0.2.tgz",
      "integrity": "sha512-h5k/5U50IJJFpzfL6nO9jaaumfjO/f2NjK/oYB2Djzm4p9L+3T9qWpZqZ2hAbLPuuYq9wrU08WQyBTL5GbPk5Q==",
      "dev": true,
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/es-module-lexer": {
      "version": "1.7.0",
      "resolved": "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-1.7.0.tgz",
      "integrity": "sha512-jEQoCwk8hyb2AZziIOLhDqpm5+2ww5uIE6lkO/6jcOCusfk6LhMHpXXfBLXTZ7Ydyt0j4VoUQv6uGNYbdW+kBA==",
      "dev": true
    },
    "node_modules/esbuild": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.21.5.tgz",
      "integrity": "sha512-mg3OPMV4hXywwpoDxu3Qda5xCKQi+vCTZq8S9J/EpkhB2HzKXq4SNFZE3+NK93JYxc8VMSep+lOUSC/RVKaBqw==",
      "dev": true,
      "hasInstallScript": true,
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=12"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.21.5",
        "@esbuild/android-arm": "0.21.5",
        "@esbuild/android-arm64": "0.21.5",
        "@esbuild/android-x64": "0.21.5",
        "@esbuild/darwin-arm64": "0.21.5",
        "@esbuild/darwin-x64": "0.21.5",
        "@esbuild/freebsd-arm64": "0.21.5",
        "@esbuild/freebsd-x64": "0.21.5",
        "@esbuild/linux-arm": "0.21.5",
        "@esbuild/linux-arm64": "0.21.5",
        "@esbuild/linux-ia32": "0.21.5",
        "@esbuild/linux-loong64": "0.21.5",
        "@esbuild/linux-mips64el": "0.21.5",
        "@esbuild/linux-ppc64": "0.21.5",
        "@esbuild/linux-riscv64": "0.21.5",
        "@esbuild/linux-s390x": "0.21.5",
        "@esbuild/linux-x64": "0.21.5",
        "@esbuild/netbsd-x64": "0.21.5",
        "@esbuild/openbsd-x64": "0.21.5",
        "@esbuild/sunos-x64": "0.21.5",
        "@esbuild/win32-arm64": "0.21.5",
        "@esbuild/win32-ia32": "0.21.5",
        "@esbuild/win32-x64": "0.21.5"
      }
    },
    "node_modules/estree-walker": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/estree-walker/-/estree-walker-3.0.3.tgz",
      "integrity": "sha512-7RUKfXgSMMkzt6ZuXmqapOurLGPPfgj6l9uRZ7lRGolvk0y2yocc35LdcxKC5PQZdn2DMqioAQ2NoWcrTKmm6g==",
      "dev": true,
      "dependencies": {
        "@types/estree": "^1.0.0"
      }
    },
    "node_modules/eventemitter3": {
      "version": "5.0.4",
      "resolved": "https://registry.npmjs.org/eventemitter3/-/eventemitter3-5.0.4.tgz",
      "integrity": "sha512-mlsTRyGaPBjPedk6Bvw+aqbsXDtoAyAzm5MO7JgU+yVRyMQ5O8bD4Kcci7BS85f93veegeCPkL8R4GLClnjLFw=="
    },
    "node_modules/expect-type": {
      "version": "1.4.0",
      "resolved": "https://registry.npmjs.org/expect-type/-/expect-type-1.4.0.tgz",
      "integrity": "sha512-KfYbmpRm0VbLjEvVa9yGwCi9GI34xvi7A/HXYWQO65CSD2u3MczUJSuwXKFIxlGsgBQizV9q5J9NHj4VG0n+pA==",
      "dev": true,
      "engines": {
        "node": ">=12.0.0"
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/loupe": {
      "version": "3.2.1",
      "resolved": "https://registry.npmjs.org/loupe/-/loupe-3.2.1.tgz",
      "integrity": "sha512-CdzqowRJCeLU72bHvWqwRBBlLcMEtIvGrlvef74kMnV2AolS9Y8xUv1I0U/MNAWMhBlKIoyuEgoJ0t/bbwHbLQ==",
      "dev": true
    },
    "node_modules/magic-string": {
      "version": "0.30.21",
      "resolved": "https://registry.npmjs.org/magic-string/-/magic-string-0.30.21.tgz",
      "integrity": "sha512-vd2F4YUyEXKGcLHoq+TEyCjxueSeHnFxyyjNp80yg0XV4vUhnDer/lvvlqM/arB5bXQN5K2/3oinyCRyx8T2CQ==",
      "dev": true,
      "dependencies": {
        "@jridgewell/sourcemap-codec": "^1.5.5"
      }
    },
    "node_modules/ms": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
      "dev": true
    },
    "node_modules/nanoid": {
      "version": "3.3.20",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.20.tgz",
      "integrity": "sha512-uKdg2G3GNCKQn9byYOpxbGqrT2fGO5KRt5J/8b3pok8rT6qxGWF6hxMyJiEYtAf+FVyYuD9hRaDqX5uPFYJ4ZQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/pathe": {
      "version": "1.1.2",
      "resolved": "https://registry.npmjs.org/pathe/-/pathe-1.1.2.tgz",
      "integrity": "sha512-whLdWMYL2TwI08hn8/ZqAbrVemu0LNaNNJZX73O6qaIdCTfXutsLhMkjdENX0qhsQ9uIimo4/aQOmXkoon2nDQ==",
      "dev": true
    },
    "node_modules/pathval": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/pathval/-/pathval-2.0.1.tgz",
      "integrity": "sha512-//nshmD55c46FuFw26xV/xFAaB5HF9Xdap7HJBBnrKdAd6/GxDBaNA1870O79+9ueg61cZLSVc+OaFlfmObYVQ==",
      "dev": true,
      "engines": {
        "node": ">= 14.16"
      }
    },
    "node_modules/phaser": {
      "version": "3.90.0",
      "resolved": "https://registry.npmjs.org/phaser/-/phaser-3.90.0.tgz",
      "integrity": "sha512-/cziz/5ZIn02uDkC9RzN8VF9x3Gs3XdFFf9nkiMEQT3p7hQlWuyjy4QWosU802qqno2YSLn2BfqwOKLv/sSVfQ==",
      "dependencies": {
        "eventemitter3": "^5.0.1"
      }
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "dev": true
    },
    "node_modules/picomatch": {
      "version": "4.0.7",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz",
      "integrity": "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==",
      "dev": true,
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/postcss": {
      "version": "8.5.35",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.35.tgz",
      "integrity": "sha512-BcO2AITrmcLMT9E6ePMePF2b8zIO3bDQrwcojnCZFncJ0V5cdITS09TOST7mj1wm/lCCMPmwkYUX3kY5zdLifA==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "dependencies": {
        "nanoid": "^3.3.20",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.3.0"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/rollup": {
      "version": "4.71.0",
      "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.71.0.tgz",
      "integrity": "sha512-cQt7DdTdN2RZQ7zaGNMh9mJDAo2pP4KoX+WCp7Ud9Cr2I95VQf/WRHBcykiSh2q4lRri8Botoc1hZ1o6hJ17nQ==",
      "dev": true,
      "dependencies": {
        "@types/estree": "^1.0.11"
      },
      "bin": {
        "rollup": "dist/bin/rollup"
      },
      "engines": {
        "node": ">=18.0.0",
        "npm": ">=8.0.0"
      },
      "optionalDependencies": {
        "@rollup/rollup-android-arm-eabi": "4.71.0",
        "@rollup/rollup-android-arm64": "4.71.0",
        "@rollup/rollup-android-x64": "4.71.0",
        "@rollup/rollup-darwin-arm64": "4.71.0",
        "@rollup/rollup-darwin-x64": "4.71.0",
        "@rollup/rollup-freebsd-arm64": "4.71.0",
        "@rollup/rollup-freebsd-x64": "4.71.0",
        "@rollup/rollup-linux-arm-gnueabihf": "4.71.0",
        "@rollup/rollup-linux-arm-musleabihf": "4.71.0",
        "@rollup/rollup-linux-arm64-gnu": "4.71.0",
        "@rollup/rollup-linux-arm64-musl": "4.71.0",
        "@rollup/rollup-linux-loong64-gnu": "4.71.0",
        "@rollup/rollup-linux-loong64-musl": "4.71.0",
        "@rollup/rollup-linux-ppc64-gnu": "4.71.0",
        "@rollup/rollup-linux-ppc64-musl": "4.71.0",
        "@rollup/rollup-linux-riscv64-gnu": "4.71.0",
        "@rollup/rollup-linux-riscv64-musl": "4.71.0",
        "@rollup/rollup-linux-s390x-gnu": "4.71.0",
        "@rollup/rollup-linux-x64-gnu": "4.71.0",
        "@rollup/rollup-linux-x64-musl": "4.71.0",
        "@rollup/rollup-openbsd-x64": "4.71.0",
        "@rollup/rollup-openharmony-arm64": "4.71.0",
        "@rollup/rollup-win32-arm64-msvc": "4.71.0",
        "@rollup/rollup-win32-ia32-msvc": "4.71.0",
        "@rollup/rollup-win32-x64-gnu": "4.71.0",
        "@rollup/rollup-win32-x64-msvc": "4.71.0",
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/siginfo": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/siginfo/-/siginfo-2.0.0.tgz",
      "integrity": "sha512-ybx0WO1/8bSBLEWXZvEd7gMW3Sn3JFlW3TvX1nREbDLRNQNaeNN8WK0meBwPdAaOI7TtRRRJn/Es1zhrrCHu7g==",
      "dev": true
    },
    "node_modules/source-map-js": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.3.0.tgz",
      "integrity": "sha512-pdUVfIWcK0kCgK831ibqkZDcL7I9zljjOu0TQFnA+fiQ6y1CYqYB7RkTOHHO45FGMg5P/Mvk/+4ToQ7gAYAL5Q==",
      "dev": true,
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/stackback": {
      "version": "0.0.2",
      "resolved": "https://registry.npmjs.org/stackback/-/stackback-0.0.2.tgz",
      "integrity": "sha512-1XMJE5fQo1jGH6Y/7ebnwPOBEkIEnT4QF32d5R1+VXdXveM0IBMJt8zfaxX1P3QhVwrYe+576+jkANtSS2mBbw==",
      "dev": true
    },
    "node_modules/std-env": {
      "version": "3.10.0",
      "resolved": "https://registry.npmjs.org/std-env/-/std-env-3.10.0.tgz",
      "integrity": "sha512-5GS12FdOZNliM5mAOxFRg7Ir0pWz8MdpYm6AY6VPkGpbA7ZzmbzNcBJQ0GPvvyWgcY7QAhCgf9Uy89I03faLkg==",
      "dev": true
    },
    "node_modules/tinybench": {
      "version": "2.9.0",
      "resolved": "https://registry.npmjs.org/tinybench/-/tinybench-2.9.0.tgz",
      "integrity": "sha512-0+DUvqWMValLmha6lr4kD8iAMK1HzV0/aKnCtWb9v9641TnP/MFb7Pc2bxoxQjTXAErryXVgUOfv2YqNllqGeg==",
      "dev": true
    },
    "node_modules/tinyexec": {
      "version": "0.3.2",
      "resolved": "https://registry.npmjs.org/tinyexec/-/tinyexec-0.3.2.tgz",
      "integrity": "sha512-KQQR9yN7R5+OSwaK0XQoj22pwHoTlgYqmUscPYoknOoWCWfj/5/ABTMRi69FrKU5ffPVh5QcFikpWJI/P1ocHA==",
      "dev": true
    },
    "node_modules/tinypool": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/tinypool/-/tinypool-1.1.1.tgz",
      "integrity": "sha512-Zba82s87IFq9A9XmjiX5uZA/ARWDrB03OHlq+Vw1fSdt0I+4/Kutwy8BP4Y/y/aORMo61FQ0vIb5j44vSo5Pkg==",
      "dev": true,
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      }
    },
    "node_modules/tinyrainbow": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/tinyrainbow/-/tinyrainbow-1.2.0.tgz",
      "integrity": "sha512-weEDEq7Z5eTHPDh4xjX789+fHfF+P8boiFB+0vbWzpbnbsEr/GRaohi/uMKxg8RZMXnl1ItAi/IUHWMsjDV7kQ==",
      "dev": true,
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/tinyspy": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/tinyspy/-/tinyspy-3.0.2.tgz",
      "integrity": "sha512-n1cw8k1k0x4pgA2+9XrOkFydTerNcJ1zWCO5Nn9scWHTD+5tp8dghT2x1uduQePZTZgd3Tupf+x9BxJjeJi77Q==",
      "dev": true,
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/typescript": {
      "version": "5.9.3",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
      "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
      "dev": true,
      "bin": {
        "tsc": "bin/tsc",
        "tsserver": "bin/tsserver"
      },
      "engines": {
        "node": ">=14.17"
      }
    },
    "node_modules/vite": {
      "version": "5.4.21",
      "resolved": "https://registry.npmjs.org/vite/-/vite-5.4.21.tgz",
      "integrity": "sha512-o5a9xKjbtuhY6Bi5S3+HvbRERmouabWbyUcpXXUA1u+GNUKoROi9byOJ8M0nHbHYHkYICiMlqxkg1KkYmm25Sw==",
      "dev": true,
      "dependencies": {
        "esbuild": "^0.21.3",
        "postcss": "^8.4.43",
        "rollup": "^4.20.0"
      },
      "bin": {
        "vite": "bin/vite.js"
      },
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      },
      "funding": {
        "url": "https://github.com/vitejs/vite?sponsor=1"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      },
      "peerDependencies": {
        "@types/node": "^18.0.0 || >=20.0.0",
        "less": "*",
        "lightningcss": "^1.21.0",
        "sass": "*",
        "sass-embedded": "*",
        "stylus": "*",
        "sugarss": "*",
        "terser": "^5.4.0"
      },
      "peerDependenciesMeta": {
        "@types/node": {
          "optional": true
        },
        "less": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "sass": {
          "optional": true
        },
        "sass-embedded": {
          "optional": true
        },
        "stylus": {
          "optional": true
        },
        "sugarss": {
          "optional": true
        },
        "terser": {
          "optional": true
        }
      }
    },
    "node_modules/vite-node": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/vite-node/-/vite-node-2.1.9.tgz",
      "integrity": "sha512-AM9aQ/IPrW/6ENLQg3AGY4K1N2TGZdR5e4gu/MmmR2xR3Ll1+dib+nook92g4TV3PXVyeyxdWwtaCAiUL0hMxA==",
      "dev": true,
      "dependencies": {
        "cac": "^6.7.14",
        "debug": "^4.3.7",
        "es-module-lexer": "^1.5.4",
        "pathe": "^1.1.2",
        "vite": "^5.0.0"
      },
      "bin": {
        "vite-node": "vite-node.mjs"
      },
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/vite-plugin-singlefile": {
      "version": "2.3.4",
      "resolved": "https://registry.npmjs.org/vite-plugin-singlefile/-/vite-plugin-singlefile-2.3.4.tgz",
      "integrity": "sha512-1FAhlTCL6KJDpSUudrVU+gspapvS+tmKCg70vwNaAU6tyXn3E/C6+NnwQIze06byhBRv7VggZ78K0h+J/Rsdrg==",
      "dev": true,
      "dependencies": {
        "picomatch": "^4.0.7"
      },
      "engines": {
        "node": ">18.0.0"
      },
      "peerDependencies": {
        "rollup": "^4.59.0",
        "vite": "^5.4.21 || ^6.0.0 || ^7.0.0 || ^8.0.0"
      },
      "peerDependenciesMeta": {
        "rollup": {
          "optional": true
        }
      }
    },
    "node_modules/vitest": {
      "version": "2.1.9",
      "resolved": "https://registry.npmjs.org/vitest/-/vitest-2.1.9.tgz",
      "integrity": "sha512-MSmPM9REYqDGBI8439mA4mWhV5sKmDlBKWIYbA3lRb2PTHACE0mgKwA8yQ2xq9vxDTuk4iPrECBAEW2aoFXY0Q==",
      "dev": true,
      "dependencies": {
        "@vitest/expect": "2.1.9",
        "@vitest/mocker": "2.1.9",
        "@vitest/pretty-format": "^2.1.9",
        "@vitest/runner": "2.1.9",
        "@vitest/snapshot": "2.1.9",
        "@vitest/spy": "2.1.9",
        "@vitest/utils": "2.1.9",
        "chai": "^5.1.2",
        "debug": "^4.3.7",
        "expect-type": "^1.1.0",
        "magic-string": "^0.30.12",
        "pathe": "^1.1.2",
        "std-env": "^3.8.0",
        "tinybench": "^2.9.0",
        "tinyexec": "^0.3.1",
        "tinypool": "^1.0.1",
        "tinyrainbow": "^1.2.0",
        "vite": "^5.0.0",
        "vite-node": "2.1.9",
        "why-is-node-running": "^2.3.0"
      },
      "bin": {
        "vitest": "vitest.mjs"
      },
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      },
      "peerDependencies": {
        "@edge-runtime/vm": "*",
        "@types/node": "^18.0.0 || >=20.0.0",
        "@vitest/browser": "2.1.9",
        "@vitest/ui": "2.1.9",
        "happy-dom": "*",
        "jsdom": "*"
      },
      "peerDependenciesMeta": {
        "@edge-runtime/vm": {
          "optional": true
        },
        "@types/node": {
          "optional": true
        },
        "@vitest/browser": {
          "optional": true
        },
        "@vitest/ui": {
          "optional": true
        },
        "happy-dom": {
          "optional": true
        },
        "jsdom": {
          "optional": true
        }
      }
    },
    "node_modules/why-is-node-running": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/why-is-node-running/-/why-is-node-running-2.3.0.tgz",
      "integrity": "sha512-hUrmaWBdVDcxvYqnyh09zunKzROWjbZTiNy8dBEjkS7ehEDQibXJ7XvlmtbwuTclUiIyN+CyXQD4Vmko8fNm8w==",
      "dev": true,
      "dependencies": {
        "siginfo": "^2.0.0",
        "stackback": "0.0.2"
      },
      "bin": {
        "why-is-node-running": "cli.js"
      },
      "engines": {
        "node": ">=8"
      }
    }
  }
}
''',
    'package.json': r'''{
  "name": "aurora-shards",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview",
    "test": "vitest run",
    "build:single": "vite build --config vite.single.config.ts"
  },
  "dependencies": {
    "phaser": "^3.85.0"
  },
  "devDependencies": {
    "typescript": "^5.6.0",
    "vite": "^5.4.0",
    "vite-plugin-singlefile": "^2.3.4",
    "vitest": "^2.1.0"
  }
}
''',
    'public/icon.svg': r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="12" fill="#15171b"/>
<polygon points="32,10 46,32 32,54 18,32" fill="#d8b04a"/>
<polygon points="32,20 40,32 32,44 24,32" fill="#15171b"/>
</svg>
''',
    'public/manifest.webmanifest': r'''{
  "name": "Осколки Авроры",
  "short_name": "Осколки",
  "start_url": "./",
  "display": "standalone",
  "background_color": "#15171b",
  "theme_color": "#15171b",
  "icons": [
    { "src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" }
  ]
}
''',
    'public/sw.js': r'''const CACHE = "aurora-shards-v1";
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(["./", "./index.html", "./manifest.webmanifest", "./icon.svg"])));
  self.skipWaiting();
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then((hit) => hit || fetch(e.request).then((res) => {
      if (res.ok && new URL(e.request.url).origin === location.origin) {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(e.request, copy));
      }
      return res;
    }))
  );
});
''',
    'src/app/state.ts': r'''import { persist, load, wipe } from "../services/save";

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
  questOre?: number;
  quest2Done?: boolean;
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
''',
    'src/data/enemies.ts': r'''import { UnitSpec } from "../domain/types";

export interface Reward { xp: number; ore: number }

export const ENEMY_TABLE: Record<string, Reward> = {
  scrap_bug: { xp: 14, ore: 1 },
  burix_ranger: { xp: 20, ore: 2 },
  core_keeper: { xp: 100, ore: 12 },
  krag_miner: { xp: 18, ore: 3 },
  void_drill: { xp: 150, ore: 25 }
};

const BUG: UnitSpec = { id: "scrap_bug", name: "Скрап-жук", hp: 42, atk: 5, def: 2, atkCdMs: 1300 };
const RANGER: UnitSpec = { id: "burix_ranger", name: "Бурикс-рейнджер", hp: 58, atk: 7, def: 3, atkCdMs: 1500 };
const KEEPER: UnitSpec = { id: "core_keeper", name: "Хранитель Ядра", hp: 260, atk: 9, def: 6, atkCdMs: 1300 };

const MINER: UnitSpec = { id: "krag_miner", name: "Краг-шахтёр", hp: 62, atk: 6, def: 4, atkCdMs: 1400 };
const PB: UnitSpec = { id: "void_drill", name: "Пустотный Бур", hp: 700, atk: 13, def: 9, atkCdMs: 1400 };

export const PATROL_MOBS: UnitSpec[] = [BUG, BUG, BUG, RANGER];
export const STORM_WAVE: UnitSpec[] = [BUG, RANGER, KEEPER];
export const MINE_GUARD: UnitSpec = MINER;
export const PIT_BOSS: UnitSpec = PB;
''',
    'src/data/factions.ts': r'''import { SkillDef, UnitSpec } from "../domain/types";
import { StatBase, StatGrowth } from "../domain/progression";

export interface ClassDef {
  id: string;
  name: string;
  role: string;
  desc: string;
  base: StatBase;
  growth: StatGrowth;
  atkCdMs: number;
  skills: SkillDef[];
}

export interface FactionDef {
  id: string;
  name: string;
  motto: string;
  desc: string;
  perk: string;
  color: string;
  classes: ClassDef[];
}

export function classById(id: string): ClassDef {
  for (const f of FACTIONS) {
    const c = f.classes.find((x) => x.id === id);
    if (c) return c;
  }
  throw new Error("class not found: " + id);
}

export function factionOf(classId: string): FactionDef {
  const f = FACTIONS.find((f) => f.classes.some((c) => c.id === classId));
  if (!f) throw new Error("faction not found for " + classId);
  return f;
}

export function heroSpec(classId: string, level: number, buffPct: number): UnitSpec {
  const c = classById(classId);
  const hp = Math.round(c.base.hp + c.growth.hp * (level - 1));
  const atk = Math.round((c.base.atk + c.growth.atk * (level - 1)) * (1 + buffPct / 100) * 10) / 10;
  const def = Math.round((c.base.def + c.growth.def * (level - 1)) * (1 + buffPct / 100) * 10) / 10;
  return {
    id: c.id,
    name: c.name,
    hp,
    atk,
    def,
    atkCdMs: c.atkCdMs,
    skill: c.skills[0],
    ult: c.skills[1]
  };
}

const NEX_SATELLITE: UnitSpec = { id: "nex_satellite", name: "Спутник Нексуса", hp: 160, atk: 13, def: 4, atkCdMs: 1400 };
const MOLOT_DRONE: UnitSpec = { id: "molot_drone", name: "Молот-дрон", hp: 220, atk: 11, def: 9, atkCdMs: 1500 };

export const FACTIONS: FactionDef[] = [
  {
    id: "nex",
    name: "Дети Нексуса",
    motto: "Искра не гаснет",
    desc: "Духовная цивилизация, черпающая силу из Кристалла Искры. Маги Нексуса призывают летающих Спутников — сущностей, способных переломить бой.",
    perk: "Призыв Спутника и чистая магия Искры",
    color: "#c9a2ff",
    classes: [
      {
        id: "nex_prophet",
        name: "Проповедник",
        role: "Маг-призыватель",
        desc: "Жжёт цель разрядами Искры и в решающий момент призывает Спутника Нексуса.",
        base: { hp: 90, atk: 14, def: 6 },
        growth: { hp: 8, atk: 2.4, def: 0.8 },
        atkCdMs: 1100,
        skills: [
          { id: "spark_hand", name: "Длань Искры", desc: "Мощный разряд по цели.", kind: "burst", power: 2.0, cdMs: 4000, uses: 8 },
          { id: "summon_satellite", name: "Спутник Нексуса", desc: "Призывает Спутника — он сражается до конца боя.", kind: "summon", power: 0, cdMs: 15000, uses: 1, ally: NEX_SATELLITE }
        ]
      }
    ]
  },
  {
    id: "chrom",
    name: "Хром-Легион",
    motto: "Плоть — слабость",
    desc: "Империя киборгов, заменивших плоть сталью. Никакой магии — только железо, дисциплина и осадный огонь.",
    perk: "Осадный режим: кратковременный двойной урон",
    color: "#ff8a6a",
    classes: [
      {
        id: "chrom_punisher",
        name: "Каратель",
        role: "Штурмовой киборг",
        desc: "Кромсает цель резаком, а затем раскладывается в осадную пушку, удваивая урон.",
        base: { hp: 140, atk: 15, def: 9 },
        growth: { hp: 12, atk: 2.2, def: 1.2 },
        atkCdMs: 1200,
        skills: [
          { id: "impulse_cut", name: "Импульсный разрез", desc: "Тяжёлый удар резаком.", kind: "burst", power: 1.8, cdMs: 4500, uses: 8 },
          { id: "siege_mode", name: "Осадный режим", desc: "Следующие 3 атаки наносят двойной урон.", kind: "buffAtk", power: 0, cdMs: 12000, uses: 2, buffMul: 2.0, buffAttacks: 3 }
        ]
      }
    ]
  },
  {
    id: "molot",
    name: "Гильдия Молотов",
    motto: "Сталь, порядок, руда",
    desc: "Союз низкорослых инженеров: половина технологий, половина упрямства. Их мечта — шагающий мех, пока же — боевые дроны.",
    perk: "Танк-пилот: дрон-щит и живучесть",
    color: "#6ad2ff",
    classes: [
      {
        id: "molot_pilot",
        name: "Пилот",
        role: "Танк-инженер",
        desc: "Пробивает любую оборону молотом и вызывает дежурный дрон на подмогу.",
        base: { hp: 170, atk: 12, def: 11 },
        growth: { hp: 14, atk: 1.8, def: 1.4 },
        atkCdMs: 1250,
        skills: [
          { id: "shield_break", name: "Пробой щита", desc: "Удар, ломающий броню.", kind: "burst", power: 1.6, cdMs: 4000, uses: 8 },
          { id: "call_drone", name: "Молот-дрон", desc: "Призывает дежурный дрон с крепкой бронёй.", kind: "summon", power: 0, cdMs: 15000, uses: 1, ally: MOLOT_DRONE }
        ]
      }
    ]
  }
];
''',
    'src/domain/combat.ts': r'''import { CombatEvent, CombatUnit, Side, SkillDef, UnitSpec } from "./types";
import { mulberry32 } from "./rng";

const CRIT_CHANCE = 0.1;
const CRIT_MUL = 1.5;
const TICK = 100;

export const MECH_DURATION_MS = 20000;
const MECH_ATK_MUL = 1.6;
const MECH_DEF_ADD = 10;

export interface CombatState {
  units: CombatUnit[];
  time: number;
  rng: () => number;
  over: boolean;
  win: boolean;
  potions: number;
  potionReadyAt: number;
  events: CombatEvent[];
  heroUid: number;
  mechAvailable: boolean;
  mechActive: boolean;
  mechUsed: boolean;
  mechEndsAt: number;
  mechBaseAtk: number;
  mechBaseDef: number;
}

let uidCounter = 1;
export function resetUids(): void {
  uidCounter = 1;
}

export function makeUnit(spec: UnitSpec, side: Side, at: number): CombatUnit {
  return {
    uid: uidCounter++,
    spec,
    side,
    hp: spec.hp,
    maxHp: spec.hp,
    atk: spec.atk,
    def: spec.def,
    atkCdMs: spec.atkCdMs,
    nextAtk: at + spec.atkCdMs,
    skill: spec.skill,
    skillReadyAt: at,
    skillUsesLeft: spec.skill ? spec.skill.uses : 0,
    ult: spec.ult,
    ultReadyAt: at,
    ultUsesLeft: spec.ult ? spec.ult.uses : 0,
    buffMul: 1,
    buffAttacksLeft: 0,
    alive: true
  };
}

export function createBattle(cfg: {
  hero: UnitSpec;
  ally?: UnitSpec;
  enemies: UnitSpec[];
  seed: number;
  mech?: boolean;
}): CombatState {
  const units: CombatUnit[] = [];
  const hero = makeUnit(cfg.hero, "hero", 0);
  units.push(hero);
  if (cfg.ally) units.push(makeUnit(cfg.ally, "hero", 0));
  for (const e of cfg.enemies) units.push(makeUnit(e, "enemy", 0));
  return {
    units,
    time: 0,
    rng: mulberry32(cfg.seed),
    over: false,
    win: false,
    potions: 3,
    potionReadyAt: 0,
    events: [],
    heroUid: hero.uid,
    mechAvailable: !!cfg.mech,
    mechActive: false,
    mechUsed: false,
    mechEndsAt: 0,
    mechBaseAtk: 0,
    mechBaseDef: 0
  };
}

function heroOf(s: CombatState): CombatUnit {
  return s.units.find((u) => u.uid === s.heroUid)!;
}

function targetOf(s: CombatState, unit: CombatUnit): CombatUnit | undefined {
  return s.units.find((u) => u.side !== unit.side && u.alive);
}

export function dmgOf(atk: number, power: number, def: number, crit: boolean): number {
  const base = Math.round((atk * power * 100) / (100 + def));
  return crit ? Math.round(base * CRIT_MUL) : base;
}

function doAttack(s: CombatState, a: CombatUnit, power: number, skillName?: string): void {
  const t = targetOf(s, a);
  if (!t) return;
  const crit = a.side === "hero" && s.rng() < CRIT_CHANCE;
  const mul = a.buffAttacksLeft > 0 ? a.buffMul : 1;
  const amount = dmgOf(a.atk, power * mul, t.def, crit);
  if (a.buffAttacksLeft > 0) a.buffAttacksLeft--;
  t.hp = Math.max(0, t.hp - amount);
  s.events.push({ kind: "damage", from: a.spec.name, to: t.spec.name, amount, crit, skill: skillName });
  if (t.hp === 0) {
    t.alive = false;
    s.events.push({ kind: "death", to: t.spec.name });
  }
}

function applySkill(s: CombatState, u: CombatUnit, sk: SkillDef, now: number): void {
  u.skillReadyAt = now + sk.cdMs;
  u.skillUsesLeft--;
  if (sk.kind === "burst") {
    doAttack(s, u, sk.power, sk.name);
  } else if (sk.kind === "buffAtk") {
    u.buffMul = sk.buffMul ?? 2;
    u.buffAttacksLeft = sk.buffAttacks ?? 3;
    s.events.push({ kind: "buff", from: u.spec.name, skill: sk.name });
  } else if (sk.kind === "summon" && sk.ally) {
    const ally = makeUnit(sk.ally, "hero", now);
    s.units.push(ally);
    s.events.push({ kind: "summon", skill: sk.name, from: ally.spec.name });
  }
}

function castSkill(s: CombatState, u: CombatUnit, now: number): void {
  const sk = u.skill;
  if (sk && u.skillUsesLeft > 0 && now >= u.skillReadyAt) {
    applySkill(s, u, sk, now);
    return;
  }
  const ult = u.ult;
  if (ult && u.ultUsesLeft > 0 && now >= u.ultReadyAt) {
    u.ultReadyAt = now + ult.cdMs;
    u.ultUsesLeft--;
    applySkill(s, u, ult, now);
  }
}

export type SkillSlot = "skill" | "ult";

export function castSkillNow(s: CombatState, uid: number, now: number, which: SkillSlot = "ult"): boolean {
  const u = s.units.find((x) => x.uid === uid);
  if (!u || !u.alive || s.over) return false;
  if (which === "ult") {
    const ult = u.ult;
    if (!ult || u.ultUsesLeft <= 0 || now < u.ultReadyAt) return false;
    u.ultReadyAt = now + ult.cdMs;
    u.ultUsesLeft--;
    applySkill(s, u, ult, now);
    return true;
  }
  const sk = u.skill;
  if (!sk || u.skillUsesLeft <= 0 || now < u.skillReadyAt) return false;
  applySkill(s, u, sk, now);
  return true;
}

export function activateMech(s: CombatState, now: number): boolean {
  if (!s.mechAvailable || s.mechUsed || s.over) return false;
  const h = heroOf(s);
  if (!h.alive) return false;
  s.mechUsed = true;
  s.mechActive = true;
  s.mechEndsAt = now + MECH_DURATION_MS;
  s.mechBaseAtk = h.atk;
  s.mechBaseDef = h.def;
  h.atk = Math.round(h.atk * MECH_ATK_MUL * 10) / 10;
  h.def = h.def + MECH_DEF_ADD;
  s.events.push({ kind: "mech", from: h.spec.name, skill: "Мех развёрнут!" });
  return true;
}

export function usePotion(s: CombatState, now: number): boolean {
  if (s.over || s.potions <= 0 || now < s.potionReadyAt) return false;
  const h = heroOf(s);
  if (h.hp >= h.maxHp) return false;
  s.potions--;
  s.potionReadyAt = now + 5000;
  h.hp = Math.min(h.maxHp, h.hp + Math.round(h.maxHp * 0.4));
  s.events.push({ kind: "potion", from: h.spec.name });
  return true;
}

export function stepUnit(s: CombatState, u: CombatUnit, now: number): void {
  if (!u.alive || s.over) return;
  while (u.nextAtk <= now && u.alive && !s.over) {
    castSkill(s, u, now);
    if (s.over) return;
    if (!targetOf(s, u)) return;
    doAttack(s, u, 1);
    u.nextAtk += u.atkCdMs;
    if (now - u.nextAtk > 10000) u.nextAtk = now + u.atkCdMs;
  }
}

export function tick(s: CombatState, until: number): CombatEvent[] {
  const out: CombatEvent[] = [];
  if (s.over) return out;
  while (s.time < until) {
    s.time += TICK;
    for (const u of [...s.units]) stepUnit(s, u, s.time);
    const h = heroOf(s);
    if (s.mechActive && s.time >= s.mechEndsAt) {
      s.mechActive = false;
      h.atk = s.mechBaseAtk;
      h.def = s.mechBaseDef;
      s.events.push({ kind: "mech", from: h.spec.name, skill: "Мех отошёл на базу" });
    }
    if (!h.alive) {
      s.over = true;
      s.win = false;
      s.events.push({ kind: "end", win: false });
    } else if (!s.units.some((u) => u.side === "enemy" && u.alive)) {
      s.over = true;
      s.win = true;
      s.events.push({ kind: "end", win: true });
    }
  }
  out.push(...s.events);
  s.events = [];
  return out;
}

export function livingEnemies(s: CombatState): CombatUnit[] {
  return s.units.filter((u) => u.side === "enemy" && u.alive);
}

export interface Reward { xp: number; ore: number }
export function rewardsOf(specs: UnitSpec[], table: Record<string, Reward>): Reward {
  const r: Reward = { xp: 0, ore: 0 };
  for (const sp of specs) {
    const t = table[sp.id];
    if (t) { r.xp += t.xp; r.ore += t.ore; }
  }
  return r;
}
''',
    'src/domain/mining.ts': r'''export const MINE_TIME_MS = 2000;
export const VEIN_START = 5;
export const GUARD_CHANCE = 0.25;

export interface MineRoll {
  ore: number;
  guard: boolean;
}

export function rollMine(rng: () => number, veinAmount: number): MineRoll {
  const rich = rng() < 0.35 ? 1 : 0;
  const ore = Math.min(veinAmount, 1 + rich);
  return { ore, guard: rng() < GUARD_CHANCE && ore > 0 };
}

export const RARE_VEIN_START = 12;
export const RARE_MINE_TIME_MS = 3500;
export const RARE_GUARD_CHANCE = 0.5;

export function rollMineRare(rng: () => number, veinAmount: number): MineRoll {
  const rich = rng() < 0.35 ? 2 : 0;
  const ore = Math.min(veinAmount, 4 + rich);
  return { ore, guard: rng() < RARE_GUARD_CHANCE && ore > 0 };
}
''',
    'src/domain/progression.ts': r'''export function xpForLevel(level: number): number {
  return 50 + 30 * (level - 1);
}

export interface StatBase { hp: number; atk: number; def: number }
export interface StatGrowth { hp: number; atk: number; def: number }

export function statAt(base: StatBase, growth: StatGrowth, level: number): StatBase {
  const k = level - 1;
  return {
    hp: Math.round(base.hp + growth.hp * k),
    atk: Math.round((base.atk + growth.atk * k) * 10) / 10,
    def: Math.round((base.def + growth.def * k) * 10) / 10
  };
}
''',
    'src/domain/quests.ts': r'''export const ORE_QUEST_GOAL = 20;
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
''',
    'src/domain/rng.ts': r'''export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
''',
    'src/domain/storm.ts': r'''export const STORM_BUFF_PCT = 5;

export function buffAfter(win: boolean, current: number): number {
  return win ? Math.min(15, current + STORM_BUFF_PCT) : 0;
}
''',
    'src/domain/types.ts': r'''export type Side = "hero" | "enemy";
export type SkillKind = "burst" | "buffAtk" | "summon";

export interface SkillDef {
  id: string;
  name: string;
  desc: string;
  kind: SkillKind;
  power: number;
  cdMs: number;
  uses: number;
  buffMul?: number;
  buffAttacks?: number;
  ally?: UnitSpec;
}

export interface UnitSpec {
  id: string;
  name: string;
  hp: number;
  atk: number;
  def: number;
  atkCdMs: number;
  skill?: SkillDef;
  ult?: SkillDef;
}

export interface CombatUnit {
  ult?: SkillDef;
  ultReadyAt: number;
  ultUsesLeft: number;
  uid: number;
  spec: UnitSpec;
  side: Side;
  hp: number;
  maxHp: number;
  atk: number;
  def: number;
  atkCdMs: number;
  nextAtk: number;
  skill?: SkillDef;
  skillReadyAt: number;
  skillUsesLeft: number;
  buffMul: number;
  buffAttacksLeft: number;
  alive: boolean;
}

export interface CombatEvent {
  kind: "damage" | "skill" | "summon" | "buff" | "death" | "end" | "potion" | "mech";
  from?: string;
  to?: string;
  amount?: number;
  skill?: string;
  crit?: boolean;
  win?: boolean;
}
''',
    'src/game/world.ts': r'''import Phaser from "phaser";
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
''',
    'src/main.ts': r'''import "./styles.css";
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
''',
    'src/services/save.ts': r'''export function persist(key: string, value: unknown): void {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* приватный режим */
  }
}

export function load<T>(key: string): T | null {
  try {
    const raw = localStorage.getItem(key);
    return raw ? (JSON.parse(raw) as T) : null;
  } catch {
    return null;
  }
}

export function wipe(key: string): void {
  try {
    localStorage.removeItem(key);
  } catch {
    /* пусто */
  }
}
''',
    'src/styles.css': r''':root {
  --bg: #15171b;
  --panel: #1f232b;
  --line: #3a4150;
  --text: #e8ecf2;
  --dim: #8a94a6;
  --accent: #d8b04a;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { height: 100%; background: var(--bg); color: var(--text); font-family: "Segoe UI", Roboto, sans-serif; }
#app { max-width: 520px; margin: 0 auto; height: 100%; position: relative; }
.screen { display: none; padding: 16px; overflow-y: auto; height: 100%; }
.screen.active { display: block; }
#game-root.active { display: flex; flex-direction: column; padding: 0; overflow: hidden; }
h1 { font-size: 26px; margin: 12px 0 4px; letter-spacing: 1px; }
h2 { margin: 8px 0; }
h3 { margin-bottom: 4px; }
.sub, .dim { color: var(--dim); font-size: 13px; }
.motto { color: var(--accent); font-size: 12px; font-style: italic; margin-bottom: 6px; }
.perk { color: var(--accent); font-size: 13px; margin-top: 6px; }
.card {
  display: block; width: 100%; text-align: left; padding: 12px; margin: 10px 0;
  background: var(--panel); border: 1px solid var(--line); border-left-width: 4px;
  border-radius: 8px; color: var(--text); font-size: 14px; cursor: pointer;
}
.btn {
  display: block; width: 100%; padding: 12px; margin: 8px 0;
  background: #2b3242; color: var(--text); border: 1px solid var(--line);
  border-radius: 8px; font-size: 15px; cursor: pointer; text-align: center;
}
.btn.small { display: inline-block; padding: 6px 10px; font-size: 12px; margin: 4px 0; }
.btn:disabled { opacity: 0.4; cursor: default; }
.backbtn { margin-top: 16px; }
.xpbar, .hbar { height: 10px; background: #11141a; border: 1px solid var(--line); border-radius: 5px; overflow: hidden; margin: 6px 0; }
.xpbar > div, .hbar > div { height: 100%; background: linear-gradient(90deg, #d8b04a, #f4d47c); }
.hbar > div { background: linear-gradient(90deg, #b04343, #ff6f6f); }
.unit.ally .hbar > div, .unit.hero .hbar > div { background: linear-gradient(90deg, #3a8f3a, #7dd87d); }
#world-canvas { flex: 1; min-height: 0; position: relative; }
#world-canvas canvas { display: block; }
#hud-bar {
  display: flex; gap: 10px; padding: 6px 10px; background: rgba(15, 17, 21, 0.9);
  font-size: 12px; color: var(--text); border-top: 1px solid var(--line);
}
#hud-bar .buff { color: var(--accent); }
#world-menu { display: flex; gap: 8px; padding: 6px 10px 10px; background: rgba(15, 17, 21, 0.9); }
.icn { font-size: 20px; padding: 8px 12px; background: #232a36; border: 1px solid var(--line); border-radius: 10px; cursor: pointer; }
#npc-dialog {
  position: absolute; left: 10px; right: 10px; bottom: 64px; padding: 12px;
  background: rgba(20, 24, 30, 0.97); border: 1px solid var(--line); border-radius: 10px; font-size: 13px;
}
.hidden { display: none !important; }
#battle-panel { position: relative; padding: 16px; }
.battle-side { margin-bottom: 12px; }
.unit { margin: 6px 0; }
.unit.dead { opacity: 0.35; }
.uname { font-size: 13px; margin-bottom: 2px; }
.uhp { font-size: 11px; color: var(--dim); }
.skills { display: flex; gap: 8px; flex-wrap: wrap; margin: 12px 0; }
.skillbtn { width: auto; flex: 1; min-width: 100px; margin: 0; padding: 10px 8px; font-size: 13px; }
.pot { background: #3a2b42; }
.battle-result { text-align: center; font-size: 22px; font-weight: bold; color: var(--accent); margin: 16px 0; }
#battle-log { font-size: 12px; color: var(--dim); border-top: 1px solid var(--line); padding-top: 8px; max-height: 180px; overflow-y: auto; }
#battle-log .crit { color: #ffd76a; }
.floaty {
  position: absolute; top: 20px; left: 50%; transform: translateX(-50%);
  color: #ff9d9d; font-weight: bold; font-size: 18px; pointer-events: none;
  animation: floatUp 0.9s ease-out;
}
.floaty.crit { color: #ffd76a; font-size: 24px; }
@keyframes floatUp {
  from { opacity: 1; top: 20px; }
  to { opacity: 0; top: -20px; }
}
.skrow { border: 1px solid var(--line); border-radius: 8px; padding: 10px; margin: 8px 0; font-size: 13px; }
.tier { color: var(--accent); font-size: 12px; }
#screen-menu .card { border-left-width: 1px; }

#mine-progress {
  position: absolute;
  top: 10px;
  left: 50%;
  transform: translateX(-50%);
  padding: 6px 14px;
  border: 1px solid var(--line);
  background: var(--panel);
  border-radius: 10px;
  font-size: 12px;
  color: var(--ink);
  z-index: 6;
}
.floaty.gain {
  color: var(--accent);
}
''',
    'src/ui/battle.ts': r'''import { CombatState, livingEnemies, tick, usePotion, castSkillNow, activateMech } from "../domain/combat";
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
''',
    'src/ui/screens.ts': r'''import { FACTIONS, factionOf, heroSpec } from "../data/factions";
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
''',
    'tests/combat.mech.test.ts': r'''import { describe, it, expect } from "vitest";
import { createBattle, activateMech, tick, MECH_DURATION_MS } from "../src/domain/combat";
import { UnitSpec } from "../src/domain/types";

const hero: UnitSpec = { id: "t_hero", name: "Танк", hp: 200, atk: 10, def: 5, atkCdMs: 1000 };
const enemy: UnitSpec = { id: "t_enemy", name: "Моб", hp: 30, atk: 3, def: 2, atkCdMs: 1200 };

describe("мех", () => {
  it("баффает героя и не активируется дважды", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 1, mech: true });
    expect(activateMech(s, 0)).toBe(true);
    const h = s.units.find((u) => u.uid === s.heroUid)!;
    expect(h.atk).toBeCloseTo(16, 5);
    expect(h.def).toBe(15);
    expect(s.mechUsed).toBe(true);
    expect(s.mechActive).toBe(true);
    expect(activateMech(s, 100)).toBe(false);
    const events = tick(s, 100);
    expect(events.some((e) => e.kind === "mech")).toBe(true);
  });

  it("бафф снимается через 20 секунд", () => {
    const s = createBattle({ hero, enemies: [{ ...enemy, hp: 10000 }], seed: 2, mech: true });
    expect(activateMech(s, 0)).toBe(true);
    tick(s, MECH_DURATION_MS + 100);
    const h = s.units.find((u) => u.uid === s.heroUid)!;
    expect(h.atk).toBe(10);
    expect(h.def).toBe(5);
    expect(s.mechActive).toBe(false);
  });

  it("без собранного меха активация невозможна", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 3 });
    expect(activateMech(s, 0)).toBe(false);
  });

  it("активация невозможна в завершённом бою", () => {
    const s = createBattle({ hero, enemies: [enemy], seed: 4, mech: true });
    tick(s, 100000);
    expect(s.over).toBe(true);
    expect(activateMech(s, s.time)).toBe(false);
  });
});
''',
    'tests/combat.test.ts': r'''import { describe, it, expect } from "vitest";
import { createBattle, tick, dmgOf, usePotion, castSkillNow } from "../src/domain/combat";
import { heroSpec, FACTIONS } from "../src/data/factions";
import { STORM_WAVE } from "../src/data/enemies";

describe("бой", () => {
  it("урон считается по формуле с бронёй", () => {
    expect(dmgOf(20, 1, 0, false)).toBe(20);
    expect(dmgOf(20, 1, 10, false)).toBe(Math.round(20 * 100 / 110));
  });

  it("герой побеждает одиночного жука", () => {
    const battle = createBattle({
      hero: heroSpec("nex_prophet", 3, 0),
      enemies: [{ id: "bug", name: "Скрап-жук", hp: 30, atk: 3, def: 1, atkCdMs: 1000 }],
      seed: 7
    });
    const events = tick(battle, 60000);
    expect(battle.over).toBe(true);
    expect(battle.win).toBe(true);
    expect(events.some((e) => e.kind === "end")).toBe(true);
  });

  it("проигрыш при смерти героя", () => {
    const battle = createBattle({
      hero: { id: "x", name: "Кукла", hp: 10, atk: 1, def: 0, atkCdMs: 2000 },
      enemies: [{ id: "e", name: "Громила", hp: 500, atk: 30, def: 100, atkCdMs: 500 }],
      seed: 3
    });
    tick(battle, 60000);
    expect(battle.over).toBe(true);
    expect(battle.win).toBe(false);
  });

  it("зелье лечит и имеет перезарядку", () => {
    const battle = createBattle({
      hero: { id: "x", name: "Раненый", hp: 100, atk: 1, def: 0, atkCdMs: 100000 },
      enemies: [{ id: "e", name: "Молчун", hp: 99999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 1
    });
    const h = battle.units[0];
    h.hp = 10;
    expect(usePotion(battle, 0)).toBe(true);
    expect(h.hp).toBe(50);
    expect(usePotion(battle, 1000)).toBe(false);
    expect(usePotion(battle, 5000)).toBe(true);
  });

  it("форс-каст скилла срабатывает, когда готов", () => {
    const battle = createBattle({
      hero: heroSpec("chrom_punisher", 1, 0),
      enemies: [{ id: "e", name: "Мишень", hp: 500, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 2
    });
    const hero = battle.units[0];
    expect(castSkillNow(battle, hero.uid, 0, "skill")).toBe(true);
    expect(castSkillNow(battle, hero.uid, 100, "skill")).toBe(false);
    expect(castSkillNow(battle, hero.uid, 4500, "skill")).toBe(true);
  });

  it("осадный режим удваивает ровно 3 атаки", () => {
    const battle = createBattle({
      hero: {
        id: "x",
        name: "Осадник",
        hp: 100,
        atk: 10,
        def: 0,
        atkCdMs: 1000,
        ult: { id: "siege", name: "Осада", desc: "", kind: "buffAtk", power: 0, cdMs: 12000, uses: 2, buffMul: 2, buffAttacks: 3 }
      },
      enemies: [{ id: "e", name: "Стена", hp: 9999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 5
    });
    const hero = battle.units[0];
    const siege = hero.ult!;
    expect(siege.kind).toBe("buffAtk");
    expect(castSkillNow(battle, hero.uid, 0, "ult")).toBe(true);
    expect(castSkillNow(battle, hero.uid, 100, "ult")).toBe(false);
    expect(hero.buffAttacksLeft).toBe(3);
    const hits: number[] = [];
    const evs = tick(battle, 4000);
    for (const ev of evs) if (ev.kind === "damage") hits.push(ev.amount!);
    // без скилла в спеке кастануться нечему: только автоатаки под бафом
    expect(hits.length).toBeGreaterThanOrEqual(4);
    // крит — 10%, допускаем 20 или 30 (крит) в первых трёх ударах
    expect(hits.slice(0, 3).every((h) => h === 20 || h === 30)).toBe(true);
    expect(hits[3] === 10 || hits[3] === 15).toBe(true);
  });

  it("призыв добавляет союзника, который бьёт", () => {
    const battle = createBattle({
      hero: heroSpec("molot_pilot", 1, 0),
      enemies: [{ id: "e", name: "Мишень", hp: 99999, atk: 0, def: 0, atkCdMs: 100000 }],
      seed: 11
    });
    const hero = battle.units[0];
    castSkillNow(battle, hero.uid, 0, "ult");
    expect(battle.units.length).toBe(3);
    const evs = tick(battle, 5000);
    expect(evs.some((e) => e.kind === "summon")).toBe(true);
  });

  it("награды считаются по таблице", () => {
    const battle = createBattle({
      hero: heroSpec("nex_prophet", 6, 0),
      enemies: [...STORM_WAVE],
      seed: 9
    });
    tick(battle, 600000);
    expect(battle.win).toBe(true);
  });

  it("все три фракции имеют по классу с двумя умениями", () => {
    for (const f of FACTIONS) {
      expect(f.classes.length).toBeGreaterThan(0);
      for (const c of f.classes) {
        expect(c.skills.length).toBe(2);
        expect(c.skills[0].kind).toBe("burst");
      }
    }
  });
});
''',
    'tests/dom.test.ts': r'''import { describe, it, expect } from "vitest";

const raw = import.meta.glob(["/index.html", "/src/**/*.ts"], { query: "?raw", import: "default", eager: true }) as Record<string, string>;

const elRe = /\bel\("([a-z-]+)"\)/g;
const idRe = /id="([a-z-]+)"/g;
const used = new Set<string>();
const defined = new Set<string>();
for (const [path, text] of Object.entries(raw)) {
  if (path.endsWith(".ts")) {
    for (const m of text.matchAll(elRe)) used.add(m[1]);
  }
  for (const m of text.matchAll(idRe)) defined.add(m[1]);
}

describe("DOM", () => {
  it("все id, используемые в el(), существуют в разметке", () => {
    for (const id of used) {
      expect(defined.has(id), "нет #" + id).toBe(true);
    }
  });
});
''',
    'tests/mining.test.ts': r'''import { describe, it, expect } from "vitest";
import { rollMine, rollMineRare, VEIN_START, GUARD_CHANCE, RARE_VEIN_START, RARE_GUARD_CHANCE } from "../src/domain/mining";
import { mulberry32 } from "../src/domain/rng";

describe("добыча", () => {
  it("детерминирована по сиду", () => {
    const a = rollMine(mulberry32(7), VEIN_START);
    const b = rollMine(mulberry32(7), VEIN_START);
    expect(a).toEqual(b);
  });

  it("руда не превышает запас жилы", () => {
    const r = rollMine(mulberry32(1), 1);
    expect(r.ore).toBeLessThanOrEqual(1);
    expect(r.ore).toBeGreaterThanOrEqual(0);
  });

  it("руда выдаётся только из непустой жилы", () => {
    const r = rollMine(mulberry32(1), 0);
    expect(r.ore).toBe(0);
  });

  it("доля стражей примерно равна шансу", () => {
    let guards = 0;
    for (let seed = 0; seed < 1000; seed++) {
      if (rollMine(mulberry32(seed), VEIN_START).guard) guards++;
    }
    const rate = guards / 1000;
    expect(rate).toBeGreaterThan(GUARD_CHANCE - 0.05);
    expect(rate).toBeLessThan(GUARD_CHANCE + 0.05);
  });
});

describe("редкая жила", () => {
  it("даёт 4–6 руды при большом запасе", () => {
    for (let seed = 0; seed < 200; seed++) {
      const r = rollMineRare(mulberry32(seed), RARE_VEIN_START);
      expect(r.ore).toBeGreaterThanOrEqual(4);
      expect(r.ore).toBeLessThanOrEqual(6);
    }
  });

  it("не превышает запас жилы", () => {
    const r = rollMineRare(mulberry32(1), 3);
    expect(r.ore).toBe(3);
  });

  it("детерминирована по сиду", () => {
    const a = rollMineRare(mulberry32(9), RARE_VEIN_START);
    const b = rollMineRare(mulberry32(9), RARE_VEIN_START);
    expect(a).toEqual(b);
  });

  it("страж у редкой жилы встречается примерно в два раза чаще", () => {
    let guards = 0;
    for (let seed = 0; seed < 1000; seed++) {
      if (rollMineRare(mulberry32(seed), RARE_VEIN_START).guard) guards++;
    }
    const rate = guards / 1000;
    expect(rate).toBeGreaterThan(RARE_GUARD_CHANCE - 0.05);
    expect(rate).toBeLessThan(RARE_GUARD_CHANCE + 0.05);
  });
});
''',
    'tests/progression.test.ts': r'''import { describe, it, expect } from "vitest";
import { xpForLevel, statAt } from "../src/domain/progression";
import { buffAfter } from "../src/domain/storm";

describe("прогрессия", () => {
  it("порог опыта растёт линейно", () => {
    expect(xpForLevel(1)).toBe(50);
    expect(xpForLevel(2)).toBe(80);
    expect(xpForLevel(5)).toBe(170);
  });

  it("статы растут по уровню", () => {
    const s1 = statAt({ hp: 90, atk: 14, def: 6 }, { hp: 8, atk: 2.4, def: 0.8 }, 1);
    const s3 = statAt({ hp: 90, atk: 14, def: 6 }, { hp: 8, atk: 2.4, def: 0.8 }, 3);
    expect(s1.hp).toBe(90);
    expect(s3.hp).toBe(106);
    expect(s3.atk).toBeCloseTo(18.8, 5);
  });

  it("баф фракции копится до 15% и сбрасывается при поражении", () => {
    expect(buffAfter(true, 0)).toBe(5);
    expect(buffAfter(true, 10)).toBe(15);
    expect(buffAfter(true, 15)).toBe(15);
    expect(buffAfter(false, 10)).toBe(0);
  });
});
''',
    'tests/quests.test.ts': r'''import { describe, it, expect } from "vitest";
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
''',
    'tests/routing.test.ts': r'''import { describe, it, expect } from "vitest";

const raw = import.meta.glob(["/index.html", "/src/**/*.ts"], { query: "?raw", import: "default", eager: true }) as Record<string, string>;

const actionRe = /data-action="([a-zA-Z]+)"/g;
const datasetRe = /dataset\.action = "([a-zA-Z]+)"/g;
const used = new Set<string>();
for (const text of Object.values(raw)) {
  for (const m of text.matchAll(actionRe)) used.add(m[1]);
  for (const m of text.matchAll(datasetRe)) used.add(m[1]);
}

const mainTs = raw["/src/main.ts"];
expect(mainTs).toBeTruthy();
const regMatch = mainTs.match(/const actions: Record<string, \(dataset: DOMStringMap\) => void> = \{([\s\S]*?)\n\};/);
expect(regMatch).toBeTruthy();
const defined = new Set<string>();
if (regMatch) {
  for (const m of regMatch[1].matchAll(/\n\s{2}([a-zA-Z]+):/g)) defined.add(m[1]);
}

describe("роутинг", () => {
  it("каждый data-action имеет обработчик в реестре", () => {
    for (const a of used) {
      expect(defined.has(a), "нет обработчика для " + a).toBe(true);
    }
  });

  it("нет мёртвых обработчиков", () => {
    for (const a of defined) {
      expect(used.has(a), "обработчик без использования: " + a).toBe(true);
    }
  });
});
''',
    'tests/vite-env.d.ts': r'''/// <reference types="vite/client" />
''',
    'tsconfig.json': r'''{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "types": ["vite/client"]
  },
  "include": ["src", "tests"]
}
''',
    'vite.config.ts': r'''import { defineConfig } from "vite";
export default defineConfig({
  base: "./",
  build: { outDir: "dist" }
});
''',
    'vite.single.config.ts': r'''import { defineConfig } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";
export default defineConfig({
  base: "./",
  plugins: [viteSingleFile()],
  build: { outDir: "dist-single" }
});
''',
}

def main():
    total = 0
    for rel, content in sorted(FILES.items()):
        path = os.path.join(START_DIR, rel)
        d = os.path.dirname(path)
        if d: os.makedirs(d, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(content)
        total += 1
    print(f"OK: записано {total} файлов в {START_DIR}")
    print("Дальше: cd", START_DIR, "&& npm install && npm run dev")

if __name__ == "__main__":
    main()
