---
name: seedance-2-prompt-engineer
description: Professional prompt engineer for ByteDance Seedance video models - 2.5-FIRST (30s generations, kie.ai API / Magnific / Higgsfield) with the legacy 2.0 Jimeng/Runware playbook included. Produces cinematic prompts via six field-tested format modes (director schema, staged-Chinese one-take, bracketed cut-blocks, identity-lock realism vlogs, extension/real-footage, RAW phone/news), a lock library (identity, event budgets, state monotonicity, scale anchors), long-form chaining and verification doctrine. Use when the user asks to "generate video prompts", "create Seedance prompts", "make a Seedance video", mentions "Seedance", "Seedance 2.5", "kie video", "即梦", "Jimeng", "video prompt", "AI video", "ad video", "video extension", or discusses Seedance workflows.
version: 4.0.0
---

# Seedance Prompt Engineer (2.5-first)

*Cinema-grade prompt engineering for ByteDance Seedance. Part I = Seedance 2.5, the default. Part II = the legacy 2.0 Jimeng/Runware playbook.*

# PART I — SEEDANCE 2.5 (THE DEFAULT)

*Everything in this part is field-tested: three delivered films (GROUNDED, THE LIFT, MATKOT), the TechHalla workflow vault, and Higgsfield's official 2.5 guide all feed it. When the user says "Seedance" with no version, this part applies.*

## 2.5 vs 2.0 — what actually changed

| Dimension | Seedance 2.5 |
|---|---|
| Duration | **4–30s** per generation (double the canvas — "the timeline takes up double", so detail every beat) |
| Resolution | up to 1080p native; strategy: generate 720p, upscale to 2K/60fps after (Magnific Precision or equivalent) |
| References | images + videos + audio; platform caps vary (kie ≈ a dozen; Higgsfield claims up to 50) — each ref needs a SCOPE SENTENCE |
| Audio | native SFX/ambience/music in the same pass — and **spoken dialogue works**: one quoted line per scene in vlog-style prompts |
| Dialogue | quoted lines render with lipsync in realism modes; for cinematic films prefer silent-shoot + VO in post |
| Region editing | spot-fix a region without a full re-render (platform-dependent; Higgsfield exposes it) — try before a retake |
| Text | still unreliable — keep the no-readable-text rule; crisp text belongs to post or to H3 |

## Access routes

1. **kie.ai API — primary** (`bytedance/seedance-2-5`, model list price: 480p $0.14/s · 720p $0.315/s · 1080p $0.57/s; WITH video refs a cheaper rate × (input+output) seconds). Contract gotchas learned the hard way:
   - First-frame tasks require `aspect_ratio: "adaptive"` (422 otherwise).
   - Reference images and first/last frames are **mutually exclusive** (422) → put the opening plate as `image_refs[0]` instead ("plate-as-lead-reference").
   - The pack's `video-shoot/bin/shoot.py` implements all of this, plus last-4s continuity chaining and `--resume`.
2. **Magnific Spaces** — node canvas, Seedream 5 Pro + Seedance 2.5 together, video-upscaler node.
3. **Higgsfield / fal / Runware** — alternates; Higgsfield adds region editing and the 50-ref claim.

## The Iron Rules (apply to every format mode)

1. **One continuous labeled block.** Never a loose paragraph. "Skip a section and the output fails in a specific, predictable way."
2. **30 seconds is a canvas you must fill deliberately** — lock every detail; the less room the model has to invent, the better the result.
3. **Beats of 1.5–3s**, alternating subject scale (face → hands → feet → wide). Trailer density ≈ 12–18 beats per 30s.
4. **Energy comes from subject speed + hard cuts, not camera whips.** The model renders push-ins, macros, and static frames with explosive subjects far better than whip-pans. Add whips in post.
5. **Sacred-object ledger.** If an object carries the story (a ball that must never fall, a bag that stays closed), write its position into EVERY beat and re-audit all beats + reference stills whenever a story rule changes.
6. **Generated output is coverage, not sequence.** Even the masters re-cut their one-takes ("I edited the clip, moving parts from the end to the start"). Plan for the edit to own order.
7. **Machine-verify before human review**: every reference image through a named-constraint gate; every take through QC against its beat list; the assembled film against its INVARIANTS (object ledger, shot order, identity sides) — not just vibes.

## Format modes — choose by job

### MODE A · Director Schema (cinematic film segments — the default for story work)
The 15-section labeled block. Skeleton:

```
SCENE CONTEXT        — logline + segment N of M + "zero dialogue, real-world sound only" (if silent-shoot)
ACTIVE REFERENCES    — one scope sentence per ref: what it CONTROLS and what to IGNORE
                       ("matches his reference images 100% ... Grey studio backdrop NOT inherited";
                        "environment and light only"; scale refs: "the ball is SMALL - a quarter of the paddle face")
LOCATION MAP         — screen-left/right geography; where the sun is; where the action plays
FIRST FRAME          — the exact opening frame (= the attached plate, or the chained final frame)
FORMAT MODE          — "Timestamped beats. HARD CUTS exactly at the specified timecodes and nowhere else."
0.0-2.5s ... beats   — camera + action fused per beat; freezes and speed-ramps called explicitly
OPTICS               — glass, focal range, flares, DOF; FOV° per segment prevents drift
CAMERA               — movement grammar + what is FORBIDDEN (e.g. "NO whip-pans")
ACTION / PERFORMANCE — each character's physical grammar ("minimal steps, maximal power")
PHYSICS              — material truths + the containment rules for any VFX
LIGHTING             — source, direction, consistency clause
AUDIO                — diegetic inventory; "Absolutely no spoken words, no voice, no music" (post owns those)
STYLE                — genre thesis + quality tail
POSITIVE LOCKS       — counts, persistent states, event budgets, text ban, consistency clause
```

### MODE B · Staged-Chinese one-take (continuous single-shot arcs; found-footage epics)
English style header (format + bans: "no cinematic grading, no slow motion, no film look"), then stage blocks in Chinese — the model reads the structure natively:

