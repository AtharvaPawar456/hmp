# Make this video: Smart Navigation Belt, Four-Way Test

Create one finished YouTube Short about a student project: a wearable navigation belt for blind and visually impaired people. Work in the `ai-short-maker` repo and use its html-video skill. Everything you need is below.

## Requirements that must not change

| Item | Value |
|---|---|
| Shape | Vertical 9:16, 1080 x 1920 |
| Length | Exactly 60 seconds, 30 fps (1,800 frames) |
| Sound | Background music only. **No voiceover. No sound effects.** |
| Language | **English only**, on screen and in every file |
| Text | Large, high contrast, readable on a phone with the sound off |
| File | MP4, H.264 video and AAC audio, about -14 LUFS |

## Goal and audience

- Audience: engineering students in India choosing a final-year or major project.
- The viewer should understand the project in one minute, then visit handmadeprojects.in or send a WhatsApp message.

## The idea

One warning, four ways to give it: light, buzzer, voice and vibration. All four run side by side so viewers choose a favourite. Then the phone is switched off and the result changes. The ending is a surprise: the belt uses all four.

## Before you build

1. Read `.claude/skills/html-video/SKILL.md`, `references/runtime-api.md`, `references/design-playbook.md` and `references/production-playbook.md`.
2. Follow this repo's `CLAUDE.md`. Never open or quote `cp.txt`.
3. Create the project in `projects/hmp-navigation-belt-four-way-test/`.
4. Every frame must depend only on time (`Reel.seek`, `Reel.every`, `data-*` attributes). Use no timers, no live CSS animation, and a fixed seed for anything random.

## Facts you may use

Source: `C:\Users\Atharva Pawar\Documents\GitHub\hmp\templates\hidden\productinfo\hardware\77-smart-wearable-navigation-assistant-for-blind-people\index.html`. If it has moved, look for the same folder name under `templates\productinfo\hardware\`.

- It is a belt worn at the waist. Three ultrasonic sensors watch the front, left and right.
- The sensors are triggered one after another, so one does not hear another's echo.
- An Arduino Nano reads the sensors and finds the side of the obstacle.
- The vibration motor on that side runs. Faster or stronger pulses mean a closer obstacle.
- The belt also has lights and a buzzer.
- An ESP32 sends obstacle data to a mobile app, which can give voice guidance. The design supports several languages.
- Vibration alerts work without the phone, because they run on the belt itself.
- Vibration does not block hearing, which blind people rely on.
- It is a student prototype. It works alongside a white cane and does not replace a cane or a guide dog.
- It does not reliably detect holes or stairs going down.
- Level: Advanced. Build time: 35-45 hours. Suitable for a final-year or major project.
- General principle, not from the page: an ultrasonic sensor measures the time an echo takes to return. A longer time means a more distant object.

**Do not claim or show:** detection range, accuracy, battery life, price, awards, user numbers, test results, named languages, object recognition, GPS, a camera, or "makes walking safe". Do not show the belt detecting stairs, holes or anything overhead.

## Pictures

- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_9.jpg`
  Front view of the belt with lights, buzzer, sensors and motors visible. Use in scene 8, and as reference for your drawing.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_15.jpg`
  Clean belt on a plain background. Use on the final card only if there is room.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png`
  HandMade Projects logo. Final card only.

Rules for these pictures:
- **All belt and people pictures are AI-made concept images.** Whenever one is on screen, show the tag "Concept image" (36 px, readable) near it. Never call it a real build, a real user or a result.
- They are only 1,024 px wide. Do not show one wider than 850 px, and do not enlarge a small crop until it is blurry.
- Do not use file_5, file_11 or file_12. Their phone screens contain broken text and an app name that is not ours.
- Draw everything else yourself as clean SVG or canvas art.

## Visual style: Four-Way Test

- Background: deep navy #0b1020 with a soft glow behind the active panel.
- One colour per option, used everywhere for that option: A Light = yellow #facc15, B Buzzer = coral #fb7185, C Voice = sky #38bdf8, D Vibration = green #4ade80.
- Panels: rounded rectangles (radius 36 px) in #151c33 with a 5 px border in the option colour.
- Flat, clean vector drawing: the same top-view person, belt and chair in every panel, with the same size and position. Only the warning differs.
- Font: Barlow Condensed ExtraBold for captions, Barlow Condensed Bold for labels (self-hosted).

