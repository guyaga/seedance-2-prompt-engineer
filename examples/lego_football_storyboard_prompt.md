# LEGO World Cup Final — France vs England (12-panel storyboard)

**Workflow:** storyboard-sheet → Seedance 2.0 animation.
**Key technique:** explicit "do not change the storyboard order" instruction. Stops Seedance from improvising shots out of sequence.

## Stage 1 — Generate the storyboard image

```
Create a cinematic ultra-realistic LEGO football short film strictly following the 12-panel storyboard
sequence below. Do not add, remove, or change any scenes — follow the storyboard order and
descriptions exactly.

Style: Ultra cinematic LEGO realism, photorealistic LEGO textures, dramatic night stadium lighting,
wet reflective grass, shallow depth of field, strong cinematic bokeh, volumetric god rays, FIFA
broadcast energy mixed with Hollywood sports movie emotion.

France vs England rivalry, France team wearing blue jerseys, England team wearing white jerseys.

Storyboard sequence to be followed strictly:

1.  Epic aerial night shot of massive LEGO World Cup stadium with fireworks exploding.
2.  LEGO fans cheering wildly with France and England flags waving and golden confetti falling.
3.  Dramatic low-angle players walking out of smoky tunnel into the pitch.
4.  Intense close-up face of French captain wearing blue jersey with dramatic rim lighting.
5.  Tense face-to-face stare-down between French captain (blue jersey) and English captain (white jersey).
6.  Fast-paced low tracking shot of English player dribbling the ball on wet reflective grass wearing
    white jersey.
7.  Extreme macro close-up of LEGO foot perfectly controlling the ball with water droplets splashing.
8.  Powerful shot of French striker running and shooting the ball towards goal in blue jersey.
9.  Dramatic slow-motion goal camera angle from behind the net — ball hitting the back of the net,
    goalkeeper diving late.
10. Explosive team celebration — French players in blue jerseys jumping, hugging, golden confetti
    raining heavily.
11. Emotional slow cinematic shot of sad English captain standing alone in white jersey as confetti
    falls around him.
12. Final heroic low-angle shot of victorious French team lifting the World Cup trophy under fireworks
    and cheering crowd.

Camera style: Dynamic Hollywood sports cinematography — use low angles, smooth tracking shots,
dramatic slow motion where appropriate, emotional close-ups, and sweeping movements. Maintain
consistent photorealistic LEGO style throughout.

Additional requirements: Wet reflective grass in all pitch shots, strong volumetric lighting,
beautiful bokeh, high detail, emotional storytelling, masterpiece quality, cinematic color grading.
```

## Stage 2 — Animate with Seedance 2.0

```bash
python bin/runware_generate.py "Cinematic ultra-realistic LEGO football short film. France in blue, England in white. Wet reflective grass, dramatic night stadium lighting, fireworks, golden confetti, FIFA broadcast energy mixed with Hollywood sports movie emotion. Follow the panels of the reference storyboard image in order: aerial stadium fireworks; fans waving flags; players exiting smoky tunnel; close-up French captain rim-lit; captains stare-down; English dribbler on wet grass; macro of LEGO foot on ball with water droplets; French striker shooting; slow-mo goal from behind the net, keeper diving late; French team celebration with confetti rain; sad English captain alone in confetti; victorious French team lifting the World Cup under fireworks. Photorealistic LEGO textures, shallow depth of field, volumetric god rays, smooth tracking, dramatic slow motion where appropriate." \
  --model full \
  --resolution 720p \
  --aspect 16:9 \
  --duration 15 \
  --ref-image ./lego_football_storyboard.png \
  --name lego_world_cup_final
```

**Estimated cost:** 720p × 15s × full = ~$2.40

## Why this prompt works

- **"strictly following ... do not add, remove, or change"** prevents Seedance from skipping or merging panels.
- **Color-coded team identification** (France=blue, England=white) repeated multiple times locks in costume colors.
- **Camera-style block at the end** consolidates the cinematography direction so it's not lost in the panel descriptions.
- **"Additional requirements"** block acts as a global override for things that should apply to every shot (wet grass, lighting, bokeh).
