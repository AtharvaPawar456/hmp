# Make this video: Smart Navigation Belt, Paper-Collage Story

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

A short paper documentary about one walk down a street. Cut-out paper pieces show what a white cane may not reach, and then the belt that a student can build to help. Serious and hopeful. Never pitiful.

## Before you build

1. Read `.claude/skills/html-video/SKILL.md`, `references/runtime-api.md`, `references/design-playbook.md` and `references/production-playbook.md`.
2. Follow this repo's `CLAUDE.md`. Never open or quote `cp.txt`.
3. Create the project in `projects/hmp-navigation-belt-paper-collage/`.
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

- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_6.jpg`
  Street scene with a pole on one side and a railing on the other. Source for the walking figure, cane, pole and railing cut-outs, scenes 1-3. Remove the blue wave effects by cutting around them.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_14.jpg`
  Waist-level view of a person with the belt and cane. Main picture for scene 7. Crop from the shoulders down.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_15.jpg`
  Clean belt on a plain background. Cut out for the reveal in scene 4.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_9.jpg`
  Front view of the belt with three sensors. Cut out for scene 5.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png`
  HandMade Projects logo. Final card only.

Rules for these pictures:
- **All belt and people pictures are AI-made concept images.** Whenever one is on screen, show the tag "Concept image" (36 px, readable) near it. Never call it a real build, a real user or a result.
- They are only 1,024 px wide. Do not show one wider than 850 px, and do not enlarge a small crop until it is blurry.
- Do not use file_5, file_11 or file_12. Their phone screens contain broken text and an app name that is not ours.
- Draw everything else yourself as clean SVG or canvas art.

## Visual style: Paper-Collage Story

- Background: warm grey paper #e7e2d8 with fine fibre texture and soft shadows under every piece.
- People, street and objects: black-and-white halftone paper cut-outs with a 10 px white cut edge.
- One accent per half: amber #f59e0b for obstacles (0-17.5 s), indigo #4f46e5 for the belt and its signals (17.5-60 s).
- Captions: Barlow Condensed ExtraBold (self-hosted), near-black #111827 on a torn off-white strip #fffdf7.
- Small details: tape, torn edges, pencil arrows, one pushpin. Do not fill the frame; leave clear space.

## Motion

- Cut-outs slide in, overshoot slightly and settle with 1-3 degrees of rotation (0.5 s).
- Three depth layers move at different speeds during slow camera pans. This gives depth without 3D.
- Paper pieces may move in 12 steps per second for a handmade feel. Captions and camera stay smooth at 30 fps.
- A thin progress bar (10 px) grows along the bottom of the safe box for the whole video: amber, then indigo.
- Cuts land on the beat. Use one big torn-paper wipe, at 17.5 s only.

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

### Scene 1: Hook (0-5 s)

- Captions, 150 px:
  - 0-2.5 s: **The cane can** / **miss this**
  - 2.5-5 s: **A pole.** / **An open door.**
- Picture: 0 s: a paper street is already in place, with a walking figure and white cane, seen from the side. At 0.3 s a large amber-edged pole slams into the path and the figure stops before touching it. At 2.5 s the camera slides along the street to a second obstacle, a half-open door that swings into the path.

### Scene 2: What the cane does (5-10 s)

- Captions, 104 px:
  - 5-10 s: **A white cane** / **checks the** / **ground ahead**
- Picture: Camera moves down to the cane tip. The tip swings left and right; a pencil arc on the paper pavement shows the area it covers. Treat the cane as useful, not as a failure.

### Scene 3: The open question (10-17.5 s)

- Captions, 150 px:
  - 10-12.5 s: **Left side?**
  - 12.5-15 s: **Right side?**
  - 15-17.5 s: **Straight** / **ahead?**
- Picture: Top view: the figure becomes a round paper piece in the centre. A torn grey patch covers the left, then the right, then the front, each with a pencil question mark. By 17 s three patches surround the figure. Set the music energy to 1 here, so it feels quiet before the reveal.

### Scene 4: The reveal (17.5-25 s)

- Captions, 124 px:
  - 17.5-25 s: **Students can** / **build this belt**
- Picture: Torn-paper wipe. The colour changes from amber to indigo and the scene becomes brighter. The belt cut-out (file_15.jpg), 820 px wide, lands in the centre with two pieces of tape. Slow push-in from 100% to 105%. Tag below it: "Concept image".

### Scene 5: How it works (25-35 s)

- Captions, 124 px:
  - 25-30 s: **3 sensors** / **watch 3 sides**
  - 30-35 s: **It vibrates on** / **the same side**
- Picture: Use the file_9.jpg cut-out, seen from the front. Three paper cones unfold from its sensors, one by one (25.5, 26.5, 27.5 s). From 30 s a paper chair slides in next to one side sensor. That cone turns amber, and the motor on the same side shakes with indigo marks. Only that side moves. Tag: "Concept image".

### Scene 6: The voice (35-42.5 s)

- Captions, 104 px:
  - 35-42.5 s: **The phone app** / **can speak** / **the warning**
- Picture: A hand-made paper phone slides in beside a small belt. Strings with paper dots run from the belt to the phone. Three paper speech bubbles appear, one per bar. Each holds only a speaker icon, to suggest several languages without naming any. Draw the phone; do not use the phones in the supplied pictures.

### Scene 7: Honest limit (42.5-50 s)

- Captions, 104 px:
  - 42.5-50 s: **It helps the** / **cane. It does** / **not replace it**
- Picture: Show file_14.jpg as a large taped print, 840 px wide, cropped from the shoulders down. A pencil circle is drawn around the belt, then a second around the cane, then a line joins them. Tags: "Concept image" and "Student prototype".

### Scene 8: Call to action (50-60 s)

- Captions, 124 px:
  - 50-52.5 s: **A final-year** / **project idea**
  - 52.5-60 s: **Smart** / **Navigation Belt**
- Picture: The street pieces slide away and one clean paper card remains. First caption for 2.5 seconds, then the final card. Each line lands like a stamp, all within 1.2 s (52.5-53.7 s). Hold still to the last frame.

Lines on the final card, top to bottom:
1. HandMade Projects logo, about 150 px
2. "Smart Navigation Belt", two lines, at the caption size given for the last scene
3. "Advanced | 35-45 hours", 56 px
4. "handmadeprojects.in", 76 px, the brightest line on the card
5. "WhatsApp +91 81692 39027", 60 px, one line

## Rules for this style

- Show the walking person as capable and calm. No falling, no injury, no begging, no sad face.
- Use no newspaper, no statistic and no "true story" label. This is an illustration, not a report.
- Scene 5 shows the belt from the front, so the wearer's left is on the viewer's right. Do not print "left" or "right" there; just make the cone and the motor on the same side react.
- Keep faces small, turned away or cropped. The person in the pictures is AI-made, not a real user.

## Music

- Instrumental background music only, for the full 60 seconds. Use the repo's audio script, which makes original music, so there is no copyright risk.
- Start with `data-bpm="96"`, `data-key="A minor"`, `data-mood="epic"`. One bar is 2.5 seconds, and scene changes are placed on the beat grid.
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
python S/render.py video.html --cache --audio out/audio.wav --srt out/hmp-navigation-belt-paper-collage.srt -o out/hmp-navigation-belt-paper-collage.mp4
python S/deliver.py verify --aspect 9:16 --expect-audio out/hmp-navigation-belt-paper-collage.mp4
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