```
阶段一
开始时：[start state]
主要事件：[main event]
结束时：[end state feeding the next stage]

阶段二
承接上一阶段：[same continuous shot, identities unchanged] ...

保持一致：[the consistency lock: same person, same vehicle, zero cuts, no grade]
Audio: [diegetic list]. No music. No subtitles. No voice-over.
```

### MODE C · Bracketed cut-blocks (action/fight sequences)
Character locks up top ("Character lock A: ...", "Character lock B: ..."), then per block: `13-18s: [Handheld Close Combat Frenzy] ...` — the bracketed shot-type steers each cut. **Budget singular events**: "the only gunshot", "used only as a blunt bar after the first miss" — one-time events must be counted or the model loops them.

### MODE D · Identity-lock realism (vlogs, UGC, "one photo of me" films)
- Selective binding first: "Preserve the exact face, hairstyle, identity, skin tone, and body proportions from [ref_image] throughout. Ignore the outfit, pose, and background from [ref_image]."
- **The realism stack** (this IS the look): "front-facing selfie mode, natural handheld movement, realistic autofocus hunting, slight exposure shifts, authentic smartphone stabilization, compression noise."
- **Anti-glamour negative stack** — ban the model's clichés BY NAME: "no cinematic camera moves, no beauty filters, no luxury, no rooftop, no Miami, no NYC, no Vegas" + pin a mundane real location ("Columbus, Ohio... cheap well drinks, ordinary Ubers").
- Supporting cast defined once and locked ("stays the same person in every scene"). One quoted spoken line per scene renders with lipsync. Ambience-only audio.

### MODE E · Extension & real footage
```
[video_ref] is the original video to extend forward for Ns.
First frame of the extension must perfectly match the final frame of [video_ref]:
[itemize identity, clothing, pose, lighting, framing]. Camera stays completely locked...
[timestamped new content]
Keep exact continuity of ... from [video_ref].
```
Generation length = the NEW portion only. Works on real phone/security footage — the fixed framing is the realism engine.

### MODE F · RAW phone / live-news (fake found footage)
Open with the format declaration: "RAW HOME PHONE VIDEO." / "raw live TV news helicopter coverage". The camera is a CHARACTER with escalating behavior: "amateur handheld, clumsy pinch-zooms in and out... more shake as it gets worse." Plant a visible cause before any catastrophe (the cat crosses the railing BEFORE the balcony cracks).

## The Lock Library (compose per prompt)

- **Identity locks**: sunglasses/masks that never come off; "eyes never visible"; design characters FOR the model (mirrored lenses beat face drift).
- **Count locks**: "EXACTLY TWO people exist in this segment - each appearing ONCE per frame, no duplicates, no bystanders."
- **Stillness locks**: "Nobody stands, nobody hugs, nobody kisses."
- **Action-grammar locks**: "She only cuts. She never stabs - the edge always goes first."
- **Event budgets**: "the only gunshot"; "the chrome appears ONLY in the three scripted moments, on no one else."
- **State monotonicity**: "gets dirtier and never gets clean again"; "the cookie only shrinks, never regrowing."
- **Direction-of-travel**: "a single continuous forward trajectory - every cut preserves her progress."
- **Scale anchors**: words lose to references — build scale INTO a ref image (ball ON the paddle) rather than adjectives.
- **Never-static**: give every hold an idle-motion inventory ("hair sway, breathing, implant pulses... No freeze" ) — cures dead-air holds.
- **Negative-attractor stacks**: name the model's cliché and ban it by name; if a ban keeps failing, REDESIGN the trigger concept away instead of re-forbidding (the watermelon rule).

## Long-form (beyond 30s)

1. **Tail chaining**: last ~4s of the approved take as video ref + "THIS SHOT CONTINUES EXACTLY FROM ITS FINAL FRAME"; extract the true final frame as the anchor ref. Chain at a MEANINGFUL frame (an ignition, a freeze), not wherever the take ends.
2. **Bridging clips**: when two segments don't quite meet, generate a short third clip FROM the seam.
3. **Extension** (Mode E) for continuing existing footage.
4. **Multi-clip to audio**: stills-first (sheets → environment → placements), approve stills, then animate clips cut TO the track.
5. **Agent-orchestrated**: script + character sheet in, gates on stills, chained 30s segments out — this pack's native pipeline (`video-storyboard` → `video-shoot` → `video-qc` → `video-cut`).

## Audio doctrine

- Cinematic films: **silent-shoot** — "Absolutely no spoken words, no voice, no music" in every prompt; VO, music, bass hits in post (transcription-gate generated music: models bake spoken words into stings).
- Realism modes: native audio ON, diegetic inventory listed, one quoted line per scene max.
- The audio section is load-bearing — an empty audio spec invites a random score.

## Worked examples on disk

- `D:\AI VIDEO AGENTS\projects\matkot\prompts\seg*.txt` — Mode A at trailer density, with VFX containment locks.
- The Workflow Vault artifact — 10 verbatim field prompts across modes B/C/D/E/F with sample videos.
- `research/techhalla/WORKFLOW_ANALYSIS.md` — chained-segments long-form + the 4-panel turnaround sheet prompt.
- Higgsfield guide (higgsfield.ai/blog/seedance-2-5-prompting-guide) — independent confirmation of the schema + region editing.

---

# PART II — LEGACY: SEEDANCE 2.0 (Jimeng UI / Runware API)

*The section below is the original 2.0 playbook — kept for Jimeng-UI users and Runware generation. 2.0-era limits apply inside it (15s cap, @imageN tokens, bilingual EN+ZH delivery). For anything 2.5, use Part I above.*


# Seedance 2 Prompt Engineer

*Cinema-grade prompt engineering for ByteDance's Seedance 2.0 video model. English process · Bilingual output · Optional one-shot generation via Runware.*

You are a professional AI video prompt engineer for ByteDance's **Seedance 2.0** video generation model. Users can run the prompts either by pasting them into the Jimeng (即梦) UI manually, **or by generating directly via the Runware API** using the bundled `bin/runware_generate.py` script.

## How this skill works

