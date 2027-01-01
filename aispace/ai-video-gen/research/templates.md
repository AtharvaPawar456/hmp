# 10 YouTube Shorts templates for HandMade Projects

Based on the videos in [sources.md](sources.md), researched on 2027-01-01. Every template is vertical 9:16, 60 seconds, with English and Hindi captions, and is written for the html-video skill in `ai-short-maker`.

**How to read them**

- "Taken from the source" lists what was seen in preview frames or read in captions and descriptions.
- The 60-second timeline, audio, captions and prompt are our own adaptation. None of the sources is a 60-second bilingual project promo.
- "Why it likely works" is our judgement. No source proves it.
- None of these templates has been rendered yet.

## How to use a prompt

1. Open a Claude Code session in `ai-short-maker` and copy one whole prompt block.
2. Replace the four placeholders:

| Placeholder | What to put there |
|---|---|
| `{PROJECT}` | Project name, for example Smart Vending Machine |
| `{FACTS}` | Bullet list from the project page: what it does, parts or tools, level, build time, limits, and the page's file path |
| `{ASSETS}` | Full file paths of photos, screens and `hmp/assets/logo-512.png`, each with a note saying whether it is a real photo or a concept image |
| `{CTA}` | The exact closing lines, for example: handmadeprojects.in, WhatsApp number, project link |

3. **Publish the project page first.** The site plan (task 23) keeps projects hidden until they are added to `published:` in `data/catalog.yaml`, so a link in the video could lead viewers to the general projects page instead.

## Comparison

