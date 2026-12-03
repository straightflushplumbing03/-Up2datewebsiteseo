# GBP Operations Runbook

**Scope:** Google Business Profile (GBP) for Straight Flush Plumbing & Leak Detection.
**Source of truth:** `growth-engine/BUSINESS_PROFILE.md`, `APPROVED_CLAIMS.md`, `SERVICE_CATALOG.md`, `SERVICE_AREAS.md`. If this runbook conflicts with those, they win.

**Internal only:** `/growth-engine/` is disallowed in `robots.txt`. Do not copy this text to a customer-facing page.

---

## 1. Live profile identifiers

| Field | Value |
|---|---|
| Business name | Straight Flush Plumbing & Leak Detection |
| Phone | (949) 374-6524 |
| Address | 78 Cameray Heights, Laguna Niguel, CA 92677 |
| Website | https://straightflushplumbingoc.com/ |
| Email | lance@straightflushplumbingoc.com |
| Owner / lead tech | Lance (answers the phone) |
| Founded | 2019 |
| Hours | Mon–Fri 08:00–19:00; Sat–Sun 09:00–18:00; 24/7 emergency calls |
| GBP CID | 11131824499170004290 |
| Maps link | https://www.google.com/maps?cid=11131824499170004290 |
| Review link | https://share.google/sb14Anzgtd7hriV9u |
| Yelp | https://www.yelp.com/biz/straight-flush-plumbing-and-leak-detection-laguna-niguel-3 |

**Rule:** never change the name to add keywords, a city, or a superlative. The owner corrected the profile name on 2026-10-23 for exactly this reason.

---

## 2. Access and automation matrix

This is the honest boundary. GitHub is connected. GBP is not yet connected.

| Platform | Read | Write | Mechanism | Secret(s) | Status |
|---|---|---|---|---|---|
| GitHub (site) | yes | yes | `GITHUB_TOKEN` | already configured | live |
| Google Business Profile | no | no | Business Profile API OAuth, or a middleware tool | `GBP_CLIENT_ID`, `GBP_CLIENT_SECRET`, `GBP_REFRESH_TOKEN`, `GBP_ACCOUNT_ID`, `GBP_LOCATION_ID` | **blocked — OAuth required** |
| Google Search Console | no | n/a | service account | `GSC_SERVICE_ACCOUNT_JSON` | blocked |
| GA4 | no | n/a | service account | `GA4_PROPERTY_ID`, `GA4_SERVICE_ACCOUNT_JSON` | blocked |
| Yelp | no | no | Yelp Fusion (read) / Yelp for Business (write) | `YELP_API_KEY` | blocked |
| Bing Places | no | no | Bing Places OAuth | `BING_PLACES_TOKEN` | blocked |
| CallRail | no | n/a | API key | `CALLRAIL_API_KEY` | blocked |
| Jobber / Housecall Pro | no | no | API key | `JOBBER_API_KEY` | blocked |
| Twilio (review SMS) | n/a | yes | Account SID + auth token | `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_NUMBER` | blocked |
| Cloudflare | n/a | yes | API token | already referenced by `purge-cloudflare-cache.yml` | check repo secrets |

**Access is not granted by saying so in chat.** Each row needs an OAuth grant or an API key stored as a secret. Never send a Google password, 2FA code, or recovery code to anyone, including an agent.

### 2.1 GBP access — path A (recommended, fastest)

Use a middleware tool that already holds GBP API approval:

1. Owner signs in to BrightLocal, Semrush Local, Podium, Birdeye, or Zapier's Google Business Profile app.
2. Owner completes the Google OAuth consent for the Straight Flush profile.
3. The tool exposes an API key.
4. Store the tool key as a secret (for example `BRIGHTLOCAL_API_KEY`).
5. The automation calls the tool's API. No Google Cloud project is needed.

Trade-off: the tool's write coverage varies. Confirm it supports posts, photos, and review replies for your plan before paying.

### 2.2 GBP access — path B (direct API, most control)

