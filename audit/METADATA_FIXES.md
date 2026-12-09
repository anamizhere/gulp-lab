# Metadata fixes: exact changes for the production session (API: owner OAuth, `youtube.force-ssl`)

**API notes (read first)**
- **`videos.update` with `part=snippet`:**
  - Send `title` and `categoryId` (both required).
  - Also re-send `description`, `tags`, `defaultLanguage` and `defaultAudioLanguage`, or they are lost.
- **`videos.update` with `part=status`:**
  - Re-send `privacyStatus`, `embeddable`, `license`, `publicStatsViewable` and `selfDeclaredMadeForKids` (false), plus the new `containsSyntheticMedia`.
  - To cancel a schedule: `privacyStatus: "private"` with **no** `publishAt`.
- **Before and after every update:** `videos.list` the video and confirm the change. Print only `id`, `title[:40]` and the changed fields; never print tokens.
- **Quota:** 10,000 units/day. Each update costs 50, `playlists.insert` 50, `playlistItems.insert` 50, `channels.update` 50.
- **Lint before any write:** the text must not contain `SOURCES_TO_ADD`, `two sentences`, `TODO` or `<`.

## P0-1 The two scheduled Shorts. **DONE (8 Dec, audit session): the owner decided to PUBLISH both at the original times**

Applied and verified by API:
- **SckyD6d9Y8U:** title `Why Milk Beats Water for Spicy Food 🌶️`; scheduled 2026-12-09 14:15 UTC. (The "Water Can't Stop" draft was dropped: Penn State found water reduces the burn too, just less than milk.)
- **6e2CrzrDnb4:** title `Why Pineapple Bites Your Tongue Back 🍍`; scheduled 2026-12-10 14:30 UTC.
- **Both:** category 24, sourced descriptions (2 links each), 7 hashtags, 11 tags, containsSyntheticMedia=true (accepted by the API; check it in Studio).
- **Later on 8 Dec, owner decision:** original titles restored (`Stop Drinking Water After Spicy Food!`, `This Fruit Literally Eats You Back!`) and altered content set to **No**. Schedule, descriptions, hashtags and tags kept.
- **Production session: do not modify these two.**

### Original recommendation (superseded)

| Video | Now | Change |
|---|---|---|
| `SckyD6d9Y8U` "Stop Drinking Water After Spicy Food!" | private, publishAt 2026-12-09 14:15 UTC | private, **no publishAt** |
| `6e2CrzrDnb4` "This Fruit Literally Eats You Back!" | private, publishAt 2026-12-10 14:30 UTC | private, **no publishAt** |

**Why:**
- They are AI-image style. That conflicts with the channel rules and the new identity, and the AI style had the worst stayed proxy (0.30).
- Both topics are good (spicy/water 3.1M, pineapple 4.0M). Remake them in v2 next month.
- **Do not delete** them.

**If the owner says "publish them anyway"**, apply this metadata first and set `containsSyntheticMedia: true`:
- **SckyD6d9Y8U:**
  - Title: `Why Water Can't Stop Spicy Burn 🌶️`
  - Category: 24
  - Description:

    ```
    Why doesn't water stop the burn from spicy food? 🌶️ Capsaicin, the chemical behind the burn, barely dissolves in water — but proteins in milk grab it and help wash it away (even skim milk works).

    Sources: <add 2 links after checking, e.g. a university food-science page + a peer-reviewed study on milk vs capsaicin>

    #shorts #spicyfood #capsaicin #foodscience #foodfacts #didyouknow #sciencefacts
    ```
  - Tags: why water doesn't help spicy food, why milk helps spicy food, capsaicin, spicy food science, milk vs water spicy food, why does spicy food burn, how to stop spicy burn, food science, food facts, gulp lab
- **6e2CrzrDnb4:**
  - Title: `Why Pineapple Hurts Your Tongue 🍍`
  - Category: 24
  - Description:

    ```
    Why does fresh pineapple make your tongue sting? 🍍 It contains bromelain, an enzyme that breaks down proteins — so the fruit's acid stings more. Heating it (like in canned pineapple) switches the enzyme off.

    Sources: <add 2 links after checking>

    #shorts #pineapple #bromelain #foodscience #foodfacts #didyouknow #science
    ```
  - Tags: why does pineapple hurt your tongue, pineapple burns tongue, bromelain, pineapple enzyme, why pineapple makes your mouth sting, canned vs fresh pineapple, food science, food facts, weird food facts, gulp lab

(The sources lines above are deliberately not finished: the lint must force real links before upload.)

## P0-2 Replace the placeholder descriptions (live now)
Base each description on what the video actually says. Download our own caption track first (`captions.list` + `captions.download`; ASR is fine) and make sure every claim matches the video.

