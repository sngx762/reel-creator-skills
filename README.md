# Reel Creator Skills
## Plan the hook. Cut to the proof.

Two Codex skills for planning, editing, and measuring Instagram Reels, TikTok, and YouTube Shorts.

**[Install](#install)** · [Pick a skill](#pick-a-skill) · [Walk through the cut](#walk-through-the-cut) · [Read the numbers](#read-the-numbers)

![Three shots of a red desk lamp: a wide shot with the lamp off, a close-up of the switch, and the lamp lighting the wall.](assets/three-shot-cut.jpg)

*Sample storyboard. Wide shot → switch → reveal.*

## Pick a skill

### [Reel Growth](skills/reel-growth/SKILL.md) · `$reel-growth`

Bring a product update or a demo. Get three hooks, a timed script, and a shot list that shows what supports each claim. If you have past metrics, compare the results and plan one test.

### [Reel Editor](skills/reel-editor/SKILL.md) · `$reel-editor`

Bring footage, your chosen script, and approved assets. Get a cut list, timed captions, and a 9:16 export when render tools are available.

## Install

Run from the root of the project where you want to use the skills. Git copies the repository. The final command installs the two skill folders for that project.

```sh
git clone https://github.com/sngx762/reel-creator-skills.git
mkdir -p .agents/skills
cp -R reel-creator-skills/skills/. .agents/skills/
```

Reopen the project in Codex, then use either skill name in your prompt.

## Walk through the cut

Say you filmed the lamp sequence above. Start with what the audience can see, then tell Editor where the cut should land.

> `$reel-growth` Plan a short demo from these three clips. Give me three openings and identify the frame that delivers on each one.

> `$reel-editor` Open on the lamp, cut to the switch, and reveal the wall lighting up on the click. Keep the source audio at the cut. Export the vertical MP4 and include the cut list.

When there’s narration, ask for timed captions and an SRT alongside the MP4. The [editing workflow](skills/reel-editor/references/workflow.md) covers previews, export checks, and the edit decision list.

## Read the numbers

Compare posts on the same platform at the same age. The audit reports median views and follows per 1,000 views by hook, format, and whether the post showed proof.

```sh
python3 reel-creator-skills/skills/reel-growth/scripts/audit.py insights.csv --min-age 7 --max-age 8
```

[Prepare your Insights CSV](skills/reel-growth/references/analytics.md). Leave missing counts blank so the audit can report the sample size for each metric.

### Tools for the edit

The audit uses Python 3. To render video, use FFmpeg and ffprobe. For captions, supply a word-timed transcript or use a local transcriber such as WhisperX. Burning captions requires an FFmpeg build with the `subtitles` filter. You can also [mix your own authorized sound effects](skills/reel-editor/references/sfx.md).
