# Dossier — make.fun bounty "Sum up 28 November's world news in one image"

## Bounty (from research file, 29 Nov 2026)

- Bounty: **Sum up 28 November's world news in one image** — https://make.fun/bounty/news-image-20261128
- Slug: `news-image-20261128` · Prize: **$100, 50 places paid** (1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each), USDC on Solana.
- Entries close: **Monday 30 Nov 2026, 07:00 WIB** (2026-11-30T00:00:00Z).
- Judging: an AI judge that can see images compares entries two at a time; the image itself must show the day's news (the judge has no news feed).
- Same format as the accepted 19 & 20 Nov entries (world-today-20261119, world-today-20261120); this build reuses their verified render pipeline.

## The image — five stories (checked 29 Nov against OneTurn day page 2026-11-28, a YouTube AP/Reuters-sourced daily roundup, Horizon, and TFI Online; all dated 28 Nov 2026)

1. **KUNAR — School blast kills 10 children in Kunar.** Explosion beside a school in Asadabad, Kunar province, Afghanistan, kills 10 students and wounds about 110, most of them children; officials blame negligence at a mining-explosives depot next door.
2. **MYANMAR — Myanmar airstrikes kill dozens of civilians.** Military airstrikes over several days kill dozens, about 20 of them when a wedding venue is hit in Shan State, witnesses say.
3. **RIYADH — Houthis fire third missile type at Riyadh.** Saudi air defences intercept a Houthi cruise missile aimed at Riyadh — the third weapon type fired at the kingdom in 72 hours; Houthis claim hits on Riyadh airport, a Jazan refinery and two power stations.
4. **DRONE WAR — Russia claims record 1,246 drones downed.** Russia says its air defences shot down 1,246 Ukrainian drones overnight, a near-record claim; Ukraine says Russia launched 162 drones and proposes a Black Sea ceasefire so food exports can flow.
5. **SPAIN — Spain heads to snap election on Sunday.** Spain holds a snap general election on Sunday; final polls put the conservative People's Party ahead of PM Pedro Sánchez's Socialists, with far-right Vox third.

Design: same newspaper front-page style as the 19 & 20 Nov entries — navy masthead "THE WORLD TODAY / SATURDAY · 28 NOVEMBER 2026", five numbered colour-tagged rows, footer citing major news outlets. Rendered in code with Python/PIL (`scripts/render.py`) — no AI image generator.

## Program

`main.ts` copies `assets/entry.png` to `/output/entry.png` — deterministic, no network, with a byte-identical hash check, size (≤1 MiB) and PNG-magic verification after the copy. Verified locally: two runs byte-identical and equal to the source asset.