## Motion

- Grid: 2 x 2. Each panel is 410 x 420 px with a 30 px gap, placed from x = 80 to 930 and y = 570 to 1440.
- All panels share one clock. The chair approaches from the left in a 2-second loop, and all four warnings start at the same frame.
- To focus on an option, its panel grows to 850 x 870 px in 0.5 s while the others fade to 0 opacity behind it. Then it returns.
- Panels move with a light spring. Captions change with a fast upward slide (0.25 s).
- No screen shake and no full-screen flashing.

## Captions

- Use the exact caption words in the storyboard. " / " marks a line break; do not print it.
- Captions sit at the top of the safe box, between y = 200 and y = 540. Pictures stay below y = 560. On the final card, text may use the whole safe box.
- Safe box for all text: left 80, right 150, top 180, bottom 470. Usable area: x 80-930, y 180-1450.
- Storyboard sizes are targets. If a line does not fit, reduce it by up to 10% or change the line break. Never go below 90 px for a caption, 48 px for a label or 36 px for a tag.
- Use a line height of 1.0 for captions in Barlow Condensed and 1.1 in Kalam.
- Contrast between text and what is directly behind it: at least 7:1. If a picture is behind the text, add a solid strip.
- A caption appears fully within 0.4 s and stays still until it changes. Show one caption at a time.
- No Hindi, no emoji, no all-capitals sentences, no word-by-word karaoke highlighting.

## Storyboard

### Scene 1: Hook (0-4 s)

- Captions, 150 px:
  - 0-2 s: **Same warning** / **4 ways**
  - 2-4 s: **Which would** / **you pick?**
- Picture: All four panels are on screen from frame 0 and already moving. Labels inside each panel, 56 px: "A Light", "B Buzzer", "C Voice", "D Vibration". From 2 s the borders light up in order, one per half second.

### Scene 2: The job (4-10 s)

- Captions, 124 px:
  - 4-7 s: **Warn someone** / **who cannot see**
  - 7-10 s: **The chair is** / **on the left**
- Picture: The grid merges into one large panel, 850 x 870 px. Top view: person wearing the belt, walking forward (up the screen). A chair comes in from the left and the left sensor cone turns white. Small label: "wearer's left". At 9.5 s it splits into four panels again.

### Scene 3: Option A (10-16 s)

- Captions, 124 px:
  - 10-13 s: **A. Light**
  - 13-16 s: **But you have** / **to see it**
- Picture: Panel A grows. A yellow light on the belt switches on clearly. At 13 s the view darkens to show that the wearer does not get this information; only the light's outline remains. Use a slow change, not blinking.

### Scene 4: Option B (16-22 s)

- Captions, 124 px:
  - 16-19 s: **B. Buzzer** / **Urgent warning**
  - 19-22 s: **But ears are** / **busy outside**
- Picture: Panel B grows. Coral sound rings leave the belt. At 19 s grey sound marks from a car, a bell and people enter the panel and overlap the coral rings.

### Scene 5: Option C (22-28 s)

- Captions, 124 px:
  - 22-25 s: **C. Voice** / **Clear words**
  - 25-28 s: **But it needs** / **the phone app**
- Picture: Panel C grows. A drawn phone shows a speaker icon and a bubble with "Obstacle on left" (52 px). At 25 s a dashed sky-blue line between belt and phone becomes bright, showing that the voice depends on it.

### Scene 6: Option D (28-34 s)

- Captions, 124 px:
  - 28-31 s: **D. Vibration** / **You feel it**
  - 31-34 s: **On that side.** / **Ears stay free**
- Picture: Panel D grows. Green marks shake on the left of the belt only. As the chair gets closer, the pulses get faster. At 31 s the grey street-sound marks from option B return and do not touch the green marks.

### Scene 7: The harder test (34-42 s)

- Captions, 124 px:
  - 34-38 s: **Now switch** / **the phone off**
  - 38-42 s: **Alerts on the** / **belt still work**
- Picture: Back to the full grid, all running. At 36 s a power icon turns off on the phone in panel C. Panel C becomes grey and its bubble disappears. A, B and D continue without a break. From 38 s their borders brighten.