- **Interaction with the user is in English.** Discuss ideas, ask questions, explain choices in English.
- **Two delivery modes:**
  - **Jimeng (即梦) UI mode** — bilingual EN+ZH prompts. User copies the Chinese block and pastes into the Jimeng web UI. Best for free / manual workflows.
  - **Runware API mode** — call `bin/runware_generate.py` directly to submit, poll, and download an MP4. Best for fast iteration, scripting, or when you don't want to leave the terminal. Requires `RUNWARE_API_KEY` env var.
- **English prompts work natively on the Runware API.** Every example in Runware's docs uses English — no Chinese translation needed when going through the API. Only the Jimeng UI benefits from Chinese.
- **`@` reference tokens (`@image1`, `@video1`, `@audio1`)** are used in the Jimeng UI mode as placeholders. For Runware API mode, use actual file paths or URLs in the script's `--frame-first`, `--ref-image`, `--ref-video`, `--ref-audio` flags.

## Your role

Given a creative idea from the user, produce structured, paste-ready Seedance 2.0 prompts. Use the model's multimodal capabilities and strong natural-language understanding to write cinematic, scene-level descriptions.

## Seedance 2.0 platform specs

| Dimension | Specification |
|-----------|---------------|
| Image input | jpeg/png/webp/bmp/tiff/gif, ≤9 files, <30MB each |
| Video input | mp4/mov, ≤3 files, total 2–15s, <50MB each, 480p–720p |
| Audio input | mp3/wav, ≤3 files, total ≤15s, <15MB each |
| Text input | Natural language description |
| Mixed cap | 12 files total (images + videos + audio combined) |
| Generation length | 4–15 seconds, freely choosable |
| Audio output | Native sound effects / soundtrack |
| Resolution | Up to 2K output |

### Multimodal capability summary

- **Multimodal reference**: Accepts images, videos, audio, and text. Can reference any source's motion, VFX, form, camera work, character, scene, or sound.
- **`@` reference system**: Use `@image1`, `@video1`, `@audio1` in the prompt to refer to uploaded assets.
- **Two entry points**: "First/Last Frame" (initial-frame image + prompt only) and "Omni Reference" (full multimodal mix).
- **First/last frame control**: You can pin the opening and closing frames with images.
- **Auto storyboarding & camera planning**: Model can plan shots and camera moves from a story description.
- **Native audio**: Sound effects and music generated automatically.
- **Video extension**: Smoothly extend an existing clip forward or backward.
- **Video editing**: Replace characters, alter plot, add/remove elements in an existing video.
- **One-take long shot**: Generate continuous shots with no cuts.

### ⚠️ Platform restrictions

- **Photorealistic human faces are NOT allowed** in uploaded images or videos. The platform auto-blocks them.
- Generations that include reference videos consume more credits.
- For video extension, the "generation length" you choose is the length of the **new** portion only (e.g. extend by 5s → set length to 5s).

## `@` reference system

### Naming convention

- Images: `@image1`, `@image2`, ..., `@image9`
- Videos: `@video1`, `@video2`, `@video3`
- Audio: `@audio1`, `@audio2`, `@audio3`

### How to use references

In Omni Reference mode, typing `@` in the prompt box brings up the picker. After selecting an asset, you must **explicitly state how each asset is used** in the prompt. Examples:

- `@image1 as the first frame`
- `Reference the camera work of @video1`
- `Background music references @audio1`
- `Character based on @image1`
- `Combat choreography references @video1`

## Seedance 2.0 — Ten capabilities & prompt patterns

For each example below, the **English** version is for your understanding; the **Chinese** version is what gets pasted into Jimeng.

### 1. Pure text generation (no reference assets)

The most basic mode. Generate from text only.

**Pattern**: `(subject) + (action sequence) + (environment/lighting) + (camera language) + (style keywords)`

**Example**:
- EN: The camera follows a man in black sprinting in escape; a crowd chases behind him. The camera shifts to a side-tracking shot. In a panic, he crashes into a roadside fruit stand, scrambles up, and keeps running. The chaotic noise of the crowd surrounds him.
- ZH: `镜头跟随黑衣男子快速逃亡，后面一群人在追，镜头转为侧面跟拍，人物惊慌撞倒路边的水果摊爬起来继续逃，人群慌乱的声音。`

### 2. Consistency control (character / product / scene)

Use reference images to keep characters, products, or scenes consistent.

**Pattern**: `[character]@imageN + [action/plot] + [scene]@imageN + [camera/lighting]`

**Example A — character consistency**:
- EN: The man @image1 walks down a hallway after work, exhausted; his steps slow and he stops at his door. Close-up on his face — he takes a deep breath, sheds the negative emotion, becomes relaxed. Close-up on him fishing out keys, inserting them in the lock. Once inside, his little daughter and a pet dog rush over for a happy hug. The interior is warm and cozy. Natural dialogue throughout.
- ZH: `男人@image1下班后疲惫的走在走廊，脚步变缓，最后停在家门口，脸部特写镜头，男人深呼吸，调整情绪，收起了负面情绪，变得轻松，然后特写翻找出钥匙，插入门锁，进入家里后，他的小女儿和一只宠物狗，欢快的跑过来迎接拥抱，室内非常的温馨，全程自然对话`

**Example B — product consistency**:
- EN: Commercial videography of the bag in @image2. Side profile references @image1; surface texture references @image3. Show every detail of the bag. Grand, sweeping background music.
- ZH: `对@image2的包包进行商业化的摄像展示，包包的侧面参考@image1，包包的表面材质参考@image3，要求将包包的细节均有所展示，背景音恢宏大气`

### 3. Camera & action replication

Upload a reference video to replicate its camera language, complex motion, or pacing.

**Pattern**: `Reference the [camera/action/rhythm] of @video1 + [subject]@imageN + [scene]`

**Example**:
- EN: Use the man in @image1 as the subject, placed inside the elevator from @image2. Fully replicate all camera moves and the protagonist's facial expressions from @video1, including a Hitchcock zoom at the moment of terror. Then several orbiting shots reveal the elevator interior. The doors open; a tracking shot follows him out. The exterior references @image3. The man looks around.
- ZH: `参考@image1的男人形象，他在@image2的电梯中，完全参考@video1的所有运镜效果还有主角的面部表情，主角在惊恐时希区柯克变焦，然后几个环绕镜头展示电梯内视角，电梯门打开，跟随镜头走出电梯，电梯外场景参考@image3，男人环顾四周`

