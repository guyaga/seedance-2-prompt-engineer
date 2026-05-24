# Seedance 2 Prompt Engineer

> Cinema-grade prompt engineering for ByteDance's **Jimeng (即梦) Seedance 2.0** video model.
> English process · bilingual output (EN explanation + ZH paste-ready prompt).

![Seedance 2 Prompt Engineer — hero](assets/hero.png)

## What it is

A [Claude Code](https://claude.com/claude-code) **skill** that turns a one-line video idea into a professional, paste-ready prompt for the Jimeng platform's Seedance 2.0 model.

- Talks to you in **English** — no Chinese fluency required.
- Asks the right clarifying questions (length, aspect ratio, reference assets, mood).
- Returns **bilingual prompts**: an English version you can read and edit, plus a Chinese version (paste-ready into Jimeng — Seedance 2.0 is trained primarily on Chinese and performs best there).
- Covers all 10 Seedance 2.0 capabilities: pure text, character consistency, camera replication, VFX copying, story completion, video extension, sound control, one-take long shots, video editing, and music beat-sync.
- Uses pro techniques out of the box: timestamped storyboards for 13–15s clips, segmented extension for >15s long-form, dialogue tagging, SFX lines.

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

## What this skill does NOT do

- **Doesn't generate the reference images** — chain into [`nano-banano-pro`](https://github.com/guyaga/nano-banano-pro), `gpt-image-2`, or any other image generator first.
- **Doesn't upload to Jimeng** — you copy-paste yourself; Jimeng has no public API.
- **Doesn't verify video output** — it's prompt engineering, not generation.

## Caveats

- The skill uses **`@image1` / `@video1` / `@audio1`** tokens. Jimeng's own docs use the Chinese tokens `@图片1` / `@视频1` / `@音频1`. If you find the English tokens are rejected by the platform, open an issue — they can be swapped back.
- **Photorealistic human faces** in uploaded reference images/videos are auto-blocked by the platform. Use illustrated or stylized references instead.

## Repo layout

```
.
├── README.md         # this file
├── SKILL.md          # the actual skill — drop in ~/.claude/skills/
├── LICENSE           # MIT
└── assets/
    ├── hero.png      # banner image
    └── workflow.png  # workflow diagram
```

## License

MIT — see [LICENSE](LICENSE).

## Credits

Built for the [Claude Code](https://claude.com/claude-code) ecosystem. Banner & diagram generated via OpenAI `gpt-image-2` through Codex CLI's `image_generation` feature.
