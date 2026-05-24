# Athletic Woman — Healthy Workout Day (12-panel storyboard)

**Workflow:** storyboard-sheet → Seedance 2.0 animation.
**Key technique:** opens with a single dense style-and-mood sentence, then concise one-line panel descriptions. Closes with a global aesthetic block. Great for product/brand campaign work.

## Stage 1 — Generate the storyboard image

```
Cinematic fitness lifestyle storyboard collage featuring an athletic woman going through a complete
healthy workout day routine, modern luxury apartment and futuristic gym aesthetic, professional
sportswear campaign style, ultra realistic commercial photography, clean wellness branding, cool
blue-grey morning tones transitioning into energetic gym lighting and warm nighttime recovery
atmosphere, premium advertisement composition, realistic storytelling, smooth cinematic mood,
high-end fitness commercial aesthetic.

Panel 1:  waking up in a modern apartment bedroom with soft sunrise window light, casual comfortable
          sleepwear, calm morning mood
Panel 2:  washing face in a minimalist bathroom sink with realistic water splashes and mirror
          reflections
Panel 3:  cinematic kitchen product shot of protein shaker beside supplement container on modern
          countertop
Panel 4:  refrigerator POV shot grabbing bananas and healthy snacks, realistic kitchen lighting
Panel 5:  preparing for workout by putting on athletic leggings, sneakers, hoodie and headphones,
          sporty professional styling
Panel 6:  sitting at dining table sipping protein shake while checking workout plan on phone
Panel 7:  walking through apartment hallway carrying gym bag, cinematic tracking composition
Panel 8:  jogging through modern urban city streets during cloudy morning, energetic motion
          atmosphere
Panel 9:  entering futuristic gym with LED lighting and luxury fitness environment
Panel 10: intense but realistic workout montage with treadmill running, stretching and strength
          training
Panel 11: post workout recovery at home while calmly drinking shake in warm evening lighting
Panel 12: peacefully sleeping in cozy bedroom with soft ambient moonlight, emotional cinematic ending

Luxury sports commercial aesthetic, motivational fitness lifestyle, clean visuals, professional
athletic campaign style, ultra detailed realism, glossy highlights, cinematic depth of field, modern
wellness branding, 8k quality, no watermark, no text overlays.
```

## Stage 2 — Animate with Seedance 2.0

```bash
python bin/runware_generate.py "Cinematic fitness lifestyle short film of an athletic woman through a healthy workout day, following the reference storyboard panels in order: sunrise bedroom wake-up; minimalist bathroom face wash with water splashes; kitchen product shot of protein shaker; fridge POV grabbing healthy snacks; getting dressed in athletic leggings and hoodie; sipping shake while checking phone; tracking shot down hallway with gym bag; jogging through urban streets; entering futuristic gym; treadmill / stretching / strength training montage; warm evening recovery at home; peaceful moonlit sleep. Cool blue-grey morning transitioning to energetic gym lighting then warm nighttime tones. Premium sportswear campaign aesthetic, realistic commercial photography, shallow depth of field, glossy highlights. No watermark, no text overlays." \
  --model full \
  --resolution 720p \
  --aspect 9:16 \
  --duration 15 \
  --ref-image ./fitness_storyboard.png \
  --name fitness_lifestyle_day
```

**Estimated cost:** 720p × 15s × full = ~$2.40

## Why this prompt works

- **Single opening style sentence** (~50 words) sets the entire mood without fragmenting into a block-and-list format.
- **Tonal progression baked in**: *"cool blue-grey morning tones transitioning into energetic gym lighting and warm nighttime recovery atmosphere"* — this maps directly to panel order and gives Seedance a color-grading arc.
- **Closing aesthetic block** with `no watermark, no text overlays` doubles as a negative prompt.
- **9:16 aspect for social-first delivery** (Reels / TikTok / Stories).