1. Create a Google Cloud project owned by the business.
2. Enable the **Business Profile API** (formerly Google My Business API).
3. Request access through Google's Business Profile API access form. Approval is not automatic.
4. Configure the OAuth consent screen (internal or external with test users).
5. Request scope `https://www.googleapis.com/auth/business.manage`.
6. Complete the OAuth flow once, store the refresh token as `GBP_REFRESH_TOKEN`.
7. Store `GBP_CLIENT_ID`, `GBP_CLIENT_SECRET`, `GBP_ACCOUNT_ID`, `GBP_LOCATION_ID`.

Trade-off: slower to start, but no per-seat middleware fee and full field coverage.

### 2.3 What is automatable once connected

| Action | Automatable | Gate |
|---|---|---|
| Publish a scheduled post from the approved queue | yes | queue row must be `approved` |
| Upload a photo with an approved caption | yes | caption checked against `APPROVED_CLAIMS.md` |
| Pull performance metrics | yes | none |
| Pull new reviews | yes | none |
| Draft a review reply | yes | owner approval before publish |
| Publish a 4–5★ reply | yes, after approval | approval required for the first 30 days, then optional |
| Publish a ≤3★ reply | no | owner writes or approves every word |
| Change categories, hours, description, service areas | no | owner approval, one change at a time |
| Change name, address, phone | no | owner only; NAP edits are Level 3 |
| Add a price or a new claim | no | must be recorded in `APPROVED_CLAIMS.md` first |

---

## 3. Category stack

Primary: **Plumber** (do not change).

Secondary, add only if the exact label exists and the service is delivered:

| Order | Category to search | Basis |
|---|---|---|
| 1 | Leak detection service | Core specialty |
| 2 | Drainage service | Drain services page |
| 3 | Drain cleaning service | Drain services page |
| 4 | Water heater repair service | Water heater page |
| 5 | Sewer cleaning service | Sewer camera + main line clearing confirmed 2026-11-17 |

Do **not** add `Sewer repair service` — only camera inspection and clearing are owner-confirmed. Do not add restoration, mold, or pool categories.

---

## 4. Services menu

Add each item with a description. No prices except leak detection, which is owner-confirmed at **$365–$525 for most homes**.

| Service | Description (paste) |
|---|---|
| Slab Leak Detection | Acoustic, electronic and thermal locating of leaks under concrete before any floor is opened. Serving Laguna Niguel, Dana Point, San Clemente and South Orange County. |
| Water Leak Detection | Hidden leaks behind walls, under floors and in the yard, isolated by pressure testing and confirmed with acoustic and thermal equipment. |
| Acoustic Leak Detection | Sound-based locating that hears water escaping a pipe through concrete, tile or drywall. Non-invasive first step for slab leaks. |
| Electronic Leak Locating | Electronic amplification and line tracing to follow a buried or under-slab line and mark the leak point above. |
| Thermal Imaging Leak Inspection | Infrared imaging of temperature anomalies from hot-water slab leaks and hidden wall leaks, confirmed with pressure testing. |
| Leak Detection (most homes) | Flat-rate detection for most homes: $365–$525. Written finding and repair options before any work begins. |
| Slab Leak Repair | Targeted repair, reroute or repipe after detection, with repair vs. reroute vs. repipe options explained in writing. |
| PEX Repiping | Whole-house repipe replacing failing copper with PEX, including pressure test and patch coordination. |
| Water Heater Repair | Tank and tankless diagnostics, thermostat, element, pilot and valve issues. |
| Water Heater Replacement | Like-for-like swap or tankless conversion, haul-away included. |
| Drain Cleaning | Kitchen, bath and main-line clogs cleared by cable or hydro jetting. |
| Sewer Camera Inspection | Video inspection of the main line. Owner-confirmed 2026-11-17; no recording or report promise. |
| Emergency Plumbing | Active leaks, burst pipes and no-water calls. 24/7 emergency line. |
| Plumbing Repair | Faucets, toilets, shut-off valves, supply lines and fixture replacements. |

Do not add services from the "claimed, no page yet" list in `SERVICE_CATALOG.md` until the owner confirms them.

---

## 5. Business description (750-character limit)