- **`KfDoAS9CFCI` The Biggest Gulp on Earth 🐋.** Current description = `two sentences, 5 source links, and #shorts #bluewhale #animals #ocean #science`. Draft:

  ```
  How does the biggest animal on Earth eat? 🐋 A blue whale lunges into a swarm of krill, takes one gigantic gulp of water, then pushes the water out through its baleen and swallows the krill.

  Sources:
  NOAA Fisheries – Blue whale: https://www.fisheries.noaa.gov/species/blue-whale
  National Geographic – Blue whale: https://www.nationalgeographic.com/animals/mammals/facts/blue-whale

  #shorts #bluewhale #whale #animalfacts #ocean #marinelife #didyouknow
  ```
- **`FDC0hoxyLz4` What Happens When a Black Hole Eats a Star? 🕳️** Current description = `two catchy sentences, 5 source links, and #shorts #blackhole …`. Draft:

  ```
  What happens when a star gets too close to a black hole? 🕳️ Gravity stretches it into a long thin stream — scientists call it spaghettification — and part of the star swirls in while the rest is flung away.

  Sources:
  NASA – Black holes: https://science.nasa.gov/universe/black-holes/
  ESO – Star torn apart by a black hole (eso2018): https://www.eso.org/public/news/eso2018/

  #shorts #blackhole #space #astronomy #spaghettification #science #spacefacts
  ```
  Keep the title as it is. Optional: drop `#sciencefacts #sciences` from the title, since hashtags in a title cut its readable length.

## P0-3 Altered or synthetic content flags (`status.containsSyntheticMedia`)
- **Set `true` on:**
  - `jHs-0TClrZg` mint
  - `i1Fr4-XM-Og` popcorn
  - `73OkpM3HUfo` brain at 3 AM
  - `GRbyz_GU0RQ` vinegar egg
  - `BPCb3Zw9MpM` cardiac long video
  - `J1Dr8hPKiVE` black out
  - `IJK6iFOkOn0` CPR/AED
- **Leave `false` / unset on:** `nn8fi_5P-1A` gum, `V8LbLF0wikY` watermelon, `FDC0hoxyLz4` black hole, `KfDoAS9CFCI` whale, `F_Z9u8SOG5I` snake.
- **Owner:** if any listed video did *not* use AI image tools, say so and the production session will revert it.
- Per YouTube, disclosure does not limit reach or monetization eligibility.

## P1 Category consistency
- **New uploads:** `categoryId 24` (Entertainment).
- **Existing videos:** optional. There's no evidence a category change helps old Shorts, so spend quota on P0 items first.

## P1 Channel keywords (`channels.update`, `part=brandingSettings`; re-send the existing title and description)

**Remove:**
- "science for kids": a made-for-kids classification risk
- "educational cartoons"
- "YouTube Shorts"
- "viral science shorts"
- "science experiments" (not our content)
- "space facts", "black holes" (no longer a focus)

**New keyword string:**
```
"Gulp Lab" "animal facts" "how animals eat" "science explained" "animated science" "science animation" "human body facts" "digestive system" "nature facts" "fun facts" "what happens if" "how it works" "cartoon science" "weird animal facts" curiosity
```

## P1 Playlists
- `Animals That Gulp 🐾`: KfDoAS9CFCI, F_Z9u8SOG5I + each new animal episode.
- `Inside Your Body 🫁`: nn8fi_5P-1A, V8LbLF0wikY + each new body episode.

Playlists are public; the playlist description is 1 sentence plus 3 hashtags.

## Standard for every new upload (summary of `CLAUDE_v2.md` §13)
- **Title:** ≤50 characters, 1 emoji, the searchable phrase.
- **Description:** line 1 = the keyword question; 2 sentences; sources (2+ real links); **6–8 hashtags** (#shorts + 2 topic + 3–5 niche, from the research lists in `CALENDAR_30_DAYS.md`), never more than 15.
- **Tags:** 8–12.
- **Settings:** category 24 · English · altered content No (code-drawn) · not made for kids · pinned question comment.

## 9 Dec 2026: altered-content review (owner request: decide Yes/No per video from its frames)
Rule used (YouTube Help): disclose realistic AI content viewers could mistake for real footage; not needed for clearly animated/unrealistic content.
- **Yes:** `73OkpM3HUfo` (photoreal lab mice/experiment), `i1Fr4-XM-Og` (photoreal popcorn kernels in a pot), `GRbyz_GU0RQ` (photoreal egg dissolving in a jar).
- **No:** `BPCb3Zw9MpM`, `J1Dr8hPKiVE`, `IJK6iFOkOn0` (Pixar-style 3D characters), `jHs-0TClrZg` (cartoon character + stylised cell art), `SckyD6d9Y8U`, `6e2CrzrDnb4` (unchanged, already No), and the code-drawn `nn8fi_5P-1A`, `V8LbLF0wikY`, `FDC0hoxyLz4`, `KfDoAS9CFCI`, `F_Z9u8SOG5I`, `_zF3noLnSqY` (explicitly set false).
Applied by API; reads don't return the field, so the PUT responses were checked.
