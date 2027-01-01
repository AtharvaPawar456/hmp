# Smart Attendance System: YouTube Shorts prompt templates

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
Make a 60-second YouTube Short promoting the "Smart Attendance System" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-attendance-problem-solution/ ; final file: projects/hmp-smart-attendance-problem-solution/out/hmp-smart-attendance-problem-solution.mp4 plus .srt for English and Hindi.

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
| 1 | 0.0-4.2 | Roll call AGAIN? | फिर से रोल कॉल? | A long paper register, names being ticked one by one, a clock hand racing. |
| 2 | 4.2-10.8 | Lecture time lost. Mistakes added. | क्लास का समय गया, गलतियाँ अलग। | Register rows fill with scribbles and question marks. |
| 3 | 10.8-18.0 | Meet the Smart Attendance System | मिलिए स्मार्ट अटेंडेंस सिस्टम से | Register is struck through; file_1 photo slams in. |
| 4 | 18.0-26.4 | Enter your ID and PIN. Done. | आईडी और पिन डालो। हो गया। | Animated keypad presses, OLED text, blue LED and buzzer. |
| 5 | 26.4-34.8 | ESP32 sends it to the website | ESP32 डेटा वेबसाइट पर भेजता है | file_4 photo, then a data pulse travels to a laptop. |
| 6 | 34.8-43.2 | Timetable and holidays in one place | टाइमटेबल और छुट्टियाँ एक जगह | file_2 and file_3 screenshots scroll. |
| 7 | 43.2-51.0 | Attendance % calculated for you | अटेंडेंस % अपने आप | A percentage ring fills (no specific claimed number; label it 'sample'). |
| 8 | 51.0-60.0 | Free project guide · handmadeprojects.in | मुफ़्त प्रोजेक्ट गाइड · आज ही बनाइए | CTA card: logo, site, WhatsApp +91 81692 39027, 'Build time 15-25 hrs'. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\22-smart-attendence-system\index.html)
- Registers students and teachers.
- Marks attendance on an ESP32 device with a 4x4 keypad and an OLED screen.
- A website keeps the timetable and holidays and calculates attendance percentages.
- Parts: ESP32, 4x4 keypad, OLED, buzzer, red and blue LEDs, battery with charging module, regulator or boost module, enclosure.
- Level: Intermediate. Build time: 15-25 hrs. For Diploma and Engineering (EXTC/ECE, Computer/IT).
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- Do not claim fingerprint, face or RFID recognition: entry is by keypad ID and PIN.
- Do not claim it stops proxy attendance. A shared PIN can still be misused.
- Do not invent accuracy, speed, price or time-saved numbers.
- Spell it 'Attendance' on screen (the site URL has 'attendence'; keep the URL as it is).
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_1.png — real photo: OLED screen showing 'Enter Password'
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_4.png — real photo: inside wiring with ESP32, keypad, battery
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_2.png — real website screenshot: student page with timetable. Blur the address and phone number fields
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_3.png — real website screenshot: branch selection
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_5.jpg — AI-generated concept scene. Use only with a small 'Concept image / सांकेतिक चित्र' tag, never as the built unit
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/22-smart-attendence-system/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style B: Build-With-Me Blueprint (parts assemble on screen)