> Straight Flush Plumbing & Leak Detection is an owner-operated plumbing and leak detection company based in Laguna Niguel, California, serving South Orange County since 2019. Lance answers the phone himself. We specialize in finding hidden slab leaks and water leaks with acoustic listening, electronic line tracing, thermal imaging and pressure isolation, so repair is targeted instead of exploratory. We also handle PEX repiping, water heaters, drains, sewer camera inspection, plumbing repair and 24/7 emergency calls. Diagnose first, cut second: you get a written finding and clear options before work begins. Serving Laguna Niguel, Dana Point, San Clemente and nearby cities. Call (949) 374-6524. Always A Safe Bet.

Do not add "top-rated", "#1", "award-winning", a license number, a warranty term, or a review count.

---

## 6. Service areas (GBP allows 20)

Use 20 of the 21 published cities in `SERVICE_AREAS.md`. Suggested set (owner confirms the exclusion):

1. Laguna Niguel
2. Dana Point
3. San Clemente
4. San Juan Capistrano
5. Mission Viejo
6. Laguna Hills
7. Laguna Beach
8. Laguna Woods
9. Aliso Viejo
10. Ladera Ranch
11. Rancho Santa Margarita
12. Coto de Caza
13. Dove Canyon
14. Foothill Ranch
15. Lake Forest
16. Irvine
17. Newport Beach
18. Costa Mesa
19. Huntington Beach
20. Tustin

Excluded by default: Orange (farthest). Do not add a city that is not in `SERVICE_AREAS.md`.

---

## 7. Hours and attributes

- Mon–Fri 08:00–19:00
- Sat–Sun 09:00–18:00
- 24/7 for emergency calls (owner-confirmed; a human answers)
- Update special hours for every holiday; stale holiday hours are a top complaint.
- Add only true attributes: onsite service, emergency service, payment methods accepted.

---

## 8. Photo plan

Upload 5 per week; keep a library of at least 40.

| Category | Shots |
|---|---|
| Identity | Truck with logo (3 angles), technician at the door |
| Team | Lance, techs, uniform |
| Detection | Acoustic headset on slab, thermal screen, tracer on a line, pressure gauge, marked floor |
| Repair | Under-sink repair, water heater swap, repipe manifold, finished patch |
| Proof | Before/after slab cut, before/after repipe wall, meter dial |
| Local | Neighborhood/street context in Laguna Niguel, Dana Point, San Clemente (no house numbers, no customer faces without permission) |

No stock photos. No other companies' work. File names like `slab-leak-detection-dana-point-01.jpg`.

---

## 9. Four-week post rotation

Publish Tuesday and Friday. One photo per post. No superlatives, no invented cases, no fake urgency.

| Week | Day | Theme | City |
|---|---|---|---|
| 1 | Tue | Meter test: the cheapest leak check | Laguna Niguel |
| 1 | Fri | Coastal copper and salt air | Dana Point |
| 2 | Tue | Long under-slab runs and water bills | San Clemente |
| 2 | Fri | What detection costs ($365–$525) | All three |
| 3 | Tue | Warm spot on the floor | Laguna Niguel |
| 3 | Fri | Find the main shut-off before you need it | Dana Point |
| 4 | Tue | Repair vs. reroute vs. repipe | San Clemente |
| 4 | Fri | Lance answers the phone | All three |

### Post copy

**1. Laguna Niguel — meter test**
> Your water meter is the cheapest leak detector you own. Turn every faucet and irrigation zone off, then watch the low-flow dial for ten minutes. If it moves, water is escaping somewhere in the house or the line feeding it. In Laguna Niguel's 1970s–1990s copper-era homes, that is often a line under the slab. We locate it with acoustic listening and pressure isolation before anyone cuts concrete. Call (949) 374-6524.

**2. Dana Point — coastal copper**
> Coastal homes age differently. Salt air, soil movement on hillside lots, and original copper under the slab are a combination we see often in Dana Point. A pinhole leak can stay hidden for months and show up first as a water bill or a warm patch of floor. Detection is non-invasive: listen, trace, confirm, mark. Call (949) 374-6524.

**3. San Clemente — long runs**
> San Clemente's single-story homes can have long under-slab runs, which means a small leak has more pipe to hide in. If the bill jumped and the meter moves with everything off, start with detection rather than demolition. We isolate hot from cold, locate the break, and give you repair, reroute and repipe options in writing. (949) 374-6524.

