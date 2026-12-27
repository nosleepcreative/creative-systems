---
name: edit
description: Use when someone wants footage, stills or a finished film cut into something, such as a first full cut, a shorter version, a teaser, a vertical clip, a montage or a new aspect ratio. Not for making new animation or judging a finished video.
---

# Edit

Turn existing material into one piece with one idea. The person makes the taste calls. You select, time, reframe and keep versions.

## Before cutting
1. Read CLAUDE.md and DESIGN.md. If they're missing, offer the setup skill, or ask for the look you need. Don't guess it.
2. Settle four things. Check the request, the files and the tracker first, and ask only about what's missing.
   - **The one idea:** what should someone feel or remember?
   - **Where it goes:** place, shape and longest length.
   - **What may be shown:** which material is theirs, licensed or already public?
   - **What must stay:** the shot, line or sound they won't lose.
3. List what you found: number of files, sizes, and anything missing, duplicated or too small.

## Pick a mode
- **First full cut:** transcribe the speech, group takes, and cut for the story before the pace. Leave the best take of each beat, and list the ones you passed over.
- **Shorter version:** choose the moments that carry the idea, then order them. A short version is its own piece, not the start of the long one.
- **Many stills:** choose one anchor, such as the eyes or the horizon, and match its place and size in every image. Use one kind of image, because switching kinds reads as flicker.
- **New shape only:** reframe shot by shot from the original. Move text instead of cropping it.

With speech, never cut inside a word. Leave 30 to 200 ms around it, and fade audio over 30 ms at each join.

## Build order
1. Say the plan in three lines: what's in, the order and the length.
2. Make a 2 to 3 second sample of the hardest part and show it first.
3. After notes, make the full cut. Open on the strongest image, vary the pace and hold the ending.
4. Add sound, then captions last. If a music library is connected, search it by mood, tempo and length, and offer two or three tracks. Use only what the person's plan licenses, and note the track name.
5. Run the review skill's checks before showing it.

## Notes and versions
- Change only what the note names. Keep everything else the same, sound included.
- If a note could mean two things, show both as stills.
- Save every version as a new file with the next number.

## Hand over
- The video and a contact sheet of its shots.
- One line each on what you left out, anything enlarged past 1.5 times, anything not confirmed as cleared, and where the music came from.

Contact sheet, one frame a second:

```
ffmpeg -i input.mp4 -vf "fps=1,scale=320:-1,tile=5x6" -frames:v 1 sheet.jpg
```

If they'll finish the cut by hand in Resolve or Premiere, hand over a timeline too:
- Keep the cuts as a list of source file, in point and out point. Make both the preview and the timeline from that one list, so they match.
- Write the timeline as Final Cut Pro 7 XML, for example with OpenTimelineIO. Point it at the original files, never at the rendered preview, or every clip arrives already cut with no room to trim.
- Say that captions, effects and sound mixing may not carry over, and that the editor may ask where the files are.

## Leave to them
The idea, the final order, and whether and when it goes out. Never post, upload or send footage to another service unless they ask for it.