````text
Make a 60-second YouTube Short promoting the "Smart Attendance System" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-attendance-blueprint-build/ ; final file: projects/hmp-smart-attendance-blueprint-build/out/hmp-smart-attendance-blueprint-build.mp4 plus .srt for English and Hindi.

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
| 1 | 0.0-4.2 | Let's build a Smart Attendance System | चलो स्मार्ट अटेंडेंस सिस्टम बनाएँ | Blank blueprint; title draws itself; faint outline of the device. |
| 2 | 4.2-10.8 | Brain: ESP32 board | दिमाग: ESP32 बोर्ड | ESP32 SVG drops into the centre and glows. |
| 3 | 10.8-18.0 | Input: 4x4 keypad | इनपुट: 4x4 कीपैड | Keypad snaps in; rows and columns light up. |
| 4 | 18.0-26.4 | Output: OLED, LEDs, buzzer | आउटपुट: OLED, LED और बज़र | Three parts fly in and wire to the ESP32. |
| 5 | 26.4-34.8 | Power: battery + charging module | पावर: बैटरी और चार्जिंग मॉड्यूल | Battery connects; power pulse runs through all wires. |
| 6 | 34.8-43.2 | Data goes to your website | डेटा आपकी वेबसाइट पर | Wireless waves to a browser window showing file_2. |
| 7 | 43.2-51.0 | Real build. 15-25 hours. Intermediate. | असली प्रोजेक्ट। 15-25 घंटे। इंटरमीडिएट। | Diagram morphs into the file_4 photo. |
| 8 | 51.0-60.0 | Full guide free · handmadeprojects.in | पूरी गाइड मुफ़्त · handmadeprojects.in | CTA card with logo and WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\22-smart-attendence-system\index.html)
- Registers students and teachers.
- Marks attendance on an ESP32 device with a 4x4 keypad and an OLED screen.
- A website keeps the timetable and holidays and calculates attendance percentages.
- Parts: ESP32, 4x4 keypad, OLED, buzzer, red and blue LEDs, battery with charging module, regulator or boost module, enclosure.
- Level: Intermediate. Build time: 15-25 hrs. For Diploma and Engineering (EXTC/ECE, Computer/IT).
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- Do not claim fingerprint, face or RFID recognition: entry is by keypad ID and PIN.
- Do not claim it stops proxy attendance. A shared PIN can still be misused.
- Do not invent accuracy, speed, price or time-saved numbers.
- Spell it 'Attendance' on screen (the site URL has 'attendence'; keep the URL as it is).
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_1.png — real photo: OLED screen showing 'Enter Password'
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_4.png — real photo: inside wiring with ESP32, keypad, battery
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_2.png — real website screenshot: student page with timetable. Blur the address and phone number fields
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_3.png — real website screenshot: branch selection
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_5.jpg — AI-generated concept scene. Use only with a small 'Concept image / सांकेतिक चित्र' tag, never as the built unit
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/22-smart-attendence-system/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style C: POV Story (second person, illustrated)

````text
Make a 60-second YouTube Short promoting the "Smart Attendance System" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-attendance-pov-story/ ; final file: projects/hmp-smart-attendance-pov-story/out/hmp-smart-attendance-pov-story.mp4 plus .srt for English and Hindi.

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
| 1 | 0.0-4.2 | POV: You're the class representative | POV: तुम क्लास रिप्रेज़ेंटेटिव हो | You hold a heavy register in a noisy classroom. |
| 2 | 4.2-10.8 | Level 1: 60 names, one by one | लेवल 1: 60 नाम, एक-एक करके | Teacher taps the desk, you call names, clock spins. |
| 3 | 10.8-18.0 | Level 2: 'Mark me too, yaar!' | लेवल 2: 'मेरी भी लगा दे यार!' | Friends crowd you; speech bubbles; you sigh. |
| 4 | 18.0-26.4 | Your idea: let a device do it | तुम्हारा आइडिया: काम डिवाइस करे | Lightbulb; hostel desk at night; sketch of keypad and screen. |
| 5 | 26.4-34.8 | Level 3: ESP32 + keypad + OLED | लेवल 3: ESP32 + कीपैड + OLED | Wiring montage ending on the file_4 photo. |
| 6 | 34.8-43.2 | Level 4: website shows the records | लेवल 4: वेबसाइट पर पूरा रिकॉर्ड | Laptop with file_3 then file_2; percentages appear. |
| 7 | 43.2-51.0 | Viva day: you explain it with confidence | वाइवा के दिन: पूरे भरोसे से जवाब | You present the device to an examiner, proud smile. |
| 8 | 51.0-60.0 | Your turn · handmadeprojects.in | अब तुम्हारी बारी · handmadeprojects.in | CTA with logo, project name, WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\22-smart-attendence-system\index.html)
- Registers students and teachers.
- Marks attendance on an ESP32 device with a 4x4 keypad and an OLED screen.
- A website keeps the timetable and holidays and calculates attendance percentages.
- Parts: ESP32, 4x4 keypad, OLED, buzzer, red and blue LEDs, battery with charging module, regulator or boost module, enclosure.
- Level: Intermediate. Build time: 15-25 hrs. For Diploma and Engineering (EXTC/ECE, Computer/IT).
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- Do not claim fingerprint, face or RFID recognition: entry is by keypad ID and PIN.
- Do not claim it stops proxy attendance. A shared PIN can still be misused.
- Do not invent accuracy, speed, price or time-saved numbers.
- Spell it 'Attendance' on screen (the site URL has 'attendence'; keep the URL as it is).
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_1.png — real photo: OLED screen showing 'Enter Password'
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_4.png — real photo: inside wiring with ESP32, keypad, battery
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_2.png — real website screenshot: student page with timetable. Blur the address and phone number fields
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_3.png — real website screenshot: branch selection
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_5.jpg — AI-generated concept scene. Use only with a small 'Concept image / सांकेतिक चित्र' tag, never as the built unit
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/22-smart-attendence-system/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style D: Chat Thread (two friends texting)