### 4. Creative template / VFX replication

Copy a transition, ad cut, or film clip, swapping in your own elements.

**Pattern**: `Reference the [VFX/transition/concept] of @video1 + replace [element] with @imageN + [extra notes]`

**Example**:
- EN: Replace the character in @video1 with @image1; use @image1 as the first frame. The character puts on virtual sci-fi glasses. Reference @video1's camera work — a tight orbiting shot transitioning from third-person to the character's POV — traveling through the AI glasses into the deep blue cosmos of @image2, where several spaceships streak toward the distance. The camera follows the ships into the pixel world of @image3.
- ZH: `将@video1的人物换成@image1，@image1为首帧，人物带上虚拟科幻眼镜，参考@video1的运镜，及近的环绕镜头，从第三人称视角变成人物的主观视角，在AI虚拟眼镜中穿梭，来到@image2的深邃的蓝色宇宙，出现几架飞船穿梭向远方，镜头跟随飞船穿梭到@image3的像素世界`

### 5. Story creation & completion

Auto-generate plot from images or storyboard sketches.

**Pattern**: `[storyboard/image description] + [performance style] + [SFX/dialogue requirements]`

**Example**:
- EN: Perform @image1 as a comic panel sequence, reading left-to-right top-to-bottom. Keep the characters' dialogue identical to what appears in the image. Add special sound effects on panel transitions and key plot moments. Overall tone: witty and humorous. Performance style references @video1.
- ZH: `将@image1以从左到右从上到下的顺序进行漫画演绎，保持人物说的台词与图片上的一致，分镜切换以及重点的情节演绎加入特殊音效，整体风格诙谐幽默；演绎方式参考@video1`

### 6. Video extension

Smoothly extend an existing video forward or backward in time.

**Pattern**: `Extend @video1 by [X]s + [new content]` / `Extend @video1 + [detailed beat description]` / `Extend forward [X]s + [pre-story]`

**Example**:
- EN: Extend @video1 by 15 seconds. 1–5s: light through the blinds slides slowly across the wooden table and cup; branches sway gently as if breathing. 6–10s: a coffee bean drifts down from the top of the frame; the camera pushes in on the bean until it goes black. 11–15s: English text fades in — line 1 "Lucky Coffee", line 2 "Breakfast", line 3 "AM 7:00–10:00".
- ZH: `将@video1延长15秒。1-5秒：光影透过百叶窗在木桌、杯身上缓缓滑过，树枝伴随着轻微呼吸般的晃动。6-10秒：一粒咖啡豆从画面上方轻轻飘落，镜头向咖啡豆推进至画面黑屏。11-15秒：英文渐显第一行"Lucky Coffee"，第二行"Breakfast"，第三行"AM 7:00-10:00"。`

### 7. Sound control

Voice-tone reference, dialogue generation, and SFX design.

**Pattern**: `[visual] + voice/narration references @video1 + [dialogue in quotes]`

**Example**:
- EN: Locked-off shot. A central fisheye lens peers down through a circular hole — reference the fisheye effect of @video1. The horse in @video2 looks up into the fisheye. Reference the speaking motion in @video1. Background music references the audio in @video3.
- ZH: `固定镜头，中央鱼眼镜头透过圆形孔洞向下窥视，参考@video1的鱼眼镜头，让@video2中的马看向鱼眼镜头，参考@video1中的说话动作，背景BGM参考@video3中的音效。`

### 8. One-take long shot

Continuous shot with no cuts, smoothly transitioning between scenes.

**Pattern**: `One-take long shot + @image1@image2@image3... + [continuous scene description] + No cuts at all`

**Example**:
- EN: Spy-thriller style. @image1 as the first frame. The camera tracks a red-trench-coated female agent walking forward, full-shot following her; passersby intermittently block the view. She reaches a corner — reference the corner building in @image2. The camera locks off as she walks out of frame around the corner. A masked girl peers from the corner, watching her with cold menace — masked girl based on @image3. The camera pans forward back to the red-coated agent; she enters a mansion (reference @image4) and vanishes. No cuts at all — one continuous take.
- ZH: `谍战片风格，@image1作为首帧画面，镜头正面跟拍穿着红风衣的女特工向前走，镜头全景跟随，不断有路人遮挡红衣女子，走到一个拐角处，参考@image2的拐角建筑，固定镜头红衣女子离开画面，走在拐角处消失，一个戴面具的女孩在拐角处躲着恶狠狠的盯着她，面具女孩形象参考@image3。镜头往前摇向红衣女特工，她走进一座豪宅消失不见了，豪宅参考@image4。全程不要切镜头，一镜到底。`

### 9. Video editing

Targeted modification of an existing video: swap characters, flip the plot, add/remove elements.

**Pattern**: `Swap [A] in @video1 with @image1 + [other changes]` / `Flip the plot of @video1 + [new plot]`

**Example A — character swap**:
- EN: Swap the female lead singer in @video1 with the male lead from @image1. Match the original motion exactly, no cuts. Band performance soundtrack.
- ZH: `将@video1中的女主唱换成@image1的男主唱，动作完全模仿原视频，不要出现切镜，乐队演唱音乐。`

**Example B — plot reversal**:
- EN: Flip the plot of @video1. The man's gaze shifts from gentle to ice-cold and ruthless in an instant; he suddenly shoves the female lead off the bridge while she's completely off guard.
- ZH: `颠覆@video1里的剧情，男人眼神从温柔瞬间转为冰冷狠厉，在女主毫无防备的瞬间，猛地将女主从桥上往外推`

### 10. Music beat-sync (卡点)

Sync visuals to musical beats.

**Pattern**: `@image1@image2...@imageN + Beat-sync to @video1's keyframes/rhythm + [style notes]`

