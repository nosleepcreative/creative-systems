# Creative Systems

A small system for making videos and motion design with Claude. It remembers your rules and your look, so you stop explaining them in every chat.

It starts from what you already have. Keep your folders, your Notion and your editor.

[See how the parts fit together](https://system.duitbetter.com)

## What's inside

| Skill | What it does |
|---|---|
| `setup` | Asks what you already have, reads it, and writes your two files |
| `edit` | A first full cut, a shorter version, or a new shape |
| `motion` | Titles, graphics, loops and After Effects expressions |
| `review` | Measures a finished video and gives you three fixes at most |
| `results` | Reads your notes and numbers, then suggests up to three rule changes |

Setup writes two files. Every skill reads them, and Results helps you keep them up to date:

- **CLAUDE.md:** where things live, how files are named, and your rules.
- **DESIGN.md:** how your work looks, moves and sounds.

## Install

You need [Claude Code](https://code.claude.com/docs). The review check also needs [FFmpeg](https://ffmpeg.org) and Python 3. Read the skills first, as you should with anything you install.

```
claude plugin marketplace add nosleepcreative/creative-systems
claude plugin install creative-systems@creative-systems
```

Then open Claude Code in the folder that holds your projects and type:

```
/creative-systems:setup
```

Have these ready if they exist. Skip any that don't.

- Your project folder
- Your Notion page or database
- Your YouTube channel, social links or portfolio
- A brand guide, or two or three finished pieces you like

Setup only reads until you approve its plan. It never moves or deletes your files.

## Make a first piece

Pick something small. Then say:

> Use the edit skill. Turn this 4-minute video into a 30-second vertical clip. The one idea is [idea]. Everything in it is mine to post.

When you have a cut:

> Use the review skill on this file. It's vertical, 30 seconds at most.

## Make it yours

After a piece is out, say:

> Use the results skill on this piece.

It looks for notes you've given more than once and suggests rules to add, change or remove. Nothing changes until you approve it.

- Want a rule now? Put it in DESIGN.md if it's about taste, or CLAUDE.md if it's about how you work.
- Something moved? Run setup again.

## What's not here yet

The diagram shows thirteen skills, and this first version has five. The others are research, thumbnail, script, design, storyboard, ingest, color and captions.

## What it won't do

- Decide what's worth making.
- Watch or listen like a person. Claude reads frames and measurements, so the last look is yours.
- Certify a video as safe for people with photosensitive epilepsy. The flash check is an estimate.

## Credits

- Easing and duration values start from [IBM Carbon](https://carbondesignsystem.com/elements/motion/overview/), adapted for keyframes.
- The speech cutting rules draw on [video-use](https://github.com/browser-use/video-use) (MIT).
- The flash limit comes from WCAG 2.2, guideline 2.3.1.

## License

[MIT](LICENSE)