**4. All three — detection cost**
> Leak detection for most homes is $365–$525, quoted before we start. That covers the diagnosis and a written finding. It is a fraction of exploratory demolition, and it tells you whether you need a repair, a reroute, or a repipe before you commit. Laguna Niguel, Dana Point, San Clemente. (949) 374-6524.

**5. Laguna Niguel — warm spot**
> A warm spot on the floor is usually a hot-water slab leak. Hot water under a slab can damage flooring and create moisture problems, so it is worth testing promptly. We confirm the leak, identify the hot side, and mark the repair point before any tile is opened. (949) 374-6524.

**6. Dana Point — shut-off**
> Everyone old enough to stay home alone should know where the main shut-off is. In an active leak, sixty seconds and a working valve can be the difference between a small repair and a flooded floor. Find it, tag it, and test it by hand once a year. If it is seized, call (949) 374-6524.

**7. San Clemente — repair vs. reroute vs. repipe**
> One leak on a sound line is usually a targeted repair. A second leak on the same line often argues for a reroute. A house with failing copper throughout is a repipe conversation. We price the realistic options when it makes sense and tell you which one we would choose in your house. (949) 374-6524.

**8. All three — owner answers**
> When you call Straight Flush, Lance answers. No call center, no script, no pressure to book a tech who has never seen your house. Diagnose first, cut second. Laguna Niguel, Dana Point, San Clemente. (949) 374-6524.

---

## 10. Q&A seed list

If the Q&A panel is live, seed from the owner account and upvote. If not, use the same answers on the matching site FAQ.

| # | Question | Answer |
|---|---|---|
| 1 | Do you serve Laguna Niguel? | Yes. Laguna Niguel is our home base. We are usually the closest leak detection team for Niguel Ranch, Marina Hills and Bear Brand. |
| 2 | Do you serve Dana Point? | Yes, including Capistrano Beach and Monarch Beach. |
| 3 | Do you serve San Clemente? | Yes, including Talega and Forster Ranch. |
| 4 | How much does leak detection cost? | $365–$525 for most homes, quoted before we start. The visit includes a written finding and repair options. |
| 5 | How do you find a leak without breaking my floor? | We pressurize the system, listen acoustically, trace the line electronically, and confirm with thermal imaging or pressure isolation before marking the repair point. |
| 6 | How long does slab leak repair take? | Detection is usually one to two hours. Repair ranges from a few hours for a targeted fix to several days for a reroute or repipe, depending on access and permit. |
| 7 | Will my insurance cover a slab leak? | Coverage depends on your policy. We provide photos and a written finding you can give your insurer. We do not promise coverage. |
| 8 | What causes slab leaks in Orange County? | Age and soil movement are the big two. Original copper under slab, expansive clay soil and hot-water lines under pressure all contribute. |
| 9 | Why is my water bill suddenly high? | Common causes are a running toilet, irrigation leak or slab leak. Turn everything off and watch the meter. If it moves, call (949) 374-6524. |
| 10 | Is a warm spot on the floor a slab leak? | Usually a hot-water slab leak. Test it promptly before flooring or moisture damage spreads. |
| 11 | Can you detect a leak in a wall? | Yes, with thermal imaging, moisture readings and pressure isolation. |
| 12 | Do you do emergency plumbing? | Yes. Call (949) 374-6524. The emergency line is answered 24/7. |
| 13 | Do you repair and replace water heaters? | Yes, tank and tankless, including tank-to-tankless conversion. |
| 14 | Do you repipe with PEX? | Yes, whole-house PEX repiping with pressure test and patch coordination. |
| 15 | Do you clear drains? | Yes, including hydro jetting and main-line clearing. |
| 16 | Do you do sewer camera inspections? | Yes. Call to confirm scope for your line. |
| 17 | Are you licensed and insured? | We are licensed and fully insured. Ask Lance for the license number and he will provide it. |
| 18 | How soon can you get here? | Same-day is often possible in Laguna Niguel, Dana Point and San Clemente. Call for the current window. |
| 19 | Do you work on condos or townhomes? | Call to confirm the specific configuration before booking. |
| 20 | What areas do you cover? | Laguna Niguel, Dana Point, San Clemente, San Juan Capistrano, Mission Viejo, Laguna Hills, Laguna Beach, Laguna Woods, Aliso Viejo, Ladera Ranch, Rancho Santa Margarita, Coto de Caza, Dove Canyon, Foothill Ranch, Lake Forest, Irvine, Newport Beach, Costa Mesa, Huntington Beach and Tustin. |
| 21 | Do you find pool leaks? | We do not advertise pool leak detection. Call to confirm before booking. |
| 22 | What payment methods do you take? | Call to confirm current payment methods. |
| 23 | Do you offer a warranty? | Ask Lance to confirm the current warranty terms in writing before work begins. |
| 24 | Why choose Straight Flush? | Owner-answered, diagnose-first, non-invasive detection, and written options before work. Based in Laguna Niguel since 2019. |