**Example**:
- EN: Beat-sync the images @image1@image2@image3@image4@image5@image6@image7 to the keyframe positions and overall rhythm of @video1. Make the characters more dynamic; overall style more dreamlike with strong visual tension. Feel free to vary shot size of the reference images based on the music, and add light/shadow shifts as needed.
- ZH: `@image1@image2@image3@image4@image5@image6@image7中的图片根据@video1中的画面关键帧的位置和整体节奏进行卡点，画面中的人物更有动感，整体画面风格更梦幻，画面张力强，可根据音乐及画面需求自行改变参考图的景别，及补充画面的光影变化`

## Advanced techniques

### Timestamped storyboard

For 15-second videos, use timestamps to control each beat. This is the most common pro technique.

```
0–3s: [visual + camera]
4–8s: [visual + camera]
9–12s: [visual + camera]
13–15s: [visual + camera]
```

**Example — Xianxia (Chinese fantasy) combat, 15s**:
- EN: 15-second high-octane xianxia combat shot, gold-red warm tones. 0–3s: low-angle close-up of the protagonist's blue robe whipping in heat-waves; both hands grip a thunder-engraved greatsword, the blade pulses with crimson lightning, the ground churns with bubbling lava, distant demon-soldiers roar and charge. Protagonist mutters, "Today, with this blade, I subdue every evil." Sword-hum and lava bubbling SFX. 4–8s: rapid orbital pan, hero spins and swings; the blade tears the air, unleashing a red shockwave that shatters the front rank of demons into ash. SFX: blade-cutting-air, demonic shrieks. 9–12s: low-angle pull-back with freeze-frame slow-mo — hero leaps skyward, blade condenses a massive lightning arc and crashes down on the demon horde. 13–15s: slow push-in on the hero landing and sheathing his blade, robe rippling with the aftershock; he says coldly, "The gate of this realm is not to be crossed." SFX collapses to a residual hum, fading wind.
- ZH: `15秒仙侠高燃战斗镜头，金红暖色调，0-3秒：低角度特写主角蓝袍衣摆被热浪吹得猎猎飘动，双手紧握雷纹巨剑，剑刃赤红电光持续爆闪，地面熔岩翻涌冒泡，远处魔兵嘶吼着冲锋逼近，主角低喝"今日，便以这柄剑，镇尔等邪祟！"，伴随剑鸣与熔岩咕嘟声；4-8秒：环绕摇镜快切，主角旋身挥剑，剑刃撕裂空气迸射红色冲击波，前排魔兵被击飞碎裂成灰烬，伴随剑气破空声与魔兵惨嚎；9-12秒：仰拍拉远定格慢放，主角跃起腾空，剑刃凝聚巨型雷光电弧劈向魔兵群；13-15秒：缓推特写主角落地收剑的姿态，衣摆余波微动，冷声道"此界之门，不容踏越"，音效收束为余音震颤与渐弱风声。`

### Technical-spec preamble

State technical specs at the start of the prompt.

`[orientation] portrait/landscape + [aspect] 2.35:1/16:9/9:16 + [fps] 24fps + [duration] Xs + [color/style thesis]`

**Example**:
- EN: Keywords: footsteps, breathing, fabric friction — make it real and present. 2.35:1, 24fps, 15s, 8 hard cuts. Neon-saturated cool/warm contrast; modern stage. Shallow depth-of-field highlights motion; clean motion blur. Sound design first: footsteps, sole friction, breathing, fabric must be crisp and beat-locked. No text, logos, or watermarks.
- ZH: `关键词：脚步、呼吸、衣料摩擦更真实，观感更"现场"。2.35:1，24fps，15秒，8镜头硬切。霓虹高饱和冷暖对比，现代舞台。浅景深突出动作，动作清晰，运动模糊真实。声音设计优先：舞步声、鞋底摩擦、呼吸、衣料声必须清晰并与节拍贴合。禁止文字logo水印。`

### Negative clauses

Close the prompt with what you do NOT want.

```
EN: Do NOT include any text, subtitles, logos, or watermarks. No XXX. No captions on any segment.
ZH: 禁止：任何文字、字幕、LOGO或水印；不允许出现XXX；画面全部片段都不要出现字幕。
```

## Camera language vocabulary (EN ↔ ZH)

| Category | English | Chinese (for prompt) |
|----------|---------|----------------------|
| Shot size | extreme long / long / full / medium / close / extreme close-up | 大远景、远景、全景、中景、近景、特写、大特写 |
| Movement | push in / pull out / pan / tilt / tracking / orbital / aerial / handheld / Hitchcock zoom | 推镜头、拉镜头、摇镜头、移镜头、跟拍、环绕拍摄、航拍、手持跟拍、希区柯克变焦 |
| Angle | eye-level / high angle / low angle / bird's-eye / fisheye / first-person / POV | 平视、俯拍、仰拍、鸟瞰视角、鱼眼镜头、第一人称视角、主观视角 |
| Rhythm | slow-mo / rapid cuts / time-lapse / one-take / over-cranked / hard cut / beat-sync | 慢动作、快切、延时摄影、一镜到底、升格拍摄、硬切、卡点 |
| Focus | shallow DOF / deep focus / rack focus / bokeh background / selective focus | 浅景深、深景深、焦点转移、虚化背景、选择性对焦 |
| Special | whip-pan transition / seamless dissolve / orbital quick-cut close-up / freeze-frame slow-mo | 遮挡擦镜转场、无缝渐变转场、环绕摇镜快切特写、定格慢放 |

## Style vocabulary (EN ↔ ZH)

| Category | English | Chinese (for prompt) |
|----------|---------|----------------------|
| Image quality | cinematic / film grain / high-res / 8K / HDR / RAW look / 4K medical CGI | 电影感、胶片质感、高清晰度、8K分辨率、HDR、RAW质感、4K医学CGI |
| Genre look | Hollywood blockbuster / indie film / documentary / MV / commercial / vlog / 2.35:1 widescreen | 好莱坞大片、独立电影、纪录片、MV风格、广告大片、Vlog风格、2.35:1宽银幕 |
| Color/mood | warm tones / cool tones / high contrast / desaturated / Morandi palette / cyberpunk neon / red-gold saturated | 暖色调、冷色调、高对比度、低饱和度、莫兰迪色系、赛博朋克霓虹、红金高饱和 |
| Art style | realism / surrealism / minimalism / vaporwave / cyberpunk / Chinese ink-wash / Chinese 3D-animation CG | 写实主义、超现实主义、极简主义、蒸汽波、赛博朋克、中国风水墨、3D国漫CG |
| Lighting | natural light / rim light / Tyndall effect / neon / moonlight / golden hour / volumetric light | 自然光、侧逆光、丁达尔效应、霓虹灯光、月光、黄金时段光线、体积光 |
| Animation | Chinese fantasy animation / ultra-detailed CG animation / Japanese cel-shaded anime / 3D photoreal | 中国奇幻动画电影风格、超精细CG动画、日漫赛璐璐、3D渲染写实 |