````text
Make a 60-second YouTube Short promoting the "Smart Attendance System" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-attendance-chat-story/ ; final file: projects/hmp-smart-attendance-chat-story/out/hmp-smart-attendance-chat-story.mp4 plus .srt for English and Hindi.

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
| 1 | 0.0-4.2 | Bro, project idea chahiye. Urgent! | भाई, प्रोजेक्ट आइडिया चाहिए। अर्जेंट! | Friend's messages arrive fast, three pops. |
| 2 | 4.2-10.8 | Tired of roll call? Build this. | रोल कॉल से परेशान? ये बनाओ। | You send file_1 photo. |
| 3 | 10.8-18.0 | What does it do? | करता क्या है? | Friend types; you reply with a 3-line feature bubble: register, mark, track. |
| 4 | 18.0-26.4 | Enter ID + PIN on the keypad. Marked. | कीपैड पर आईडी + पिन। हाज़िरी दर्ज। | Keypad animation sent as a video-style attachment. |
| 5 | 26.4-34.8 | Website handles timetable + holidays | टाइमटेबल और छुट्टियाँ वेबसाइट पर | Screenshots file_2 and file_3 sent as attachments. |
| 6 | 34.8-43.2 | Parts? ESP32, keypad, OLED, battery | पार्ट्स? ESP32, कीपैड, OLED, बैटरी | A parts checklist card ticks itself. |
| 7 | 43.2-51.0 | How long? 15-25 hrs. Guide is free! | कितना समय? 15-25 घंटे। गाइड फ्री! | Friend reacts with excitement. |
| 8 | 51.0-60.0 | Get it: handmadeprojects.in | यहाँ से लो: handmadeprojects.in | Link preview card grows into the CTA with WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\22-smart-attendence-system\index.html)
- Registers students and teachers.
- Marks attendance on an ESP32 device with a 4x4 keypad and an OLED screen.
- A website keeps the timetable and holidays and calculates attendance percentages.
- Parts: ESP32, 4x4 keypad, OLED, buzzer, red and blue LEDs, battery with charging module, regulator or boost module, enclosure.
- Level: Intermediate. Build time: 15-25 hrs. For Diploma and Engineering (EXTC/ECE, Computer/IT).
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- Do not claim fingerprint, face or RFID recognition: entry is by keypad ID and PIN.
- Do not claim it stops proxy attendance. A shared PIN can still be misused.
- Do not invent accuracy, speed, price or time-saved numbers.
- Spell it 'Attendance' on screen (the site URL has 'attendence'; keep the URL as it is).
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_1.png — real photo: OLED screen showing 'Enter Password'
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_4.png — real photo: inside wiring with ESP32, keypad, battery
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_2.png — real website screenshot: student page with timetable. Blur the address and phone number fields
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_3.png — real website screenshot: branch selection
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_5.jpg — AI-generated concept scene. Use only with a small 'Concept image / सांकेतिक चित्र' tag, never as the built unit
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/22-smart-attendence-system/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## Style E: Viva Challenge (quiz with countdown)

