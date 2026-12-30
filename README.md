# Reel Creator Skills

Plan, edit, and measure short-form video with two AI agent skills for Codex.

Create a stronger opening, turn your footage into a vertical edit, and learn from the posts you publish.

[Install](#install) · [Skills](#the-skills) · [Example workflow](#example-workflow) · [Analytics](#analyze-your-posts) · [FAQ](#faq)

## What you can do

- **Plan a video** around a real product, story, or demonstration.
- **Explore three hooks** and choose one that fits the viewer and the evidence.
- **Build a script** with narration, on-screen text, visual proof, and a clear next step.
- **Edit your footage** with cuts, captions, approved B-roll, and sound effects.
- **Compare posts** using consistent snapshots of views, follows, and other available metrics.

The skills work independently. Use them together to go from an idea to a finished edit.

## The skills

| Skill | Use it when | Typical output |
| --- | --- | --- |
| [**Reel Growth**](skills/reel-growth/SKILL.md) | You want a hook, a script, a content idea, or an analysis of past posts | Three hooks, a timed script, visual suggestions, a caption, and one experiment |
| [**Reel Editor**](skills/reel-editor/SKILL.md) | You have footage to edit for Reels, TikTok, or Shorts | An edit decision list, captions, a preview, and a vertical video when rendering tools are available |

## Install

Run these commands from the root of the project where you want to use the skills.

```sh
git clone https://github.com/sngx762/reel-creator-skills.git
mkdir -p .agents/skills
cp -R reel-creator-skills/skills/. .agents/skills/
```

Open the project in Codex and invoke `$reel-growth` or `$reel-editor`. Keep each skill's `references` and `scripts` folders together with its `SKILL.md`.

## Example workflow

Imagine you have built a saved-search feature and recorded a demo.

**1. Plan the video**

> $reel-growth Turn this saved-search demo into a 40-second Reel. Give me three opening hooks, a timed script, and the screen recordings needed to support each claim.

Give the skill your notes, demo, and intended audience. It will use the material to draft a script and flag any proof that is still needed.

**2. Edit the footage**

> $reel-editor Use these recordings and the approved script to make a vertical video. Keep the speech clear, add readable captions, and export an MP4 and an SRT file.

The editor preserves the source files, records the chosen cuts, and checks the export. The default target is 1080 × 1920 H.264 MP4 with AAC audio. See the [editing workflow](skills/reel-editor/references/workflow.md) for details.

**3. Learn from the result**

Export a consistent snapshot of your post metrics, then run the audit below. Use the findings to choose one variable to test in the next video.

## Analyze your posts

The included Python script groups posts by platform, hook, format, and whether they show proof. It reports median views, follows per 1,000 views, and sample sizes. If reach is supplied, it also reports follows per 1,000 accounts reached.

Create an `insights.csv` file with these required columns:

```csv
id,platform,age_days,views,follows,format,hook,proof
post-1,instagram,7,1200,8,demo,problem,yes
post-2,instagram,7,1800,12,demo,result,yes
```

These rows are example data. Leave unavailable metrics blank. Then run:

```sh
python3 reel-creator-skills/skills/reel-growth/scripts/audit.py insights.csv --min-age 7 --max-age 8
```

Compare posts at a similar age and treat small groups as starting hypotheses. The [analytics guide](skills/reel-growth/references/analytics.md) explains the schema and metrics.

## Requirements

- **Codex** or another agent that supports `SKILL.md` files.
- **Python 3** for the optional analytics script. It uses the standard library.
- **FFmpeg and ffprobe** for video editing and export.
- A **word-timed transcript** or an available local speech-to-text tool with word alignment for timed captions. Burning captions requires an FFmpeg build with the `subtitles` filter.
- Your own footage and any approved graphics or audio. See the [sound effects guide](skills/reel-editor/references/sfx.md).

## FAQ

**Do I need analytics to use Reel Growth?**

No. Give it an idea, a product update, or a demonstration. When there is no post history, it will propose ideas to test.

**Can I use the skills separately?**

Yes. Use Growth for planning and analysis, or Editor for footage you already have.

**Will the skills publish my video?**

You control publication. The skills prepare the script and edit for your review.

**Does this guarantee views or followers?**

Results depend on the content and audience. The skills help you create, review, and test ideas using the evidence available.
