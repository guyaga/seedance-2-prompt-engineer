# Seedance Prompt Engineer (2.5-first)

> Cinema-grade prompt engineering for ByteDance **Seedance — 2.5-first** (30s generations via kie.ai / Magnific / Higgsfield), with the full legacy **Seedance 2.0 Jimeng (即梦) / Runware** playbook included.

## What's new in v4.0.0

**Part I — Seedance 2.5 (the new default):** field-tested on three delivered AI films.

- **Six format modes:** the 15-section Director Schema (timestamped cinematic segments) · staged-Chinese 阶段 one-take scaffold · bracketed cut-blocks for action (with budgeted singular events) · identity-lock realism vlogs (the anti-glamour negative stack, spoken lines with lipsync) · video extension with first-frame seam-pinning (works on real footage) · RAW phone / live-news fake-found-footage.
- **The Lock Library:** identity locks, count locks, stillness locks, action-grammar locks ("she only cuts, she never stabs"), event budgets, state monotonicity, direction-of-travel invariants, scale-anchor references, never-static idle motion, negative-attractor stacks.
- **Long-form doctrine:** last-seconds tail chaining, bridging clips, extension, stills-first multi-clip assembly cut to audio.
- **kie.ai contract gotchas** documented: adaptive aspect for first-frame tasks, refs-vs-frames mutual exclusivity, plate-as-lead-reference.
- **Verification doctrine:** machine-gate references and takes against named constraints; audit the assembled film against its invariants.

**Part II** keeps the complete 2.0 playbook below, unchanged.

![Seedance 2 Prompt Engineer — hero](assets/hero.png)

## What it is