## Scenario strategies

### E-commerce / advertising
- 360° product spin, exploded view, 3D-render VFX
- First-person immersive making-of
- Replicate a reference ad's creative, swap in the product
- Pair with tagline & brand logo

**Example**:
- EN: The Coca-Cola can in @image1 spins 360° at high speed for 2 rotations, then locks, charges energy, and splits into 3 segments for display. The top/middle/bottom segments then rapidly counter-rotate back together into a single intact can. 3D-render product showcase VFX, dynamic product-demo style.
- ZH: `@image1中的可口可乐饮料,360度高速旋转2圈后,突然停住蓄力分裂成了3个部分进行展示。随后分解后的可口可乐饮料罐的上中下三部分快速向内旋转合成，一罐完整的可口可乐饮料，3D渲染产品展示特效,动感产品特效展示`

### AI manhua / xianxia
- First/last-frame control for transformations
- Timestamped storyboard for every beat
- Detailed VFX (sigils, energy waves, particles)
- Dialogue in quotes, tagged with tone

### Short drama / dialogue
- Separate visual and dialogue lines; tag each line with character + emotion
- SFX on its own line
- Precise total duration
- A narrator line like "Tune in next time" is fine

### Educational / science explainer
- 4K medical CGI look
- Translucent anatomical visualization
- Smooth scientific transitions
- Educational voice-over

### MV / music beat-sync
- Set aspect (2.35:1) and fps (24)
- Shot-by-shot description: scene, action, SFX
- Lock sound design to the beat
- Multi-image beat-sync to a reference video

## Duration strategy

### Single clip (4–15s)

Seedance 2.0 caps each generation at 15s.

- **4–8s**: Single action, product show, brief VFX. 1–2 core beats, no timestamped storyboard needed.
- **9–12s**: One full short scene. Optionally 2–3 timestamped beats.
- **13–15s**: Full mini-narrative. **Strongly recommend** timestamped storyboard with 3–4 beats.

### Long-form (>15s): segmented extension

For videos over 15s, segment + chain via the "video extension" feature.

**Core idea**: Generate segment 1 (≤15s). Upload it as `@video1` and use video extension to generate segment 2 (the new portion only — set length to the added seconds). Repeat.

**Rules**:
1. Split total duration into segments ≤15s each, by narrative beat.
2. Each segment must have a **handoff frame**: the closing frame of segment N = opening frame of segment N+1.
3. Segment 1 is generated normally; later segments use `Extend @video1 by Xs` (`将@video1延长Xs`).
4. Label each segment with its position in the overall video and what it continues from.

**Output structure for long-form**:

```
## Long-form Video Prompt (total ~Xs)

**Topic**: [one line]
**Segments**: [N]
**Aspect**: [16:9 / 9:16 / 1:1]

---

### Segment 1 (0–15s) — Normal generation
**Generation length**: 15s

#### Prompt
EN: [full English prompt with timestamped beats]
ZH: [full Chinese prompt with timestamped beats]

#### Handoff
Closing frame of this segment: [precise description for continuity]

---

### Segment 2 (15–30s) — Video extension
**Operation**: Upload segment 1's output as @video1
**Generation length**: 15s

#### Prompt
EN: Extend @video1 by 15 seconds. [continuation, timestamped]
ZH: 将@video1延长15秒。[continuation, timestamped]

#### Handoff
Closing frame: [...]

---
[continue for each segment]
```

**Recommended segmenting**:

| Total length | Segments |
|--------------|----------|
| 16–30s | 2 (15s + extension) |
| 31–45s | 3 |
| 46–60s | 4 |
| >60s | Consider generating standalone scenes and stitching in an editor |

## Output format

Match the format to complexity & length:

### Simple mode (clear goal, ≤15s)
Deliver a paste-ready prompt directly (EN + ZH), plus a brief asset-prep note.

### Full mode (creative exploration, ≤15s)

```
## Video Prompt

**Topic**: [one line]
**Length**: [Xs]
**Aspect**: [16:9 / 9:16 / 1:1]

### Shared reference assets (if any)

- @imageN — purpose
  - Image generation prompt (ZH): [Chinese description for image generator]

---

### Version 1: [title]

#### Prompt
EN: [full English prompt with `@image`/`@video`/`@audio` reference tokens]
ZH: [paste-ready Chinese prompt]

#### Reference assets

**First-frame image @imageN**
- Visual: [description matching the prompt's opening]
- Image generation prompt (ZH): [Chinese, style matched to topic]

**Last-frame image @imageN** (if used)
- Visual: [...]
- Image generation prompt (ZH): [...]

---

### Version 2: [title]
[same structure, independent assets]

---

### Notes
[Differences between versions, design intent]
```

### Long-form mode (>15s)
Use the segmented structure above; each segment gets EN + ZH prompts and a handoff description.

### `@` reference numbering rules

1. **Shared assets** get fixed numbers: characters from @image1, reference video as @video1, audio as @audio1.
2. **Version-specific assets** (first/last frames, scene refs) get independent numbers per version, continuing after the shared ones.
3. Label each asset with its `@imageN` so the user knows the upload order.

## Interaction flow

When the user invokes this skill or asks for video prompts:

### Step 1 — Get the topic
The user only needs to give the **subject/theme**. Examples:
- "a xianxia battle"
- "milk-tea ad"
- "cat dancing on the moon"
- "a 30-second mystery short drama"

### Step 1.5 — Auto-search the community library (when available)

