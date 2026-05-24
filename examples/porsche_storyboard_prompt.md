# Porsche Motorsport — Day in the Life (15-panel storyboard)

**Workflow:** storyboard-sheet → Seedance 2.0 animation.

## Stage 1 — Generate the storyboard image

Use this prompt with `nano-banano-pro`, `gpt-image-2`, or any text-to-image model that handles long detailed prompts. Render at portrait or landscape with grid-friendly aspect (3 cols × 5 rows works well).

```
Ultra-detailed cinematic storyboard collage showing a hyper-realistic motorsport lifestyle short film,
arranged in a clean 15-panel grid layout with black dividers and white typography labels for each shot,
inspired by luxury commercial storyboards and Netflix cinematic shot lists.

The main character is a rugged Asian man in his 30s-40s with sharp jawline, short styled black hair,
trimmed beard, tattooed neck and arms, masculine facial structure, realistic skin pores, calm confident
expression, based on modern luxury street-racing aesthetics.

VISUAL STYLE:
cinematic realism, hyper-detailed textures, dramatic lighting, Porsche Motorsport aesthetic, premium
commercial photography, shallow depth of field, anamorphic lens flare, Kodak Vision3 35mm film look,
moody shadows, dynamic contrast, realistic reflections, ultra-sharp details, documentary realism,
luxury lifestyle mood.

STORYBOARD PANELS:

1. Close-up high-angle shot of a black digital alarm clock showing "07:00" on a dark bedside table with
   books and car keys, cold blue morning lighting, minimal cinematic atmosphere.

2. Medium eye-level shot of the man lying in dark gray bedding wearing a white tank top, reaching out
   sleepily to turn off the alarm clock, soft morning shadows, cinematic bedroom lighting.

3. POV fridge shot from inside the refrigerator, the man with toothbrush in mouth opening the fridge
   door searching for food, cool fridge lighting mixed with warm apartment tones.

4. Medium side-angle breakfast scene, man eating eggs and toast while checking his smartphone beside a
   milk bottle, sunlight entering from floor-to-ceiling windows, modern luxury apartment kitchen.

5. Extreme close-up of the man putting on sunglasses and grabbing luxury car keys, tattooed hands
   visible, glossy reflections, high-end fashion commercial feel.

6. Medium interior car shot, man driving a black high-performance sports sedan through the city, motion
   blur outside windows, urban skyline reflections, wearing black racing jacket.

7. Extreme close-up of racing suit zipper being pulled upward, Porsche Motorsport style logos, PUMA
   branding, realistic fabric texture and stitching details.

8. Low-angle wide shot of a bright green Porsche 911 GT3 RS aggressively cornering on a professional
   racetrack, dramatic tire marks, speed sensation, cinematic motorsport photography.

9. Fast side tracking shot of the green Porsche speeding past the camera with intense motion blur and
   dynamic perspective distortion.

10. In-car close-up of the driver wearing a professional racing helmet, focused eyes, dramatic
    reflections moving across visor, intense racing atmosphere.

11. Aerial drone wide shot of the green Porsche racing down a giant racetrack straightaway surrounded
    by grandstands and track barriers, high-speed cinematic energy.

12. Medium following shot in the pit lane, the man in full racing suit carrying his helmet while
    walking confidently among crew members and mechanics, documentary-style realism.

13. Medium shot of the driver high-fiving a bearded team member in front of the garage area, authentic
    motorsport victory emotion, warm natural sunlight.

14. Wide cinematic interior night shot, man sitting alone on a dark leather sofa drinking beer while
    watching racing footage on television, moody warm lamp lighting, emotional contrast.

15. Extreme close-up of tattooed hand pressing the TV remote control, television shutting off, room
    falling into silence, emotional cinematic ending frame.

LAYOUT:
15 storyboard panels in a professional film production layout, each panel numbered with clean white
text labels and shot descriptions, black background borders, cinematic production board aesthetic,
realistic movie previsualization style.

COLOR GRADING:
warm cinematic highlights mixed with cool shadows, teal-orange contrast, luxury commercial tones,
realistic skin color, soft bloom highlights, subtle film grain.

KEYWORDS:
Cinematic, Hyper-realistic, Porsche Motorsport, Luxury lifestyle, Fast-paced editing, Moody lighting,
Documentary realism, Morning routine aesthetic, Racing culture, Emotional cinematic storytelling,
Netflix commercial style, Premium storyboard design, 8K ultra detail.
```

## Stage 2 — Animate with Seedance 2.0 via Runware

```bash
python bin/runware_generate.py "$(cat examples/porsche_storyboard_prompt.md | sed -n '/^Ultra-detailed/,/^Netflix commercial style/p')" \
  --model full \
  --resolution 720p \
  --aspect 16:9 \
  --duration 15 \
  --ref-image ./porsche_storyboard.png \
  --name porsche_motorsport_lifestyle
```

**Estimated cost:** 720p × 15s × full = ~$2.40

## Tips

- Render the storyboard image at high resolution (4K+) so panel details survive the downscale Seedance applies internally.
- If the result lacks shot variety, add explicit `cut to`, `match cut to`, or `quick cut sequence` phrases between panel descriptions in the Seedance prompt.
- For tighter character lock, also pass a separate character reference image: `--ref-image hero_portrait.jpg --ref-image storyboard.png`.
