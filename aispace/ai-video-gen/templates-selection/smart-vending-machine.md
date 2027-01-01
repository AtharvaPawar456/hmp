# Smart Vending Machine: YouTube Shorts prompt templates

Five styles, each a complete prompt. Open a Claude Code session in `ai-short-maker`, copy one whole block and paste it.

Common settings: vertical 9:16, 60 seconds, English + Hindi captions.

| Style | Name | Voiceover |
|---|---|---|
| A | Problem → Solution (bold explainer) | Hindi |
| B | Build-With-Me Blueprint (parts assemble on screen) | None |
| C | POV Story (second person, illustrated) | Hindi |
| D | Chat Thread (two friends texting) | None |
| E | Viva Challenge (quiz with countdown) | Hindi |

---

## Style A: Problem → Solution (bold explainer)

````text
Make a 60-second YouTube Short promoting the "Smart Vending Machine" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-vending-problem-solution/ ; final file: projects/hmp-smart-vending-problem-solution/out/hmp-smart-vending-problem-solution.mp4 plus .srt for English and Hindi.

LANGUAGES
- One video with BOTH languages on screen in every scene: English caption on top (large), Hindi (Devanagari) directly below (smaller, in the accent colour).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.
- Use the exact caption text in the storyboard. Shorten only if check_layout.py fails, and tell me what changed.

STYLE A: Problem → Solution (bold explainer)
- Look: Dark navy stage (#0b1020), HandMade Projects indigo (#4f46e5 / #818cf8) accent, amber (#f59e0b) for the pain point. Huge headlines, one idea per scene, photo cards with soft shadows. Scenes 1-2 feel tense and cramped; from scene 3 the layout opens up and brightens.
- Motion: Hard cuts on the beat, word-by-word rise on headlines, slow push-in on photos, drawn red strike-through over the old way, green tick on the new way.
- Music and SFX: data-bpm 100, mood tense for scenes 1-2 then launch; whoosh on each cut, a soft hit on the reveal.
- Voice: Hindi voiceover, hi-IN-MadhurNeural. Write a separate short spoken Hindi script (do not read the captions).

STORYBOARD (scene | seconds | English caption | Hindi caption | visual)
| # | Time | English | Hindi | Visual |
|---|---|---|---|---|
| 1 | 0.0-4.2 | Small vendor. No vending machine. | छोटा दुकानदार। वेंडिंग मशीन नहीं। | A lone street stall beside an expensive glowing machine. |
| 2 | 4.2-10.8 | Buying one alone costs too much | अकेले खरीदना बहुत महँगा | Price tag icon grows; stall shrinks. No figures. |
| 3 | 10.8-18.0 | One machine. Many vendors. | एक मशीन। कई विक्रेता। | Three vendor avatars merge into the machine; concept image reveals. |
| 4 | 18.0-26.4 | Choose on the website. Pay online. | वेबसाइट पर चुनो, ऑनलाइन भुगतान करो। | Drawn phone web page, product tiles, generic 'Pay' button. |
| 5 | 26.4-34.8 | ESP32 spins the motor. Product drops. | ESP32 मोटर घुमाता है, सामान गिरता है। | Spiral coil turns, item falls, IR beam detects it, buzzer. |
| 6 | 34.8-43.2 | Sales tracked for every vendor | हर विक्रेता की बिक्री का हिसाब | Sample bar chart per vendor. |
| 7 | 43.2-51.0 | Monthly payouts and demand insights | मासिक भुगतान और डिमांड की जानकारी | Calendar flips; top-selling item highlighted. |
| 8 | 51.0-60.0 | Your major project · handmadeprojects.in | आपका मेजर प्रोजेक्ट · handmadeprojects.in | CTA: logo, 'Free guide', 'Advanced · 30-40 hrs', WhatsApp +91 81692 39027. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\14-smart-vending-machine\index.html)
- Several vendors can register on one machine.
- Customers choose a product on a website, pay online and collect it from a motor-driven dispenser controlled by an ESP32.
- Sales are tracked, demand can be seen, and monthly vendor payouts are calculated.
- Parts: ESP32, OLED, DC gear motors or continuous servos with spiral coils, L298N drivers, IR drop sensors, buzzer, LEDs, 12 V adapter with buck converter, cabinet.
- Level: Advanced. Build time: 30-40 hrs. For final-year / major projects (EXTC/ECE, Computer/IT).
- The college demo uses the payment gateway's test mode.
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- No cash, coin, card-tap or phone-tap payment: payment is online through the website only.
- Do not show a UPI, bank or payment-gateway logo, or a real QR code.
- The supplied photo shows the words 'Grab n' Go' and a 'Card / Phone' tap symbol. Crop or cover both; do not use that name or suggest tapping.
- Do not claim real money was handled, or invent earnings, sales or accuracy numbers. Mark demo data 'sample'.
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_14_Smart_Vending_Machine\file_1.jpeg — concept image of a vending cabinet. Treat as illustrative: add a small 'Concept image / सांकेतिक चित्र' tag and apply the crop or cover rule above
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/14-smart-vending-machine/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style B: Build-With-Me Blueprint (parts assemble on screen)

