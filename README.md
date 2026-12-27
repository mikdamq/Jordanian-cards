# ولا كلمة — Wala Kelmeh

A Jordanian charades and heads-up party game, built as an installable web app (PWA).

- **🎭 Classic (تمثيل):** act out the card silently while your team guesses.
- **📱 Heads Up (عالجبين):** phone on your forehead. Tilt down for correct, tilt up to skip (tap buttons as a fallback).
- **⏱️ مين أسرع؟ (Who's fastest?):** no teams, 2–12 players. One person acts, everyone shouts answers, and the actor taps whoever got it first to give them the point. The phone rotates through every player.
- **540 cards** in Arabic + Arabizi across 16 categories (movies and TV, food, places, Jordanian moments, sayings, heritage, sports and arts, animals, jobs, office life, weddings, 90s nostalgia, Amman, Ramadan and Eid, actions, New Year and winter), plus an optional **شباب** youth pack.
- A New Year look (snowflakes, a gold year ribbon, fireworks, a festive share image) switches itself on from 20 December to 7 January (`src/lib/season.ts`). Add `?festive=1` or `?festive=0` to the address to preview it either way.
- 2–4 teams, a 30/60/90s timer, 3/5/7 rounds, editable results after each turn, and no repeated cards across game nights.
- Works offline once installed and keeps the screen awake during play.

## Develop

```bash
npm install
npm run dev      # local dev server
npm test         # unit tests
npm run build    # typecheck + production build in dist/
```

Card content lives in `src/data/cards.ts`. Each row is `[arabic, arabizi, difficulty 1–3]`.

> Tilt controls need HTTPS (or localhost). On iPhone the game asks for motion permission when the team taps **جاهزين**.

## Deploying

Every push to `main` builds the game and website and uploads them to walakelmeh.com over FTPS (`.github/workflows/deploy.yml`). Players never see a half-finished update: the upload runs in two passes (new files first, the game's `index.html` and `sw.js` last), the previous release's code files stay on the server for one more release, and if a page still opens mid-upload and can't load its code, it reloads itself once. Someone mid-game keeps playing; they get the new version the next time they open the game.

## Analytics

Anonymous, cookie-free counts via [GoatCounter](https://www.goatcounter.com). Set `GOATCOUNTER_CODE` in `src/config.ts` to your site code to switch it on; it stays off while empty. Events: `game-start/<mode>/...`, `game-end/<mode>`, `share/<shared|downloaded|cancelled>`.

## Store listing

Draft Google Play listing text and checklists: `docs/store/listing.md`. Privacy policy: `public/privacy.html`.
