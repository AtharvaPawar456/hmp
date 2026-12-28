# Task 14: Project content filling (handed to a Sonnet agent)

**Who does what**
- **Sonnet agent (content):** writes the content files described below, one YAML file per project, in `aispace/content/<category>/<id>.yaml`. It does **not** touch the database, the generator, the generated HTML or any other file, and it does not commit.
- **Claude Opus (import, later):** checks every file, imports the content into `mydjtest/db.sqlite3` (after a backup), rebuilds the site, verifies and publishes.

**Scope:** Part A: 185 visible projects whose detail sections (summary, applications, components, FAQ, viva questions, what's included) are empty. Not included: the 34 new agriculture projects (hardware #88–121, already written), the 27 cyber security projects (already filled; software doesn't need a components list) and hidden projects. Part B (near the end): 48 brand-new AI / ML projects (#57–104). Part C (at the end): 29 brand-new Basic electronics projects (hardware #122–150).

## Instructions for the Sonnet agent

Work batch by batch (column **Batch**, about 20 projects each; several agents can take different batches). For each row:

1. Read the project's current page (column **Page**) to learn what the project is: its title, highlight, tags, difficulty, build time and description. Stay consistent with it. Do not rename the project or change what it does.
2. Write `aispace/content/<category>/<id>.yaml` in exactly this format (UTF-8, two-space indent, block scalars for long text):

```yaml
category: hardware          # as in the table
id: 2                       # as in the table
name: Anti-theft Flooring System   # copied exactly from the table
abstract: >-
  3–5 plain sentences: the problem, what the project does, how it works, who it's for.
applications:               # 4–6 short items
  - Shops and showrooms after closing hours
bom:                        # components / materials list, 5–15 rows
  - {qty: "1", part: "Arduino Uno", purpose: "Reads the sensors and drives the alarm"}
faq:                        # 4–6 questions a student or parent would ask before buying
  - q: Do I need prior Arduino experience?
    a: No. The guide starts from wiring the board and uploading the first sketch.
viva:                       # 6–10 questions an examiner would ask, with model answers
  - q: Why did you use a piezo sensor instead of a pressure mat?
    a: Piezo discs are cheap, need no external power and give a clear voltage spike on each step.
included: [support, viva-help]
description:                # ONLY when the table says "rewrite"; leave this key out when it says "keep"
  overview: 2–3 sentences.
  features: [4–6 short items]
  how_it_works: 3–5 sentences.
  steps: [5–8 build steps, one line each]
  learn: [4–6 skills the student gains]
safety: >-                  # ONLY for builds using mains power (230 V), heaters, blades, fire,
  One or two sentences.     # chemicals, sharp tools, or children working with hot glue/scissors
```

**Content rules**
- Plain, friendly English for Indian students. Match the level in the table: college levels (diploma, be, final-year, pg) get technical depth; school levels (class-1-4 … class-11-12) get simple words, and for class 1–7 the viva questions are simple "why/what happens if" questions a child can answer.
- **bom**: real, commonly available parts or materials with sensible quantities. **No prices, no shop names, no brand names** except standard module names (Arduino Uno, ESP32, DHT11, HC-SR04, L298N…). Software projects: list the main software and libraries with qty "1" (or leave `bom: []` if there's nothing meaningful). Craft and science projects: list the materials (paper, glue, cardboard…).
- **included**: only from `kit, source-code, circuit, report, ppt, video, support, viva-help`, and only what the project really comes with. If unsure, use `[support, viva-help]` (the default). Never promise a kit, video or report that isn't mentioned on the page.
- **faq** answers must be true for every buyer: don't promise delivery dates, prices, discounts, certificates or guaranteed marks.
- Technically correct: right sensors for the job, correct voltages, no made-up components or standards.
- Original wording: don't copy text from websites, books or other project sellers.
- Don't use the `|` character anywhere (the importer uses it as a separator).
- Don't mention HandMadeProjects staff by name, or any other company or person.
- When done with a row, tick its checkbox in the table below. If a project is unclear (the page says too little to know what it is), write the file with `needs_review: "<the question>"` at the top and move on.

**Allowed values (for reference)**
- levels: diploma, be, final-year, pg, class-1-4, class-5-7, class-8-10, class-11-12
- included: kit, source-code, circuit, report, ppt, video, support, viva-help

## Steps for Claude Opus (after the content is ready)

- [x] 1. Sonnet agent fills all batches (user runs it; user tells me when it's done).
- [x] 2. Validate every file: parses, required keys present, allowed values only, no `|`, no prices, name/id match the db. List problems and any `needs_review` items for the user.
- [x] 3. Back up the db; import: abstract, applications (one per line), bom (`qty | part | purpose`), faq / viva_qa (`q | a`), included; description → prodinfo in the guide format (only "rewrite" rows); safety note into prodinfo.
- [x] 4. Rebuild; check all 185 pages show the detail sections; link check; screenshots of a few pages per category.
- [x] 5. **Ask the user before publishing**, then commit + push the site and check live.
- [x] 6. Close task.

## Projects to fill (185)

Columns: **Desc**: `keep` = description is fine, `rewrite` = also write the `description` block. Levels/Audience come from the current data.

| # | Batch | Category | ID | Project | Audience | Levels | Desc | Page (read this) | Output file | Done |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | B01 | hardware | 2 | Anti-theft Flooring System | college | diploma,be | keep | `productinfo/hardware/2-anti-theft-flooring-system/index.html` | `aispace/content/hardware/2.yaml` | [x] |
| 2 | B01 | hardware | 9 | Robotic ARM for Material Segregation | college | be,final-year | keep | `productinfo/hardware/9-robotic-arm-for-material-segregation/index.html` | `aispace/content/hardware/9.yaml` | [x] |
| 3 | B01 | hardware | 10 | SALTO - The Jumping Robot | college | be,final-year | keep | `productinfo/hardware/10-salto-the-jumping-robot/index.html` | `aispace/content/hardware/10.yaml` | [x] |
| 4 | B01 | hardware | 11 | MIT Transform Smart Desk | college | diploma,be | keep | `productinfo/hardware/11-mit-transform-smart-desk/index.html` | `aispace/content/hardware/11.yaml` | [x] |
| 5 | B01 | hardware | 12 | IoT Interactive Aquarium | college | diploma,be | keep | `productinfo/hardware/12-iot-interactive-aquarium/index.html` | `aispace/content/hardware/12.yaml` | [x] |
| 6 | B01 | hardware | 13 | Smart Locker System | college | be,final-year | keep | `productinfo/hardware/13-smart-locker-system/index.html` | `aispace/content/hardware/13.yaml` | [x] |
| 7 | B01 | hardware | 14 | Smart Vending Machine | college | be,final-year | keep | `productinfo/hardware/14-smart-vending-machine/index.html` | `aispace/content/hardware/14.yaml` | [x] |
| 8 | B01 | hardware | 15 | Smart Pill Reminder and Automatic Medicine Dispensing System | college | be,final-year | keep | `productinfo/hardware/15-smart-pill-reminder-and-automatic-medicine-dispensing-system/index.html` | `aispace/content/hardware/15.yaml` | [x] |
| 9 | B01 | hardware | 17 | Weather Station | college | diploma,be | keep | `productinfo/hardware/17-weather-station/index.html` | `aispace/content/hardware/17.yaml` | [x] |
| 10 | B01 | hardware | 18 | Smart Home Controlling System | college | diploma,be | keep | `productinfo/hardware/18-smart-home-controlling-system/index.html` | `aispace/content/hardware/18.yaml` | [x] |
| 11 | B01 | hardware | 19 | Radar System | college | diploma,be | keep | `productinfo/hardware/19-radar-system/index.html` | `aispace/content/hardware/19.yaml` | [x] |
| 12 | B01 | hardware | 20 | Smart Irrigation System | college | diploma,be | keep | `productinfo/hardware/20-smart-irrigation-system/index.html` | `aispace/content/hardware/20.yaml` | [x] |
| 13 | B01 | hardware | 21 | Smart Parking System | college | be,final-year | keep | `productinfo/hardware/21-smart-parking-system/index.html` | `aispace/content/hardware/21.yaml` | [x] |
| 14 | B01 | hardware | 22 | Smart Attendence System | college | diploma,be | keep | `productinfo/hardware/22-smart-attendence-system/index.html` | `aispace/content/hardware/22.yaml` | [x] |
| 15 | B01 | hardware | 23 | Transmission Line Fault Detection | college | be,final-year | keep | `productinfo/hardware/23-transmission-line-fault-detection/index.html` | `aispace/content/hardware/23.yaml` | [x] |
| 16 | B01 | hardware | 32 | IoT-Enabled Smart Object Sorting Machine with Real-Time Monitoring | college | be,final-year | keep | `productinfo/hardware/32-iot-enabled-smart-object-sorting-machine-with-real-time-moni/index.html` | `aispace/content/hardware/32.yaml` | [x] |
| 17 | B01 | hardware | 33 | iBin: IoT-Based Smart Waste Sorting and Monitoring System | college | diploma,be | keep | `productinfo/hardware/33-ibin-iot-based-smart-waste-sorting-and-monitoring-system/index.html` | `aispace/content/hardware/33.yaml` | [x] |
| 18 | B01 | hardware | 34 | Smart Biometric Door Access System with IoT Integration | college | diploma,be | keep | `productinfo/hardware/34-smart-biometric-door-access-system-with-iot-integration/index.html` | `aispace/content/hardware/34.yaml` | [x] |
| 19 | B01 | hardware | 35 | Smart IoT-Based Door Access and Monitoring System | college | diploma,be | keep | `productinfo/hardware/35-smart-iot-based-door-access-and-monitoring-system/index.html` | `aispace/content/hardware/35.yaml` | [x] |
| 20 | B01 | hardware | 36 | Smart IoT-Enabled Bluetooth Car with Remote Monitoring | college | diploma,be | keep | `productinfo/hardware/36-smart-iot-enabled-bluetooth-car-with-remote-monitoring/index.html` | `aispace/content/hardware/36.yaml` | [x] |
| 21 | B02 | hardware | 38 | Smart Firefighting Robot with Dual Mode Operation | college | be,final-year | keep | `productinfo/hardware/38-smart-firefighting-robot-with-dual-mode-operation/index.html` | `aispace/content/hardware/38.yaml` | [x] |
| 22 | B02 | hardware | 39 | Smart IoT-Based Automated Pet Feeder with Real-Time Monitoring | college | diploma,be | keep | `productinfo/hardware/39-smart-iot-based-automated-pet-feeder-with-real-time-monitori/index.html` | `aispace/content/hardware/39.yaml` | [x] |
| 23 | B02 | hardware | 40 | Autonomous Mini Car for Ultrasonic Collision Avoidance | college | diploma,be | keep | `productinfo/hardware/40-autonomous-mini-car-for-ultrasonic-collision-avoidance/index.html` | `aispace/content/hardware/40.yaml` | [x] |
| 24 | B02 | hardware | 41 | Automatic Rain-Sensing Cloth Shade System | college | diploma,be | keep | `productinfo/hardware/41-automatic-rain-sensing-cloth-shade-system/index.html` | `aispace/content/hardware/41.yaml` | [x] |
| 25 | B02 | hardware | 42 | Smart Auto Door System Using Motion Detection | college | diploma,be | keep | `productinfo/hardware/42-smart-auto-door-system-using-motion-detection/index.html` | `aispace/content/hardware/42.yaml` | [x] |
| 26 | B02 | hardware | 43 | Smart Waste Segregation Bin | college | diploma,be | keep | `productinfo/hardware/43-smart-waste-segregation-bin/index.html` | `aispace/content/hardware/43.yaml` | [x] |
| 27 | B02 | hardware | 44 | Smart Gas Leakage Detector with Safety Alert System | college | diploma,be | keep | `productinfo/hardware/44-smart-gas-leakage-detector-with-safety-alert-system/index.html` | `aispace/content/hardware/44.yaml` | [x] |
| 28 | B02 | hardware | 45 | Smart Plant Irrigation and Humidity Control System | college | diploma,be | keep | `productinfo/hardware/45-smart-plant-irrigation-and-humidity-control-system/index.html` | `aispace/content/hardware/45.yaml` | [x] |
| 29 | B02 | hardware | 46 | Smart Automatic Street Light System | college | diploma,be | keep | `productinfo/hardware/46-smart-automatic-street-light-system/index.html` | `aispace/content/hardware/46.yaml` | [x] |
| 30 | B02 | hardware | 47 | Smart 1-Axis Solar Tracker System | college | diploma,be | keep | `productinfo/hardware/47-smart-1-axis-solar-tracker-system/index.html` | `aispace/content/hardware/47.yaml` | [x] |
| 31 | B02 | hardware | 48 | Smart Dual-Axis Solar Tracker System | college | diploma,be | keep | `productinfo/hardware/48-smart-dual-axis-solar-tracker-system/index.html` | `aispace/content/hardware/48.yaml` | [x] |
| 32 | B02 | hardware | 49 | Smart Touchless Water Dispenser | college | diploma,be | keep | `productinfo/hardware/49-smart-touchless-water-dispenser/index.html` | `aispace/content/hardware/49.yaml` | [x] |
| 33 | B02 | hardware | 50 | Smart Water Level Indicator Using Arduino | college | diploma,be | keep | `productinfo/hardware/50-smart-water-level-indicator-using-arduino/index.html` | `aispace/content/hardware/50.yaml` | [x] |
| 34 | B02 | hardware | 51 | Smart Rain-Activated Car Wiper | college | diploma,be | keep | `productinfo/hardware/51-smart-rain-activated-car-wiper/index.html` | `aispace/content/hardware/51.yaml` | [x] |
| 35 | B02 | hardware | 52 | Smart Staircase Lighting System | college | diploma,be | keep | `productinfo/hardware/52-smart-staircase-lighting-system/index.html` | `aispace/content/hardware/52.yaml` | [x] |
| 36 | B02 | hardware | 53 | Mini Wireless Power Transfer Module | college | diploma,be | keep | `productinfo/hardware/53-mini-wireless-power-transfer-module/index.html` | `aispace/content/hardware/53.yaml` | [x] |
| 37 | B02 | hardware | 54 | LiFi Audio Transmission Mini System | college | diploma,be | keep | `productinfo/hardware/54-lifi-audio-transmission-mini-system/index.html` | `aispace/content/hardware/54.yaml` | [x] |
| 38 | B02 | hardware | 55 | BLE-Controlled Smart Car Using ESP32 | college | diploma,be | keep | `productinfo/hardware/55-ble-controlled-smart-car-using-esp32/index.html` | `aispace/content/hardware/55.yaml` | [x] |
| 39 | B02 | hardware | 57 | AI-Based Smart Medicine Reminder and Dispensing System | college | be,final-year | keep | `productinfo/hardware/57-ai-based-smart-medicine-reminder-and-dispensing-system/index.html` | `aispace/content/hardware/57.yaml` | [x] |
| 40 | B02 | hardware | 58 | AI-Based Fall Detection and Alert System for Senior Citizens | college | be,final-year | keep | `productinfo/hardware/58-ai-based-fall-detection-and-alert-system-for-senior-citizens/index.html` | `aispace/content/hardware/58.yaml` | [x] |
| 41 | B03 | hardware | 59 | Smart Respiratory Monitoring System using IoT Sensors | college | be,final-year | keep | `productinfo/hardware/59-smart-respiratory-monitoring-system-using-iot-sensors/index.html` | `aispace/content/hardware/59.yaml` | [x] |
| 42 | B03 | hardware | 60 | Smart Soil Quality Analysis and Automated Fertilizer Recommendation System | college | be,final-year | keep | `productinfo/hardware/60-smart-soil-quality-analysis-and-automated-fertilizer-recomme/index.html` | `aispace/content/hardware/60.yaml` | [x] |
| 43 | B03 | hardware | 61 | IoT-Based Smart Greenhouse Monitoring and Climate Control System | college | diploma,be | keep | `productinfo/hardware/61-iot-based-smart-greenhouse-monitoring-and-climate-control-sy/index.html` | `aispace/content/hardware/61.yaml` | [x] |
| 44 | B03 | hardware | 62 | Automated Seed Sowing Robot for Precision Farming | college | be,final-year | keep | `productinfo/hardware/62-automated-seed-sowing-robot-for-precision-farming/index.html` | `aispace/content/hardware/62.yaml` | [x] |
| 45 | B03 | hardware | 63 | Smart Agricultural Weather Prediction and Decision Support System | college | be,final-year | keep | `productinfo/hardware/63-smart-agricultural-weather-prediction-and-decision-support-s/index.html` | `aispace/content/hardware/63.yaml` | [x] |
| 46 | B03 | hardware | 64 | Smart Kitchen Safety Monitoring and Automation System | college | diploma,be | keep | `productinfo/hardware/64-smart-kitchen-safety-monitoring-and-automation-system/index.html` | `aispace/content/hardware/64.yaml` | [x] |
| 47 | B03 | hardware | 65 | Smart Waste Segregation System for Residential Applications | college | be,final-year | keep | `productinfo/hardware/65-smart-waste-segregation-system-for-residential-applications/index.html` | `aispace/content/hardware/65.yaml` | [x] |
| 48 | B03 | hardware | 66 | Smart Water Consumption Monitoring System for Homes | college | diploma,be | keep | `productinfo/hardware/66-smart-water-consumption-monitoring-system-for-homes/index.html` | `aispace/content/hardware/66.yaml` | [x] |
| 49 | B03 | hardware | 67 | Autonomous Fire Detection and Rescue Robot | college | be,final-year | keep | `productinfo/hardware/67-autonomous-fire-detection-and-rescue-robot/index.html` | `aispace/content/hardware/67.yaml` | [x] |
| 50 | B03 | hardware | 68 | Hybrid Renewable Energy Monitoring and Control System | college | be,final-year | keep | `productinfo/hardware/68-hybrid-renewable-energy-monitoring-and-control-system/index.html` | `aispace/content/hardware/68.yaml` | [x] |
| 51 | B03 | hardware | 69 | Smart Parking Slot Detection and Reservation System | college | be,final-year | keep | `productinfo/hardware/69-smart-parking-slot-detection-and-reservation-system/index.html` | `aispace/content/hardware/69.yaml` | [x] |
| 52 | B03 | hardware | 70 | IoT-Based Smart Street Lighting Monitoring and Adaptive Control System | college | be,final-year | keep | `productinfo/hardware/70-iot-based-smart-street-lighting-monitoring-and-adaptive-cont/index.html` | `aispace/content/hardware/70.yaml` | [x] |
| 53 | B03 | hardware | 71 | Smart Pollution Monitoring and Prediction System | college | be,final-year | keep | `productinfo/hardware/71-smart-pollution-monitoring-and-prediction-system/index.html` | `aispace/content/hardware/71.yaml` | [x] |
| 54 | B03 | hardware | 72 | Automated Inventory Management System using RFID and IoT | college | diploma,be | keep | `productinfo/hardware/72-automated-inventory-management-system-using-rfid-and-iot/index.html` | `aispace/content/hardware/72.yaml` | [x] |
| 55 | B03 | hardware | 73 | IoT-Based Noise Pollution Monitoring System | college | diploma,be | keep | `productinfo/hardware/73-iot-based-noise-pollution-monitoring-system/index.html` | `aispace/content/hardware/73.yaml` | [x] |
| 56 | B03 | hardware | 74 | Smart Forest Fire Detection and Alert System | college | be,final-year | keep | `productinfo/hardware/74-smart-forest-fire-detection-and-alert-system/index.html` | `aispace/content/hardware/74.yaml` | [x] |
| 57 | B03 | hardware | 75 | Smart RFID-Based Attendance and Access Management System | college | diploma,be | keep | `productinfo/hardware/75-smart-rfid-based-attendance-and-access-management-system/index.html` | `aispace/content/hardware/75.yaml` | [x] |
| 58 | B03 | hardware | 76 | IoT-Based Smart Locker System with Remote Access | college | be,final-year | keep | `productinfo/hardware/76-iot-based-smart-locker-system-with-remote-access/index.html` | `aispace/content/hardware/76.yaml` | [x] |
| 59 | B03 | hardware | 77 | Smart Wearable Navigation Assistant for Blind People | college | be,final-year | keep | `productinfo/hardware/77-smart-wearable-navigation-assistant-for-blind-people/index.html` | `aispace/content/hardware/77.yaml` | [x] |
| 60 | B03 | hardware | 78 | Smart IV Drip Rate Monitoring and Alert System | college | be,final-year | keep | `productinfo/hardware/78-smart-iv-drip-rate-monitoring-and-alert-system/index.html` | `aispace/content/hardware/78.yaml` | [x] |
| 61 | B04 | hardware | 79 | Wearable Health Vitals Monitoring Band with Emergency SOS | college | be,final-year | keep | `productinfo/hardware/79-wearable-health-vitals-monitoring-band-with-emergency-sos/index.html` | `aispace/content/hardware/79.yaml` | [x] |
| 62 | B04 | hardware | 80 | Automated Poultry Farm Climate and Feed Monitoring System | college | diploma,be | keep | `productinfo/hardware/80-automated-poultry-farm-climate-and-feed-monitoring-system/index.html` | `aispace/content/hardware/80.yaml` | [x] |
| 63 | B04 | hardware | 81 | Smart Drip Irrigation Control System based on Soil Moisture and Weather Forecast | college | diploma,be | keep | `productinfo/hardware/81-smart-drip-irrigation-control-system-based-on-soil-moisture/index.html` | `aispace/content/hardware/81.yaml` | [x] |
| 64 | B04 | hardware | 82 | IoT-Based Smart Fire Extinguisher Cabinet with Auto Alert | college | be,final-year | keep | `productinfo/hardware/82-iot-based-smart-fire-extinguisher-cabinet-with-auto-alert/index.html` | `aispace/content/hardware/82.yaml` | [x] |
| 65 | B04 | hardware | 83 | Smart Home Intrusion Detection and Automated Response System | college | be,final-year | keep | `productinfo/hardware/83-smart-home-intrusion-detection-and-automated-response-system/index.html` | `aispace/content/hardware/83.yaml` | [x] |
| 66 | B04 | hardware | 84 | Solar-Powered Smart Dustbin with Fill-Level Monitoring | college | be,final-year | keep | `productinfo/hardware/84-solar-powered-smart-dustbin-with-fill-level-monitoring/index.html` | `aispace/content/hardware/84.yaml` | [x] |
| 67 | B04 | hardware | 85 | IoT-Based Smart Helmet for Rider Safety and Accident Alert | college | be,final-year | keep | `productinfo/hardware/85-iot-based-smart-helmet-for-rider-safety-and-accident-alert/index.html` | `aispace/content/hardware/85.yaml` | [x] |
| 68 | B04 | hardware | 86 | Smart Library Book Tracking and Automated Return System using RFID | college | be,final-year | keep | `productinfo/hardware/86-smart-library-book-tracking-and-automated-return-system-usin/index.html` | `aispace/content/hardware/86.yaml` | [x] |
| 69 | B04 | hardware | 87 | AI-Based Smart Traffic Signal Control System for Congestion Management | college | be,final-year | keep | `productinfo/hardware/87-ai-based-smart-traffic-signal-control-system-for-congestion/index.html` | `aispace/content/hardware/87.yaml` | [x] |
| 70 | B05 | electrical | 1 | IoT Smart Energy Meter with ESP32 and Blynk | college | diploma,be | keep | `productinfo/electrical/1-iot-smart-energy-meter-with-esp32-and-blynk/index.html` | `aispace/content/electrical/1.yaml` | [x] |
| 71 | B05 | electrical | 2 | PZEM-004T MQTT Energy Meter with SMS Alerts | college | diploma,be | keep | `productinfo/electrical/2-pzem-004t-mqtt-energy-meter-with-sms-alerts/index.html` | `aispace/content/electrical/2.yaml` | [x] |
| 72 | B05 | electrical | 3 | Arduino MPPT Solar Charge Controller | college | be,final-year | keep | `productinfo/electrical/3-arduino-mppt-solar-charge-controller/index.html` | `aispace/content/electrical/3.yaml` | [x] |
| 73 | B05 | electrical | 4 | DIY 1 kW ESP32 MPPT Solar Charge Controller | college | final-year,pg | keep | `productinfo/electrical/4-diy-1-kw-esp32-mppt-solar-charge-controller/index.html` | `aispace/content/electrical/4.yaml` | [x] |
| 74 | B05 | electrical | 5 | Automatic Solar Tracker | college | diploma,be | keep | `productinfo/electrical/5-automatic-solar-tracker/index.html` | `aispace/content/electrical/5.yaml` | [x] |
| 75 | B05 | electrical | 6 | Solar UPS with Automatic Changeover | college | be,final-year | keep | `productinfo/electrical/6-solar-ups-with-automatic-changeover/index.html` | `aispace/content/electrical/6.yaml` | [x] |
| 76 | B05 | electrical | 7 | Solar Water Pumping System | college | be,final-year | keep | `productinfo/electrical/7-solar-water-pumping-system/index.html` | `aispace/content/electrical/7.yaml` | [x] |
| 77 | B05 | electrical | 8 | Hybrid Wind-Solar Power Generator | college | be,final-year | keep | `productinfo/electrical/8-hybrid-wind-solar-power-generator/index.html` | `aispace/content/electrical/8.yaml` | [x] |
| 78 | B05 | electrical | 9 | Microgrid Energy Manager (Islanded / Grid-Connected) | college | final-year,pg | keep | `productinfo/electrical/9-microgrid-energy-manager-islanded-grid-connected/index.html` | `aispace/content/electrical/9.yaml` | [x] |
| 79 | B05 | electrical | 10 | Sine Wave Inverter with PIC and SG3524 | college | be,final-year | keep | `productinfo/electrical/10-sine-wave-inverter-with-pic-and-sg3524/index.html` | `aispace/content/electrical/10.yaml` | [x] |
| 80 | B05 | electrical | 11 | Three-Phase Sine Inverter with Arduino | college | final-year,pg | keep | `productinfo/electrical/11-three-phase-sine-inverter-with-arduino/index.html` | `aispace/content/electrical/11.yaml` | [x] |
| 81 | B05 | electrical | 12 | SimpleFOC BLDC Servo Drive | college | final-year,pg | keep | `productinfo/electrical/12-simplefoc-bldc-servo-drive/index.html` | `aispace/content/electrical/12.yaml` | [x] |
| 82 | B05 | electrical | 13 | Soft Starter for Three-Phase Induction Motor | college | be,final-year | keep | `productinfo/electrical/13-soft-starter-for-three-phase-induction-motor/index.html` | `aispace/content/electrical/13.yaml` | [x] |
| 83 | B05 | electrical | 14 | Regenerative Braking E-Bike with BMS | college | be,final-year | keep | `productinfo/electrical/14-regenerative-braking-e-bike-with-bms/index.html` | `aispace/content/electrical/14.yaml` | [x] |
| 84 | B05 | electrical | 15 | Wireless BMS for EV Battery Packs | college | final-year,pg | keep | `productinfo/electrical/15-wireless-bms-for-ev-battery-packs/index.html` | `aispace/content/electrical/15.yaml` | [x] |
| 85 | B05 | electrical | 16 | DIY Qi Wireless Charging Pad | college | diploma,be | keep | `productinfo/electrical/16-diy-qi-wireless-charging-pad/index.html` | `aispace/content/electrical/16.yaml` | [x] |
| 86 | B05 | electrical | 17 | ZVS Royer Wireless Power Transmitter | college | diploma,be | keep | `productinfo/electrical/17-zvs-royer-wireless-power-transmitter/index.html` | `aispace/content/electrical/17.yaml` | [x] |
| 87 | B05 | electrical | 18 | ESP32 Power Monitor with Automatic Power Factor Correction | college | be,final-year | keep | `productinfo/electrical/18-esp32-power-monitor-with-automatic-power-factor-correction/index.html` | `aispace/content/electrical/18.yaml` | [x] |
| 88 | B05 | electrical | 19 | NILM Appliance Identifier from Harmonic Signatures | college | final-year,pg | keep | `productinfo/electrical/19-nilm-appliance-identifier-from-harmonic-signatures/index.html` | `aispace/content/electrical/19.yaml` | [x] |
| 89 | B05 | electrical | 20 | LoRa-Based Transformer Health Monitoring | college | be,final-year | keep | `productinfo/electrical/20-lora-based-transformer-health-monitoring/index.html` | `aispace/content/electrical/20.yaml` | [x] |
| 90 | B06 | electrical | 21 | Smart IoT Earth Leakage Circuit Breaker with Auto Recloser | college | be,final-year | keep | `productinfo/electrical/21-smart-iot-earth-leakage-circuit-breaker-with-auto-recloser/index.html` | `aispace/content/electrical/21.yaml` | [x] |
| 91 | B06 | electrical | 22 | Series Arc Fault Detector | college | final-year,pg | keep | `productinfo/electrical/22-series-arc-fault-detector/index.html` | `aispace/content/electrical/22.yaml` | [x] |
| 92 | B06 | electrical | 23 | Ball and Beam PID Balancer | college | be,final-year | keep | `productinfo/electrical/23-ball-and-beam-pid-balancer/index.html` | `aispace/content/electrical/23.yaml` | [x] |
| 93 | B06 | electrical | 24 | Inverted Pendulum Stabiliser | college | final-year,pg | keep | `productinfo/electrical/24-inverted-pendulum-stabiliser/index.html` | `aispace/content/electrical/24.yaml` | [x] |
| 94 | B06 | electrical | 25 | Smartphone ECG Monitor with AD8232 and ESP32 | college | be,final-year | keep | `productinfo/electrical/25-smartphone-ecg-monitor-with-ad8232-and-esp32/index.html` | `aispace/content/electrical/25.yaml` | [x] |
| 95 | B06 | electrical | 26 | Real-Time FFT Spectrum Analyser on ESP32 | college | be,final-year | keep | `productinfo/electrical/26-real-time-fft-spectrum-analyser-on-esp32/index.html` | `aispace/content/electrical/26.yaml` | [x] |
| 96 | B06 | electrical | 27 | IoT-Based DIY PLC System | college | be,final-year | keep | `productinfo/electrical/27-iot-based-diy-plc-system/index.html` | `aispace/content/electrical/27.yaml` | [x] |
| 97 | B06 | electrical | 28 | IoT Smart Grid Monitor | college | be,final-year | keep | `productinfo/electrical/28-iot-smart-grid-monitor/index.html` | `aispace/content/electrical/28.yaml` | [x] |
| 98 | B06 | electrical | 29 | Grid Stability Study with High Solar PV Share | college | final-year,pg | keep | `productinfo/electrical/29-grid-stability-study-with-high-solar-pv-share/index.html` | `aispace/content/electrical/29.yaml` | [x] |
| 99 | B06 | electrical | 30 | Solar Microgrid with Load Prioritisation | college | be,final-year | keep | `productinfo/electrical/30-solar-microgrid-with-load-prioritisation/index.html` | `aispace/content/electrical/30.yaml` | [x] |
| 100 | B06 | electrical | 31 | Short-Circuit Current Predictor with Neural Networks | college | final-year,pg | keep | `productinfo/electrical/31-short-circuit-current-predictor-with-neural-networks/index.html` | `aispace/content/electrical/31.yaml` | [x] |
| 101 | B06 | electrical | 32 | STATCOM for Power Quality Improvement | college | final-year,pg | keep | `productinfo/electrical/32-statcom-for-power-quality-improvement/index.html` | `aispace/content/electrical/32.yaml` | [x] |
| 102 | B06 | electrical | 33 | Open-Source Microgrid SCADA Testbed | college | be,final-year | keep | `productinfo/electrical/33-open-source-microgrid-scada-testbed/index.html` | `aispace/content/electrical/33.yaml` | [x] |
| 103 | B06 | electrical | 34 | Microgrid Power Hardware-in-the-Loop Rig | college | final-year,pg | keep | `productinfo/electrical/34-microgrid-power-hardware-in-the-loop-rig/index.html` | `aispace/content/electrical/34.yaml` | [x] |
| 104 | B06 | electrical | 35 | Teaching Microgrid Hardware Kit | college | final-year,pg | keep | `productinfo/electrical/35-teaching-microgrid-hardware-kit/index.html` | `aispace/content/electrical/35.yaml` | [x] |
| 105 | B06 | electrical | 36 | Open-Source Residential Battery Management Controller | college | final-year,pg | keep | `productinfo/electrical/36-open-source-residential-battery-management-controller/index.html` | `aispace/content/electrical/36.yaml` | [x] |
| 106 | B06 | electrical | 37 | Solar Data Logger with Arduino | college | diploma,be | keep | `productinfo/electrical/37-solar-data-logger-with-arduino/index.html` | `aispace/content/electrical/37.yaml` | [x] |
| 107 | B06 | electrical | 38 | LabVIEW PV Monitoring with DAQ | college | be,final-year | keep | `productinfo/electrical/38-labview-pv-monitoring-with-daq/index.html` | `aispace/content/electrical/38.yaml` | [x] |
| 108 | B06 | electrical | 39 | Off-Grid Rural Power System Design | college | be,final-year | keep | `productinfo/electrical/39-off-grid-rural-power-system-design/index.html` | `aispace/content/electrical/39.yaml` | [x] |
| 109 | B06 | electrical | 40 | Micro-Hydro Power Generator | college | be,final-year | keep | `productinfo/electrical/40-micro-hydro-power-generator/index.html` | `aispace/content/electrical/40.yaml` | [x] |
| 110 | B07 | electrical | 41 | Solar EV Charging Station | college | be,final-year | keep | `productinfo/electrical/41-solar-ev-charging-station/index.html` | `aispace/content/electrical/41.yaml` | [x] |
| 111 | B07 | electrical | 42 | Hybrid Battery-Supercapacitor Power Smoothing | college | final-year,pg | keep | `productinfo/electrical/42-hybrid-battery-supercapacitor-power-smoothing/index.html` | `aispace/content/electrical/42.yaml` | [x] |
| 112 | B07 | electrical | 43 | BQ24650 MPPT Charger PCB | college | final-year,pg | keep | `productinfo/electrical/43-bq24650-mppt-charger-pcb/index.html` | `aispace/content/electrical/43.yaml` | [x] |
| 113 | B07 | electrical | 44 | MPPT Design Walkthrough with Arduino | college | be,final-year | keep | `productinfo/electrical/44-mppt-design-walkthrough-with-arduino/index.html` | `aispace/content/electrical/44.yaml` | [x] |
| 114 | B07 | electrical | 45 | Synchronous Buck MPPT Controller (Video Series Build) | college | be,final-year | keep | `productinfo/electrical/45-synchronous-buck-mppt-controller-video-series-build/index.html` | `aispace/content/electrical/45.yaml` | [x] |
| 115 | B07 | electrical | 46 | PV Power Forecasting with LSTM | college | be,final-year | keep | `productinfo/electrical/46-pv-power-forecasting-with-lstm/index.html` | `aispace/content/electrical/46.yaml` | [x] |
| 116 | B07 | electrical | 47 | PWM vs MPPT Charge Controller Comparison | college | diploma,be | keep | `productinfo/electrical/47-pwm-vs-mppt-charge-controller-comparison/index.html` | `aispace/content/electrical/47.yaml` | [x] |
| 117 | B07 | electrical | 48 | Energy-Efficient Street Lighting | college | diploma,be | keep | `productinfo/electrical/48-energy-efficient-street-lighting/index.html` | `aispace/content/electrical/48.yaml` | [x] |
| 118 | B07 | electrical | 49 | DC-DC Boost Converter for Solar Charger | college | be,final-year | keep | `productinfo/electrical/49-dc-dc-boost-converter-for-solar-charger/index.html` | `aispace/content/electrical/49.yaml` | [x] |
| 119 | B07 | electrical | 50 | Bidirectional DC-DC Converter for Energy Storage | college | final-year,pg | keep | `productinfo/electrical/50-bidirectional-dc-dc-converter-for-energy-storage/index.html` | `aispace/content/electrical/50.yaml` | [x] |
| 120 | B07 | electrical | 51 | Resonant LLC DC-DC Converter | college | final-year,pg | keep | `productinfo/electrical/51-resonant-llc-dc-dc-converter/index.html` | `aispace/content/electrical/51.yaml` | [x] |
| 121 | B07 | electrical | 52 | Grid-Tied Three-Phase Inverter | college | final-year,pg | keep | `productinfo/electrical/52-grid-tied-three-phase-inverter/index.html` | `aispace/content/electrical/52.yaml` | [x] |
| 122 | B08 | science | 3 | Paper Plate Sundial | school | class-1-4,class-5-7 | keep | `productinfo/science/3-paper-plate-sundial/index.html` | `aispace/content/science/3.yaml` | [x] |
| 123 | B08 | science | 4 | Balloon-Powered Car | school | class-1-4,class-5-7 | keep | `productinfo/science/4-balloon-powered-car/index.html` | `aispace/content/science/4.yaml` | [x] |
| 124 | B08 | science | 7 | Magnet Fishing Game | school | class-1-4 | keep | `productinfo/science/7-magnet-fishing-game/index.html` | `aispace/content/science/7.yaml` | [x] |
| 125 | B08 | science | 8 | Water Filtration Model with Sand and Charcoal | school | class-5-7 | keep | `productinfo/science/8-water-filtration-model-with-sand-and-charcoal/index.html` | `aispace/content/science/8.yaml` | [x] |
| 126 | B08 | science | 9 | Electric Circuit Quiz Board | school | class-5-7 | keep | `productinfo/science/9-electric-circuit-quiz-board/index.html` | `aispace/content/science/9.yaml` | [x] |
| 127 | B08 | science | 10 | Electromagnet Crane Model | school | class-5-7,class-8-10 | keep | `productinfo/science/10-electromagnet-crane-model/index.html` | `aispace/content/science/10.yaml` | [x] |
| 128 | B08 | science | 11 | Hydraulic Arm Using Syringes | school | class-5-7,class-8-10 | keep | `productinfo/science/11-hydraulic-arm-using-syringes/index.html` | `aispace/content/science/11.yaml` | [x] |
| 129 | B08 | science | 13 | Pizza Box Solar Oven | school | class-5-7,class-8-10 | keep | `productinfo/science/13-pizza-box-solar-oven/index.html` | `aispace/content/science/13.yaml` | [x] |
| 130 | B08 | science | 15 | Automatic Street Light Using LDR and Transistor | school | class-8-10 | keep | `productinfo/science/15-automatic-street-light-using-ldr-and-transistor/index.html` | `aispace/content/science/15.yaml` | [x] |
| 131 | B08 | science | 16 | Rain Alarm Using a Simple Sensor Circuit | school | class-8-10 | keep | `productinfo/science/16-rain-alarm-using-a-simple-sensor-circuit/index.html` | `aispace/content/science/16.yaml` | [x] |
| 132 | B08 | science | 17 | Wind Turbine Model Generating Electricity | school | class-8-10 | keep | `productinfo/science/17-wind-turbine-model-generating-electricity/index.html` | `aispace/content/science/17.yaml` | [x] |
| 133 | B08 | science | 18 | Periscope and Kaleidoscope: Reflection of Light | school | class-8-10,class-5-7 | keep | `productinfo/science/18-periscope-and-kaleidoscope-reflection-of-light/index.html` | `aispace/content/science/18.yaml` | [x] |
| 134 | B08 | science | 20 | Smart Dustbin with Arduino and Ultrasonic Sensor | school | class-8-10,class-11-12 | keep | `productinfo/science/20-smart-dustbin-with-arduino-and-ultrasonic-sensor/index.html` | `aispace/content/science/20.yaml` | [x] |
| 135 | B08 | science | 21 | Drip Irrigation Model with Plastic Bottles | school | class-8-10 | keep | `productinfo/science/21-drip-irrigation-model-with-plastic-bottles/index.html` | `aispace/content/science/21.yaml` | [x] |
| 136 | B08 | science | 23 | Electromagnetic Induction Shake Torch Model | school | class-11-12,class-8-10 | keep | `productinfo/science/23-electromagnetic-induction-shake-torch-model/index.html` | `aispace/content/science/23.yaml` | [x] |
| 137 | B08 | science | 24 | Arduino Automatic Plant Watering System | school | class-11-12,class-8-10 | keep | `productinfo/science/24-arduino-automatic-plant-watering-system/index.html` | `aispace/content/science/24.yaml` | [x] |
| 138 | B08 | science | 26 | Arduino Heat and Smoke Alarm | school | class-11-12,class-8-10 | keep | `productinfo/science/26-arduino-heat-and-smoke-alarm/index.html` | `aispace/content/science/26.yaml` | [x] |
| 139 | B08 | science | 27 | Maglev Train Model with Ceramic Magnets | school | class-11-12,class-8-10 | keep | `productinfo/science/27-maglev-train-model-with-ceramic-magnets/index.html` | `aispace/content/science/27.yaml` | [x] |
| 140 | B08 | science | 29 | Arduino Pulse Rate Monitor | school | class-11-12 | keep | `productinfo/science/29-arduino-pulse-rate-monitor/index.html` | `aispace/content/science/29.yaml` | [x] |
| 141 | B08 | science | 30 | Classroom Temperature Data Logger with Arduino and Python | school | class-11-12 | keep | `productinfo/science/30-classroom-temperature-data-logger-with-arduino-and-python/index.html` | `aispace/content/science/30.yaml` | [x] |
| 142 | B09 | science | 31 | Hydroelectric Power Plant Working Model | school | class-11-12,class-8-10 | keep | `productinfo/science/31-hydroelectric-power-plant-working-model/index.html` | `aispace/content/science/31.yaml` | [x] |
| 143 | B10 | craft | 24 | Origami Parrot | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/24-origami-parrot/index.html` | `aispace/content/craft/24.yaml` | [x] |
| 144 | B10 | craft | 30 | Origami Four-Leaf Flower | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/30-origami-four-leaf-flower/index.html` | `aispace/content/craft/30.yaml` | [x] |
| 145 | B10 | craft | 31 | Origami Aeroplane | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/31-origami-aeroplane/index.html` | `aispace/content/craft/31.yaml` | [x] |
| 146 | B10 | craft | 32 | Origami Bird | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/32-origami-bird/index.html` | `aispace/content/craft/32.yaml` | [x] |
| 147 | B10 | craft | 33 | Origami Chicken | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/33-origami-chicken/index.html` | `aispace/content/craft/33.yaml` | [x] |
| 148 | B10 | craft | 34 | Origami Crab | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/34-origami-crab/index.html` | `aispace/content/craft/34.yaml` | [x] |
| 149 | B10 | craft | 35 | Origami Dino | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/35-origami-dino/index.html` | `aispace/content/craft/35.yaml` | [x] |
| 150 | B10 | craft | 36 | Origami Dragon Bird | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/36-origami-dragon-bird/index.html` | `aispace/content/craft/36.yaml` | [x] |
| 151 | B10 | craft | 37 | Origami Dragon Butterfly | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/37-origami-dragon-butterfly/index.html` | `aispace/content/craft/37.yaml` | [x] |
| 152 | B10 | craft | 38 | Origami Dragonfly | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/38-origami-dragonfly/index.html` | `aispace/content/craft/38.yaml` | [x] |
| 153 | B10 | craft | 39 | Origami Fish | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/39-origami-fish/index.html` | `aispace/content/craft/39.yaml` | [x] |
| 154 | B10 | craft | 40 | Origami Flowers | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/40-origami-flowers/index.html` | `aispace/content/craft/40.yaml` | [x] |
| 155 | B10 | craft | 41 | Origami Fox | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/41-origami-fox/index.html` | `aispace/content/craft/41.yaml` | [x] |
| 156 | B10 | craft | 42 | Origami Frog | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/42-origami-frog/index.html` | `aispace/content/craft/42.yaml` | [x] |
| 157 | B10 | craft | 43 | Origami Heart | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/43-origami-heart/index.html` | `aispace/content/craft/43.yaml` | [x] |
| 158 | B10 | craft | 44 | Origami Jellyfish | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/44-origami-jellyfish/index.html` | `aispace/content/craft/44.yaml` | [x] |
| 159 | B10 | craft | 45 | Origami Monkey | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/45-origami-monkey/index.html` | `aispace/content/craft/45.yaml` | [x] |
| 160 | B10 | craft | 46 | Paper Dino Origami | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/46-paper-dino-origami/index.html` | `aispace/content/craft/46.yaml` | [x] |
| 161 | B10 | craft | 47 | Origami Pikachu | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/47-origami-pikachu/index.html` | `aispace/content/craft/47.yaml` | [x] |
| 162 | B10 | craft | 48 | Origami Plant Pot | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/48-origami-plant-pot/index.html` | `aispace/content/craft/48.yaml` | [x] |
| 163 | B11 | craft | 49 | Origami Pond Fish | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/49-origami-pond-fish/index.html` | `aispace/content/craft/49.yaml` | [x] |
| 164 | B11 | craft | 50 | Origami Puppy | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/50-origami-puppy/index.html` | `aispace/content/craft/50.yaml` | [x] |
| 165 | B11 | craft | 51 | Origami T-Rex | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/51-origami-t-rex/index.html` | `aispace/content/craft/51.yaml` | [x] |
| 166 | B11 | craft | 52 | Origami Tulip | school | class-1-4,class-5-7 | rewrite | `productinfo/craft/52-origami-tulip/index.html` | `aispace/content/craft/52.yaml` | [x] |
| 167 | B11 | craft | 53 | Pipe Cleaner Snails | school | class-1-4,class-5-7 | keep | `productinfo/craft/53-pipe-cleaner-snails/index.html` | `aispace/content/craft/53.yaml` | [x] |
| 168 | B11 | craft | 54 | Pipe Cleaner Letter Flower Stem | school | class-1-4,class-5-7 | keep | `productinfo/craft/54-pipe-cleaner-letter-flower-stem/index.html` | `aispace/content/craft/54.yaml` | [x] |
| 169 | B11 | craft | 55 | Pipe Cleaner Lotus Flower | school | class-5-7,class-8-10 | keep | `productinfo/craft/55-pipe-cleaner-lotus-flower/index.html` | `aispace/content/craft/55.yaml` | [x] |
| 170 | B11 | craft | 56 | Pipe Cleaner Lily Bouquet | school | class-5-7,class-8-10 | keep | `productinfo/craft/56-pipe-cleaner-lily-bouquet/index.html` | `aispace/content/craft/56.yaml` | [x] |
| 171 | B11 | craft | 57 | Pipe Cleaner Flower Vase Bouquet | school | class-1-4,class-5-7,class-8-10 | keep | `productinfo/craft/57-pipe-cleaner-flower-vase-bouquet/index.html` | `aispace/content/craft/57.yaml` | [x] |
| 172 | B11 | craft | 58 | Pipe Cleaner Flower Diya Holders | school | class-5-7,class-8-10 | keep | `productinfo/craft/58-pipe-cleaner-flower-diya-holders/index.html` | `aispace/content/craft/58.yaml` | [x] |
| 173 | B11 | craft | 59 | Pipe Cleaner Carnation Bunch | school | class-1-4,class-5-7 | keep | `productinfo/craft/59-pipe-cleaner-carnation-bunch/index.html` | `aispace/content/craft/59.yaml` | [x] |
| 174 | B11 | craft | 60 | Pipe Cleaner Flower Keychains | school | class-5-7,class-8-10 | keep | `productinfo/craft/60-pipe-cleaner-flower-keychains/index.html` | `aispace/content/craft/60.yaml` | [x] |
| 175 | B11 | craft | 61 | Pipe Cleaner Bunny and Chick | school | class-1-4 | keep | `productinfo/craft/61-pipe-cleaner-bunny-and-chick/index.html` | `aispace/content/craft/61.yaml` | [x] |
| 176 | B11 | craft | 62 | Pipe Cleaner Mini Fish | school | class-1-4,class-5-7 | keep | `productinfo/craft/62-pipe-cleaner-mini-fish/index.html` | `aispace/content/craft/62.yaml` | [x] |
| 177 | B12 | software | 25 | Resume Parser : AI Project | college | diploma,be | keep | `productinfo/software/25-resume-parser-ai-project/index.html` | `aispace/content/software/25.yaml` | [x] |
| 178 | B12 | software | 26 | AI Video Summarization and Quiz Generation Project | college | be,final-year | keep | `productinfo/software/26-ai-video-summarization-and-quiz-generation-project/index.html` | `aispace/content/software/26.yaml` | [x] |
| 179 | B12 | software | 27 | AI-Powered Recommendation System | college | be,final-year | keep | `productinfo/software/27-ai-powered-recommendation-system/index.html` | `aispace/content/software/27.yaml` | [x] |
| 180 | B12 | software | 28 | Question and Answering System using RAG : AI | college | be,final-year | keep | `productinfo/software/28-question-and-answering-system-using-rag-ai/index.html` | `aispace/content/software/28.yaml` | [x] |
| 181 | B12 | software | 29 | AI based Content Planner | college | be,final-year | keep | `productinfo/software/29-ai-based-content-planner/index.html` | `aispace/content/software/29.yaml` | [x] |
| 182 | B12 | software | 30 | Keyword Research using Genai | college | diploma,be | keep | `productinfo/software/30-keyword-research-using-genai/index.html` | `aispace/content/software/30.yaml` | [x] |
| 183 | B12 | software | 31 | PicQuery: Reverse Image Search and Insight Engine | college | be,final-year | keep | `productinfo/software/31-picquery-reverse-image-search-and-insight-engine/index.html` | `aispace/content/software/31.yaml` | [x] |
| 184 | B12 | software | 36 | WhatsApp Retention Marketing for Cafés | - | - | keep | `productinfo/software/36-whatsapp-retention-marketing-for-cafes/index.html` | `aispace/content/software/36.yaml` | [x] |
| 185 | B13 | simulation | 56 | Automated Parking Gate Controller | college | diploma,be | keep | `productinfo/simulation/56-automated-parking-gate-controller/index.html` | `aispace/content/simulation/56.yaml` | [x] |

---

# Part B: 48 new AI / ML projects (software #57–104, task 15)

These projects don't exist yet, so write **everything** for each one. Same rules as above, plus:

- Read 2–3 existing AI / ML pages first for tone and depth, e.g. `productinfo/software/28-question-and-answering-system-using-rag-ai/index.html` and `productinfo/software/41-phishing-url-detector/index.html` (a filled page with all sections).
- **name** and **id**: exactly as in the table. **highlight**: one sentence, built from the brief in the table.
- **tags**: start with the row's **Group tag** exactly, then 4–6 more lowercase tags. Never use another row's group tag (generative ai, nlp, computer vision, predictive analytics, recommendation system, speech ai), and never use these words (they route projects into the cyber security sections): security, cyber, threat, firewall, fraud, scam, phishing, malware, ransomware, password, encryption, pii, intrusion, forensic, honeypot.
- **difficulty**: beginner, intermediate or advanced. **time**: a range like `20-30 hrs`. **branches**: usually `[computer-it, ai-ds]` (add others only if they really fit, from: computer-it, ai-ds, extc-ece, electrical, mechanical, instrumentation, civil, automobile, biomedical). **levels**: from diploma, be, final-year, pg.
- **description** is always required here (overview, features, tech, steps, learn), and `tech` names the real stack (Python, scikit-learn, PyTorch/TensorFlow, OpenCV, Whisper, an LLM API or a local model, LangChain/LlamaIndex, Streamlit/Flask/React…). Prefer free or open-source options and say where a paid API can be swapped for a local model.
- **bom** = the software stack: `{qty: "1", part: "OpenCV", purpose: "Face detection and drawing"}`; datasets go here too (public datasets only, e.g. Kaggle/UCI, with their names).
- **note**: when the **Care** column has text, add a `note:` field (1–2 sentences, shown on the page as a responsible-use box) that covers it, and reflect it in the features or FAQ.

Extra fields for Part B, on top of the Part A format:

```yaml
highlight: One sentence.
tags: [generative ai, rag, flashcards, pdf, study tools]
difficulty: intermediate
time: "25-35 hrs"
branches: [computer-it, ai-ds]
levels: [be, final-year]
description:
  overview: ...
  features: [...]
  tech: One paragraph naming the stack.
  steps: [...]
  learn: [...]
note: >-   # only when the Care column has text
  ...
```

| # | Batch | ID | Group tag | Project | Brief | Care | Output file | Done |
|---|---|---|---|---|---|---|---|---|
| 1 | B14 | 57 | generative ai | AI Study Notes Generator | Turn lecture PDFs or slides into short notes, flashcards and practice questions. | - | `aispace/content/software/57.yaml` | [x] |
| 2 | B14 | 58 | generative ai | Mock Interview Coach | Ask role-specific questions, listen to the answers and give feedback on content and delivery. | - | `aispace/content/software/58.yaml` | [x] |
| 3 | B14 | 59 | generative ai | AI Cover Letter and Resume Tailor | Rewrite a resume and cover letter to match a job description without inventing experience. | Must never invent experience; say so in the features. | `aispace/content/software/59.yaml` | [x] |
| 4 | B14 | 60 | generative ai | Chat with Your Database | Convert plain-English questions into safe, read-only SQL and show the results as charts. | Read-only database user; explain the SQL-injection and prompt-injection safeguards. | `aispace/content/software/60.yaml` | [x] |
| 5 | B14 | 61 | generative ai | Meeting Minutes and Action Item Extractor | Transcribe a recording and list decisions, owners and due dates. | Record only with everyone's consent. | `aispace/content/software/61.yaml` | [x] |
| 6 | B14 | 62 | generative ai | Multi-Agent Travel Planner | Separate agents handle budget, route and stay, then combine them into one itinerary. | - | `aispace/content/software/62.yaml` | [x] |
| 7 | B14 | 63 | generative ai | AI Code Review Assistant | Comment on pull requests with likely bugs, style issues and suggested fixes. | - | `aispace/content/software/63.yaml` | [x] |
| 8 | B14 | 64 | generative ai | Personal Knowledge Base Chatbot | Search and question your own notes, with each answer linked to its source. | - | `aispace/content/software/64.yaml` | [x] |
| 9 | B14 | 65 | generative ai | RAG Evaluation Dashboard | Measure how accurate and grounded a question-answering system's replies are. | - | `aispace/content/software/65.yaml` | [x] |
| 10 | B14 | 66 | generative ai | College Helpdesk Chatbot | Answer admission, fee and timetable questions in English, Hindi and Marathi. | - | `aispace/content/software/66.yaml` | [x] |
| 11 | B14 | 67 | nlp | Fake News Detector | Classify news articles and highlight the phrases that influenced the result. | Present it as a helper that flags articles to check, not a final judge of truth. | `aispace/content/software/67.yaml` | [x] |
| 12 | B14 | 68 | nlp | Product Review Sentiment Analyzer | Summarize what customers like and dislike, feature by feature. | - | `aispace/content/software/68.yaml` | [x] |
| 13 | B14 | 69 | nlp | Customer Support Ticket Router | Tag incoming complaints by topic and urgency and send them to the right team. | - | `aispace/content/software/69.yaml` | [x] |
| 14 | B14 | 70 | nlp | Legal Document Simplifier | Explain rental agreements and policies in plain language and flag unusual clauses. | Add "not legal advice; consult a lawyer for decisions". | `aispace/content/software/70.yaml` | [x] |
| 15 | B14 | 71 | nlp | Regional Language Translator | Translate between English and Indian languages with a custom glossary. | - | `aispace/content/software/71.yaml` | [x] |
| 16 | B14 | 72 | nlp | Automatic Short Answer Grader | Score written answers against a model answer and explain the marks. | A teacher reviews and can override every mark. | `aispace/content/software/72.yaml` | [x] |
| 17 | B15 | 73 | nlp | Plagiarism and Paraphrase Detector | Find copied or reworded passages across student submissions. | - | `aispace/content/software/73.yaml` | [x] |
| 18 | B15 | 74 | computer vision | Face Recognition Attendance System | Mark class attendance from a camera, with consent and a manual correction screen. | Consent, secure storage and deletion of face data must be in the features. | `aispace/content/software/74.yaml` | [x] |
| 19 | B15 | 75 | computer vision | Sign Language to Text Translator | Recognize hand gestures from a webcam and show them as words. | Say which sign set it covers (e.g. a starter set of Indian Sign Language signs/alphabet). | `aispace/content/software/75.yaml` | [x] |
| 20 | B15 | 76 | computer vision | Plant Disease Detector | Identify crop diseases from a leaf photo and suggest next steps. | Suggestions are a first check; confirm with an agriculture officer. | `aispace/content/software/76.yaml` | [x] |
| 21 | B15 | 77 | computer vision | Helmet and Number Plate Detection | Spot riders without helmets in traffic video and read the plate. | Use public datasets or your own footage; handle plate data responsibly. | `aispace/content/software/77.yaml` | [x] |
| 22 | B15 | 78 | computer vision | Handwritten Answer Sheet Digitizer | Convert handwriting into editable text using OCR. | - | `aispace/content/software/78.yaml` | [x] |
| 23 | B15 | 79 | computer vision | Invoice and Receipt Data Extractor | Read bills and export vendor, date, tax and total to a spreadsheet. | - | `aispace/content/software/79.yaml` | [x] |
| 24 | B15 | 80 | computer vision | Driver Drowsiness Alert | Track eye closure and yawning and sound an alarm. | A driver aid only; never a reason to keep driving when tired. | `aispace/content/software/80.yaml` | [x] |
| 25 | B15 | 81 | computer vision | Yoga and Gym Posture Corrector | Use pose estimation to count repetitions and point out wrong form. | - | `aispace/content/software/81.yaml` | [x] |
| 26 | B15 | 82 | computer vision | Waste Sorting Classifier | Identify plastic, paper, metal and wet waste from a camera image. | - | `aispace/content/software/82.yaml` | [x] |
| 27 | B15 | 83 | computer vision | Road Pothole Detector | Find potholes in dashcam footage and mark them on a map. | - | `aispace/content/software/83.yaml` | [x] |
| 28 | B15 | 84 | computer vision | Crowd Counting and Queue Monitor | Estimate how busy a canteen or counter is in real time. | Counts people only; no face recognition or identification. | `aispace/content/software/84.yaml` | [x] |
| 29 | B15 | 85 | computer vision | Virtual Mouse with Hand Gestures | Move the cursor and click using only a webcam. | - | `aispace/content/software/85.yaml` | [x] |
| 30 | B15 | 86 | predictive analytics | Student Performance Predictor | Identify students who may need help early, with the reasons shown. | Used to offer help, never to label or punish students; anonymised data. | `aispace/content/software/86.yaml` | [x] |
| 31 | B15 | 87 | predictive analytics | House Price Estimator | Predict prices from location and features and compare several regression models. | - | `aispace/content/software/87.yaml` | [x] |
| 32 | B15 | 88 | predictive analytics | Sales Demand Forecasting | Predict next month's stock needs for a small shop. | - | `aispace/content/software/88.yaml` | [x] |
| 33 | B16 | 89 | predictive analytics | Loan Approval Predictor with Bias Check | Score applications and test whether the model treats groups fairly. | Public dataset; fairness metrics; a learning project, not a lending tool. | `aispace/content/software/89.yaml` | [x] |
| 34 | B16 | 90 | predictive analytics | Customer Churn Prediction | Find customers likely to leave and suggest how to keep them. | - | `aispace/content/software/90.yaml` | [x] |
| 35 | B16 | 91 | predictive analytics | Crop Yield and Recommendation System | Suggest crops from soil, rainfall and temperature data. | Group tag is predictive analytics (not recommendation system). | `aispace/content/software/91.yaml` | [x] |
| 36 | B16 | 92 | predictive analytics | Electricity Consumption Forecaster | Predict household usage and estimate the next bill. | - | `aispace/content/software/92.yaml` | [x] |
| 37 | B16 | 93 | predictive analytics | Air Quality Prediction | Forecast pollution levels for a city from weather and past readings. | - | `aispace/content/software/93.yaml` | [x] |
| 38 | B16 | 94 | predictive analytics | Disease Risk Screening Tool | Estimate diabetes or heart risk from public datasets, for learning only and not diagnosis. | Must say clearly: for learning only, not a diagnosis; see a doctor. | `aispace/content/software/94.yaml` | [x] |
| 39 | B16 | 95 | predictive analytics | Used Car Price Predictor | Estimate resale value from age, mileage, fuel type and condition. | - | `aispace/content/software/95.yaml` | [x] |
| 40 | B16 | 96 | recommendation system | Movie Recommendation Engine | Suggest films using ratings and similarity, and compare both methods. | - | `aispace/content/software/96.yaml` | [x] |
| 41 | B16 | 97 | recommendation system | Course and Career Path Recommender | Suggest skills and courses based on a student's goals and current level. | - | `aispace/content/software/97.yaml` | [x] |
| 42 | B16 | 98 | recommendation system | Recipe Suggester from Ingredients | Recommend dishes from what is in the kitchen. | - | `aispace/content/software/98.yaml` | [x] |
| 43 | B16 | 99 | recommendation system | Visual Product Search | Upload a photo and find similar items in a shop's catalog. | Group tag is recommendation system; don't add "computer vision" as a tag. | `aispace/content/software/99.yaml` | [x] |
| 44 | B16 | 100 | recommendation system | Music Recommender by Mood | Build playlists from audio features and the listener's chosen mood. | - | `aispace/content/software/100.yaml` | [x] |
| 45 | B16 | 101 | speech ai | Voice Controlled Desktop Assistant | Open apps, search and set reminders by speaking. | - | `aispace/content/software/101.yaml` | [x] |
| 46 | B16 | 102 | speech ai | Speech Emotion Recognition | Detect emotions such as anger or happiness from voice clips. | - | `aispace/content/software/102.yaml` | [x] |
| 47 | B16 | 103 | speech ai | Pronunciation Practice App | Compare a learner's speech with the target and highlight weak sounds. | - | `aispace/content/software/103.yaml` | [x] |
| 48 | B16 | 104 | speech ai | Bird and Animal Sound Identifier | Recognize species from short recordings. | - | `aispace/content/software/104.yaml` | [x] |

---

# Part C: 29 new Basic electronics projects (hardware #122–150, task 16)

New projects: write **everything**, in the **Part B format** (highlight, tags, difficulty, time, branches, levels, full description, abstract, applications, bom, faq, viva, included), with these differences:

- Read 2–3 existing pages first for tone, e.g. `productinfo/hardware/52-smart-staircase-lighting-system/index.html` and a filled hardware page such as `productinfo/hardware/113-fish-pond-water-monitor/index.html`.
- These are **beginner circuits** (some intermediate: metal detector, amplifier, motor controller, music LEDs). Audience is college: **levels** `[diploma, be]` (first-year and diploma students); **branches** mostly `[extc-ece, electrical]`, add instrumentation where it fits.
- **tags**: start with the row's **Group tag** exactly (led circuits, alarm circuits, sound and games, motor control), then 4–6 more lowercase tags such as the main ICs (555 timer, 4017, lm386, bc547, ldr). Never use another row's group tag. Never use these words, which route projects into other sections: iot, esp32, wifi, wi-fi, cloud, blynk, firebase, thingspeak, robot, rover, smart car, health, medical, patient, elderly, agriculture, farm, crop, irrigation, seed, greenhouse, soil quality.
- Prefer the **classic discrete/IC circuit** named in the brief (555, 4017, LM386, transistors, LDR, thermistor). Mention an Arduino version only as an optional extension, unless the brief needs one (e.g. PWM dimmer can be 555 or Arduino: pick one main build and mention the other).
- **bom**: real components with values (e.g. `{qty: "2", part: "10 kΩ resistor", purpose: "..."}`), plus breadboard/PCB, battery or adapter, wires. 6–15 rows. No prices.
- **how it works / viva**: explain the actual electronics (astable vs monostable 555, transistor as a switch, voltage divider with an LDR, hysteresis, PWM duty cycle, LC oscillators…) at a first-year level, correct values and formulas (e.g. 555 frequency f ≈ 1.44 / ((R1 + 2R2)·C)).
- **Care** column: `safety:` text goes into the `safety` field; other text is a tagging instruction for you.

| # | Batch | ID | Group tag | Project | Brief | Care | Output file | Done |
|---|---|---|---|---|---|---|---|---|
| 1 | B17 | 122 | led circuits | LED Chaser | Running lights built with a 555 timer and a 4017 counter. | - | `aispace/content/hardware/122.yaml` | [x] |
| 2 | B17 | 123 | led circuits | Traffic Light Sequencer | Cycle red, yellow and green with adjustable timing. | - | `aispace/content/hardware/123.yaml` | [x] |
| 3 | B17 | 124 | led circuits | Automatic Night Lamp | An LDR and transistor switch a light on after dark. | safety: if it switches a mains lamp, it must go through a relay module in a closed box under supervision; the default build uses an LED lamp on low voltage. | `aispace/content/hardware/124.yaml` | [x] |
| 4 | B17 | 125 | led circuits | LED Blinker | A first astable circuit using a 555 or two transistors. | - | `aispace/content/hardware/125.yaml` | [x] |
| 5 | B17 | 126 | led circuits | LED Dimmer | Control brightness with PWM. | - | `aispace/content/hardware/126.yaml` | [x] |
| 6 | B17 | 127 | led circuits | RGB Colour Mixer | Blend colours with three potentiometers. | - | `aispace/content/hardware/127.yaml` | [x] |
| 7 | B17 | 128 | led circuits | Electronic Candle | A flickering LED that can be blown out. | - | `aispace/content/hardware/128.yaml` | [x] |
| 8 | B17 | 129 | led circuits | Police Siren Light | Alternating red and blue flashes. | - | `aispace/content/hardware/129.yaml` | [x] |
| 9 | B17 | 130 | led circuits | Music Reactive LEDs | Lights that pulse with sound. | - | `aispace/content/hardware/130.yaml` | [x] |
| 10 | B17 | 131 | led circuits | Emergency Light | Turn on a battery lamp during a power cut. | safety: power-cut sensing uses a low-voltage DC adapter output, never mains directly; correct Li-ion/lead-acid charging and a fuse. | `aispace/content/hardware/131.yaml` | [x] |
| 11 | B17 | 132 | alarm circuits | Clap Switch | Toggle a load with two claps. | safety: the default load is low voltage; a mains load only through a relay module in a closed box under supervision. | `aispace/content/hardware/132.yaml` | [x] |
| 12 | B17 | 133 | alarm circuits | Laser Tripwire Alarm | Sound a buzzer when a beam is broken. | safety: use a low-power (class 1/2) laser module and never point it at eyes. | `aispace/content/hardware/133.yaml` | [x] |
| 13 | B17 | 134 | alarm circuits | Door Open Alarm | A magnetic switch triggers a chime. | - | `aispace/content/hardware/134.yaml` | [x] |
| 14 | B17 | 135 | alarm circuits | Touch Switch | Turn a light on with a fingertip. | safety: the touch plate must only ever connect to the low-voltage circuit. | `aispace/content/hardware/135.yaml` | [x] |
| 15 | B17 | 136 | alarm circuits | Heat Sensor Alarm | A thermistor warns when temperature rises. | - | `aispace/content/hardware/136.yaml` | [x] |
| 16 | B18 | 137 | alarm circuits | Rain Alarm | Beep when water bridges a sensor plate. | - | `aispace/content/hardware/137.yaml` | [x] |
| 17 | B18 | 138 | alarm circuits | Water Overflow Buzzer | A simple transistor probe for tanks. | - | `aispace/content/hardware/138.yaml` | [x] |
| 18 | B18 | 139 | alarm circuits | Dry Soil Indicator | Light an LED when a plant needs water. | Don't use the words irrigation, farm or crop in tags (they route to the agriculture sections). | `aispace/content/hardware/139.yaml` | [x] |
| 19 | B18 | 140 | alarm circuits | Metal Detector | Find coins and nails with a coil oscillator. | - | `aispace/content/hardware/140.yaml` | [x] |
| 20 | B18 | 141 | alarm circuits | Vibration Alarm | Sense knocks on a door or box. | - | `aispace/content/hardware/141.yaml` | [x] |
| 21 | B18 | 142 | alarm circuits | Panic Alarm | A loud latching siren on one press. | Don't use the words elderly, health or patient in tags (they route to the medical section). | `aispace/content/hardware/142.yaml` | [x] |
| 22 | B18 | 143 | sound and games | Buzz Wire Game | Guide a loop along a wire without touching it. | - | `aispace/content/hardware/143.yaml` | [x] |
| 23 | B18 | 144 | sound and games | Battery Level Indicator | LEDs show remaining charge. | - | `aispace/content/hardware/144.yaml` | [x] |
| 24 | B18 | 145 | sound and games | Electronic Doorbell | A 555 tone generator with a push button. | - | `aispace/content/hardware/145.yaml` | [x] |
| 25 | B18 | 146 | sound and games | Mini Piano | Buttons play notes through a speaker. | - | `aispace/content/hardware/146.yaml` | [x] |
| 26 | B18 | 147 | sound and games | Small Audio Amplifier | Drive a speaker with an LM386. | - | `aispace/content/hardware/147.yaml` | [x] |
| 27 | B18 | 148 | motor control | DC Motor Speed and Direction Controller | Change speed with PWM and reverse with switches. | - | `aispace/content/hardware/148.yaml` | [x] |
| 28 | B18 | 149 | motor control | Temperature Controlled Fan | Start a small fan when it gets warm. | - | `aispace/content/hardware/149.yaml` | [x] |
| 29 | B18 | 150 | motor control | IR Object Counter Turnstile | Count and gate objects passing a sensor. | - | `aispace/content/hardware/150.yaml` | [x] |

## Progress (2026-12-28)

- Validation of all 262 files: 0 real problems. Decisions applied at import: `kit` dropped from `included` on 112 files (no page mentions a kit; `report` kept: pages have a "Report Contents" section); #36 (café service) imported without viva questions (the agent's `needs_review` question).
- Imported (backup `dbbak/db.sqlite3.before-task14`): 185 updated, 77 inserted (software #57–104, hardware #122–150).
- Rebuild: 422 pages, 23,109 links 0 broken; all 77 new projects in their intended sections; detail sections on all 262 pages; mobile 375 px OK.
- Images attached for #57–104 and #122–140 (hmp_assets 5720adb). **#141–150 still on the placeholder.**
- Note: 233 of the content files were already in the folder when the agriculture batch was published, and went into commit 04c9402 with it.

Published 2026-12-28 in 7a59b83 (images: hmp_assets 5720adb, a9519a9); live check OK.
