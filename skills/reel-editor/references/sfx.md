# Local sound effects

Use approved sound effects from the project or an authorized local library. When a catalog is available, check the filename, duration, timing anchor, suggested gain and provenance. The timing anchor is the point in the sound that should sync to the visual event. Without a catalog, audition the effect to find the anchor and choose a starting level.

## Place SFX on an edited timeline

- Choose by visual/story event: whoosh or transition for actual movement, pop for a label or number appearing, UI for a visible click, impact for a meaningful reveal, glitch for an intentionally digital cut, riser before suspense/reveal, foley for matching actions. Avoid inserting generic effects on every caption or cut.
- Calculate offset = max(0, event_seconds - anchor_seconds); map to post-cut time, not raw source timestamp. Trim sound when appropriate, not speech. Mark selected ID, event and rationale in the EDL. Follow the user's explicit direction about amount, make sound effects optional if unsuitable.
- Start from suggested_gain_db, then balance by ear against the actual speech. Keep SFX distinctly below speech, use short fades on trims, avoid clipping and sudden jumps, and retain intelligibility. Check decoded output, timing, peaks and audio/video duration. For multiple effects use one independent audio input per event or create a dedicated effects stem; mix with normalize=0 and a limiter rather than inadvertently attenuating the main dialogue.
- Example (one effect at 1.2 seconds in an existing speech video, adjust gain and event duration to match):
  ```sh
  ffmpeg -i cut.mp4 -i assets/pop.wav \
    -filter_complex '[1:a]volume=-18dB,adelay=1200:all=1[s];[0:a][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0:latency=1[a]' \
    -map 0:v:0 -map '[a]' -c:v copy -c:a aac -b:a 160k output-sfx.mp4
  ```
  Preserve the input and existing caption files. Verify the final audio track and audible events, especially if the input has no audio or unusual channel layout.

## Optional Mixkit import

Mixkit offers free SFX for incorporated video projects: https://mixkit.co/free-sound-effects/
Its current SFX license https://mixkit.co/license/modal/sfxFree/ and terms https://mixkit.co/terms/ restrict automated mass downloading, stock redistribution, and redistribution within tools or templates. Do not bulk-download or bundle Mixkit assets in a skill, distribute standalone source assets, or treat previews as production files. If the user has manually acquired and authorized a specific sound for the video, inspect its license and use the local file in that project. For individual browsing, useful categories include whoosh, pop, click, impact, glitch, riser, transition, keyboard, notification. Do not auto-download external music. Keep manually imported licensed SFX distinct from the built-in library.