````text
Make a 60-second YouTube Short promoting the "Smart Vending Machine" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-vending-blueprint-build/ ; final file: projects/hmp-smart-vending-blueprint-build/out/hmp-smart-vending-blueprint-build.mp4 plus .srt for English and Hindi.

LANGUAGES
- One video with BOTH languages on screen in every scene: English caption on top (large), Hindi (Devanagari) directly below (smaller, in the accent colour).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.
- Use the exact caption text in the storyboard. Shorten only if check_layout.py fails, and tell me what changed.

STYLE B: Build-With-Me Blueprint (parts assemble on screen)
- Look: Engineering blueprint: deep blue (#0a2a5e) grid paper, white and cyan line art, yellow highlight for the active part. Draw each component as clean SVG and label it. Real photos appear as taped-on prints.
- Motion: Components fly in one per beat and snap into a block diagram; wires draw themselves (stroke animation); a pulse travels along the wire to show data flow. A small progress bar 'BUILD 1/6 ... 6/6' sits inside the safe box.
- Music and SFX: data-bpm 110, mood playful; click SFX when a part snaps in, tick for each wire. No voiceover.
- Voice: No voiceover. The video must be fully understandable from captions, music and SFX.

STORYBOARD (scene | seconds | English caption | Hindi caption | visual)
| # | Time | English | Hindi | Visual |
|---|---|---|---|---|
| 1 | 0.0-4.2 | Let's build a Smart Vending Machine | चलो स्मार्ट वेंडिंग मशीन बनाएँ | Blueprint cabinet outline draws itself. |
| 2 | 4.2-10.8 | Brain: ESP32 with Wi-Fi | दिमाग: Wi-Fi वाला ESP32 | ESP32 drops in and glows. |
| 3 | 10.8-18.0 | Muscle: motors + spiral coils | ताकत: मोटर और स्पाइरल कॉइल | Four coils and two L298N drivers snap into place. |
| 4 | 18.0-26.4 | Proof of delivery: IR sensors | डिलीवरी की पुष्टि: IR सेंसर | IR beam draws; a falling item breaks it; tick. |
| 5 | 26.4-34.8 | Screen and sound: OLED + buzzer | स्क्रीन और आवाज़: OLED + बज़र | OLED shows 'Dispensing…', buzzer waves. |
| 6 | 34.8-43.2 | Web page: register, order, pay | वेब पेज: रजिस्टर, ऑर्डर, पेमेंट | Browser window wireframes; signal to ESP32. |
| 7 | 43.2-51.0 | Server verifies payment, then dispenses | सर्वर पेमेंट जाँचे, तभी सामान निकले | Flow: Pay → Server check → ESP32 → Motor, pulse travelling. |
| 8 | 51.0-60.0 | Full guide free · handmadeprojects.in | पूरी गाइड मुफ़्त · handmadeprojects.in | CTA with logo, level and build time, WhatsApp. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\14-smart-vending-machine\index.html)
- Several vendors can register on one machine.
- Customers choose a product on a website, pay online and collect it from a motor-driven dispenser controlled by an ESP32.
- Sales are tracked, demand can be seen, and monthly vendor payouts are calculated.
- Parts: ESP32, OLED, DC gear motors or continuous servos with spiral coils, L298N drivers, IR drop sensors, buzzer, LEDs, 12 V adapter with buck converter, cabinet.
- Level: Advanced. Build time: 30-40 hrs. For final-year / major projects (EXTC/ECE, Computer/IT).
- The college demo uses the payment gateway's test mode.
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- No cash, coin, card-tap or phone-tap payment: payment is online through the website only.
- Do not show a UPI, bank or payment-gateway logo, or a real QR code.
- The supplied photo shows the words 'Grab n' Go' and a 'Card / Phone' tap symbol. Crop or cover both; do not use that name or suggest tapping.
- Do not claim real money was handled, or invent earnings, sales or accuracy numbers. Mark demo data 'sample'.
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_14_Smart_Vending_Machine\file_1.jpeg — concept image of a vending cabinet. Treat as illustrative: add a small 'Concept image / सांकेतिक चित्र' tag and apply the crop or cover rule above
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/14-smart-vending-machine/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style C: POV Story (second person, illustrated)