### Scene 8: The twist (42-50 s)

- Captions, 124 px:
  - 42-46 s: **This belt** / **uses all four**
  - 46-50 s: **Vibration shows** / **the side**
- Picture: The phone comes back on. All four panels shrink into coloured dots and fly onto one belt: file_9.jpg, 820 px wide, tag "Concept image". Pointer lines: yellow to the lights, coral to the buzzer, green to the motors, and sky blue to a small drawn phone beside the belt. From 46 s the green pointer is strongest and the motors pulse one at a time.

### Scene 9: Call to action (50-60 s)

- Captions, 124 px:
  - 50-53 s: **Which one did** / **you pick?**
  - 53-60 s: **Smart** / **Navigation Belt**
- Picture: First caption with the four letters A B C D in their colours and the line "Tell us in the comments" (60 px). At 53 s the final card replaces it. Everything is in place by 54 s and holds still to the last frame. Keep a small line on the card: "Works alongside a white cane" (48 px).

Lines on the final card, top to bottom:
1. HandMade Projects logo, about 150 px
2. "Smart Navigation Belt", two lines, at the caption size given for the last scene
3. "Advanced | 35-45 hours", 56 px
4. "handmadeprojects.in", 76 px, the brightest line on the card
5. "WhatsApp +91 81692 39027", 60 px, one line

## Rules for this style

- Do not show a winner badge, score, percentage or ranking. The comparison explains what each option is good for.
- Do not say that the lights show direction. The source page is not clear on this.
- No countdown timer and no quiz host.
- The remark about busy ears comes from the page's viva answer that vibration does not block hearing. Do not claim the buzzer fails.

## Music

- Instrumental background music only, for the full 60 seconds. Use the repo's audio script, which makes original music, so there is no copyright risk.
- Start with `data-bpm="120"`, `data-key="C major"`, `data-mood="playful"`. One bar is 2 seconds, and scene changes are placed on the beat grid.
- Use `data-energy` to shape it: 1 at the start, 2 from the explanation, 3 for the strongest moment, then 2 for the final card. End with a clean fade in the last 1.5 seconds.
- Do not add `data-hit` or any `data-sfx`. Scene changes can create sounds by default, so set `data-sfx="none"` on every scene and also build the audio with `--sfx-gain 0`.

## Steps and approval

1. Build the page. Write `facts.md` listing each on-screen line and the fact it comes from.
2. Run `check_layout.py video.html --shots out/review/` and fix every finding.
3. Make one still per caption and **look at each one at phone size (about 360 px wide)**. Fix anything you cannot read at once, any overlap, and any picture that does not match its caption.
4. Show me the stills on one contact sheet and **wait for my approval**.
5. After approval, render from the project folder (`S` is the skill's `scripts` folder; run Python as the repo README says):

```bash
python S/render.py video.html --manifest-only --manifest-out out/manifest.json
python S/audio.py --manifest out/manifest.json --sfx-gain 0 --lufs -14 -o out/audio.wav
python S/render.py video.html --cache --audio out/audio.wav --srt out/hmp-navigation-belt-four-way-test.srt -o out/hmp-navigation-belt-four-way-test.mp4
python S/deliver.py verify --aspect 9:16 --expect-audio out/hmp-navigation-belt-four-way-test.mp4
```

6. Write `out/youtube.txt` in English: a title under 100 characters, a 3-line description, handmadeprojects.in, the WhatsApp number, and hashtags including #Shorts. Add the project page link only if https://handmadeprojects.in/productinfo/hardware/77-smart-wearable-navigation-assistant-for-blind-people/ opens the project itself. If it redirects elsewhere, leave it out and tell me.

## Finished when

- [ ] The video is 1080 x 1920, 30 fps and exactly 60.0 seconds.
- [ ] The audio contains music and nothing else.
- [ ] All text is English, inside the safe box and readable on a phone.
- [ ] Every AI-made picture has its "Concept image" tag.
- [ ] The video says the belt works alongside a white cane.
- [ ] Left and right match in every scene.
- [ ] The final card stays still and readable to the last frame.
- [ ] You have told me about anything you changed or could not check.
