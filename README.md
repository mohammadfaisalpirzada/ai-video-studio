# AI Video Studio

A programmatic, agent-driven video production repository built around **HyperFrames**, **FFmpeg**, **Nano Banana**, and **Antigravity** (`/plan`, `/swarm`, `/learn`).

## The 7-Step AI Video Editing Workflow

1. **Study References (Style Bible)**
   - Collect 2-5 reference videos or frames in `references/`.
   - Analyze pacing, typography, color palette, camera motion, transitions, and sound design.
   - Document the rules in `docs/STYLE_BIBLE.md` (copied from [STYLE_BIBLE_TEMPLATE.md](docs/STYLE_BIBLE_TEMPLATE.md)).
2. **Plan / Storyboard**
   - Use `/plan` or `/grill-me` in Antigravity to generate a shot-by-shot storyboard in `docs/STORYBOARD.md` (copied from [STORYBOARD_TEMPLATE.md](docs/STORYBOARD_TEMPLATE.md)).
   - Approve timing, voiceover script, and asset list before building.
3. **Generate Visual Assets (Nano Banana 3)**
   - Generate textures, cutouts, backgrounds, and 2.5D/3D surface maps using the `image-generator` (Nano Banana) subagent.
   - Save assets under `assets/images/` and `assets/textures/`.
4. **Build with Swarm (`/swarm`)**
   - Launch parallel agents for:
     - **Camera & Motion**: GSAP timelines, Three.js / CSS 3D camera moves in `index.html` and `compositions/`.
     - **3D & Visual Elements**: Layer compositions, SVG/Canvas/Blender assets.
     - **Sound & Voiceover**: `scripts/tts_kokoro.py` / `edge-tts` / `ffmpeg` audio mixing and beat sync (`hyperframes beats`).
     - **Testing & QA**: `hyperframes check`, `hyperframes snapshot`, and layout/contrast verification.
5. **Fix Draft 1**
   - Preview with `npm run dev` or `npx hyperframes preview --background`.
   - Retire the swarm and have the coordinator apply targeted polish in a single pass.
6. **Render Final**
   - Run `scripts/render_check.ps1` (executes `hyperframes check`, `hyperframes render -o out/final.mp4`, and `ffprobe` validation).
7. **Save Skill with `/learn`**
   - Save reusable style rules and workflow patterns in `.agents/skills/ai-video-workflow/SKILL.md` or via `/learn` for future videos.

## Installed Tooling Stack

- **Composition & Rendering**: `hyperframes`, `ffmpeg`, `ffprobe`
- **Python Automation & TTS**: `moviepy`, `kokoro-onnx`, `soundfile`, `edge-tts`, `opencv-python-headless`, `pillow`
- **Desktop & Post-Production**: `LosslessCut`, `Shotcut`, `Kdenlive`, `Blender`, `Audacity`, `HandBrake`, `OBS Studio`, `ImageMagick`, `yt-dlp`

## Quick Commands

```powershell
# Preview in browser
npm run dev

# Validate composition (lint + runtime + layout)
npm run check

# Render final MP4 and verify with ffprobe
./scripts/render_check.ps1
```
