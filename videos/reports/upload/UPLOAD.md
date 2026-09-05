# Upload folder

Everything needed to publish, in the order you need it. Nothing here is
generated at upload time — drag the files straight from this folder.

Rebuild any of it with `make upload` from `videos/` (see `../../docs/PLAYBOOK.md`).

| File | Goes where |
|---|---|
| `3_fan-technical-short_9x16.mp4` | the Short — 1080x1920, 60 fps, 87.9 s, -14.2 LUFS |
| `short_captions_en.srt` | Subtitles for the Short (42 cues, English) |
| `thumbnail_9x16.png` | Thumbnail for the Short |
| `2_fan-technical_16x9.mp4` | the long-form — 1920x1080 60fps, 3:08, -14.1 LUFS |
| `long_captions_en.srt` | Subtitles for the long-form (61 cues) |
| `thumbnail_16x9.png` | Thumbnail for the long-form |

**No music in the Short.** `silencedetect` finds no gap of 0.5 s anywhere in the
narration, so a bed fills nothing, and the track that ships with
MoneyPrinterTurbo has no license file anywhere in `resource/` — an unverifiable
bed is a Content ID claim waiting to take 100 % of the video's revenue. If you
ever want music on a video that *does* have room for it, use the YouTube Audio
Library (Studio → Audio library; free, needs a sign-in, **not** a subscription)
and pass the track to `mux.sh`.

---

## Upload 1 — the Short

`youtube.com/upload` → drop `3_fan-technical-short_9x16.mp4`

**Title**

```
A 50 W fan is a 50 W heater
```

**Description**

```
A fan does not cool a room. Every watt it draws ends up as heat in that
room - the motor's I²R losses immediately, the air's kinetic energy a
moment later when viscosity dissipates it. P_elec = Q_heat, exactly.

It cools *you* by thinning the still, humid boundary layer on your skin,
which raises h in Q = hAΔT by roughly 6x, and by driving evaporation:
0.1 L/h of sweat at h_fg = 2.4 MJ/kg carries away about 67 W.

Leaving a fan running in an empty room is a small space heater.

Animated in Manim.
```

**Settings**

```
Thumbnail ............... thumbnail_9x16.png
Audience ................ Not made for kids          <- blocks publish if unset
Age restriction ......... No
Paid promotion .......... No
Altered content ......... No    (generic TTS narrator, not a real person's voice)
Language ................ English
Caption certification ... has not aired on TV
License ................. Standard YouTube License
Embedding ............... allow
Shorts remixing ......... allow
Category ................ Education
```

**Video elements → Subtitles → Upload file → `short_captions_en.srt`**

Do not skip this. The scene draws its own terse labels but nothing is burned in,
so a muted viewer currently gets no words at all — and YouTube indexes caption
text for search.

**Checks** → a Content ID claim would surface here. Should come back clean.
If anything flags, do not publish over it.

**Visibility** → Public, or schedule for a weekday 17:00–20:00 local.

**Tags**

```
fan, does a fan cool a room, thermodynamics, heat transfer, convection,
boundary layer, evaporative cooling, physics explained, engineering, manim
```

Tags carry almost no ranking weight — title, the first two description lines and
your spoken words do the work. Fill them in and move on.

---

## Upload 2 — the long-form

**Rebuilt.** The original was withheld because it claimed 67 W of evaporative
cooling is *more than* resting skin heat loss (it is about four fifths of it) and
the scene file had been lost, so it could not be re-rendered. This is a new 16:9
scene against a corrected, re-narrated script that `review.py` passes clean.

This is the one that can actually earn: ~EUR 2-10 RPM against EUR 0.02-0.10 for
Shorts. Upload it the same day as the Short.

`2_fan-technical_16x9.mp4`, `thumbnail_16x9.png`, `long_captions_en.srt`, same
settings as above.

**Title**

```
Why your fan heats the room (and still cools you)
```

Description as above, plus chapters — they render on long-form, not on Shorts.
Taken from this cut's own cue sheet, not the Short's:

```
00:00 The claim: a sealed room
00:12 Inside the motor
00:26 Copper losses - I2R
00:33 How little reaches the shaft
00:41 Shaft power into moving air
00:53 Viscous dissipation
01:08 The energy balance
01:21 It cools people, not rooms
01:29 The boundary layer
01:38 Newton's law of cooling
02:00 Thin the film, h climbs 6x
02:15 Evaporation and latent heat
02:50 A heater with excellent marketing
```

## After publishing

1. **Pin a comment on the Short** linking the long-form. Shorts descriptions are
   collapsed and barely clicked; a pinned comment is the funnel that works.
2. Studio → Content → confirm the **Restrictions** column reads "None".
3. Add both to a playlist so the long-form gets suggested after the Short.

## Getting paid, in one box

```
YPP full (ads)     1,000 subs + (4,000 public watch-h /12 mo  OR  10 M Shorts views /90 d)
YPP fan-funding      500 subs + 3 uploads /90 d + (3,000 watch-h  OR  3 M Shorts views)
                     └─ Super Thanks + memberships only, no ad share
AdSense pays out   at €70 for a EUR account
```

Paid per **ad impression** (CPM), not per click and not per view — a view with
no ad served earns nothing. Long-form: 55 % of the ad revenue on your video.
Shorts: 45 % of your share of a pooled monthly pot, after music licensing is
deducted from it.

⚠️ YouTube's inauthentic-content policy (tightened July 2025) demonetizes
mass-produced, repetitive content. This video is original — custom Manim, real
physics — and is fine. Churning out `1_fan-stock-footage_16x9.mp4`-style output
(shuffled Pexels b-roll + TTS, MoneyPrinterTurbo end to end) is close to the
exact thing that policy names.
