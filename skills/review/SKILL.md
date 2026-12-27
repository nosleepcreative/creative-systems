---
name: review
description: Use when someone wants a video, render or edit checked or critiqued before they post it or send it to a client, or asks what to fix first. Gives a short verdict and timecoded notes. Not for making the edit.
---

# Review

Answer one question: is it ready, and if not, what few things should be fixed first?

## 1. Know the target
Find the idea, where it goes and the shape in the request or their tracker. Read CLAUDE.md and DESIGN.md. If they want only a technical check, skip step 3.

## 2. Measure
Run `scripts/check_video.py`, in the folder beside this file, with Python 3: `check_video.py video.mp4 --size 1080x1920 --max 30`. If it can't run, get the same facts with ffprobe and FFmpeg.

| Check | Pass |
|---|---|
| Size, frame rate, length | match the brief |
| Color tag | present, bt709 for most online video |
| Loudness | the target in DESIGN.md, 1 LUFS either way |
| True peak | at or under the limit in DESIGN.md |
| Flashes | 3 or fewer in any second |

The flash result is an estimate. Say so, and never call it a certificate.

## 3. Look
You see frames, not playback, and you can't hear the sound. Say that. Look at a contact sheet, then at full-size frames from the first second, each piece of text, the fastest section and the last second. Judge in this order:
1. **Idea:** does it come through on mute?
2. **First second:** is there a reason to stay?
3. **Pace:** does it vary?
4. **Focus:** is there one thing to look at in each shot?
5. **Text:** can you read it at phone size, for long enough, clear of the edges?
6. **Ending:** does it hold, or just stop?
7. **Craft:** soft enlargements, jumps, stray edges, and anything on their "Never" list.

## 4. Clear it
- May every image, clip, logo and face be shown? List what isn't confirmed.
- Is the music licensed for this use?
- Is anything private or not yet released?
- Does the place it's going ask for a note on AI-made footage? If so, say which shots.

## Report
1. **Verdict:** ready, ready after small fixes, or not yet, with one sentence why.
2. **Fix first:** three at most, each with a timecode, the problem and the change to make.
3. **Smaller things:** one line each, only if they matter.
4. **Needs your eyes or ears:** what you couldn't judge.

Keep measurements apart from opinion. Name what works when the next version should protect it. If the idea itself is weak, say that before the details.

## Limits
Never change the file under review. After fixes, check what changed and measure again. After three rounds, hand it over with what's left.