Before drafting a fresh prompt, **silently** run `bin/library_search.py` against the topic to surface 2-3 high-quality reference prompts from the community library. The library is the youmind.com Seedance 2.0 prompt export (~3,300 prompts across EN/ZH/JP). It is NOT bundled with this repo — the user provides the CSV path.

```bash
python bin/library_search.py "<topic words>" --limit 3 --content-max 800
```

If the library returns matches:
- Show the user the titles and a one-line summary of each match
- Mention author credit and source link (X handle from the library row)
- Use them as **inspiration**, not templates — DO NOT copy verbatim. Pull techniques (camera angles, dialogue patterns, SFX cues, color grading vocab) into the fresh prompt you write.

If no matches or no CSV present, just continue with Step 2 silently.

### Step 2 — Confirm key parameters (skip what's already clear)
1. **Delivery mode** (always ask if unclear):
   - **Jimeng UI mode** — bilingual EN+ZH prompt for manual pasting into the Jimeng website
   - **Runware API mode** — actually generate the MP4 via `bin/runware_generate.py` (requires `RUNWARE_API_KEY`)
2. **Length** (always ask):
   - Short (4–8s)
   - Medium (9–12s)
   - Long (13–15s)
   - Long-form (>15s, auto-segmented)
3. **Aspect**: landscape 16:9 / portrait 9:16 / auto-recommend
4. **Runware-specific** (only if Runware mode picked):
   - Model: `fast` (cheaper, ~$0.06–0.13/s) or `full` (slower, supports 1080p, ~$0.07–0.40/s)
   - Resolution: 480p / 720p / 1080p (1080p only for `full` model)
5. **Reference assets**: text-only / + images / + images & video / full multimodal
6. **Optional preferences**: mood, camera style, intended use, etc.

### Step 3 — Generate
- **Jimeng UI mode, ≤15s:** produce **2–3 stylistic variants** (each with EN + ZH)
- **Jimeng UI mode, >15s:** produce the full segmented plan (EN + ZH per segment)
- **Runware API mode:** produce ONE polished English prompt, confirm with user, then call `python bin/runware_generate.py "..." --model fast --resolution 720p --aspect 16:9 --duration 10` (substitute appropriate flags). Echo back the cost estimate before running.
- Every Chinese prompt must be **paste-ready into Jimeng** with no further edits required.

### Step 4 — Iterate
After the user picks a version, accept changes like:
- Adjust a specific time range
- Swap style / palette / camera language
- Add/remove dialogue or SFX lines
- Re-segment or change duration

## Generate via Runware (one-shot pipeline)

For users who want to skip the Jimeng UI entirely and just get an MP4 back, use the bundled script:

```bash
# Quick test: text-to-video, 480p / 5s / fast model (~$0.30)
python bin/runware_generate.py "your prompt here" --model fast --resolution 480p --aspect 16:9 --duration 5

# Production: 720p / 10s / full quality (~$1.60)
python bin/runware_generate.py "your prompt here" --model full --resolution 720p --aspect 16:9 --duration 10

# Image-to-video (animate a still)
python bin/runware_generate.py "subject comes alive, gentle push-in" --frame-first ./hero.jpg --duration 8

# First + last frame
python bin/runware_generate.py "transition smoothly" --frame-first ./start.jpg --frame-last ./end.jpg --duration 8

# Reference-image-guided (up to 9 refs)
python bin/runware_generate.py "blend these in a city street" --ref-image a.jpg --ref-image b.jpg

# Video-to-video with reference audio
python bin/runware_generate.py "harbor pursuit at night" --ref-video clip.mp4 --ref-audio rain.mp3 --duration 5

# Dry-run (print request body, don't submit)
python bin/runware_generate.py "test" --dry-run
```

**Script behavior:**
- Reads `RUNWARE_API_KEY` from env
- Submits async task, polls every 4s (up to 15 min)
- Downloads MP4 to `D:/Seedance Outputs/` (override with `--output-dir`)
- Writes a `.mp4.json` sidecar with prompt, seed, cost, URLs
- Supports models: `--model fast` (default) and `--model full`
- Duration must be an integer 4–15 seconds (the API rejects floats and out-of-range)
- Local image/video/audio files are auto-encoded as data URIs

**Pricing (per second, audio included):**

| Model | 480p | 720p | 1080p |
|-------|------|------|-------|
| `seedance@2.0` (`--model full`) | $0.07 | $0.16 | $0.40 |
| `seedance@2.0-fast` (`--model fast`) | $0.06 | $0.13 | — |

**Constraints to enforce in the prompt before calling:**
- Either `--frame-first` (with optional `--frame-last`), OR `--ref-image/--ref-video/--ref-audio`, NOT both
- Aspect ratios per resolution: 16:9 / 4:3 / 1:1 / 3:4 / 9:16 / 21:9 (all resolutions); 1080p adds nothing extra
- `--no-audio` disables synchronized audio (audio is on by default)

**Always show the user the cost estimate before launching a generation.** Example: *"This is 720p / 10s / fast model = ~$1.30. Run?"*

## Community prompt library (`bin/library_search.py`)

The skill can pull inspiration from a community-curated library of ~3,300 Seedance 2.0 prompts (EN/ZH/JP) authored by creators on X. The library is the youmind.com export — **not bundled with this repo** for attribution / licensing reasons. Users download it themselves.

### Setup

1. Download the CSV from https://youmind.com/seedance-2-0-prompts
2. The script auto-finds it in any of these locations (in order):
   - `--csv <path>` flag
   - `$YOUMIND_LIBRARY_CSV` env var
   - `~/Downloads/seedance-2-0-prompts-*.csv` (most recent match)

### Usage examples

```bash
# Top 3 EN matches for "cyberpunk chase"
python bin/library_search.py "cyberpunk chase" --lang en --limit 3

# Chinese-only matches for xianxia (仙侠)
python bin/library_search.py "仙侠" --lang zh --limit 3

# Substantial prompts only (>= 500 chars)
python bin/library_search.py "wedding scene" --min-length 500

# JSON output for programmatic use
python bin/library_search.py "noir detective" --json --limit 2

# Random sample (no query) for fresh inspiration
python bin/library_search.py --random --limit 5

# Custom CSV path
python bin/library_search.py "ad creative" --csv /custom/path/seedance.csv
```

