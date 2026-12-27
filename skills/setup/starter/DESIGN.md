---
version: 0.1
name: "[Name, channel or client]"
description: "[One sentence: how the work feels]"
colors:
  background: "[#FFFFFF]"
  text: "[#111111]"
  accent: "[#0055FF]"
typography:
  title: { font: "[Font]", size: 96px }     # on a frame 1080 px wide
  caption: { font: "[Font]", size: 48px }
motion:
  ease:        # keyframe influence, out / in      same curve in code
    move: "20 / 62"           # cubic-bezier(0.20, 0, 0.38, 1)
    move-big: "40 / 70"       # cubic-bezier(0.40, 0, 0.30, 1)
    enter: "0 / 62"           # cubic-bezier(0, 0, 0.38, 1)
    exit: "20 / 0"            # cubic-bezier(0.20, 0, 1, 1)
  duration: { tick: 70ms, quick: 150ms, base: 240ms, slow: 400ms, hero: 700ms }
formats: { wide: 1920x1080, feed: 1080x1350, tall: 1080x1920 }
audio: { loudness: -14 LUFS, true-peak: -1 dBTP }
---

# [Name, channel or client]

Replace everything in [brackets]. The numbers are safe places to start, not rules. Delete any line you don't mean.

## Overview
[Three words for how it should feel, such as calm, precise, playful.]
[One thing people should recognize as yours, even with the sound off.]

## Colors
- Text is [text color] on [background color]. Aim for a contrast of at least 4.5 to 1.
- The accent marks one thing in a shot. [What do you use it for?]
- Don't add a color that isn't listed here.

## Typography
- Two sizes in a frame at most: title and caption.
- Titles: two lines at most. Captions: two lines, about 32 characters each.
- Hold text long enough to read it aloud twice.
- [Uppercase, sentence case or lowercase?]

## Layout
- Keep text 5% in from every edge. On tall videos, also keep it out of the top 12% and the bottom 20%, where apps draw their own buttons.
- Reframe each shape from the original. Don't crop a finished video.
- One thing to look at in each shot.

## Motion
- Use the easing and durations above. They started as interface values, so make them longer for big moves or big screens.
- One thing leads and the rest supports it.
- Vary the pace. If everything is fast, nothing is.
- No more than 3 flashes in any second, fast cuts included.
- [How do your cuts usually feel: hard, soft, on the beat?]

## Captions and sound
- Caption every spoken word. The video should make sense on mute.
- Use music you have a license for, and write down where it came from.
- [Your usual sound: music first, voice first, or room sound?]

## Never
- [Three things you never want to see in the work.]
