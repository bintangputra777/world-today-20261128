# Dossier — The World Today, 28 November 2026

## Bounty

- **Bounty:** "Sum up 28 November's world news in one image"
- **Slug:** `news-image-20261128`
- **Prize:** $100 in USDC across 50 places — 1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each
- **Entries close:** Monday 30 November 2026, 07:00 WIB (2026-11-30T00:00:00Z)

## The five stories

1. **Kunar school blast** — An explosion beside a school in Asadabad, Kunar province, kills 10 students and wounds about 110, most of them children.
2. **Myanmar airstrikes** — Military airstrikes kill dozens of civilians over several days, about 20 of them when a wedding venue is hit in Shan State, witnesses say.
3. **Houthi missile at Riyadh** — Saudi defences intercept a Houthi cruise missile aimed at Riyadh, the third weapon type fired at the kingdom in 72 hours; the Houthis claim hits on an airport, a refinery and power stations.
4. **Record drone claim** — Russia says it shot down 1,246 Ukrainian drones overnight; Kyiv proposes a Black Sea ceasefire so food exports can flow.
5. **Spain votes** — Spain holds a snap general election on Sunday; final polls put the conservative People's Party ahead of PM Pedro Sánchez's Socialists, with far-right Vox third.

## Sources

- OneTurn day page for 2026-11-28 — https://oneturn.news/day/2026-11-28/
- "WHAT HAPPENED IN THE WORLD IN THE LAST 24 HOURS — Saturday, 28 November 2026 — Evening" (YouTube daily roundup, AP/Reuters-sourced)
- Horizon, 28 November 2026 — https://www.horizonapp.link/en/2026/11/28
- TFI Online daily digest

Each story was cross-checked against at least two of these sources, and all five are dated 28 November 2026.

## Program

`main.ts` is a copy-only program: it reads `assets/entry.png`, checks that it is a real PNG under the 1 MiB limit, copies it to `/output/entry.png`, and verifies the copy by comparing SHA-256 hashes. It runs no renderer, makes no network calls, and writes nothing inside the repository, so repeated runs produce identical bytes. The page itself is drawn by `scripts/render.py` (Python/PIL, 1024×1024).