---

## 11. Review engine

### 11.1 Ask every customer, no gating

- No filtering by satisfaction. Asking only happy customers violates Google policy.
- No discounts, gift cards, or drawings for reviews.
- One ask per job. Do not re-ask within 90 days.

### 11.2 Sequence

| Touch | Timing | Channel |
|---|---|---|
| 0 | At completion | In person + QR card |
| 1 | +30 minutes | SMS with the review link |
| 2 | +24 hours | SMS reminder, only if no click |
| 3 | +72 hours | Email |
| 4 | +7 days | Final SMS |

Stop on reply, opt-out, or an existing review.

### 11.3 SMS #1

> Hi [First name], thanks for choosing Straight Flush today. If we earned it, would you take 30 seconds to leave a Google review? It helps neighbors in [city] find us: https://share.google/sb14Anzgtd7hriV9u
> Mention what we fixed and your neighborhood if you can. Reply STOP to opt out.

### 11.4 Email #1

**Subject:** Quick favor, [First name]?

> Hi [First name],
>
> Thanks again for having us out to [city]. If the work met your expectations, a short Google review would help other homeowners decide who to call: https://share.google/sb14Anzgtd7hriV9u
>
> Two sentences is plenty — what we fixed and your neighborhood. If something was not right, reply and Lance will make it right.
>
> Lance
> Straight Flush Plumbing & Leak Detection
> (949) 374-6524

### 11.5 Tech script

> "Everything's working and tested. One quick thing — we're a small local company, and Google reviews are how neighbors in [city] find us. If you feel like we did right by you, would you mind leaving a short review? I'll text you the link right now."

If they hesitate: "No pressure. The link will be in your texts."
If they ask what to write: "Two sentences — what we fixed and your neighborhood."

Do not say "five stars" or offer anything in exchange.

### 11.6 Reply rules

- Reply within 24 hours on weekdays, 48 on weekends.
- Under 60 words. No defensiveness. Always give the phone number.
- No job details the reviewer did not share.
- ≤3★: owner replies, offers a direct call, never argues.

**5★**
> Thank you, [name]. Glad we could get the [service] sorted in [city]. Appreciate you trusting a local, owner-run shop. — Lance

**4★**
> Thanks, [name]. Glad it went well. If there was anything we could have done better, call me directly at (949) 374-6524. — Lance

**1–2★**
> [Name], I am sorry we fell short. I want to understand what happened and make it right. Please call me directly at (949) 374-6524. — Lance, owner

---

## 12. Measurement

| Metric | Source | Target |
|---|---|---|
| GBP calls | GBP Performance | +30% by day 60 |
| Direction requests | GBP Performance | trend |
| Website clicks | GBP Performance + GA4 UTM | +40% by day 60 |
| Bookings | booking link + GA4 | track cost per booked job |
| Review velocity | GBP | 15–25/month |
| Rating | GBP | ≥4.8 |
| Map Pack, 5×5 grid | Local Falcon / BrightLocal | top 3 in ≥60% by day 90 |
| AI recommendation | `growth-engine/data/ai_visibility_history.jsonl` | score ≥2 on 60% of money prompts |

---

## 13. Next 7 days

1. Owner confirms whether the address is shown or hidden as a service-area business.
2. Owner completes OAuth for one middleware tool (path A) or starts the Business Profile API request (path B).
3. Store the credentials as secrets; do not paste them in chat.
4. Add the four secondary categories and the services menu.
5. Publish the description and confirm hours.
6. Upload 15 photos.
7. Put the review link in the invoice, email signature, and QR card.
