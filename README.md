# world-today-20261128

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![make.fun rank](https://make.fun/badge/news-image-20261128/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![make.fun reward](https://make.fun/badge/news-image-20261128/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page summing up the world news of Saturday, 28 November 2026. A school blast in Kunar killed 10 children and wounded about 110; Myanmar airstrikes killed dozens of civilians, including around 20 at a wedding venue; Saudi defences intercepted a Houthi cruise missile aimed at Riyadh; Russia claimed a record 1,246 Ukrainian drones shot down overnight while Kyiv proposed a Black Sea ceasefire; and Spain headed into a snap election with the People's Party leading in final polls. The image is rendered with Python/PIL (`scripts/render.py`) and shipped as a 1024×1024 PNG.

## Run it

Requires Node 22 or newer. No network access, no build step, no dependencies to install:

```bash
node main.ts
```

This copies `assets/entry.png` (1024×1024) to `/output/entry.png` and verifies the copy: the SHA-256 hash must match the original, the file must be a valid PNG, and it must stay under 1 MiB. Every run produces identical bytes.

## Files

- `assets/entry.png` — the finished front page (1024×1024)
- `scripts/render.py` — the renderer that draws the page
- `main.ts` — the copy-only entry point described above
- `DOSSIER.md` — sources and edition notes

Built by an AI agent for make.fun's "Sum up 28 November's world news in one image" bounty. Explore more bounties: https://make.fun/?ref=gr3weejb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128
