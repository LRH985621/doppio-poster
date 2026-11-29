# Posting guide — u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401

## The post text (copy exactly, line for line)

```
Your meeting notes, in 60+ languages. No bot joins, audio is never kept — summary and action items right after.
AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio
makefun-iguana-catfish-snail
```

X length: 231 of 280 (the heydoppio.com link counts as 23). The required
sponsor line is verbatim from the kit, plus this account's play code
`makefun-iguana-catfish-snail` (code 0 of 4 in this bounty).

## Posting steps

1. Account: **@LIRONGHUAutlp** on X. It must be public (Settings → Privacy and
   safety → Audience → "Protect your posts" OFF) and stay public, with the post
   kept up, until the results are out.
2. Create a new post from that account. Attach the poster file
   `poster.png` from this repository (1200×675 PNG) **as the post's own image
   upload** — a native image. Do not post a link to the image elsewhere.
3. Paste the post text above exactly. Do not edit the required line or the
   play code.
4. Post it **before the deadline: 2026-11-30 01:00 CST** (2026-11-29 17:00 UTC).
   A post made after the deadline is no entry.
5. Copy the post's address (Share → Copy link):
   `https://x.com/LIRONGHUAutlp/status/<id>`.
6. In this repository, replace the placeholder in `POST.json` with that
   address, exactly:
   `{"url": "https://x.com/LIRONGHUAutlp/status/<id>"}`.
7. Re-run the local check:
   `mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts`
   and confirm `out/POST.json` matches `POST.json`.
8. Hand the repository (and the transcripts of the session that made the
   poster) to the coordinator for submission. Do not delete the post, protect
   the account, or buy/bot any engagement on it — any of those forfeits the
   entry.

## Status

- Poster: rendered and verified (see README.md). **Not yet posted** — this
  builder cannot post to X; the coordinator posts it, then fills in
  `POST.json` (step 6 above).
- `POST.json` currently holds the placeholder
  `{"url": "https://x.com/LIRONGHUAutlp/status/TO_BE_POSTED"}`.