A [Claude Code](https://claude.com/claude-code) **skill** that turns a one-line video idea into a professional, paste-ready prompt for ByteDance's Seedance 2.0 video model — and can optionally run it end-to-end via the Runware API to deliver an actual MP4.

- **Two delivery modes:**
  - **Jimeng UI mode** — bilingual English + Chinese prompts you paste into the Jimeng (即梦) web UI.
  - **Runware API mode** — call the bundled `bin/runware_generate.py` script and get back a finished MP4. Supports both `bytedance:seedance@2.0` and `bytedance:seedance@2.0-fast` (cheaper, ~$0.06–0.13/sec).
- Talks to you in **English** — no Chinese fluency required.
- Asks the right clarifying questions (length, aspect ratio, reference assets, mood).
- Covers all 10 Seedance 2.0 capabilities: pure text, character consistency, camera replication, VFX copying, story completion, video extension, sound control, one-take long shots, video editing, and music beat-sync.
- Uses pro techniques out of the box: timestamped storyboards for 13–15s clips, segmented extension for >15s long-form, dialogue tagging, SFX lines.
- Includes the **storyboard-sheet workflow** — generate a multi-panel storyboard image first, then animate it with Seedance using the same prompt + the storyboard as a reference image. Three canonical examples in [`examples/`](examples/).

## How it works

![Workflow — input to bilingual output](assets/workflow.png)

```
your idea ─► clarifying Qs ─► 2–3 stylistic variants ─► iterate ─► paste into Jimeng
                                                                   │
                                                                   ▼
                                                  EN explanation + ZH paste-ready prompt
```

1. **You give a one-liner.** e.g. *"a cat astronaut floating outside the ISS, watching Earth, 12 seconds"*
2. **It asks 2–3 questions.** Length (4–8s / 9–12s / 13–15s / >15s), aspect ratio, what reference assets you have, mood.
3. **It returns variants.** Each one has an EN explanation and a ZH prompt block ready to paste.
4. **You iterate.** Swap a beat, change the palette, adjust dialogue.
5. **You paste the Chinese prompt into Jimeng** and upload any `@image1` / `@video1` / `@audio1` references it referenced.

## Install

### Claude Code (recommended)

Drop the folder into your Claude Code skills directory:

```bash
# macOS / Linux
git clone https://github.com/guyaga/seedance-2-prompt-engineer.git \
  ~/.claude/skills/seedance-2-prompt-engineer

# Windows (PowerShell)
git clone https://github.com/guyaga/seedance-2-prompt-engineer.git `
  "$env:USERPROFILE\.claude\skills\seedance-2-prompt-engineer"
```

Then in Claude Code:

```
/seedance-2-prompt-engineer
```

Or just describe what you want — the skill auto-triggers on phrases like *"generate video prompts"*, *"Seedance"*, *"即梦"*, *"Jimeng"*, *"video prompt"*, *"short drama"*, *"ad video"*, *"video extension"*.

### Use it standalone

The `SKILL.md` file is self-contained. Paste it into any LLM as a system/instruction message and it'll behave the same way — no Claude Code required.

## Example interaction

> **You:** make a Seedance prompt for a noir detective lighting a cigarette in a rainy Tokyo alley, 13 seconds
>
> **Skill:** A few quick choices — aspect (16:9 / 9:16)? Pure text or have reference images of the detective? Mood (gritty / stylized / dreamlike)?
>
> **You:** 9:16, text-only, gritty
>
> **Skill:**
>
> **Version 1 — Classic noir**
> - **EN:** *13s portrait shot, 9:16, 24fps. 0–4s: low-angle close-up of a gloved hand striking a match, sodium-yellow flame against teal rain-soaked alley. 5–9s: rack focus to detective's silhouetted face under a fedora; cigarette catches, smoke curls into the rain. 10–13s: slow pull-out as he exhales — neon kanji signs reflected in puddles around his shoes. SFX: rain on pavement, distant traffic, match strike, low jazz saxophone.*
> - **ZH:** `13秒竖屏镜头，9:16，24fps。0-4秒：低角度特写戴手套的手划火柴，钠黄火焰在青蓝色雨夜小巷中亮起...`

You copy the Chinese block into Jimeng. Done.

## Generate via Runware (one-shot)

The bundled script handles the full pipeline — submit → poll → download — to `D:/Seedance Outputs/` (override with `--output-dir`).

```bash
# Setup (once)
$env:RUNWARE_API_KEY = "<your-runware-key>"     # PowerShell
export RUNWARE_API_KEY="<your-runware-key>"     # Bash

# Quick test: 480p / 5s / fast (~$0.30)
python bin/runware_generate.py "a cat astronaut floating outside the ISS, watching Earth" \
  --model fast --resolution 480p --aspect 16:9 --duration 5

# Production: 720p / 10s / full model (~$1.60)
python bin/runware_generate.py "your detailed cinematic prompt" \
  --model full --resolution 720p --aspect 16:9 --duration 10

# Image-to-video (animate a still)
python bin/runware_generate.py "subject comes alive, gentle push-in" \
  --frame-first ./hero.jpg --duration 8

# First + last frame
python bin/runware_generate.py "transition smoothly" \
  --frame-first start.jpg --frame-last end.jpg --duration 8

# Storyboard-sheet → animation
python bin/runware_generate.py "cinematic 12-shot sequence following the storyboard panels..." \
  --ref-image ./storyboard.png --model full --resolution 720p --aspect 16:9 --duration 15

# Dry-run (print request body, don't submit)
python bin/runware_generate.py "test" --dry-run --duration 5
```

### Pricing (per second, audio included)

| Model | 480p | 720p | 1080p |
|-------|------|------|-------|
| `seedance@2.0` (`--model full`) | $0.07 | $0.16 | $0.40 |
| `seedance@2.0-fast` (`--model fast`) | $0.06 | $0.13 | — |

Duration must be an integer between **4 and 15 seconds**. For >15s, generate multiple clips with overlapping reference frames and stitch in an editor.

## Community prompt library (search ~3,300 prompts)

Want inspiration from the wild? `bin/library_search.py` searches an external prompt library (the youmind.com export). The CSV is **not bundled** with this repo — download it from https://youmind.com/seedance-2-0-prompts and drop into `~/Downloads/` (or pass `--csv <path>`).

```bash
# Top 3 EN matches
python bin/library_search.py "cyberpunk chase" --lang en --limit 3

# Chinese-only matches (filter by language)
python bin/library_search.py "仙侠" --lang zh --limit 3

# Random sample (no query)
python bin/library_search.py --random --limit 5

# JSON output (for piping into other tools)
python bin/library_search.py "noir detective" --json --limit 2
```

The skill itself auto-runs this in step 1.5 of its interaction flow when a CSV is present — silently pulling 2–3 high-quality reference prompts to inform the fresh one it writes. All matches include author attribution and a link to the original X post.

## Storyboard-sheet workflow

A growing trend: produce a single multi-panel storyboard image first, then pass it to Seedance as a reference image with a near-identical prompt. Seedance treats each panel as a shot reference and weaves them into a cinematic multi-shot video.

See [`examples/`](examples/) for three full canonical examples:

- [Porsche motorsport day-in-the-life](examples/porsche_storyboard_prompt.md) — 15-panel luxury commercial
- [LEGO World Cup Final](examples/lego_football_storyboard_prompt.md) — 12-panel sports cinematic
- [Athletic woman workout day](examples/fitness_lifestyle_storyboard_prompt.md) — 12-panel fitness campaign, 9:16

## What this skill does NOT do

- **Doesn't generate the reference / storyboard images** — chain into [`nano-banano-pro`](https://github.com/guyaga/nano-banano-pro), `gpt-image-2`, or any other image generator first.
- **Doesn't upload to Jimeng** — you copy-paste the Chinese prompt yourself; the Jimeng UI has no public API. (Use Runware mode if you want one-shot generation.)
- **Doesn't verify video output** — it's a prompt + generation runner, not a QA loop.

## Caveats

- The skill uses **`@image1` / `@video1` / `@audio1`** tokens. Jimeng's own docs use the Chinese tokens `@图片1` / `@视频1` / `@音频1`. If you find the English tokens are rejected by the platform, open an issue — they can be swapped back.
- **Photorealistic human faces** in uploaded reference images/videos are auto-blocked by the platform. Use illustrated or stylized references instead.

## Repo layout

```
.
├── README.md            # this file
├── SKILL.md             # the actual skill — drop in ~/.claude/skills/
├── LICENSE              # MIT
├── bin/
│   ├── runware_generate.py   # Python wrapper for Runware Seedance 2.0 API
│   └── library_search.py     # Search the youmind.com community prompt library
├── examples/                 # canonical storyboard-sheet examples
│   ├── README.md
│   ├── porsche_storyboard_prompt.md
│   ├── lego_football_storyboard_prompt.md
│   └── fitness_lifestyle_storyboard_prompt.md
└── assets/
    ├── hero.png         # banner image
    └── workflow.png     # workflow diagram
```

## License

MIT — see [LICENSE](LICENSE).

## Credits

Built for the [Claude Code](https://claude.com/claude-code) ecosystem. Banner & diagram generated via OpenAI `gpt-image-2` through Codex CLI's `image_generation` feature.
