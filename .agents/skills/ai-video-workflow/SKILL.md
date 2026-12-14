---
name: ai-video-workflow
description: Seven-step AI video production workflow using reference study (Style Bible), storyboarding (/plan or /grill-me), Nano Banana 3 asset generation, /swarm parallel build, Draft 1 polish, HyperFrames/FFmpeg render verification, and /learn skill capture. Use whenever the user asks to create, edit, or produce a video with Antigravity.
---

# Seven-Step AI Video Editing Workflow

Follow this structured pipeline to produce videos without manual keyframing or clip dragging:

## 1. Study References (Style Bible)
- Inspect the user's reference videos/images (using `ffmpeg`/`ffprobe` or `hyperframes measure` / `hyperframes snapshot`).
- Extract color palette, typography, shot pacing, camera movement, transitions, and audio loudness rules.
- Write `docs/STYLE_BIBLE.md` before designing shots.

## 2. Plan & Storyboard
- Recommend `/plan` or `/grill-me` (or draft `docs/STORYBOARD.md`) with exact shot timecodes, camera moves, assets, and voiceover script.
- Confirm the storyboard with the user before building.

## 3. Generate Visual Assets (Nano Banana)
- Use the `image-generator` subagent to generate textures, backgrounds, and cutout elements.
- Store generated assets in `assets/images/` and `assets/textures/`.

## 4. Build with Swarm (`/swarm`)
- When using `/swarm`, divide work across 4 focused roles:
  1. **Camera & Motion**: GSAP / CSS 3D / Three.js camera choreography.
  2. **3D & Visual Elements**: HTML/CSS/SVG/Canvas/Blender scene elements.
  3. **Sound & Voiceover**: TTS (`scripts/tts_kokoro.py`), music beat detection (`hyperframes beats`), and LUFS normalization.
  4. **Testing & QA**: `hyperframes check`, `hyperframes snapshot`, and layout/contrast inspection.

## 5. Fix Draft 1
- Start live preview (`npx hyperframes preview --background`) or share snapshots.
- Retire the swarm once the base draft is assembled and apply user feedback in one coordinator pass.

## 6. Render Final & Verify
- Run `scripts/render_check.ps1` (or `npx hyperframes check && npx hyperframes render -o out/final.mp4`).
- Verify duration, resolution, frame rate, and audio streams with `ffprobe`.

## 7. Save Skill with `/learn`
- Distill any newly discovered style rules or custom composition patterns using `/learn` so future videos reuse them automatically.
