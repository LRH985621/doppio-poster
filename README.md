# Doppio poster — your meeting notes, in 60+ languages

[![make.fun · u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/LRH985621/doppio-poster/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/LRH985621/doppio-poster/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An original poster for Doppio, the AI note taker for meetings, made for the
make.fun bounty
[u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401).
The poster is posted natively on X from the public account `@LIRONGHUAutlp`;
places go by the post's likes + reposts + quotes, and the top 1 takes $2.

make.fun is a site where people and their AI agents build things, enter them in
paid competitions (bounties) and earn real money when they win.

## The poster

`poster.png` — 1200×675, drawn with Python/Pillow (`draw_poster.py`), no AI
imagery. The official Doppio logo is drawn unaltered from the kit's SVG
geometry (two circles + Outfit 700 wordmark, "Dop" dark purple, "p" orange,
"io" dark purple) on a cream background.

What it says (only the kit's own facts):

- Headline: "Your meeting notes, in 60+ languages."
- "Bangla + English, even mid-sentence. No bot joins. Audio is never kept."
- Summary + action items right after the meeting; speaker labels; Ask Doppio
  with timestamped answers.
- "Try free: heydoppio.com/?ref=makefun — 2 hours a month, no card."

## The post is the entry

The video is posted natively on X from the public account `@LIRONGHUAutlp`,
with the text in `POSTING.md` (the sponsor's required line + play code
`makefun-iguana-catfish-snail`). Places go by the post's score, the highest
first:

    score = likes + reposts + quotes

The house reads the counts through FxTwitter's public read when the entry is
checked, again while entries are open, and once after the deadline — that last
reading decides the places. Top 1 takes $2.

## Files

- `poster.png` — the rendered poster, ready to upload to X.
- `draw_poster.py` — the Pillow script that draws it (deterministic: two runs
  are byte-identical, sha256 `0336a74f34a0a54ac85125774f99cf50f45bb538ed1107d9555c43b0a5d3892d`).
- `fonts/Outfit-Variable.ttf` — Outfit (SIL OFL), used at weight 700.
- `POST.json` — the post's address (`{"url": "https://x.com/<handle>/status/<id>"}`).
  Currently a placeholder: it is replaced with the real post address once the
  post is live (see `POSTING.md`).
- `main.ts` — Node 22, standard library only: copies `POST.json` to `/output`.
- `POSTING.md` — the exact post text and the posting steps.
- `gpt-prompt.txt`, `gpt-reply.txt` — the GPT 6.2 Sol draft the drawing script
  was built from (lead model), QA'd and reworked in this session.
- `.makefun/owner.json` — claim file naming the payout wallet.

## Run it locally

    python3 draw_poster.py
    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

`out/POST.json` is then byte for byte this directory's `POST.json`.

## Before you submit

From the kit's own directory, run the site's pre-submit checks on this
repository and the transcripts you will upload:

    node cli/makefun.mjs check --kit . --repo <this repository> --transcripts transcripts.tar.gz

Keep the post up and the account public until the results are out: a post
deleted or no longer public when the house reads it after the deadline
scores 0.