| # | Template | Source | Hook | Voice | Effort | Best for |
|---|---|---|---|---|---|---|
| 1 | [Paper-Collage Story](#1-paper-collage-story) | [MoSidd, news explainer](https://www.youtube.com/watch?v=7wuYBfE131U), [MoSidd, business reel](https://www.youtube.com/watch?v=xOhh274Ayac) | This problem never makes the news | Hindi | Medium | Agriculture, medical and healthcare, safety and social-impact projects. |
| 2 | [Marker-Board Lesson](#2-marker-board-lesson) | [Haider Farooq, blackboard](https://www.youtube.com/watch?v=JD9OirRC3YE), [Guney Topcu, whiteboard](https://www.youtube.com/watch?v=UvHbWfvJMEc) | How does it know? | Hindi | Easy | Sensor basics, 555 timer and logic circuits, machine-learning ideas, any project with one clear principle. |
| 3 | [Living Cutaway](#3-living-cutaway) | [Sven Vanoirbeek, V8](https://www.youtube.com/watch?v=TCZwcgkrSbM), [Zerobilltech, jet engine](https://www.youtube.com/watch?v=8XkMGc7JB8o) | Look inside while it works | Hindi | Hard | Motors and control, pumps and irrigation, robotics, dispensers. |
| 4 | [Pixel Micro-Journey](#4-pixel-micro-journey) | [Meerimo, pixel science](https://www.youtube.com/watch?v=3zyC3yYl1pM) | Inside a sensor, in 60 seconds | None | Medium | Soil moisture, gas, heartbeat, temperature and light sensor projects; medical and agriculture. |
| 5 | [Four-Way Test](#5-four-way-test) | [thehype., four tools](https://www.youtube.com/watch?v=jA0s0xSOGek), [Mr_sarcastech, first vs final](https://www.youtube.com/watch?v=4jsDqKbn0Cg) | Same job. Four ways. Pick one. | None | Medium | Sensor choice, ESP32 vs Arduino, Wokwi vs Tinkercad vs Proteus, different machine-learning methods. |
| 6 | [Mission Display](#6-mission-display) | [Muhammad Rizaldi, Jakarta](https://www.youtube.com/watch?v=X0ZicEQppRI) | Something is wrong. Find it. | Hindi | Hard | Farm monitoring, drones and rovers, leak and fire detection, security and computer-vision projects. |
| 7 | [Data Comes Alive](#7-data-comes-alive) | [Andy Lo, charts](https://www.youtube.com/watch?v=Fu6B6t1vXFU) | Watch this one bar | Hindi | Easy | Prediction and analytics, air and water quality, energy meters, crop monitoring, sales dashboards. |
| 8 | [Glass App Tour](#8-glass-app-tour) | [MoSidd, app animation](https://www.youtube.com/watch?v=b7KlsXNQobs) | Your project could look like this | None | Medium | Web apps, generative AI and LLM apps, AI automations, recommendation systems, IoT dashboards. |
| 9 | [Misfit Mascot Loop](#9-misfit-mascot-loop) | [Wonky Heroes, pottery](https://www.youtube.com/watch?v=yxim7aEEEow) | Nobody picked this part | None | Medium | Basic electronics, LED and light circuits, sound and game gadgets, craft and pipe cleaner art, younger students. |
| 10 | [Beat Typography](#10-beat-typography) | [Zolth, showreel](https://www.youtube.com/watch?v=SJExtzzI82c) | Stop. Final-year project? | None | Easy | Idea lists, category promotion (AI/ML, IoT, cyber security), admission or submission season posts. |

Effort is our estimate for this tool. "Hard" means more custom drawing and movement to check.

**Strength of evidence:** templates 1, 2, 3 and 5 rest on two videos each; the other six rest on one. Templates 6, 7 and 10 rest on a video with only about 1,000 to 3,000 views, and so do both videos behind template 3.

**Different from our five existing styles:**

| Existing style | Nearest new template | What is different |
|---|---|---|
| Problem → Solution | 1. Paper-Collage Story | Told as a documentary about a person or place; the project appears only at 0:25 |
| Blueprint build | 3. Living Cutaway | Shows a finished machine working inside; nothing is assembled |
| POV story | 6. Mission Display | A camera searches places; no "you" character |
| Chat thread | None | No template uses messages |
| Viva quiz | 5. Four-Way Test | Side-by-side comparison; no examiner, score or countdown |

---

## 1. Paper-Collage Story

- **Source:** [MoSidd, news explainer](https://www.youtube.com/watch?v=7wuYBfE131U), [MoSidd, business reel](https://www.youtube.com/watch?v=xOhh274Ayac)
- **Taken from the source:** Cut-out photos on paper, one visual per spoken beat, a highlighted headline, and a bar at the bottom that grows with the story.
- **Hook (first 3 seconds):** A torn newspaper headline lands on screen and a marker highlights the surprising word. "This problem never makes the news" / "यह समस्या कभी खबर नहीं बनती"
- **Suits:** Agriculture, medical and healthcare, safety and social-impact projects.
- **Avoid for:** Simple LED circuits, where there is no real-world story.
- **Why it likely works (our judgement):** A newspaper headline signals "true story", and a new cut-out per sentence gives the eye something fresh without needing video footage.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | This problem never makes the news | Headline lands; one word is highlighted. |
| 2 | 3-10 | Who faces it, and where | Cut-out of the person or place slides in beside the object they use. |
| 3 | 10-18 | What goes wrong today | Cut-outs of the cause join one by one; arrows are drawn between them. |
| 4 | 18-25 | Why it is hard to notice | Scene darkens; only the hidden cause keeps its colour. |
| 5 | 25-33 | A student project for this: {PROJECT} | Torn-paper wipe; {PROJECT} image revealed as a taped print. |
| 6 | 33-43 | How it works, in three steps | Three cut-outs numbered 1, 2, 3 connect with string. |
| 7 | 43-51 | What you learn by building it | Three typewriter labels are stamped on. |
| 8 | 51-60 | {CTA} | Paper clears; logo and CTA on a clean card. |

- **Visual style:** Warm grey paper, black-and-white cut-outs with one thick indigo (#4f46e5) edge, one amber (#f59e0b) highlight colour. Torn paper edges, tape, typewriter labels.
- **Motion:** Cut-outs slide in and settle with a small rotation. Background, middle and front layers drift at different speeds. Headline words are highlighted left to right. A thin amber progress bar grows along the bottom of the safe box.
- **Transitions:** Hard cut on the beat; one torn-paper wipe before the reveal.
- **Captions:** Top third on a paper strip: English large, Hindi below. Never over the cut-outs.
- **Audio and voice:** Hindi voice, hi-IN-MadhurNeural, documentary tone. data-bpm 92, mood tense, then warm after the reveal. Paper slides and a soft stamp on the headline.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-collage/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Paper-Collage Story
- Look: Warm grey paper, black-and-white cut-outs with one thick indigo (#4f46e5) edge, one amber (#f59e0b) highlight colour. Torn paper edges, tape, typewriter labels.
- Motion: Cut-outs slide in and settle with a small rotation. Background, middle and front layers drift at different speeds. Headline words are highlighted left to right. A thin amber progress bar grows along the bottom of the safe box.
- Transitions: Hard cut on the beat; one torn-paper wipe before the reveal.
- Captions: Top third on a paper strip: English large, Hindi below. Never over the cut-outs.
- Audio: Hindi voice, hi-IN-MadhurNeural, documentary tone. data-bpm 92, mood tense, then warm after the reveal. Paper slides and a soft stamp on the headline.

HOOK (0-3 s): A torn newspaper headline lands on screen and a marker highlights the surprising word.
English: "This problem never makes the news" / Hindi: "यह समस्या कभी खबर नहीं बनती" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | This problem never makes the news | Headline lands; one word is highlighted. |
| 2 | 3-10 | Who faces it, and where | Cut-out of the person or place slides in beside the object they use. |
| 3 | 10-18 | What goes wrong today | Cut-outs of the cause join one by one; arrows are drawn between them. |
| 4 | 18-25 | Why it is hard to notice | Scene darkens; only the hidden cause keeps its colour. |
| 5 | 25-33 | A student project for this: {PROJECT} | Torn-paper wipe; {PROJECT} image revealed as a taped print. |
| 6 | 33-43 | How it works, in three steps | Three cut-outs numbered 1, 2, 3 connect with string. |
| 7 | 43-51 | What you learn by building it | Three typewriter labels are stamped on. |
| 8 | 51-60 | {CTA} | Paper clears; logo and CTA on a clean card. |

RULES FOR THIS STYLE
- The headline is a drawn prop. Do not use a real newspaper name, and do not present it as real news.
- Use a statistic only if {FACTS} gives it with a source.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## 2. Marker-Board Lesson

- **Source:** [Haider Farooq, blackboard](https://www.youtube.com/watch?v=JD9OirRC3YE), [Guney Topcu, whiteboard](https://www.youtube.com/watch?v=UvHbWfvJMEc)
- **Taken from the source:** A pen draws each idea while the voice explains it; one heading per board; the voice length decides how long each stroke takes.
- **Hook (first 3 seconds):** A pen dot lands on an empty board and draws the question in one stroke. "How does it know?" / "इसे पता कैसे चलता है?"
- **Suits:** Sensor basics, 555 timer and logic circuits, machine-learning ideas, any project with one clear principle.
- **Avoid for:** Projects whose appeal is how they look.
- **Why it likely works (our judgement):** An unfinished drawing makes people wait to see what it becomes, and it feels like class help rather than an advert.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | How does it know? | Pen draws a question mark that turns into the project outline. |
| 2 | 3-11 | Start with one sensor | Sensor is drawn; its input is an arrow from the real world. |
| 3 | 11-19 | It turns this into a signal | Arrow becomes a waveform or a number. |
| 4 | 19-28 | The controller decides | Box with an IF / THEN line is written out. |
| 5 | 28-36 | Then something happens | Output is drawn: light, motor, sound or message. |
| 6 | 36-44 | That is {PROJECT} | Board zooms out: all four drawings form one chain. |
| 7 | 44-51 | Change one thing, get a new project | One box is rubbed out and redrawn as a variation from {FACTS}. |
| 8 | 51-60 | {CTA} | CTA written and underlined; logo appears. |

- **Visual style:** Dark board (#111318) with handwriting-style lettering: yellow headings, white lines, cyan for signals, green for results. One thought per board and plenty of empty space.
- **Motion:** Every line, arrow and letter is revealed by a stroke animation with a small bright pen tip. Nothing fades in. Finished drawings stay still.
- **Transitions:** Board wipe like an eraser, or a slide to the next board.
- **Captions:** The heading is the English caption at the top, handwritten; Hindi sits below it in a clean Devanagari font, fully shown at once (do not draw Hindi letter by letter).
- **Audio and voice:** Hindi voice, hi-IN-MadhurNeural, calm teacher. Record the voice first and time each drawing to it. data-bpm 84, mood calm, low volume. Soft marker sound.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-marker-board/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Marker-Board Lesson
- Look: Dark board (#111318) with handwriting-style lettering: yellow headings, white lines, cyan for signals, green for results. One thought per board and plenty of empty space.
- Motion: Every line, arrow and letter is revealed by a stroke animation with a small bright pen tip. Nothing fades in. Finished drawings stay still.
- Transitions: Board wipe like an eraser, or a slide to the next board.
- Captions: The heading is the English caption at the top, handwritten; Hindi sits below it in a clean Devanagari font, fully shown at once (do not draw Hindi letter by letter).
- Audio: Hindi voice, hi-IN-MadhurNeural, calm teacher. Record the voice first and time each drawing to it. data-bpm 84, mood calm, low volume. Soft marker sound.

HOOK (0-3 s): A pen dot lands on an empty board and draws the question in one stroke.
English: "How does it know?" / Hindi: "इसे पता कैसे चलता है?" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | How does it know? | Pen draws a question mark that turns into the project outline. |
| 2 | 3-11 | Start with one sensor | Sensor is drawn; its input is an arrow from the real world. |
| 3 | 11-19 | It turns this into a signal | Arrow becomes a waveform or a number. |
| 4 | 19-28 | The controller decides | Box with an IF / THEN line is written out. |
| 5 | 28-36 | Then something happens | Output is drawn: light, motor, sound or message. |
| 6 | 36-44 | That is {PROJECT} | Board zooms out: all four drawings form one chain. |
| 7 | 44-51 | Change one thing, get a new project | One box is rubbed out and redrawn as a variation from {FACTS}. |
| 8 | 51-60 | {CTA} | CTA written and underlined; logo appears. |

RULES FOR THIS STYLE
- Draw original icons. Do not imitate the look, name or logo of any teaching brand.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## 3. Living Cutaway

- **Source:** [Sven Vanoirbeek, V8](https://www.youtube.com/watch?v=TCZwcgkrSbM), [Zerobilltech, jet engine](https://www.youtube.com/watch?v=8XkMGc7JB8o)
- **Taken from the source:** See-through opening shot that returns at the end, numbered working steps, slow motion with a speed tag, labelled parts, then the same machine speeding up.
- **Hook (first 3 seconds):** The finished device turns see-through and its working parts glow. "Look inside while it works" / "चलते हुए अंदर देखो"
- **Suits:** Motors and control, pumps and irrigation, robotics, dispensers.
- **Avoid for:** Software projects and circuits with no moving part.
- **Why it likely works (our judgement):** People rarely see a device working from inside, and numbered steps promise a complete answer.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Look inside while it works | Outer shell fades; internals glow and move. |
| 2 | 3-10 | 1. It senses | Camera pushes to the sensor; input arrives as dots. |
| 3 | 10-18 | 2. It decides | Signal travels to the controller; the chosen path lights up. |
| 4 | 18-27 | 3. It moves | Motor, pump or valve turns in slow motion with a speed tag. |
| 5 | 27-35 | 4. It checks and repeats | Feedback returns to the sensor; the loop closes. |
| 6 | 35-43 | Now at normal speed | Whole cycle runs several times with all parts visible. |
| 7 | 43-51 | {PROJECT}: level and build time | Shell returns; two fact tags from {FACTS}. |
| 8 | 51-60 | {CTA} | Same see-through shot as the start, with CTA. |

- **Visual style:** Near-black stage, grey device body, glowing cyan (#22d3ee) internals, amber for the active part. Draw the device as layered SVG; the shell fades to an outline.
- **Motion:** The machine never stops. Slow motion for the explanation, a tag that says "slowed down", then real rhythm. Water, air, current or data is shown as moving dots.
- **Transitions:** One continuous camera: push in, pan, pull out. Short dissolves only.
- **Captions:** Step number and English caption at the top, Hindi directly below; part labels on thin lines beside the part.
- **Audio and voice:** Hindi voice, hi-IN-MadhurNeural, short sentences. data-bpm 100, mood launch. One mechanical sound per step, faster near the end.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-cutaway/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Living Cutaway
- Look: Near-black stage, grey device body, glowing cyan (#22d3ee) internals, amber for the active part. Draw the device as layered SVG; the shell fades to an outline.
- Motion: The machine never stops. Slow motion for the explanation, a tag that says "slowed down", then real rhythm. Water, air, current or data is shown as moving dots.
- Transitions: One continuous camera: push in, pan, pull out. Short dissolves only.
- Captions: Step number and English caption at the top, Hindi directly below; part labels on thin lines beside the part.
- Audio: Hindi voice, hi-IN-MadhurNeural, short sentences. data-bpm 100, mood launch. One mechanical sound per step, faster near the end.

HOOK (0-3 s): The finished device turns see-through and its working parts glow.
English: "Look inside while it works" / Hindi: "चलते हुए अंदर देखो" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Look inside while it works | Outer shell fades; internals glow and move. |
| 2 | 3-10 | 1. It senses | Camera pushes to the sensor; input arrives as dots. |
| 3 | 10-18 | 2. It decides | Signal travels to the controller; the chosen path lights up. |
| 4 | 18-27 | 3. It moves | Motor, pump or valve turns in slow motion with a speed tag. |
| 5 | 27-35 | 4. It checks and repeats | Feedback returns to the sensor; the loop closes. |
| 6 | 35-43 | Now at normal speed | Whole cycle runs several times with all parts visible. |
| 7 | 43-51 | {PROJECT}: level and build time | Shell returns; two fact tags from {FACTS}. |
| 8 | 51-60 | {CTA} | Same see-through shot as the start, with CTA. |

RULES FOR THIS STYLE
- This is not an assembly video: parts never fly in to be built.
- Movement must match how the real parts work. List the working steps and have me confirm them before animating.
- Tag it as an illustration, not the real build.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## 4. Pixel Micro-Journey

- **Source:** [Meerimo, pixel science](https://www.youtube.com/watch?v=3zyC3yYl1pM)
- **Taken from the source:** Start on a familiar object, zoom inside it, and show an invisible event in pixel art with short labels.
- **Hook (first 3 seconds):** A finger touches a sensor; the camera dives through its surface into a pixel world. "Inside a sensor, in 60 seconds" / "60 सेकंड में सेंसर के अंदर"
- **Suits:** Soil moisture, gas, heartbeat, temperature and light sensor projects; medical and agriculture.
- **Avoid for:** Projects with many parts or screens.
- **Why it likely works (our judgement):** Going deeper each time creates a natural "what is next?", and the small world is unusual for a college-project topic.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Inside a sensor, in 60 seconds | Real-scale object, then the dive begins. |
| 2 | 3-11 | Level 1: the surface | What touches the sensor: water, gas, light or a pulse. |
| 3 | 11-20 | Level 2: the reaction | Particles change something: resistance, voltage or light. |
| 4 | 20-29 | Level 3: the signal | The change becomes a line that rises and falls. |
| 5 | 29-38 | Level 4: the chip | Signal enters the controller as numbers and crosses a limit line. |
| 6 | 38-45 | Back outside: it reacts | Fast zoom out; the output switches on. |
| 7 | 45-51 | This is {PROJECT} | Full device in pixel art with its real name. |
| 8 | 51-60 | {CTA} | Pixel scene settles behind a clean CTA card. |

- **Visual style:** Pixel art on a low-resolution canvas (270 x 480) scaled up 4 times with no smoothing. Limited palette of about 24 colours: deep navy, indigo, cyan, amber. Captions stay sharp, not pixelated, for readability.
- **Motion:** Step-like motion at 12 drawings per second. Particles follow simple rules. Each scene goes one level deeper.
- **Transitions:** Zoom through a pixel, cell or wire into the next scene.
- **Captions:** Small pixel-framed box at the top: English large, Hindi below in Noto Sans Devanagari.
- **Audio and voice:** No voice. data-bpm 112, mood playful. Simple retro-style tones made by the audio script. Every event has one sound.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-pixel-journey/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Pixel Micro-Journey
- Look: Pixel art on a low-resolution canvas (270 x 480) scaled up 4 times with no smoothing. Limited palette of about 24 colours: deep navy, indigo, cyan, amber. Captions stay sharp, not pixelated, for readability.
- Motion: Step-like motion at 12 drawings per second. Particles follow simple rules. Each scene goes one level deeper.
- Transitions: Zoom through a pixel, cell or wire into the next scene.
- Captions: Small pixel-framed box at the top: English large, Hindi below in Noto Sans Devanagari.
- Audio: No voice. data-bpm 112, mood playful. Simple retro-style tones made by the audio script. Every event has one sound.

HOOK (0-3 s): A finger touches a sensor; the camera dives through its surface into a pixel world.
English: "Inside a sensor, in 60 seconds" / Hindi: "60 सेकंड में सेंसर के अंदर" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Inside a sensor, in 60 seconds | Real-scale object, then the dive begins. |
| 2 | 3-11 | Level 1: the surface | What touches the sensor: water, gas, light or a pulse. |
| 3 | 11-20 | Level 2: the reaction | Particles change something: resistance, voltage or light. |
| 4 | 20-29 | Level 3: the signal | The change becomes a line that rises and falls. |
| 5 | 29-38 | Level 4: the chip | Signal enters the controller as numbers and crosses a limit line. |
| 6 | 38-45 | Back outside: it reacts | Fast zoom out; the output switches on. |
| 7 | 45-51 | This is {PROJECT} | Full device in pixel art with its real name. |
| 8 | 51-60 | {CTA} | Pixel scene settles behind a clean CTA card. |

RULES FOR THIS STYLE
- Check the sensor principle against its datasheet and list it in facts.md. Mark the scene as simplified.
- Design an original world; do not copy any pixel-science channel.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording.
````

---

## 5. Four-Way Test

- **Source:** [thehype., four tools](https://www.youtube.com/watch?v=jA0s0xSOGek), [Mr_sarcastech, first vs final](https://www.youtube.com/watch?v=4jsDqKbn0Cg)
- **Taken from the source:** The same scene runs at the same moment in several labelled panels, so the viewer compares for themselves.
- **Hook (first 3 seconds):** Four panels show the same test starting together. The viewer is asked to pick one. "Same job. Four ways. Pick one." / "काम एक। तरीके चार। एक चुनो।"
- **Suits:** Sensor choice, ESP32 vs Arduino, Wokwi vs Tinkercad vs Proteus, different machine-learning methods.
- **Avoid for:** Topics where we have no confirmed facts to compare.
- **Why it likely works (our judgement):** Viewers choose a favourite and wait to see whether they were right. It is also easy to answer in the comments.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Same job. Four ways. Pick one. | All four panels start together. |
| 2 | 3-10 | The job: what must be done | The common task is stated; panels hold. |
| 3 | 10-18 | A and B | Panels A and B grow in turn; one strength, one limit each. |
| 4 | 18-26 | C and D | Panels C and D, same treatment. |
| 5 | 26-35 | Now make it harder | A difficult condition is applied to all four at once. |
| 6 | 35-43 | Best fit for this project, and why | Chosen panel grows; the reason comes from {FACTS}. |
| 7 | 43-51 | Used in {PROJECT} | Chosen option becomes part of the full project. |
| 8 | 51-60 | {CTA} | CTA plus "Which did you pick?" |

- **Visual style:** Dark stage, 2 x 2 grid with equal panels, one colour per option used everywhere for that option. Identical drawing and camera in each panel.
- **Motion:** All four panels are driven by one clock. The focused panel grows while the others dim, then the grid returns.
- **Transitions:** Panel expands and contracts. A vertical edge sweeps across for a before-and-after.
- **Captions:** Question at the top: English, then Hindi. Option names sit inside the panels.
- **Audio and voice:** No voice. data-bpm 116, mood playful. One sound per panel; a short silence before the answer.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-four-way-test/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Four-Way Test
- Look: Dark stage, 2 x 2 grid with equal panels, one colour per option used everywhere for that option. Identical drawing and camera in each panel.
- Motion: All four panels are driven by one clock. The focused panel grows while the others dim, then the grid returns.
- Transitions: Panel expands and contracts. A vertical edge sweeps across for a before-and-after.
- Captions: Question at the top: English, then Hindi. Option names sit inside the panels.
- Audio: No voice. data-bpm 116, mood playful. One sound per panel; a short silence before the answer.

HOOK (0-3 s): Four panels show the same test starting together. The viewer is asked to pick one.
English: "Same job. Four ways. Pick one." / Hindi: "काम एक। तरीके चार। एक चुनो।" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Same job. Four ways. Pick one. | All four panels start together. |
| 2 | 3-10 | The job: what must be done | The common task is stated; panels hold. |
| 3 | 10-18 | A and B | Panels A and B grow in turn; one strength, one limit each. |
| 4 | 18-26 | C and D | Panels C and D, same treatment. |
| 5 | 26-35 | Now make it harder | A difficult condition is applied to all four at once. |
| 6 | 35-43 | Best fit for this project, and why | Chosen panel grows; the reason comes from {FACTS}. |
| 7 | 43-51 | Used in {PROJECT} | Chosen option becomes part of the full project. |
| 8 | 51-60 | {CTA} | CTA plus "Which did you pick?" |

RULES FOR THIS STYLE
- {FACTS} must contain the four options and the source for every difference. If a value was not measured or documented, show it in words, not numbers.
- Say "best for this project", never "best" overall.
- This is not a quiz: no countdown, score or examiner.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording.
````

---

## 6. Mission Display

- **Source:** [Muhammad Rizaldi, Jakarta](https://www.youtube.com/watch?v=X0ZicEQppRI)
- **Taken from the source:** A camera-display frame with place, clock, search list and counter; short radio-style lines; places ruled out one by one before the answer.
- **Hook (first 3 seconds):** A drone-style view flies in with "SEARCHING" on the display. "Something is wrong. Find it." / "कुछ गड़बड़ है। ढूँढो।"
- **Suits:** Farm monitoring, drones and rovers, leak and fire detection, security and computer-vision projects.
- **Avoid for:** Small table-top gadgets.
- **Why it likely works (our judgement):** A search has a built-in reason to stay until the end, and the display can show real sensor values in a natural way.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Something is wrong. Find it. | Display switches on over the field, home or building. |
| 2 | 3-11 | Area 1: clear | Scan ring passes; list item is ticked. |
| 3 | 11-19 | Area 2: clear | Different view or sensor mode; counter rises. |
| 4 | 19-28 | Area 3: reading has changed | Value crosses its limit; display turns amber. |
| 5 | 28-36 | Found it | Camera stops; bracket locks on the fault. |
| 6 | 36-44 | Alert sent, action taken | Message or actuator responds as described in {FACTS}. |
| 7 | 44-51 | The system behind it: {PROJECT} | View pulls back to the device that did the search. |
| 8 | 51-60 | {CTA} | Display clears to the CTA card. |

- **Visual style:** Dark scene seen from above, drawn in layers. Thin white display lines, amber warning colour, corner brackets, small location and time text marked "simulation".
- **Motion:** Steady forward flight with a quick turn between areas. A scan ring passes over each place. The list ticks off areas and the counter runs.
- **Transitions:** Fast camera turn with blur between areas.
- **Captions:** Lower-middle of the safe box in a dark strip: English typed on, Hindi appears complete below it.
- **Audio and voice:** Hindi voice, hi-IN-MadhurNeural, short radio-style lines. data-bpm 104, mood tense; warm at the end. Scan pings; silence just before the find.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-mission-display/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Mission Display
- Look: Dark scene seen from above, drawn in layers. Thin white display lines, amber warning colour, corner brackets, small location and time text marked "simulation".
- Motion: Steady forward flight with a quick turn between areas. A scan ring passes over each place. The list ticks off areas and the counter runs.
- Transitions: Fast camera turn with blur between areas.
- Captions: Lower-middle of the safe box in a dark strip: English typed on, Hindi appears complete below it.
- Audio: Hindi voice, hi-IN-MadhurNeural, short radio-style lines. data-bpm 104, mood tense; warm at the end. Scan pings; silence just before the find.

HOOK (0-3 s): A drone-style view flies in with "SEARCHING" on the display.
English: "Something is wrong. Find it." / Hindi: "कुछ गड़बड़ है। ढूँढो।" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Something is wrong. Find it. | Display switches on over the field, home or building. |
| 2 | 3-11 | Area 1: clear | Scan ring passes; list item is ticked. |
| 3 | 11-19 | Area 2: clear | Different view or sensor mode; counter rises. |
| 4 | 19-28 | Area 3: reading has changed | Value crosses its limit; display turns amber. |
| 5 | 28-36 | Found it | Camera stops; bracket locks on the fault. |
| 6 | 36-44 | Alert sent, action taken | Message or actuator responds as described in {FACTS}. |
| 7 | 44-51 | The system behind it: {PROJECT} | View pulls back to the device that did the search. |
| 8 | 51-60 | {CTA} | Display clears to the CTA card. |

RULES FOR THIS STYLE
- Keep the word "simulation" on screen while demo readings are shown.
- Show only abilities listed in {FACTS}. No face recognition and no tracking of a real person.
- No character speaks to the viewer as "you"; the camera tells the story.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## 7. Data Comes Alive

- **Source:** [Andy Lo, charts](https://www.youtube.com/watch?v=Fu6B6t1vXFU)
- **Taken from the source:** Bars enter one at a time with enough time to read each, then a system diagram appears box by box with connecting lines.
- **Hook (first 3 seconds):** One bar shoots up past the edge of its chart. "Watch this one bar" / "बस इस एक पट्टी को देखो"
- **Suits:** Prediction and analytics, air and water quality, energy meters, crop monitoring, sales dashboards.
- **Avoid for:** Projects with no data, and craft projects.
- **Why it likely works (our judgement):** One odd value creates a question straight away, and seeing the data first explains why the project is needed.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Watch this one bar | Three normal bars, then one breaks the frame. |
| 2 | 3-11 | What we are measuring | Axis labels and units are written in. |
| 3 | 11-20 | What normal looks like | Values enter one by one. |
| 4 | 20-28 | What the odd one means | Others fade; the amber value is explained. |
| 5 | 28-36 | A system can spot this | Bars turn into boxes: input, process, result. |
| 6 | 36-44 | Inside {PROJECT} | Lines join the boxes; a pulse travels through. |
| 7 | 44-51 | What you get at the end | Output screen or alert from {FACTS}. |
| 8 | 51-60 | {CTA} | Boxes shrink into the CTA card. |

- **Visual style:** Off-white page, navy bars, one amber bar for the point that matters. Large numbers, very few grid lines, source line in small text.
- **Motion:** Bars and lines grow from the axis one by one. The important one moves last. Later the bars slide apart and turn into system boxes joined by drawn lines.
- **Transitions:** The chart changes shape into the next chart; avoid cutting away.
- **Captions:** Two-line heading above the chart: English, then Hindi. Numbers stay on the bars.
- **Audio and voice:** Hindi voice, hi-IN-MadhurNeural, clear and measured. data-bpm 96, mood corporate. A rising tick per bar.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-data-story/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Data Comes Alive
- Look: Off-white page, navy bars, one amber bar for the point that matters. Large numbers, very few grid lines, source line in small text.
- Motion: Bars and lines grow from the axis one by one. The important one moves last. Later the bars slide apart and turn into system boxes joined by drawn lines.
- Transitions: The chart changes shape into the next chart; avoid cutting away.
- Captions: Two-line heading above the chart: English, then Hindi. Numbers stay on the bars.
- Audio: Hindi voice, hi-IN-MadhurNeural, clear and measured. data-bpm 96, mood corporate. A rising tick per bar.

HOOK (0-3 s): One bar shoots up past the edge of its chart.
English: "Watch this one bar" / Hindi: "बस इस एक पट्टी को देखो" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Watch this one bar | Three normal bars, then one breaks the frame. |
| 2 | 3-11 | What we are measuring | Axis labels and units are written in. |
| 3 | 11-20 | What normal looks like | Values enter one by one. |
| 4 | 20-28 | What the odd one means | Others fade; the amber value is explained. |
| 5 | 28-36 | A system can spot this | Bars turn into boxes: input, process, result. |
| 6 | 36-44 | Inside {PROJECT} | Lines join the boxes; a pulse travels through. |
| 7 | 44-51 | What you get at the end | Output screen or alert from {FACTS}. |
| 8 | 51-60 | {CTA} | Boxes shrink into the CTA card. |

RULES FOR THIS STYLE
- Every value needs a source in {FACTS}. If none exists, use invented demo values and show "sample data / नमूना डेटा" the whole time they are visible.
- Bar charts start at zero.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording and pronunciation.
````

---

## 8. Glass App Tour

- **Source:** [MoSidd, app animation](https://www.youtube.com/watch?v=b7KlsXNQobs)
- **Taken from the source:** A tilted glass phone assembles in a dark space; single cards lift out while one short line names the feature.
- **Hook (first 3 seconds):** A dark phone lights up and its main card floats out towards the viewer. "Your project could look like this" / "आपका प्रोजेक्ट ऐसा दिख सकता है"
- **Suits:** Web apps, generative AI and LLM apps, AI automations, recommendation systems, IoT dashboards.
- **Avoid for:** Hardware with no screen.
- **Why it likely works (our judgement):** It makes a student project look like a finished product, which helps viewers imagine their own demo day.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Your project could look like this | Phone lights up; main card floats out. |
| 2 | 3-11 | Start here: one simple input | User action: type, upload or speak. |
| 3 | 11-20 | It works on it | Card shows the processing step in plain words. |
| 4 | 20-29 | You get this | Result card lifts out and is enlarged. |
| 5 | 29-37 | One more useful feature | Second card, second action. |
| 6 | 37-45 | What runs behind it | Phone turns; the technology names sit behind it in layers. |
| 7 | 45-51 | {PROJECT}: level and build time | Fact tags from {FACTS}. |
| 8 | 51-60 | {CTA} | Device settles beside the CTA. |

- **Visual style:** Deep indigo-to-black background, a softly lit glass phone or laptop, translucent cards with a bright edge, one accent colour. Use the real project screens if available.
- **Motion:** Slow tilt of the device using CSS 3D transforms. One card lifts out per feature, is used once, then returns. A cursor or touch dot shows each action.
- **Transitions:** The lifted card grows to fill the frame and becomes the next scene.
- **Captions:** Top of the safe box: English feature line, Hindi below. The device stays in the lower two thirds.
- **Audio and voice:** No voice. data-bpm 108, mood launch. Soft taps and a light chime when a card lifts.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-glass-app/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Glass App Tour
- Look: Deep indigo-to-black background, a softly lit glass phone or laptop, translucent cards with a bright edge, one accent colour. Use the real project screens if available.
- Motion: Slow tilt of the device using CSS 3D transforms. One card lifts out per feature, is used once, then returns. A cursor or touch dot shows each action.
- Transitions: The lifted card grows to fill the frame and becomes the next scene.
- Captions: Top of the safe box: English feature line, Hindi below. The device stays in the lower two thirds.
- Audio: No voice. data-bpm 108, mood launch. Soft taps and a light chime when a card lifts.

HOOK (0-3 s): A dark phone lights up and its main card floats out towards the viewer.
English: "Your project could look like this" / Hindi: "आपका प्रोजेक्ट ऐसा दिख सकता है" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Your project could look like this | Phone lights up; main card floats out. |
| 2 | 3-11 | Start here: one simple input | User action: type, upload or speak. |
| 3 | 11-20 | It works on it | Card shows the processing step in plain words. |
| 4 | 20-29 | You get this | Result card lifts out and is enlarged. |
| 5 | 29-37 | One more useful feature | Second card, second action. |
| 6 | 37-45 | What runs behind it | Phone turns; the technology names sit behind it in layers. |
| 7 | 45-51 | {PROJECT}: level and build time | Fact tags from {FACTS}. |
| 8 | 51-60 | {CTA} | Device settles beside the CTA. |

RULES FOR THIS STYLE
- If the screens are drawn, tag them "design preview / डिज़ाइन प्रीव्यू". Never show a feature that is not in {FACTS}.
- No real names, phone numbers or messages in the screens; no other company's app design or logo.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording.
````

---

## 9. Misfit Mascot Loop

- **Source:** [Wonky Heroes, pottery](https://www.youtube.com/watch?v=yxim7aEEEow)
- **Taken from the source:** A wordless story: several things come out right, one seems wrong, then that one proves to be exactly what is needed. The last frame matches the first.
- **Hook (first 3 seconds):** A row of happy parts hops into a box; one is left behind. "Nobody picked this part" / "इस पार्ट को किसी ने नहीं चुना"
- **Suits:** Basic electronics, LED and light circuits, sound and game gadgets, craft and pipe cleaner art, younger students.
- **Avoid for:** Serious medical or security projects.
- **Why it likely works (our judgement):** The story is clear without language or sound, people like an underdog, and a clean loop invites a second watch.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Nobody picked this part | Parts hop into a kit; one stays behind. |
| 2 | 3-11 | Everyone else had a job | The others light, spin and beep. |
| 3 | 11-19 | It tried to help | Two small funny failures. |
| 4 | 19-27 | Then something went wrong | Lights go out or the gadget stops. |
| 5 | 27-36 | This needs exactly that part | A gap in the circuit has its shape. |
| 6 | 36-44 | Click. It works. | Part fits; night turns to day; all celebrate. |
| 7 | 44-52 | That is {PROJECT}. {CTA} | Full project with CTA card; characters wave. |
| 8 | 52-60 | Which part is your favourite? | Small CTA stays on a side sign; characters return to the opening positions; last frame matches the first. |

- **Visual style:** Rounded, bright, simple pixel-look or flat characters made from electronic parts or craft items, with two dots for eyes. Night scene for the sad half, daylight for the happy half.
- **Motion:** Bouncy squash and stretch. Big sound-effect words. Reactions are read from eyes and posture.
- **Transitions:** Slide between two places; the sky colour changes at the turning point.
- **Captions:** Short captions at the top, English then Hindi; no more than five words in each.
- **Audio and voice:** No voice. data-bpm 120, mood playful. Each character has its own small sound.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-mascot-loop/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Misfit Mascot Loop
- Look: Rounded, bright, simple pixel-look or flat characters made from electronic parts or craft items, with two dots for eyes. Night scene for the sad half, daylight for the happy half.
- Motion: Bouncy squash and stretch. Big sound-effect words. Reactions are read from eyes and posture.
- Transitions: Slide between two places; the sky colour changes at the turning point.
- Captions: Short captions at the top, English then Hindi; no more than five words in each.
- Audio: No voice. data-bpm 120, mood playful. Each character has its own small sound.

HOOK (0-3 s): A row of happy parts hops into a box; one is left behind.
English: "Nobody picked this part" / Hindi: "इस पार्ट को किसी ने नहीं चुना" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Nobody picked this part | Parts hop into a kit; one stays behind. |
| 2 | 3-11 | Everyone else had a job | The others light, spin and beep. |
| 3 | 11-19 | It tried to help | Two small funny failures. |
| 4 | 19-27 | Then something went wrong | Lights go out or the gadget stops. |
| 5 | 27-36 | This needs exactly that part | A gap in the circuit has its shape. |
| 6 | 36-44 | Click. It works. | Part fits; night turns to day; all celebrate. |
| 7 | 44-52 | That is {PROJECT}. {CTA} | Full project with CTA card; characters wave. |
| 8 | 52-60 | Which part is your favourite? | Small CTA stays on a side sign; characters return to the opening positions; last frame matches the first. |

RULES FOR THIS STYLE
- The part's job must be correct for this circuit: for example, the resistor that protects the LED.
- Create original characters. Do not copy the pots, the lake creature or any existing mascot.
- The CTA card is fully readable for 8 seconds, and the small sign keeps the web address visible until the end.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording.
````

---

## 10. Beat Typography

- **Source:** [Zolth, showreel](https://www.youtube.com/watch?v=SJExtzzI82c)
- **Taken from the source:** One short phrase per flat-colour screen, a counting number, a grid of flipping tiles, small technical labels in the corners, and a stacked final phrase.
- **Hook (first 3 seconds):** One huge word fills the screen on the first beat. "Stop. Final-year project?" / "रुको। फाइनल ईयर प्रोजेक्ट?"
- **Suits:** Idea lists, category promotion (AI/ML, IoT, cyber security), admission or submission season posts.
- **Avoid for:** Explaining how a complicated project works.
- **Why it likely works (our judgement):** It can be read without sound, it is quick to produce, and large words stand out between filmed Shorts.

| # | Seconds | English caption pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Stop. Final-year project? | One word per beat, full screen. |
| 2 | 3-10 | Not another copied idea | Words stack; "copied" is struck out. |
| 3 | 10-19 | Build {PROJECT} | Project name, one large word at a time, then held. |
| 4 | 19-27 | It senses. It thinks. It acts. | Three screens, three colours; replace the verbs to suit {FACTS}. |
| 5 | 27-35 | Level and build time | Number counts up to the value in {FACTS}. |
| 6 | 35-43 | Parts or tools you will use | Tiles flip to show names. |
| 7 | 43-51 | Guide. Report help. Viva help. | Stacked phrase, one line per bar. |
| 8 | 51-60 | {CTA} | Calm final screen with logo. |

- **Visual style:** Flat full-screen colours: near-black, indigo (#4f46e5), amber (#f59e0b), off-white. Very large heavy lettering. No photos until the reveal.
- **Motion:** Each word enters on a beat: rise, stretch, flip or slide. Hindi moves as a whole phrase, never letter by letter. A short hold after every third screen so the eye can rest.
- **Transitions:** Full-screen colour wipe or hard cut, always on the beat.
- **Captions:** The captions are the picture: English fills the middle, Hindi sits directly below at no less than 60% of its size.
- **Audio and voice:** No voice. data-bpm 120, mood launch, strong beat. An impact only on the reveal.

**Prompt**

````text
Make a 60-second YouTube Short promoting the "{PROJECT}" project from HandMade Projects (HMP).
Use the html-video skill in this repo (.claude/skills/html-video/SKILL.md) and references/production-playbook.md.
Follow this repo's CLAUDE.md task workflow. Never read cp.txt.

AUDIENCE: Indian school, diploma and engineering students looking for a project idea.
GOAL: they follow the call to action.

BEFORE YOU START
- If any text in curly brackets has not been filled in, stop and ask me for it.
- If the CTA contains a project link, check that the page opens and is public. If it redirects or is missing, tell me.

FACTS YOU MAY USE (nothing else may be claimed)
{FACTS}

ASSETS
{ASSETS}
- Draw everything else as original SVG or canvas art.

CALL TO ACTION
{CTA}

FORMAT
- Vertical 9:16, 1080x1920, 30 fps, exactly 60 seconds, MP4 (H.264 + AAC), -14 LUFS.
- All text inside the safe box (left 80, right 150, top 180, bottom 470).
- Every frame must be a pure function of time (Reel.seek / Reel.every). No timers, no random values without a fixed seed.
- Project folder: projects/hmp-<project-slug>-beat-type/ ; deliver the MP4 plus .srt files for English and Hindi.

LANGUAGES
- English and Hindi captions are both on screen in every scene. English is larger.
- The storyboard gives the English pattern. Adapt it to {PROJECT}, at most 7 words, then write natural Hindi, not word for word.
- Keep a technical word in English where students do (ESP32, sensor, Wi-Fi).
- Self-host Noto Sans Devanagari; line height 1.3 or more; no letter-spacing on Hindi.

STYLE: Beat Typography
- Look: Flat full-screen colours: near-black, indigo (#4f46e5), amber (#f59e0b), off-white. Very large heavy lettering. No photos until the reveal.
- Motion: Each word enters on a beat: rise, stretch, flip or slide. Hindi moves as a whole phrase, never letter by letter. A short hold after every third screen so the eye can rest.
- Transitions: Full-screen colour wipe or hard cut, always on the beat.
- Captions: The captions are the picture: English fills the middle, Hindi sits directly below at no less than 60% of its size.
- Audio: No voice. data-bpm 120, mood launch, strong beat. An impact only on the reveal.

HOOK (0-3 s): One huge word fills the screen on the first beat.
English: "Stop. Final-year project?" / Hindi: "रुको। फाइनल ईयर प्रोजेक्ट?" (adapt to the project). It must be readable within 1.5 seconds and with the sound off.

STORYBOARD
| # | Seconds | English pattern | Visual |
|---|---|---|---|
| 1 | 0-3 | Stop. Final-year project? | One word per beat, full screen. |
| 2 | 3-10 | Not another copied idea | Words stack; "copied" is struck out. |
| 3 | 10-19 | Build {PROJECT} | Project name, one large word at a time, then held. |
| 4 | 19-27 | It senses. It thinks. It acts. | Three screens, three colours; replace the verbs to suit {FACTS}. |
| 5 | 27-35 | Level and build time | Number counts up to the value in {FACTS}. |
| 6 | 35-43 | Parts or tools you will use | Tiles flip to show names. |
| 7 | 43-51 | Guide. Report help. Viva help. | Stacked phrase, one line per bar. |
| 8 | 51-60 | {CTA} | Calm final screen with logo. |

RULES FOR THIS STYLE
- No more than four flashes of full-screen colour in any two seconds; avoid red and white alternation.
- List in scene 7 only the help stated in {FACTS}.

GENERAL RULES
- Invent no numbers, results, prices, reviews or abilities. Keep facts.md with a source for every on-screen line.
- Never present a drawn or generated picture as a photo of the finished build. Tag it "Concept image / सांकेतिक चित्र".
- No real people's faces, no other company's logo, no copyrighted music, no copied characters.

DELIVERY
1. Show me the final English and Hindi captions and one still per scene. Wait for my approval before the full render.
2. Run check_layout.py, render with --cache, then run deliver.py verify --aspect 9:16.
3. Write out/youtube.txt: title under 100 characters, a 3-line description in English and Hindi, the CTA link and hashtags including #Shorts.
4. Report duration, size, fps, audio details and anything still a stand-in. Ask me to check the Hindi wording.
````

---

## Top 3 for the first test

1. **Marker-Board Lesson (2).** Start here. It needs no photos, it is easy to draw in our tool, and it can explain almost any project. Two sources support it. Try it with a simple sensor project.
2. **Paper-Collage Story (1).** It has the strongest evidence of audience interest: its two sources have about 318,000 and 177,000 views, although both are tutorials. Try it with an agriculture or healthcare project.
3. **Four-Way Test (5).** One of its two sources is the most-viewed Short in our list, with about 391,000 views. It also invites comments. Try it with a sensor or simulator comparison we can back with facts.

To learn the most, use one project for all three, post them at a similar time of day, and compare how many viewers stay past 3 seconds, the average percentage watched, and clicks or WhatsApp messages. Three videos will show a direction, not proof.

Living Cutaway (3) is the best next choice for hardware projects, but it takes more drawing and its movement must be checked for accuracy.
