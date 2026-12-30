# Reel Creator Skills

**Plan, cut, and measure Reels, TikToks, and Shorts with two agent skills.**

[Reel Growth](skills/reel-growth/SKILL.md) writes hooks and scripts around proof you can show. [Reel Editor](skills/reel-editor/SKILL.md) turns your footage into a vertical edit with timed captions. Run either skill on its own, or hand the script and shot list from Growth to Editor.

## Pick a skill

| Skill | Give it | Get back |
| --- | --- | --- |
| `$reel-growth` | A product update, working demo, or past post metrics | Three hooks, a timed script, a shot list tied to evidence, a caption, and one test |
| `$reel-editor` | Raw footage, optional script, and approved assets | A cut list, timed captions, a preview, and a vertical MP4 when rendering tools are available |

## Install in Codex

```sh
git clone https://github.com/sngx762/reel-creator-skills.git
cd reel-creator-skills
mkdir -p .agents/skills
cp -R skills/reel-growth skills/reel-editor .agents/skills/
```

Run the last two commands from your project root to install there instead, using the path to the cloned `skills/` directory as the copy source. In another agent that supports `SKILL.md`, copy each complete skill folder into its skills directory. Keep the `references/` and `scripts/` folders with their skill.

## Try a product demo

**Plan the reel.** Attach the demo or describe what it actually shows.

> $reel-growth Turn this saved-search demo into a 35-second Reel. Give me three hooks and mark which shot proves each claim. End with one call to action.

**Cut the footage.** Pass the chosen script and raw clips to the editor.

> $reel-editor Cut these clips to the approved script. Keep complete words at each cut and return a captioned preview, the SRT, and a 1080×1920 MP4.

**Review the numbers.** Export comparable snapshots from your account insights. The Python script summarizes median views and follows per 1,000 views by platform, hook, format, and proof. It also reports sample sizes.

```sh
python3 skills/reel-growth/scripts/audit.py insights.csv --min-age 7 --max-age 8
```

Use the [CSV schema and metric definitions](skills/reel-growth/references/analytics.md). Keep missing counts blank.

## What you need

- **Growth** uses your notes, evidence, or optional analytics export. The audit script runs with Python 3 and its standard library.
- **Editor** uses FFmpeg and ffprobe for actual cuts and rendering. Supply a word-timed transcript or use a local speech transcriber with word alignment, such as WhisperX. Burned subtitles require an FFmpeg build with the subtitles filter. See the [editing workflow](skills/reel-editor/references/workflow.md).
- **Sound effects** are optional. Bring authorized audio and follow the [mixing guide](skills/reel-editor/references/sfx.md). The repository ships the skill instructions and audit script. Media, models, and machine-specific helpers are separate.

The skills use footage and evidence you provide. You control the final export and publication.
