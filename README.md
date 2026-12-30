<div align="center">
  <h1><img src="assets/reel-creator-banner.jpg" alt="Reel Creator Skills" width="900"></h1>
  <p><strong>Plan, edit, and measure short-form video in Codex.</strong></p>
  <p>For Instagram Reels, TikTok, and YouTube Shorts.</p>
  <p>
    <a href="#quick-start">Install</a> ·
    <a href="#the-skills">Skills</a> ·
    <a href="#see-it-in-action">Demo</a> ·
    <a href="#audit-your-posts">Analytics</a> ·
    <a href="#faq">FAQ</a>
  </p>
</div>

## The skills

| Skill | Give it | Get back |
| :--- | :--- | :--- |
| [**Reel Growth**](skills/reel-growth/SKILL.md) · `$reel-growth` | A product update, demo, or past post metrics | Three hooks, a timed script, a shot list tied to evidence, and one experiment |
| [**Reel Editor**](skills/reel-editor/SKILL.md) · `$reel-editor` | Raw footage, an optional script, and approved assets | A cut list, timed captions, a preview, and a vertical MP4 when rendering tools are available |

## Quick start

Install both skills in your current Codex project. Run this from the project root.

```sh
git clone https://github.com/sngx762/reel-creator-skills.git
mkdir -p .agents/skills
cp -R reel-creator-skills/skills/reel-growth reel-creator-skills/skills/reel-editor .agents/skills/
```

Reopen the project in Codex and use `$reel-growth` or `$reel-editor` in a prompt.

## See it in action

Say you just shipped saved searches. Give Growth a recording of the feature and use its shot list to brief Editor.

**Plan the reel**

> `$reel-growth` Turn this saved-search demo into a 35-second Reel. Draft three hooks and identify the shot that proves each claim. End with one call to action.

**Cut the footage**

> `$reel-editor` Use the approved script and these clips. Show the saved search as soon as it’s mentioned. Export a captioned preview, the SRT, and a 1080×1920 MP4.

The editor keeps the source clips intact and records each cut in an edit decision list. See the [editing workflow](skills/reel-editor/references/workflow.md) for output files and checks.

## Audit your posts

Export snapshots at a consistent age, such as day seven. The audit reports median views, follows per 1,000 views, and sample sizes by platform, hook, format, and whether the post showed proof.

```sh
python3 reel-creator-skills/skills/reel-growth/scripts/audit.py insights.csv --min-age 7 --max-age 8
```

Keep missing counts blank. Use the [CSV schema and metric definitions](skills/reel-growth/references/analytics.md) to prepare your export.

## FAQ

**What tools do I need?** Growth works with your notes and evidence. The audit uses Python 3. Editor uses FFmpeg and ffprobe, plus a word-timed transcript or a local transcriber such as WhisperX. Burning subtitles requires an FFmpeg build with the `subtitles` filter.

**Can I bring my own sound effects?** Yes. Use authorized audio and follow the [mixing guide](skills/reel-editor/references/sfx.md). Media, speech models, and machine-specific helpers are separate.

**Can I use another agent?** If it supports `SKILL.md`, copy both complete skill folders into its skills directory. Each skill works independently.

**Who publishes the video?** You control the final export and publication.
