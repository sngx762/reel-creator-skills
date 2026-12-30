---
name: reel-editor
description: Turn authorized raw talking-head or product-demo footage into an edited vertical short with word-timed captions, retake and silence edits, B-roll, pacing, and final quality checks. Use for Reels, Shorts and TikTok editing with FFmpeg and available local speech-to-text; for audience strategy alone use reel-growth.
metadata:
  version: "1.3"
---

# Reel Editor

A repeatable, non-destructive editing pipeline. Use supplied footage, project recordings, and approved assets only. No automatic publishing.

1. **Intake.** Inspect file metadata with ffprobe; inventory original clips, transcript language, deliverable length, brand style and target aspect ratio. Preserve raw files and write a separate work folder. Check free disk and existing tool/model availability before installation or download. Never assume tools are installed.
2. **Hook.** Read supplied script or hook library, choose an opening that matches the actual footage and claim. If growth strategy is requested, use the available reel-growth skill. Don't manufacture proof or a library of supposedly proven hooks.
3. **Rough cut.** Transcribe speech locally with existing WhisperX (word-level timestamps), or another compatible installed transcriber with usable word alignment. Review confidence, silence windows, repetitions and retakes; keep intentional pauses and meaningful words. Protect complete words and inspect cut boundaries. Save an edit decision list (EDL) with source time, kept ranges, reasons and output offsets. If only planning is possible, return the EDL or storyboard honestly without pretending to render.
4. **Captions.** Derive captions from the actual post-cut speech or correctly remap word times through the EDL. Group about 2–3 words where natural, adjust for Russian/Uzbek word length and readability. Correct product names, avoid invented text, ensure safe margins and contrast. Keep subtitle file as well as burned captions when requested.
5. **Visual proof/B-roll.** Inventory the user's approved files. Insert screen recordings or screenshot examples of actual product behavior; use test data and redact sensitive info. Capture a local demo or simulator only where available and authorized. Do not collect arbitrary protected web images or music. Show visual changes when they explain a point: hard cuts, occasional subtle zoom, UI overlays. Approximately 3 seconds between changes is a creative starting point, never a rigid rule.
6. **Audio.** Preserve intelligible voice and smooth cut boundaries. For music, use only authorized user-supplied material, an authorized connected/local audio library, or original music from the available approved music-generation workflow. Never fetch protected soundtracks or recreate recognizable music; silent or voice-only is fine. Set music below speech, fade transitions and avoid clipping. When sound effects suit the edit, use approved assets or an available local SFX library. Follow [sfx.md](references/sfx.md) for placement, gain and mix checks.
7. **Render and verify.** Default to 1080×1920 H.264 MP4/AAC, preserving an appropriate frame rate. First create a small preview. Recheck cut joins, captions over faces/UI, sync, audio audibility, aspect ratio, opening hook and ending CTA. Run ffprobe, check a representative strip of frames and listen/watch available output before claiming success. Reshoot requests are suggestions, not excuses to alter footage beyond scope.

Read [workflow.md](references/workflow.md) for edit artifacts, macOS constraints and verification. Ask before installing large software or models, accessing external accounts, spending money or publishing.

Inspiration: Aiden Johnston's [Reel](https://www.instagram.com/reel/DegOQG6Tydw/), English ASR, 30 Dec 2026. The creator describes his process; his private hook library and asset collection are not supplied. Compatible ready-made alternative to investigate: [VEED open-edit](https://github.com/veedstudio/open-edit); not required to use this skill.

## Local tools

If `reel-transcribe INPUT OUTPUT_PREFIX [LANGUAGE]` is already installed, it can produce JSON and SRT using a local whisper.cpp model. Default language is auto. Treat its timing as approximate and inspect joins and captions, especially multi-token words. Otherwise use a supplied word-timed transcript or an available local transcriber with word alignment, such as WhisperX.

Use `ffmpeg` or an existing `reel-ffmpeg` wrapper. Confirm that the FFmpeg build has the filters required for the requested export, including `subtitles` for burning SRT or ASS. Use `ffprobe` to verify the result.