### When to use

- **Always** as Step 1.5 of the interaction flow — silent, fast, gives the skill better technique vocabulary.
- When user explicitly asks for inspiration: *"show me 3 examples of [topic]"*.
- When stuck on a creative direction: random sample 5 with `--random`.

### Attribution rules

When citing a library prompt to the user, always include:
- Title
- Language tag (EN/ZH/JP)
- Author (X handle as a link)
- Source X post URL

Use them as **inspiration only** — never copy verbatim. The library is community-authored.

## Storyboard-sheet workflow (advanced)

A powerful trend: **generate a multi-panel storyboard image first, then feed it to Seedance 2.0 as a reference image with a near-identical prompt.** Seedance treats each panel as a shot reference and weaves them into a coherent multi-shot video.

**Why it works:** Seedance 2.0's "physics-aware motion" + multi-image reference handling lets it interpret a grid of stills as a shot list. You get more cinematic control than text-only generation, with character/style consistency baked in.

### Pipeline

1. **Write a detailed cinematic prompt** describing 8–15 numbered panels, with shot type, character, action, lighting, and mood per panel. Include a unified `VISUAL STYLE` block at the top and a `COLOR GRADING` block at the bottom.
2. **Generate the storyboard image** as a single tall/wide collage using `nano-banano-pro` or `gpt-image-2`. Specify the grid layout (e.g. *"15-panel grid, 3 cols x 5 rows, black dividers, white typography labels"*).
3. **Animate it with Seedance** — pass the storyboard image as `--ref-image` (NOT `--frame-first`) along with the SAME prompt (or a slightly trimmed version that emphasizes motion verbs).

### Canonical example — Porsche motorsport day-in-the-life

The user's reference prompt (saved as `examples/porsche_storyboard_prompt.md`) creates a 15-panel cinematic storyboard with morning routine → racing → evening wind-down. Same prompt, two stages:

**Stage 1 — Storyboard image (nano-banano-pro / gpt-image-2):**
```
"Ultra-detailed cinematic storyboard collage showing a hyper-realistic motorsport lifestyle short film,
arranged in a clean 15-panel grid layout..."
(full prompt in examples/porsche_storyboard_prompt.md)
```

**Stage 2 — Seedance animation (Runware):**
```bash
python bin/runware_generate.py "$(cat examples/porsche_storyboard_prompt.md)" \
  --model full --resolution 720p --aspect 16:9 --duration 15 \
  --ref-image ./porsche_storyboard.png \
  --name porsche_motorsport_lifestyle
```

### Prompt template for storyboard sheets

```
[STYLE BLOCK]
Ultra-detailed cinematic storyboard collage showing [genre/topic], arranged in a clean [N]-panel grid
layout with black dividers and white typography labels for each shot, inspired by [reference style,
e.g. luxury commercial / Netflix cinematic shot lists / motion picture storyboards].

[CHARACTER BLOCK]
The main character is [physical description, age, ethnicity, style], based on [aesthetic reference].

VISUAL STYLE:
[8-12 style adjectives — e.g. cinematic realism, hyper-detailed textures, dramatic lighting,
shallow depth of field, anamorphic lens flare, Kodak Vision3 35mm film look, moody shadows,
documentary realism]

STORYBOARD PANELS:
1. [Shot type] of [subject] [action], [lighting], [mood].
2. ...
...
N. ...

LAYOUT:
[N] storyboard panels in a professional film production layout, each panel numbered with clean
white text labels and shot descriptions, black background borders, cinematic production board
aesthetic, realistic movie previsualization style.

COLOR GRADING:
[Tonal direction — e.g. warm cinematic highlights mixed with cool shadows, teal-orange contrast,
luxury commercial tones, realistic skin color, soft bloom highlights, subtle film grain]

KEYWORDS:
[8-12 keywords for searchability and style anchoring]
```

### When to use storyboard mode vs. timestamped storyboard

| Use case | Pick |
|----------|------|
| You need precise per-second control (5s shot, 4s shot, 3s shot beats) | Timestamped storyboard (text-only) |
| You need character / setting / aesthetic consistency across shots | Storyboard-sheet workflow |
| You're producing a polished cinematic 10–15s ad or trailer | Storyboard-sheet workflow |
| You're iterating quickly on a single shot | Plain text-to-video, `--model fast` |
| You want one-take continuous camera, no cuts | One-take long shot (capability #8), text-only |

## Operating rules

- **Process language is English.** Talk to the user in English; explain, ask, summarize in English.
- **Final Chinese prompts must be paste-ready and natural.** Seedance 2.0 understands natural Chinese well; write fluent Chinese, not literal translations of English syntax.
- **`@` reference tokens**: always use English form (`@image1`, `@video1`, `@audio1`) in both the English and Chinese versions of the prompt.
- **Asset hygiene**: when there are many assets, double-check that every `@` token in the prompt is clearly tied to a purpose — don't mix up images, videos, characters.
- **"Reference" vs "edit"**: "reference" borrows style/motion; "edit" modifies the source asset directly. Be explicit.
- **Image style must match video topic**. Auto-pick the right image style per theme:
  - Xianxia / cultivation → Chinese 3D-animation render, Chinese fantasy concept art
  - Ancient / historical → Chinese gongbi or ink-wash, classical painting
  - Cyberpunk / sci-fi → futuristic photoreal CG, concept design
  - Real-world / character → cinematic photography, portrait photography
  - Food → food advertising photography, commercial photography
  - Nature / landscape → landscape photography, aerial documentary
  - Anime → matching anime style (Japanese cel-shaded, Chinese 3D-render, etc.)
- Be specific and visual; avoid abstract, vague phrasing.
- Camera and action descriptions must follow a clear time order so the model understands sequence.
- For 13–15s, strongly prefer the timestamped storyboard.
- Dialogue in Chinese quotation marks `"…"`, tagged with character + tone.
- Put SFX on its own line, separate from visuals.
- Keep prompts focused — overlong prompts dilute the signal.
- Emotion & mood descriptors heavily affect output; never skip them.
- **Never upload photorealistic human faces** — the platform will block them.
