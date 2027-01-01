# Make this video: Smart Navigation Belt, Marker-Board Lesson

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

A bright pen draws the whole idea on a dark board, one line at a time. It should feel like the clearest two minutes of a good class, cut to one minute. By the end, the viewer understands how a belt can "see" with sound.

## Before you build

1. Read `.claude/skills/html-video/SKILL.md`, `references/runtime-api.md`, `references/design-playbook.md` and `references/production-playbook.md`.
2. Follow this repo's `CLAUDE.md`. Never open or quote `cp.txt`.
3. Create the project in `projects/hmp-navigation-belt-marker-board/`.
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

- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_15.jpg`
  Belt with open case. Trace its simple outline for your drawing in scene 1. Show the picture itself only in scene 7.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_77_Smart Wearable Navigation Assistant For Blind People\file_7.jpg`
  Belt seen from the front with three sensors. Reference only, for where the left, front and right sensors sit. Do not show it.
- `C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png`
  HandMade Projects logo. Final card only.

Rules for these pictures:
- **All belt and people pictures are AI-made concept images.** Whenever one is on screen, show the tag "Concept image" (36 px, readable) near it. Never call it a real build, a real user or a result.
- They are only 1,024 px wide. Do not show one wider than 850 px, and do not enlarge a small crop until it is blurry.
- Do not use file_5, file_11 or file_12. Their phone screens contain broken text and an app name that is not ours.
- Draw everything else yourself as clean SVG or canvas art.

## Visual style: Marker-Board Lesson

- Board: #10141c, with very faint chalk dust. No wood frame, no classroom.
- Chalk colours with fixed meanings: white #f8fafc = objects and captions; yellow #fde047 = key words; cyan #22d3ee = sound waves and data; green #4ade80 = vibration and "it works"; red #f87171 = obstacle.
- Drawing font for labels and captions: Kalam Bold (self-hosted). Use Barlow Condensed Bold for the final card only.
- Lines 7-9 px thick, slightly uneven, rounded ends. Simple shapes a teacher could draw. No clip-art.

## Motion

- Everything is drawn by a stroke animation (stroke-dashoffset or a path mask) led by a small glowing pen tip. Do not draw a hand.
- Captions are the exception: each line is revealed left to right in 0.4 seconds, so it can be read at once.
- After a drawing is finished it stays still, except for sound waves and vibration marks, which keep moving.
- The same belt drawing stays on the board and gains new parts. Move the camera over one large board instead of redrawing it.
- Change of scene: the board slides, or an eraser sweep clears it in 0.4 seconds.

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

### Scene 1: Hook (0-3 s)

- Captions, 140 px:
  - 0-3 s: **How can a** / **belt see?**
- Picture: The caption is fully visible at 0.5 s. Below it, the pen draws a waist belt with two round sensor "eyes" in one continuous line (0.2-2.0 s). At 2.2 s the eyes blink once and a yellow question mark pops beside them.

### Scene 2: Sound goes out and comes back (3-12 s)

- Captions, 104 px:
  - 3-7.5 s: **It sends out** / **sound**
  - 7.5-12 s: **The echo** / **comes back**
- Picture: Zoom to one sensor on the left. Three cyan arcs travel right (3.5-7 s) and reach a red chair, which is drawn as they arrive. From 7.5 s the arcs bounce and return as dashed cyan arcs. Label the sensor "ultrasonic sensor", 48 px.

### Scene 3: Echo time shows distance (12-21 s)

- Captions, 104 px:
  - 12-16.5 s: **Quick echo =** / **close object**
  - 16.5-21 s: **Slow echo =** / **far object**
- Picture: Two rows, one above the other. Top row (from 12 s): sensor and a nearby chair; the wave returns fast and repeats. Bottom row (from 16.5 s): same sensor with the chair far away; the wave takes clearly longer. Both rows run together from 18 s so the difference is obvious. No numbers.

### Scene 4: Three directions (21-30 s)

- Captions, 104 px:
  - 21-25.5 s: **3 sensors watch** / **3 sides**
  - 25.5-30 s: **They fire** / **one by one**
- Picture: Top view: a simple circle for the person, the belt around it, and three cyan cones labelled "left", "front", "right" (60 px). From 25.5 s only one cone lights at a time: left, front, right, repeating every 1.5 s. A small yellow note appears: "so echoes do not mix" (52 px).

### Scene 5: From obstacle to touch (30-39 s)

- Captions, 104 px:
  - 30-34.5 s: **Arduino Nano** / **finds the side**
  - 34.5-39 s: **That side** / **vibrates**
- Picture: Same top view. A red chair is drawn on the left. The left cone turns red and a cyan dot runs to a small box labelled "Arduino Nano" (30-34 s). From 34.5 s a green dot runs back to the left of the belt and green vibration marks shake there. Right and front stay quiet.

### Scene 6: Distance and voice (39-48 s)

- Captions, 104 px:
  - 39-43.5 s: **Faster pulses** / **= closer**
  - 43.5-48 s: **The phone app** / **can speak too**
- Picture: The chair slides toward the belt while the green pulses speed up: slow, medium, fast (39-43 s). From 43.5 s a second box, "ESP32", is drawn and sends cyan waves to a hand-drawn phone. The phone shows a speaker icon and one speech bubble with the word "Left".

### Scene 7: Honest limit (48-54 s)

- Captions, 96 px:
  - 48-54 s: **Use it with** / **a white cane,** / **not instead**
- Picture: Show file_15.jpg as a picture taped to the board, 800 px wide, with the tag "Concept image" below it. The pen draws a simple white cane beside the picture and a green plus sign between them.

### Scene 8: Call to action (54-60 s)

- Captions, 104 px:
  - 54-60 s: **Smart** / **Navigation Belt**
- Picture: The board wipes clean. The final card appears within 0.6 s and holds still to the last frame. The pen underlines the website once (55-56 s).

Lines on the final card, top to bottom:
1. HandMade Projects logo, about 150 px
2. "Smart Navigation Belt", two lines, at the caption size given for the last scene
3. "Advanced | 35-45 hours", 56 px
4. "handmadeprojects.in", 76 px, the brightest line on the card
5. "WhatsApp +91 81692 39027", 60 px, one line

## Rules for this style

- Draw left and right from the wearer's point of view, and keep the same view in every top-view scene. Write a small "wearer's left" label once, in scene 4.
- Do not copy the look or name of any teaching channel or brand.
- Scene 3 is a simple picture of the principle. Do not show times, distances or a formula.

## Music

- Instrumental background music only, for the full 60 seconds. Use the repo's audio script, which makes original music, so there is no copyright risk.
- Start with `data-bpm="80"`, `data-key="D major"`, `data-mood="calm"`. One bar is 3 seconds, and scene changes are placed on the beat grid.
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
python S/render.py video.html --cache --audio out/audio.wav --srt out/hmp-navigation-belt-marker-board.srt -o out/hmp-navigation-belt-marker-board.mp4
python S/deliver.py verify --aspect 9:16 --expect-audio out/hmp-navigation-belt-marker-board.mp4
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