````text
Make a 60-second YouTube Short promoting the "Smart Vending Machine" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-vending-pov-story/ ; final file: projects/hmp-smart-vending-pov-story/out/hmp-smart-vending-pov-story.mp4 plus .srt for English and Hindi.

LANGUAGES
- One video with BOTH languages on screen in every scene: English caption on top (large), Hindi (Devanagari) directly below (smaller, in the accent colour).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.
- Use the exact caption text in the storyboard. Shorten only if check_layout.py fails, and tell me what changed.

STYLE C: POV Story (second person, illustrated)
- Look: Flat vector illustration in warm daylight colours, an Indian engineering student as 'you' (drawn character, no real faces), simple college and hostel backgrounds. The project photo appears when 'you' finish building it. You may reuse .claude/skills/pov-video/runtime/pov-cast.js and pov-world.js if they fit; otherwise draw simple SVG characters.
- Motion: Character idle motion, gentle parallax, camera push-ins, emotion changes (bored → confused → excited → proud). Level badges 'LEVEL 1-4' mark progress.
- Music and SFX: data-bpm 92, mood warm; footstep, chalk, coin or notification SFX where they fit the story.
- Voice: Hindi voiceover, en-US-EmmaMultilingualNeural, second person ('tum'), conversational.

STORYBOARD (scene | seconds | English caption | Hindi caption | visual)
| # | Time | English | Hindi | Visual |
|---|---|---|---|---|
| 1 | 0.0-4.2 | POV: Your final year project is due | POV: फाइनल ईयर प्रोजेक्ट सिर पर है | You stare at an empty notebook; calendar pages fly. |
| 2 | 4.2-10.8 | Level 1: Another LED blink? No! | लेवल 1: फिर से LED ब्लिंक? नहीं! | You cross out boring ideas. |
| 3 | 10.8-18.0 | Level 2: A snack stall near campus | लेवल 2: कैंपस के पास एक स्टॉल | A vendor closes shop early; you get the idea. |
| 4 | 18.0-26.4 | Your idea: one machine, many vendors | आइडिया: एक मशीन, कई विक्रेता | Sketch becomes a cabinet drawing. |
| 5 | 26.4-34.8 | Level 3: ESP32, motors, sensors | लेवल 3: ESP32, मोटर, सेंसर | Workbench montage; first coil turns; small victory. |
| 6 | 34.8-43.2 | Level 4: Website + test-mode payment | लेवल 4: वेबसाइट + टेस्ट-मोड पेमेंट | You tap order on the web page; item drops. |
| 7 | 43.2-51.0 | Demo day: the examiners are impressed | डेमो डे: परीक्षक खुश | Examiners clap; concept image shown as your poster. |
| 8 | 51.0-60.0 | Start yours · handmadeprojects.in | अपना शुरू करो · handmadeprojects.in | CTA with logo and WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\14-smart-vending-machine\index.html)
- Several vendors can register on one machine.
- Customers choose a product on a website, pay online and collect it from a motor-driven dispenser controlled by an ESP32.
- Sales are tracked, demand can be seen, and monthly vendor payouts are calculated.
- Parts: ESP32, OLED, DC gear motors or continuous servos with spiral coils, L298N drivers, IR drop sensors, buzzer, LEDs, 12 V adapter with buck converter, cabinet.
- Level: Advanced. Build time: 30-40 hrs. For final-year / major projects (EXTC/ECE, Computer/IT).
- The college demo uses the payment gateway's test mode.
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- No cash, coin, card-tap or phone-tap payment: payment is online through the website only.
- Do not show a UPI, bank or payment-gateway logo, or a real QR code.
- The supplied photo shows the words 'Grab n' Go' and a 'Card / Phone' tap symbol. Crop or cover both; do not use that name or suggest tapping.
- Do not claim real money was handled, or invent earnings, sales or accuracy numbers. Mark demo data 'sample'.
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_14_Smart_Vending_Machine\file_1.jpeg — concept image of a vending cabinet. Treat as illustrative: add a small 'Concept image / सांकेतिक चित्र' tag and apply the crop or cover rule above
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/14-smart-vending-machine/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style D: Chat Thread (two friends texting)

