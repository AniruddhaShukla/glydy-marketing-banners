# Glydy: Instagram post prompts for Marketing

Your first five posts all tell one story: the inbound aircraft (Where's My Flight). This pack covers the rest of the app. Every prompt below is ready to paste into the image project, and each one uses the same visual system so the grid stays consistent.

Real app screenshots are in `screenshots/`. They were taken in the iOS simulator on 6 Dec 2026, iPhone 17 Pro, dark mode, from a live flight (AA 1397 MIA→MCI).

---

## House style (paste at the top of every prompt)

> 1080×1080 Instagram post. Clean white background, generous margins (~96px). Top-left: a small rounded pill tag, pale teal fill (#E6F6F9), teal uppercase letter-spaced text (#1F7F8F). Headline in heavy Inter/SF Pro Display, tight tracking: line 1 in near-black navy (#111827), line 2 in Glydy teal (#2FB0C8). Body copy in medium grey (#4B5563), ~30px, max 3 lines. Optional big stat number in teal with a 2-line caption beside it. Glydy app icon (black rounded square, teal map-pin with cream plane, "Glydy" wordmark) placed in one corner with a soft shadow. Small grey footer line bottom-left. No gradients, no stock photos, no emoji.

**Phone-mockup variant** (for posts that use a screenshot): same layout, but put the screenshot inside a modern iPhone frame (Dynamic Island, thin black bezel). Tilt it 0–6°, let it bleed off the bottom or right edge, and add a soft drop shadow. Crop the screenshot to the card that matters. Never show the whole tall screen.

**Copy rules:** plain words, no jargon. Don't promise outcomes ("never be late"). Glydy predicts, it doesn't guarantee. Any stat that isn't from the app needs a source before it's published.

---

## 1. Live gate + delay alerts

- **Tag:** FLIGHT ALERTS
- **Screenshot:** `19-push-alerts-crop.png` (bottom alert: "Arrival gate change: DL3884")
- **Prompt:**
  > [House style, floating card instead of a phone] Headline: "Gate changed?" / "You knew first." Body: "Gate changes, delays, boarding and departure, pushed to your phone the moment they happen." Below the text, the real iOS notification at full width: "TIME SENSITIVE · Arrival gate change: DL3884 · Now arriving at Gate D4 in MSP (was Gate D6)". Don't show the phone's clock or carrier. Footer: "Glydy · Flight alerts".

## 2. Your gate, from above

- **Tag:** GATE VIEW
- **Screenshot:** `08-gate-satellite.png` (satellite view of MIA Concourse D with a yellow "D40" marker)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Tap your gate." / "See exactly where it is." Body: "One tap on your gate opens a satellite view of the concourse, with restrooms, food and water around it." The phone shows a satellite airport apron with parked jets and a single yellow "D40" pin on the terminal. Footer: "Glydy · Airport intelligence".

## 3. Food & restrooms near your gate (Assistant)

- **Tag:** GLYDY ASSISTANT
- **Screenshot:** `07-assistant.png` (chat answers "What's to eat near gate D40?" with a list + mini map)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "What's to eat" / "near gate D40?" Body: "Ask Glydy anything about your trip. It already knows your flight, your gate and your airport." The phone shows a chat bubble asking the question, then a card "Near Gate D40 · MIA · 2 found" listing La Carreta (94 m) and TGI Fridays (123 m) above a small map with teal fork-and-knife pins. Footer: "Glydy · Ask about your trip".

## 4. Pilot weather, in plain words

- **Tag:** PILOT WEATHER
- **Screenshot:** `03-conditions-pilot-weather.png` (green VFR badges, clouds, wind at MIA and MCI)
- **Prompt:**
  > [House style] Headline: "The weather pilots fly by." / "Now on your phone." Body: "Cloud ceiling, visibility, crosswind and storms forecast for your takeoff and landing. These are the same reports the cockpit reads." Below, draw a simple two-column card: "MIA · DEPARTURE" with green "VFR → VFR" badges, "Clouds None · Wind ESE 6 kt"; "MCI · ARRIVAL" with a green "VFR" badge, "Wind NNW 10 kt". Footer: "Glydy Plus · Pilot Weather".

## 5. Is anything going wrong today? (Conditions)

- **Tag:** AIRPORT CONDITIONS
- **Screenshot:** `03-conditions-pilot-weather.png` (top card: AA / MIA / MCI all "Normal")
- **Prompt:**
  > [House style] Headline: "Ground stop in Newark?" / "Know before you leave." Body: "FAA delays and ground stops at both your airports, plus your airline's on-time picture, all in one glance." Show three columns styled like a status board: "AA · AIRLINE", "EWR · DEPARTURE", "SFO · ARRIVAL". Two read green "Normal", one reads amber "Delays · 45 min". Footer: "Glydy Plus · Conditions".

## 6. Your travel year, in numbers (Stats) ⭐ best shareable post

- **Tag:** YOUR FLYING, IN NUMBERS
- **Screenshot:** `09-stats.png` (307 flights, 408,380 miles, world route map, "16.4× around the world")
- **Prompt:**
  > [House style, but dark: background #0B0F14, white headline line 1, teal line 2] Headline: "16× around the world." / "Glydy counted every mile." Body: "Flights, miles, hours aloft, airports and countries. Your whole flying life on one screen." Center: a dark world map with glowing teal great-circle arcs between hubs in North America, Europe and the Middle East. Beside it, big stats: "307 flights", "408,380 miles", "1,061 hours aloft". Footer: "Glydy · Stats".
- **Carousel idea:** Slide 2 uses `10-stats-more.png`: "1 in 4 of your flights were on United", drawn as a dot grid with one dot per flight. Slide 3: "72% of your flights arrived on time" as a green-to-red dot grid.

## 7. On-time record

- **Tag:** DELAY HISTORY
- **Screenshot:** `09-stats.png` (bottom: "72% of your flights arrived on time" dot grid) + `10-stats-more.png` (avg 35m late, worst 6h 36m)
- **Prompt:**
  > [House style] Headline: "Your worst delay:" / "6 hours 36 minutes." Body: "Glydy keeps score: how often you're on time, your average delay, and the one you'd rather forget." Under the headline, draw a grid of small rounded squares, mostly green, then yellow, orange and a few red at the end. Caption: "72% arrived on time". Footer: "Glydy · Stats".

## 8. Know your aircraft

- **Tag:** AIRCRAFT
- **Screenshot:** `04-aircraft-card.png` (white 737-800 illustration on a starry navy panel; ICAO B738 · 2/Jet)
- **Prompt:**
  > [House style] Headline: "Not just a flight number." / "A real airplane." Body: "See the exact aircraft type flying you tonight, and the tail number that's actually on its way." Center: a clean side-profile illustration of a white Boeing 737-800 on a deep navy panel with tiny stars. Below, in monospaced text: "B738 · 2 JET ENGINES · N973NN". Footer: "Glydy · Aircraft".

## 9. Time-zone math, done

- **Tag:** LANDING TIME
- **Screenshot:** `05-arrival-timezone.png` ("12:15 AM +1" with chip "−1 hr · That's 1:15 AM in Miami")
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Landing at 12:15 AM." / "That's 1:15 back home." Body: "Glydy shows the landing time where you land and where you left, so the 'I've landed' text goes out at a sensible hour." Crop the phone to the arrival card: green "ARRIVAL · MCI", huge "12:15 AM +1", a weather chip "35° Mostly Clear", and a lavender chip "−1 hr · That's 1:15 AM in Miami". Footer: "Glydy · Built for real trips".

## 10. Live Activities on your Lock Screen

- **Tag:** LIVE ACTIVITIES
- **Screenshot:** `15-live-activity-crop.png` (Lock Screen card: UA 2436, SFO → DEN, countdown, gate D9)
- **Prompt:**
  > [House style, floating card instead of a phone] Headline: "Your flight." / "Right on your Lock Screen." Body: "Countdown, gate and where your plane is, before you board." Below the text, the real Live Activity card at full width: "UA 2436 · On Time", SFO 6:56 PM → DEN 10:20 PM, "Gate departure in 1:16:56", yellow gate pill "↗ D9", and "Your plane is at gate D9 · arrived 5:32 PM". Footer: "Glydy Plus · Live Activities".

## 11. Delayed or cancelled? See every other way home

- **Tag:** ALTERNATE FLIGHTS
- **Screenshot:** none yet
- **Prompt:**
  > [House style] Headline: "Flight cancelled." / "Plan B in seconds." Body: "Glydy lists every other non-stop on your route that day, before the rebooking line forms." Show a crossed-out flight row "DL 1660 · CANCELLED" in red, then three clean rows below it with times and airline logos as placeholder circles: "UA 512 · 6:05 PM", "AA 2231 · 7:40 PM", "WN 88 · 9:15 PM". Footer: "Glydy Plus · Alternate Flights".

## 12. Find the restroom with no signal (Offline Airports)

- **Tag:** OFFLINE AIRPORTS
- **Screenshot:** `16-offline-crop.png` (places with opening hours, "Show all 159 places", "Saved for offline · 66 KB")
- **Prompt:**
  > [House style] Headline: "No signal." / "Still know where the restroom is." Body: "Save an airport's restrooms, food, water and ATMs before you fly. They're still there in airplane mode, abroad or underground." Visual: a simple terminal-map line drawing with teal icons for restroom, fork and knife, water drop and ATM, and an iOS status bar showing the airplane-mode icon. Footer: "Glydy Plus · Offline Airports".

## 13. Landing in the US? Passport control wait

- **Tag:** PASSPORT CONTROL
- **Screenshot:** `18-wait-times-crop.png` (hourly wait chart, Mondays, Terminal A, busiest around 8 AM at ~41 min). The crop doesn't name the airport or the type of line, so confirm both before using it.
- **Prompt:**
  > [House style] Headline: "Landing at JFK at 4 PM?" / "Expect a 45-minute line." Body: "See the typical US passport-control wait for the hour you land, for US and non-US passports." Stat block: big teal "45 min" with the caption "typical wait, non-US passports, 4–5 PM". A smaller grey "15 min · US passports" sits beside it. Footer: "Glydy Plus · Passport Control". *(Pull real numbers from the app for the chosen airport and hour before posting.)*

## 14. Radar on your route

- **Tag:** WEATHER RADAR
- **Screenshot:** `17-radar-crop.png` (SFO → DEN route with live radar)
- **Prompt:**
  > [House style, floating card instead of a phone] Headline: "Rain on your route?" / "See it on the map." Body: "Live NOAA radar across the US, drawn right over your flight path." The card shows the real radar map with the blue SFO → DEN route line. Footer: "Glydy Plus · Weather Radar".

## 15. Pack for where you land

- **Tag:** WEATHER AT BOTH ENDS
- **Screenshot:** `03-conditions-pilot-weather.png` ("At takeoff 77° Clear · E 3 mph") + `05-arrival-timezone.png` ("At landing 35° Mostly Clear · NNW 12 mph")
- **Prompt:**
  > [House style] Headline: "Leaving at 77°." / "Landing at 35°. Bring a jacket." Body: "Glydy shows the weather at takeoff and at landing, for the hour you'll actually be there." Visual: two rounded chips stacked with a thin dotted flight path between them. Top chip: crescent-moon icon, "At takeoff · MIA · 77° Clear". Bottom chip: crescent-moon icon, "At landing · MCI · 35° Mostly Clear". Big teal stat to the right: "−42°" with the caption "Miami to Kansas City, same night". Footer: "Glydy · Weather at both ends".

## 16. Know which phase your flight is in

- **Tag:** FLIGHT PROGRESS
- **Screenshot:** `02-flight-map.png` (bottom sheet: "Departs in 28 min", orange progress bar, Pre-flight / Taxi / In flight / Taxi)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Boarding? Taxiing? Airborne?" / "Always know where it's at." Body: "One bar shows your flight's phase, from the gate to the runway to the sky and back to a gate." Crop the phone to the bottom sheet: "Miami to Kansas City · 3h 32m · 1,253 mi", an orange dot with "Departs in 28 min", orange "13m late" on the right, and a segmented progress bar with the first segment filled orange and labels "Pre-flight · Taxi · In flight · Taxi". Footer: "Glydy · Flight progress".

## 17. Your arrival gate, before you land

- **Tag:** ARRIVAL GATE
- **Screenshot:** `01-flight-card.png` (yellow "↘ A6" pill) + `05-arrival-timezone.png` (arrival card with "↘ A6")
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Tight connection?" / "Know your arrival gate in the air." Body: "Glydy shows the gate you'll pull into, not just the one you left from, so you can plan the walk before the doors open." Crop the phone to the arrival card: green "ARRIVAL · MCI", large "12:15 AM +1", struck-through "11:59 PM", and a bright yellow gate pill "↘ A6" with a soft glow. Footer: "Glydy · Arrival gates".

## 18. "Pick me up at 12:15"

- **Tag:** SHARE YOUR FLIGHT
- **Screenshot:** `02-flight-map.png` (share button in the bottom sheet) + `05-arrival-timezone.png`
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Stop texting updates." / "Share the flight once." Body: "Send your flight to whoever's picking you up. They'll see the landing time, the gate and any delay as it changes." The phone shows an iOS share sheet rising over the Glydy arrival card ("MCI · 12:15 AM +1 · ↘ A6 · Delayed 16 min"), with a Messages bubble preview above it: "AA 1397 lands 12:15 AM at gate A6". Footer: "Glydy · Share a flight".

## 19. What air traffic control calls your flight

- **Tag:** AVGEEK
- **Screenshot:** `04-aircraft-card.png` (airline card: American Airlines · ONEWORLD · ATC CALLSIGN AMERICAN · ICAO AAL · IATA AA)
- **Prompt:**
  > [House style] Headline: "ATC doesn't say 'AA 1397'." / "They say 'American 1397'." Body: "Glydy shows the callsign, airline codes and alliance behind every flight number." Center: a clean card with a placeholder circle logo, "American Airlines" and a grey "ONEWORLD" label, then three monospaced columns: "ATC CALLSIGN · AMERICAN", "ICAO · AAL", "IATA · AA". Footer: "Glydy · Airline details".

## 20. Your home airport

- **Tag:** YOUR FLYING, IN NUMBERS
- **Screenshot:** `10-stats-more.png` (Airports · 81, "27% of your flights started or ended in Kansas City", "53 departures · 31 arrivals")
- **Prompt:**
  > [House style, but dark: background #0B0F14, white headline line 1, teal line 2] Headline: "More than 1 in 4 flights through MCI." / "Glydy knows your home base." Body: "See which airports you use most, and how many flights left from or landed at each one." Under the headline, draw a dot grid of small rounded squares with the first quarter in white and the rest in dark grey. Below it, a row: large monospaced "MCI", "Kansas City", "53 departures · 31 arrivals", and "84" on the right. Big teal stat: "27%" with the caption "of flights started or ended here". Footer: "Glydy · Stats".

## 21. Every flight, mapped

- **Tag:** ROUTE MAP
- **Screenshot:** `02-flight-map.png` (satellite map with the MIA→MCI great-circle line, "3h 32m · 1,253 mi")
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "1,253 miles. 3 hours 32." / "Every flight, mapped." Body: "See your route on a satellite map, with the distance and flight time for the trip ahead." The phone shows a satellite map of the eastern US with a bright blue line from Miami to Kansas City, a white plane icon at Miami and a green dot at Kansas City. A small floating pill near the top reads "AA 1397". Footer: "Glydy · Route map".

## 22. Notes that travel with the flight

- **Tag:** FLIGHT NOTES
- **Screenshot:** `04-aircraft-card.png` (bottom: "Notes · Tap to Edit")
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Seat 14C. Confirmation XJ7K2." / "Kept right on the flight." Body: "Add your seat, confirmation code or pickup plan to the flight itself. It's there when you open the trip." Crop the phone to a dark "Notes" card filled in with three short lines: "Seat 14C", "Conf. XJ7K2", "Mom picking up at door 4". Footer: "Glydy · Flight notes". *(Seat, confirmation code and pickup note are made-up placeholders. Don't use a real booking.)*

## 23. Crosscheck

- **Tag:** CROSSCHECK
- **Screenshot:** `11-crosscheck.png` (UA 2436, "Worth watching", weather at DEN and SFO)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Your flight says on time." / "Glydy says worth watching." Body: "Crosscheck looks at what could slow you down, and how confident it is. It's a prediction, not a guarantee." The phone shows the Crosscheck screen: yellow "Worth watching", "Departure reported on time", then "What could slow you down" with a "Weather at DEN" card. Footer: "Glydy Plus · Crosscheck".

## 24. Layovers (2-slide carousel)

- **Tag:** LAYOVERS
- **Screenshots:** `12-layover-flights.png` (slide 1), `13-layover-map.png` (slide 2)
- **Prompt, slide 1:**
  > [House style, phone-mockup variant] Headline: "1h 39m in Denver." / "Which gate is next?" Body: "Glydy shows your layover between your two flights, and the walk between gates." The phone shows UA 2436 SFO → DEN, a "Layover in DEN · Est. 1h 39m · B44 → B38" row, then UA 1924 DEN → IAD. Footer: "Glydy · Layovers".
- **Prompt, slide 2:**
  > [House style, phone-mockup variant] Headline: "Land at B44." / "Leave from B38." Body: "See both gates on one map, and the food and coffee near them." The phone shows the satellite map of DEN with yellow pins on both gates. Footer: "Glydy · Layovers".

## 25. Baggage claim

- **Tag:** BAGGAGE CLAIM
- **Screenshot:** `14-arrival-baggage.png` (arrival card with gate B44 and carousel 14, taken before departure)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Bags at carousel 14." / "You knew before takeoff." Body: "When the airline posts your carousel, it shows up right next to your arrival gate." Crop the phone to the arrival card with the yellow "↘ B44" and suitcase "14" pills. Footer: "Glydy · Baggage claim".

## 26. Opening hours

- **Tag:** OPENING HOURS
- **Screenshot:** `13-layover-map.png` (bottom sheet: Cantina Grill and Novo Coffee, both open until 9 PM)
- **Prompt:**
  > [House style, phone-mockup variant] Headline: "Landing at 10:20 PM?" / "The coffee shop closes at 9." Body: "Glydy shows opening hours for places near your gate, so you know to eat before you board." Zoom the phone in on the "Near Gates B44 & B38" list. Footer: "Glydy · Airport intelligence".

## 28. Brand post (pinned)

- **Tag:** none
- **Screenshot:** `13-layover-map.png`
- **Prompt:**
  > [House style, but dark: background #0B0F14, white headline line 1, teal line 2] Headline: "Not just your flight." / "Your whole journey." Body: "The aircraft, the airport, the gate, and what's around it." An upright phone on the right shows the DEN gate map. Footer: "Glydy for iPhone".

## 29. Inbound aircraft alerts

- **Tag:** INBOUND AIRCRAFT ALERTS
- **Screenshot:** `19-push-alerts-crop.png` (top two alerts, 7 minutes apart)
- **Prompt:**
  > [House style, floating cards instead of a phone] Headline: "Your plane just landed." / "Your phone already told you." Body: "Get an alert when it lands, and another when it reaches your gate." Below the text, two stacked iOS notifications: "Inbound aircraft has arrived at the gate" (now) and "Inbound aircraft has landed" (7m ago), both for DL3884 at IND. Don't show the phone's clock or carrier. Footer: "Glydy · Flight alerts".

---

## Multi-image formats

These reuse the screenshots above in formats that suit tall phone screens.

### A. Zoom-in Reel or carousel: "From the map to a sandwich"

- **Screenshots:** `02-flight-map.png` → `08-gate-satellite.png` → `07-assistant.png`
- **Slides:**
  1. Route map of the US. Headline: "Flying MIA → MCI tonight."
  2. Satellite view of Concourse D with the yellow "D40" pin. Headline: "Here's your gate."
  3. Assistant card "Near Gate D40 · 2 found". Headline: "And dinner, 94 m away."
- **Reel version:** a screen recording zooming from the route line down to the gate, then cutting to the assistant answer. Keep it 7–10 s with no voiceover and on-screen captions only.

### B. "The board vs. Glydy"

- **Prompt:**
  > [House style] Split the canvas vertically. Left half, labelled "THE BOARD" in grey: a generic amber-on-black airport departure board row "AA 1397 · KANSAS CITY · D40 · DELAYED". Right half, labelled "GLYDY" in teal: the Glydy flight card from `01-flight-card.png`, showing the new time 9:40 PM (was 9:27), "13m late", arrival 12:15 AM +1 and the arrival gate "↘ A6". Headline above: "'Delayed.' Delayed until when?" / "Glydy tells you the rest." Footer: "Glydy · Flight alerts". *(Draw the board as a generic illustration. Don't copy a real airport's signage.)*

### C. Instagram Stories (1080×1920)

- **Screenshots:** `03-conditions-pilot-weather.png`, `05-arrival-timezone.png`, `06-wheres-my-flight.png`
- **Prompt:**
  > Same house style, 1080×1920. Pill tag and two-line headline in the top third. The phone mockup fills the bottom two-thirds and bleeds off the bottom edge. Because the format is tall, you can show a full detail screen with only light cropping. Leave the top 250px and bottom 300px free of text for the Stories UI.

### D. Assistant question carousel

- **Screenshot:** `07-assistant.png` (suggestion chips "Cafes near gate D40", "Restrooms near gate D40", "ATM…")
- **Slides:** one question per slide, set in a large chat-bubble style: "What's to eat near gate D40?", "Where's the nearest restroom?", "Is there a cafe near my gate?", "Any ATMs before security?" The last slide shows the app icon and "Ask Glydy about your trip." *(Only show answers you actually got from the app, so capture each one before designing its slide.)*

### E. Dark-mode hero shot

- **Screenshots:** `01-flight-card.png`, `02-flight-map.png`, `09-stats.png`
- **Prompt:**
  > [House style, but dark: background #0B0F14] Three iPhone mockups fanned left to right and tilted −8°, 0° and +8°: flight card, route map, stats. Soft teal glow behind the centre phone. Headline above: "Every flight." / "One app." Glydy app icon bottom-right. Footer: "Glydy · Download on the App Store". Use it for the pinned profile post or a launch announcement.

---

## Series ideas (for planning the grid)

| Series | Posts | Hook |
|---|---|---|
| **"Before the board does"** | 1, 5, 10, 11, 16, 23, 29, B | Glydy tells you first |
| **"At the airport"** | 2, 3, 12, 13, 17, 24, 25, 26, A, D | Your gate, food, restrooms, lines |
| **"Pilot-grade"** | 4, 8, 14, 19 | Data the cockpit uses, in plain words |
| **"Your flying, wrapped"** | 6, 7, 20 | Shareable stats; end-of-year campaign (it's December, so this is timely) |
| **"For the people picking you up"** | 9, 15, 18, 22 | Landing time, weather and gate for whoever's waiting |
| **Profile / evergreen** | 21, 28, E | Hero shots and the pinned post |

## Notes

- Screenshots `09`/`10` show a real account's flight history (307 flights). Confirm that's OK to show, or recreate the numbers in the design rather than using the raw screenshot. The same applies to post 20.
- Post 18 (share) and post 22 (notes) describe features from the visible UI: the share button and the "Tap to Edit" notes card. Check what the shared view actually shows the recipient before posting 18.
- `06-wheres-my-flight.png` is the inbound-aircraft story from the first five posts. Here it's only used in the Stories format (C).
- Not captured yet: Alternate Flights and the Dynamic Island. Those need a flight in the right state, or a real device.
- Number 27 (live planes and callsigns around your gate) is on hold because the feature may be removed. Avoid screenshots that show live callsigns until that's decided.
- Screenshots `11` to `18` were taken on 21 Dec 2026 (UA 2436 SFO→DEN, UA 1924 DEN→IAD). Screenshot `19` is from 22 Dec 2026 (DL3884 IND→MSP). Files ending in `-crop` are partial screens, so use them as floating cards, not inside a phone frame.
- Plus features are marked "Glydy Plus" in the footer. Keep that labelling so free users aren't misled.