````text
Make a 60-second YouTube Short promoting the "Smart Attendance System" project guide from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian diploma and engineering students looking for a project idea.
GOAL: they open the project page or message on WhatsApp.

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the 9:16 safe box (left 80, right 150, top 180, bottom 470).
- Project folder: projects/hmp-smart-attendance-viva-quiz/ ; final file: projects/hmp-smart-attendance-viva-quiz/out/hmp-smart-attendance-viva-quiz.mp4 plus .srt for English and Hindi.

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
| 1 | 0.0-4.2 | Can you clear this IoT viva? | क्या तुम ये IoT वाइवा पास करोगे? | file_1 blurred behind a big title and three empty stars. |
| 2 | 4.2-10.8 | Q1: How does a 4x4 keypad work? | Q1: 4x4 कीपैड कैसे काम करता है? | Question card, 2 second countdown. |
| 3 | 10.8-18.0 | Rows and columns are scanned | रो और कॉलम स्कैन होते हैं | Keypad grid animates one row at a time, green tick. |
| 4 | 18.0-26.4 | Q2: What if Wi-Fi fails? | Q2: Wi-Fi बंद हो जाए तो? | Question card, countdown, broken Wi-Fi icon. |
| 5 | 26.4-34.8 | Save in ESP32 flash, send later | ESP32 फ्लैश में सेव, बाद में भेजें | Entries queue into a chip, then fly to the server. Tag: 'design approach'. |
| 6 | 34.8-43.2 | Q3: How should PINs be stored? | Q3: पिन कैसे स्टोर करें? | Countdown, then answer flips: 'As hashes, not plain text / हैश के रूप में'. |
| 7 | 43.2-51.0 | This is the Smart Attendance System | ये है स्मार्ट अटेंडेंस सिस्टम | file_4 and file_2 in a split reveal; 'ESP32 · Keypad · OLED · Website'. |
| 8 | 51.0-60.0 | Score 3/3? Build it · handmadeprojects.in | 3/3 आया? अब बनाओ · handmadeprojects.in | CTA with logo and WhatsApp number. |

The hook must be readable in the first 1.5 seconds, including with sound off. Hold the final CTA to the last frame.

FACTS YOU MAY USE (source: C:\Users\Atharva Pawar\Documents\GitHub\hmp\productinfo\hardware\22-smart-attendence-system\index.html)
- Registers students and teachers.
- Marks attendance on an ESP32 device with a 4x4 keypad and an OLED screen.
- A website keeps the timetable and holidays and calculates attendance percentages.
- Parts: ESP32, 4x4 keypad, OLED, buzzer, red and blue LEDs, battery with charging module, regulator or boost module, enclosure.
- Level: Intermediate. Build time: 15-25 hrs. For Diploma and Engineering (EXTC/ECE, Computer/IT).
- The guide is free. Help with report, viva preparation and source code is available on WhatsApp.

DO NOT
- Do not claim fingerprint, face or RFID recognition: entry is by keypad ID and PIN.
- Do not claim it stops proxy attendance. A shared PIN can still be misused.
- Do not invent accuracy, speed, price or time-saved numbers.
- Spell it 'Attendance' on screen (the site URL has 'attendence'; keep the URL as it is).
- No real people's faces, no other company's logo or branding, no copyrighted music.
- Never present a drawn or generated picture as a photo of the finished build.

ASSETS
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_1.png — real photo: OLED screen showing 'Enter Password'
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_4.png — real photo: inside wiring with ESP32, keypad, battery
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_2.png — real website screenshot: student page with timetable. Blur the address and phone number fields
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_3.png — real website screenshot: branch selection
- C:\Users\Atharva Pawar\Documents\GitHub\hmp_assets\assets\project_data\hardware\_22_Smart_Attendence_System\file_5.jpg — AI-generated concept scene. Use only with a small 'Concept image / सांकेतिक चित्र' tag, never as the built unit
- C:\Users\Atharva Pawar\Documents\GitHub\hmp\assets\logo-512.png — HandMade Projects logo (small in scene 1 corner at most; full in the CTA).
- Draw anything else as SVG. Keep a facts.md mapping every on-screen line to its source.

CTA (scene 8)
- handmadeprojects.in
- WhatsApp +91 81692 39027
- YouTube description file (out/youtube.txt): title under 100 characters, 3-line description in English and Hindi, the project link https://handmadeprojects.in/productinfo/hardware/22-smart-attendence-system/ and hashtags including #Shorts #IoTProjects #EngineeringProjects.

DELIVERY
1. Show me a contact sheet of stills (all 8 scenes) and wait for my approval before the full render.
2. Run check_layout.py, then render with --cache and verify with deliver.py verify --aspect 9:16.
3. Report duration, resolution, fps, audio details, and anything that is still a stand-in. Ask me to check the Hindi wording and pronunciation.
````