````text
Make a 60-second YouTube Short promoting the "Smart Vending Machine" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-vending-chat-story/ ; final file: projects/hmp-smart-vending-chat-story/out/hmp-smart-vending-chat-story.mp4 plus .srt for English and Hindi.

LANGUAGES
- One video with BOTH languages on screen in every scene: English caption on top (large), Hindi (Devanagari) directly below (smaller, in the accent colour).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.
- Use the exact caption text in the storyboard. Shorten only if check_layout.py fails, and tell me what changed.

STYLE D: Chat Thread (two friends texting)
- Look: A generic messaging screen in dark mode inside a phone frame. Do NOT copy WhatsApp or any real app's logo, colours or layout. Friend bubble on the left, 'you' on the right, photos and diagrams sent as attachments that expand to full screen. Each bubble shows the English line large and the Hindi line under it.
- Motion: Typing dots, bubbles pop in on the beat, auto-scroll, attachment zoom. The newest bubble must always sit above the bottom 470px safe margin.
- Music and SFX: data-bpm 96, mood playful, low volume; message-pop and send SFX. No voiceover.
- Voice: No voiceover. Text is the voice; keep each bubble on screen long enough to read in both languages.

STORYBOARD (scene | seconds | English caption | Hindi caption | visual)
| # | Time | English | Hindi | Visual |
|---|---|---|---|---|
| 1 | 0.0-4.2 | Major project idea? Something unique! | मेजर प्रोजेक्ट आइडिया? कुछ अलग! | Friend's messages pop in. |
| 2 | 4.2-10.8 | A vending machine many vendors share | एक वेंडिंग मशीन, कई विक्रेता | You send the concept image. |
| 3 | 10.8-18.0 | How do people pay? | लोग पैसे कैसे देंगे? | Friend types. |
| 4 | 18.0-26.4 | Online, on the website. Test mode for demo. | वेबसाइट पर ऑनलाइन। डेमो में टेस्ट मोड। | Drawn web order page sent as attachment. |
| 5 | 26.4-34.8 | Then ESP32 runs the motor. Item drops. | फिर ESP32 मोटर चलाता है, सामान बाहर। | Coil animation as a video-style attachment. |
| 6 | 34.8-43.2 | Extra: sales tracking + monthly payouts | साथ में: सेल्स ट्रैकिंग + मासिक भुगतान | Sample chart card. |
| 7 | 43.2-51.0 | Level? Advanced, 30-40 hrs | लेवल? एडवांस्ड, 30-40 घंटे | Friend: 'Perfect for final year!' |
| 8 | 51.0-60.0 | Free guide: handmadeprojects.in | मुफ़्त गाइड: handmadeprojects.in | Link preview grows into CTA with WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\14-smart-vending-machine\index.html)
- Several vendors can register on one machine.
- Customers choose a product on a website, pay online and collect it from a motor-driven dispenser controlled by an ESP32.
- Sales are tracked, demand can be seen, and monthly vendor payouts are calculated.
- Parts: ESP32, OLED, DC gear motors or continuous servos with spiral coils, L298N drivers, IR drop sensors, buzzer, LEDs, 12 V adapter with buck converter, cabinet.
- Level: Advanced. Build time: 30-40 hrs. For final-year / major projects (EXTC/ECE, Computer/IT).
- The college demo uses the payment gateway's test mode.
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- No cash, coin, card-tap or phone-tap payment: payment is online through the website only.
- Do not show a UPI, bank or payment-gateway logo, or a real QR code.
- The supplied photo shows the words 'Grab n' Go' and a 'Card / Phone' tap symbol. Crop or cover both; do not use that name or suggest tapping.
- Do not claim real money was handled, or invent earnings, sales or accuracy numbers. Mark demo data 'sample'.
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_14_Smart_Vending_Machine\file_1.jpeg — concept image of a vending cabinet. Treat as illustrative: add a small 'Concept image / सांकेतिक चित्र' tag and apply the crop or cover rule above
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/14-smart-vending-machine/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style E: Viva Challenge (quiz with countdown)

````text
Make a 60-second YouTube Short promoting the "Smart Vending Machine" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-vending-viva-quiz/ ; final file: projects/hmp-smart-vending-viva-quiz/out/hmp-smart-vending-viva-quiz.mp4 plus .srt for English and Hindi.

LANGUAGES
- One video with BOTH languages on screen in every scene: English caption on top (large), Hindi (Devanagari) directly below (smaller, in the accent colour).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.
- Use the exact caption text in the storyboard. Shorten only if check_layout.py fails, and tell me what changed.

STYLE E: Viva Challenge (quiz with countdown)
- Look: Game-show look: black stage, neon indigo and lime, big question cards, a circular 3-2-1 countdown ring, answer reveal with a tick. A score strip at the top (inside the safe box) shows Q1 Q2 Q3.
- Motion: Cards slam in, countdown ring drains over 2 seconds, correct answer flips over, small confetti on reveal. The project photo is the background of the hook and the outro.
- Music and SFX: data-bpm 120, mood playful; countdown ticks, ding on reveal, rising sweep into the CTA.
- Voice: Hindi voiceover, en-US-BrianMultilingualNeural, energetic quiz-host tone. Keep lines very short so the countdown is silent.

STORYBOARD (scene | seconds | English caption | Hindi caption | visual)
| # | Time | English | Hindi | Visual |
|---|---|---|---|---|
| 1 | 0.0-4.2 | Final-year viva: can you answer these? | फाइनल ईयर वाइवा: जवाब दे पाओगे? | Concept image blurred behind title and three empty stars. |
| 2 | 4.2-10.8 | Q1: Why does a motor need a driver? | Q1: मोटर को ड्राइवर क्यों चाहिए? | Question card and countdown. |
| 3 | 10.8-18.0 | Pins can't supply motor current | पिन से मोटर का करंट नहीं मिलता | L298N appears between ESP32 and motor; tick. |
| 4 | 18.0-26.4 | Q2: How do you know the item dropped? | Q2: सामान गिरा, कैसे पता चले? | Countdown, falling item. |
| 5 | 26.4-34.8 | An IR sensor detects it | IR सेंसर पकड़ लेता है | Beam breaks, tick. |
| 6 | 34.8-43.2 | Q3: Why verify payment on the server? | Q3: पेमेंट सर्वर पर क्यों जाँचें? | Countdown, then flip: 'Browser messages can be faked / ब्राउज़र का संदेश नकली हो सकता है'. |
| 7 | 43.2-51.0 | This is the Smart Vending Machine | ये है स्मार्ट वेंडिंग मशीन | Concept image reveal with 'ESP32 · OLED · Motors · Web'. |
| 8 | 51.0-60.0 | Build it · handmadeprojects.in | इसे बनाओ · handmadeprojects.in | CTA with logo, 'Free guide', WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\14-smart-vending-machine\index.html)
- Several vendors can register on one machine.
- Customers choose a product on a website, pay online and collect it from a motor-driven dispenser controlled by an ESP32.
- Sales are tracked, demand can be seen, and monthly vendor payouts are calculated.
- Parts: ESP32, OLED, DC gear motors or continuous servos with spiral coils, L298N drivers, IR drop sensors, buzzer, LEDs, 12 V adapter with buck converter, cabinet.
- Level: Advanced. Build time: 30-40 hrs. For final-year / major projects (EXTC/ECE, Computer/IT).
- The college demo uses the payment gateway's test mode.
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- No cash, coin, card-tap or phone-tap payment: payment is online through the website only.
- Do not show a UPI, bank or payment-gateway logo, or a real QR code.
- The supplied photo shows the words 'Grab n' Go' and a 'Card / Phone' tap symbol. Crop or cover both; do not use that name or suggest tapping.
- Do not claim real money was handled, or invent earnings, sales or accuracy numbers. Mark demo data 'sample'.
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_14_Smart_Vending_Machine\file_1.jpeg — concept image of a vending cabinet. Treat as illustrative: add a small 'Concept image / सांकेतिक चित्र' tag and apply the crop or cover rule above
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/14-smart-vending-machine/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````
