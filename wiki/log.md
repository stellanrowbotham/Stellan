---
type: meta
section: brain
title: Log
tags: [meta]
created: 2026-10-10
---

# Log
Append-only, newest at the bottom. Each entry starts with `## [YYYY-MM-DD] op | subject`.
Last 5 entries: `grep "^## \[" wiki/log.md | tail -5`
The log from the earlier LLM Wiki demo (2026-10-01 to 2026-10-02) is in git history at commit `b76fec2`.

## [2026-10-10] schema | v2: LLM Wiki becomes Stellan's Brain
- Stellan asked to clear the LLM Wiki demo and restructure it into three sections. Answers to clarifying questions: FlowPilot is the business, and ACE is Stellan's business assistant in Claude chats. The Apprentice is a product Stellan is building. The daily run-through is a morning check-in plus an end-of-day review. The old pages should be deleted.
- \- deleted the 15 demo pages (sources, entities, concepts, analyses) and 3 raw files (Karpathy idea file, qmd README, qmd code excerpts)
- ~ `CLAUDE.md` rewritten as v2: sections, `hub` and `daily` page types, morning and evening workflows, investing and business guardrails
- ~ `tools/wiki.py`: new page types, plus support for daily pages that link several raw files
- + [[investing-apprentice]], [[flowpilot]], [[ace]], [[daily-run-through]]
- ~ [[overview]] rewritten as the Stellan's Brain home page; [[index]] regrouped by section
- → The first morning check-in fills in the hubs' Open questions, one at a time

## [2026-10-10] schema | v2.1: live app, agents, and the daily email
- Stellan asked for an app showing the brain, daily emails, live agent activity, and a place to drop links (for example a hockey schedule to add to the calendar, or a stock to research). Answers to clarifying questions: email goes to rowbs34@gmail.com at 6:30 AM Toronto time, agents run every 2 h from 7am to 11pm, and schedule links go into Google Calendar as well as the brain.
- + App published: https://claude.ai/artifact/RmkjrydKPNeqMoYjDdNXm5 (private database, readable and writable only by the owner and editors)
- + `agents/README.md`, `agents/protocol.md`, `agents/inbox-agent.md`, `agents/morning-brief.md`
- + [[schedule]]
- ~ `CLAUDE.md` §0/§2/§3/§4/§6.7/§10, [[overview]], [[daily-run-through]], [[index]]
- ⚠️ The cloud environment blocks most websites (nhl.com, finance.yahoo.com, wikipedia.org tested). Web search works. Until network access is widened, agents fall back to search and mark links they can't open as "Needs you".
- → Routines: Brain · Inbox agent and Brain · Morning brief

## [2026-10-10] ingest | Connected apps: Command Centre, Apprentice dashboard, request page, ACE outreach log
- Read: Command Centre app (its 6 agents from its database), Investing Apprentice dashboard, WebsitePublisher request page (project 28751), and Google Doc "Ace — Contacted Businesses Log (v8)". The FlowPilot Manus site couldn't be opened (DNS blocked from the cloud).
- Mode: unsupervised (Stellan asked to "fill it with information")
- + [[src-command-centre]], [[src-flowpilot-request-page]], [[src-ace-outreach-log]], [[connected-apps]]
- ~ [[ace]] (cold-outreach agent, 69 businesses in 4 batches), [[flowpilot]] (offer, funnel, n8n, pipeline), [[investing-apprentice]] (simulation, 5 levels, Level 1, blocked on data), [[daily-run-through]] (open loops), [[schedule]] (team details removed), [[overview]], [[index]]
- ⚠️ Two morning briefings now exist (6:30 AM here, 7:45 AM Command Centre). Status: open
- ⚠️ The GitHub repo is PUBLIC. Business names and emails were kept out of the wiki (aggregates only); the full list is in the app database at `ace/outreach`, without emails
- → Stellan: make the repo private; decide on one or two briefings; reconnect n8n

## [2026-10-10] schema | v2.2: brain map, Talk to ACE, connected apps
- App v2: an Obsidian-style brain map (canvas graph of sections, 10 agents, apps, wiki pages, ACE's 18 industries, 16 towns and 69 businesses, plus inbox and research). Tapping a dot opens a sheet with live status, links and connections. Added a Talk to ACE button and pinned the app to the sidebar for phone use.
- App database: + `external/commandcentre`, + `ace/outreach`, ~ `brain/snapshot` (filled with real information)
- ~ `agents/protocol.md` (sync the Command Centre every run, sync the ACE log daily, public-repo guardrail), `CLAUDE.md` §7 and §10, `tools/wiki.py` (`raw: app:<path>`)

## [2026-11-17] schema | FlowPilot daily Instagram reels
- + `reels/` (engine, calendar of 30 episodes, brand kit, posted log), `agents/flowpilot-reels.md`
- + [[instagram-reels]]
- ~ [[flowpilot]] (Snapshot, Tool stack, Pages), [[index]], CLAUDE.md (§2 layout, §6.7, changelog v2.3)
- ep00 "The Second Shift" made in chat and posted to Instagram @flowpilot2026: https://www.instagram.com/reel/Df0oPRxnKNr/
- ~ the "FlowPilot daily Instagram post" scheduled task: Canva image at 8:32 → a new code-rendered reel at 7:00 AM Toronto
- → ⚠️ videos are committed to the public repo (~12 MB/day); a cheaper host is an open question

## [2026-11-17] schema | Voices for the daily reels + monetization
- + `reels/engine/voice.py` (ElevenLabs lines mixed with music ducking, plus captions), ep00 `voice.json` + `vo/`
- ~ `agents/flowpilot-reels.md` (step 3b: script, generate, download, mix, captions), `reels/README.md` (voice cast, voice styles), `reels/calendar.md` (voice idea per episode)
- + `reels/out/ep00-second-shift-voiced.mp4`: voiced remake of ep00 (Owner + Pilot)
- + [[reels-monetization]] (query filed back) · ~ [[instagram-reels]], [[flowpilot]] (open question 5), [[index]]
- research: Buffer, Hootsuite and WERSM on 2026 monetization; 2026 lists of AI business ideas
- ⚠️ ElevenLabs account usage couldn't be read (the connector needs extra permissions), so the credit budget is unknown

## [2026-11-17] schema | Reel queue: producer + poster (never miss a post)
- ⚠️ The 2026-11-17 5:41 AM run fired but never posted or pushed anything (it had to clone, design, voice, render and post in one session)
- + ep01-plumber-race (sports commentary) and ep02-salon-midnight (midnight booking skit), both voiced, posted by hand: https://www.instagram.com/reel/Df2nZLWiDyC/ · https://www.instagram.com/reel/Df2nlAUnK7A/
- + `reels/queue.json`, `agents/flowpilot-poster.md`, `reels/engine/lib.js` (shared drawing), `reels/engine/music.py` (shared synth)
- ~ `agents/flowpilot-reels.md` is now the producer (keeps 3 ready, never posts); the poster task runs 6:57 AM with backups at 9:57 and 12:57 and alerts by push
- ~ [[instagram-reels]], CLAUDE.md §6.7 + changelog v2.4, `reels/calendar.md`, `reels/posted.md`

## [2026-11-17] edit | Reel producer run (agent run, 7:37 PM)
- Reconciled `reels/queue.json` with Instagram: no new posts since ep01/ep02
- + ep03-dental-noshow (villain parody "The No-Show", split screen, 104 BPM A minor) and ep04-landscape-kitchen ("Bot Kitchen" cooking-show parody, 116 BPM F major swing), both voiced, both `ready`
- Queue: 2 ready + 1 reserve. Next poster run 2026-11-18 6:57 AM picks ep03

## [2026-11-18] edit | Reel producer run (agent run, 7:37 PM)
- Reconciled the queue: ep03-dental-noshow posted 2026-11-18 at 6:58 AM by the poster (https://www.instagram.com/reel/Df4c5y2lm1x/), the first fully automatic post
- + ep05-bakery-documentary (nature-documentary parody, receipt printer, 80 BPM G major) and ep06-gym-levelup (arcade level-up, chiptune 128 BPM), both voiced, both `ready`
- Queue: 3 ready (ep04, ep05, ep06) + 1 reserve

## [2026-11-21] edit | Reel producer run (agent run, 7:37 PM)
- ⚠️ The 2026-11-19 and 2026-11-20 producer runs stalled on a Composio approval prompt and built nothing. This run skipped the Instagram reconcile (the poster dedupes on its own)
- + ep07-autoshop-kanban (job board that moves itself, poll CTA, 100 BPM E) and ep08-realtor-pov (whispered POV, "without a bot" detour, tape rewind, 84 BPM A minor), both voiced, both `ready`
- ⚠️ The Owner voice (Jacob, `bcXKpJEti28IoAWz1NfD`) failed on all 4 takes; ep07 shows the owner's line as on-screen text
- ~ `agents/flowpilot-reels.md` (skip reconcile if Composio prompts), `reels/README.md` (Owner voice note)

## [2026-11-22] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook; Composio prompts in this session)
- + ep09-cleaning-mythfact ("Myth or Fact" game show, Old-School Owner loses, 120 BPM Bb) and ep10-restaurant-terminal (retro green terminal, deadpan computer voice, 96 BPM D minor), both voiced, both `ready`
- Voices used without problems: Ian, Bill, Adam (robotic), Melissa, Brian (Pilot)

## [2026-11-23] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- + ep11-groomer-tower ("Waitlist Control Tower": radar town map, Pilot as air-traffic control fills a cancelled 2:00 PM slot, local-pride CTA "MAP", 100 BPM E minor), voiced, `ready`
- + ep12-accountant-truecrime ("The Case of the Missing Receipts": noir true-crime parody narrated by Grav, clock spin through 4 weeks, detective document bot, DM "DOCS", 84 BPM C minor), voiced, `ready`
- Voices used without problems: Brian (Pilot, incl. air-traffic style), Laura, Grav. ElevenLabs hit a concurrency limit briefly and retried by itself
- Queue: ep04–ep12 marked `ready` (several have likely posted; the poster dedupes by caption) + 1 reserve

## [2026-11-24] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- + ep13-barber-comic (4-panel comic strip "Barber vs the Gremlin": Cedric narrates, Callum is the Missed Call gremlin, Adam is the rebooking bot, CTA "CUT", 112 BPM F major swing), voiced, `ready`
- + ep14-physio-quiz ("Which bot do you need? Physio edition": 3-question quiz with countdown rings, Ian hosts, Pilot reveals the intake + reminder bot, score-in-comments CTA, 124 BPM A major), voiced, `ready`
- Voices used without problems: Cedric, Callum, Adam, Ian, Brian. ElevenLabs hit a brief concurrency limit and retried by itself
- Queue: ep04–ep14 marked `ready` (several likely posted; the poster dedupes by caption) + 1 reserve

## [2026-11-25] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- + ep15-florist-asmr (whispered "calm count" of holiday messages, labeled-example time calculator 30 × 3 min = 90 min, breathing florist, CTA "ROSES", music-box 70 BPM D major), voiced, `ready`
- + ep16-hvac-trailer (horror-trailer parody "the furnace died at 2 AM": title cards, frost creeping in, voicemail, then the after-hours line answers and the window turns warm; CTA DM "PLAN"), voiced, `ready`
- Voices used without problems: Lip (whisper), Harry (trailer), Laura, Brian. ElevenLabs hit a brief concurrency limit and retried by itself

## [2026-11-26] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- + ep17-coffee-autopost (6 AM cafe rush, DM from a regular, the daily special already posted itself, behind-the-scenes pipeline, CTA "BREW", lo-fi 88 BPM Bb), voiced, `ready`
- + ep18-photo-splitscreen (split screen "the old way vs with a bot": slow robotic auto-reply vs instant reply with packages and a booking link, send-to-a-friend CTA, 104 BPM E major), voiced, `ready`
- Voices used without problems: Melissa, Laura, Brian, Adam, Cedric. ElevenLabs hit a brief concurrency limit and retried by itself

## [2026-11-27] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- + ep19-tutor-textspiral (9 texts to move one session swirl into a spiral, the bot sucks them up and offers tap-to-pick slots; CTA "SCHEDULE" instead of the calendar's "PLAN", already used by ep16; 96 BPM C major), voiced, `ready`
- + ep20-roofer-forecast (TV storm-watch parody: radar map with "leads at 90 km/h", then a reply race, ladder vs bot, BOOKED stamp and "tonight's forecast" card; CTA "ROOF"; 118 BPM A major), voiced, `ready`
- Voices used without problems: Laura, Melissa, Brian, Caliph. ElevenLabs hit a brief concurrency limit and retried by itself

## [2026-11-28] schema | Reel producer run (agent run, 7:37 PM): no build, queue ahead
- Skipped the Instagram reconcile (per the playbook)
- Estimated queue: last confirmed post ep03 on 2026-11-18; at one post per day, ep04–ep13 are out by now, leaving about 7 ready (ep14–ep20). Above the target of 3, so no episodes were built (saves ElevenLabs credits)
- ~ `agents/flowpilot-reels.md` step 1: when the reconcile is skipped, estimate the ready count and build only up to 3 (it said "build 2" every time, which over-built)
- → Next rows still planned: 21 onward in `reels/calendar.md`

## [2026-11-29] edit | Reel producer run (agent run, 7:37 PM): no build
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep14 out by now, leaving about 6 ready (ep15–ep20). Above 3, so no episodes were built

## [2026-11-30] edit | Reel producer run (agent run, 7:37 PM): no build
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep15 out by now, leaving about 5 ready (ep16–ep20). Above 3, so no episodes were built

## [2026-12-01] edit | Reel producer run (agent run, 7:37 PM): no build
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep16 out by now, leaving about 4 ready (ep17–ep20). Above 3, so no episodes were built; the next run should build 1 (rows 21+ in `reels/calendar.md`)

## [2026-12-03] edit | Reel producer run (agent run, 7:37 PM)
- ⚠️ The 2026-12-02 run tried the Instagram reconcile once; the Composio call waited on an approval prompt, then the worker restarted, so nothing was logged. This run skipped the reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep18 out by now, leaving about 2 ready (ep19, ep20), so 1 episode was built
- + ep21-nails-pov (POV: the nail tech's DMs at 11 PM pile up, the bot books them, lights out, a week of slots fills in; CTA DM "BOOK"; lo-fi 78 BPM F major), voiced (Melissa, Brian), `ready`

## [2026-12-04] edit | Reel producer run (agent run, 7:37 PM): blocked, no build
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep19 out by now, leaving about 2 ready (ep20, ep21), so 1 episode was due (row 22, contractor)
- ⚠️ ElevenLabs connected but its tools failed to load in this session, so no voices could be made and nothing was built. Push sent. The queue still covers about 2 days plus the reserve

## [2026-12-05] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook). ElevenLabs worked again
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep20 out by now, leaving about 1 ready (ep21), so 2 episodes were built
- + ep22-contractor-receipts (old-school contractor types and deletes an awkward money text, myth/fact cards, an invoice receipt prints itself; save-this CTA; 100 BPM G major), voiced (Bill, Brian), `ready`
- + ep23-yoga-winback (soft "we miss you, Jamie": a clock spins through 30 days, Jamie daydreams on the couch, gets the studio's message, books Thursday and is back on the mat; save-this CTA; ambient 72 BPM D major), voiced (Lip, Laura, Brian), `ready`
- Queue estimate after this run: ep21, ep22, ep23 ready + reserve

## [2026-12-06] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep21 out by now, leaving about 2 ready (ep22, ep23), so 1 episode was built
- + ep24-boutique-terminal (pink retro "Boutique OS" answers "> where is my order" and a return in seconds, then an on-screen poll; poll-in-caption CTA; 104 BPM A minor), voiced (Laura, Adam, Brian), `ready`
- ~ `reels/calendar.md`: +14 planned rows (31–44) since fewer than 7 were left

## [2026-12-07] edit | Reel producer run (agent run, 7:37 PM)
- Skipped the Instagram reconcile (per the playbook)
- Estimate: one post per day since ep03 on 2026-11-18 puts ep04–ep22 out by now, leaving about 2 ready (ep23, ep24), so 1 episode was built
- + ep25-chiro-radio (morning-radio DJ reads a chiropractor's daily rundown while a robot assembles from Schedule, Intake forms, Messages and Waitlist parts; CTA DM "PLAN"; 112 BPM C major), voiced (Ian, Melissa, Brian), `ready`

## [2026-12-08] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read approval stalls unattended runs). Estimate per playbook: one post a day since ep03 (2026-11-18), so ep04–ep23 are out and about 2 were ready (ep24, ep25). Built 1.
- + `reels/episodes/ep26-spa-giftcards/`: spa gift card + add-on reminder bot, game-XP format, epic-trailer voice (Harry), owner (Melissa), Pilot (Brian). CTA: comment GIFT (new keyword). Labelled "example scenario".
- ~ `reels/queue.json` (+ep26, ready), `reels/calendar.md` row 26 → ready.
- → Queue estimate: about 3 ready (ep24, ep25, ep26) plus the reserve. Next planned: row 27 (dog walker).

## [2026-12-09] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read approval stalls unattended runs). Estimate per playbook: one post a day since ep03 (2026-11-18), so ep04–ep24 are out and about 2 were ready (ep25, ep26). Built 1.
- + `reels/episodes/ep27-dogwalker-map/`: dog walker walk-update bot (photo + route + note), live-map format, dog's inner monologue (Laura), owner (Bill), Pilot (Brian). CTA: comment WALK (new keyword). Labelled "example scenario" in the caption.
- ~ `reels/queue.json` (+ep27, ready), `reels/calendar.md` row 27 → ready.
- → Queue estimate: about 3 ready (ep25, ep26, ep27) plus the reserve. Next planned: row 28 ("Which bot first?" quiz).

## [2026-12-10] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read approval stalls unattended runs). Estimate per playbook: one post a day since ep03 (2026-11-18), so ep04–ep25 are out and about 2 were ready (ep26, ep27). Built 1.
- + `reels/episodes/ep28-whichbot-gameshow/`: "Which Bot First?" game show recapping 6 bots behind numbered doors, host (Callum), Pilot (Brian). CTA: comment your door number 1–6 (engagement post).
- ~ `reels/queue.json` (+ep28, ready), `reels/calendar.md` row 28 → ready.
- → Queue estimate: about 3 ready (ep26, ep27, ep28) plus the reserve. Next planned: row 29 (med spa myth vs fact).

## [2026-12-11] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read approval stalls unattended runs). Estimate per playbook: one post a day since ep03 (2026-11-18), so ep04–ep26 are out and about 2 were ready (ep27, ep28). Built 1.
- + `reels/episodes/ep29-medspa-myths/`: med spa consultation follow-up bot, myth-vs-fact format (3 rounds), myth voice (Ian), Pilot (Brian) as the calm fact-checker. CTA: send to a friend who runs a clinic.
- ~ `reels/queue.json` (+ep29, ready), `reels/calendar.md` row 29 → ready.
- → Queue estimate: about 3 ready (ep27, ep28, ep29) plus the reserve. Next planned: row 30 (data entry → CRM, time calculator).

## [2026-12-12] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep27 are out and ep28, ep29 were ready.
- + `reels/episodes/ep30-copypaste-crm/`: copy-paste meltdown (Adam), Pilot explains, labeled example time calculator, data entry bot syncs the CRM; CTA DM "CRM". 51 s, 6 ElevenLabs lines.
- ~ `reels/queue.json` (ep30 ready), `reels/calendar.md` row 30 ready.
- → Ready ≈ 3 (estimated). Next: row 31 driving school.

## [2026-12-13] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep28 are out and ep29, ep30 were ready.
- + `reels/episodes/ep31-drivingschool-xp/`: retro game HUD, a road map with 3 levels (book, rebook, test-day reminder), announcer (Caliph), student (Melissa), Pilot; CTA Comment "DRIVE". 49.5 s, 7 ElevenLabs lines.
- ~ `reels/queue.json` (ep31 ready), `reels/calendar.md` row 31 ready.
- → Ready ≈ 3 (estimated). Next: row 32 bike shop.

## [2026-12-14] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep29 are out and ep30, ep31 are ready.
- ⚠️ Blocked: ElevenLabs quota used up (13 of 40,000 credits left). 3 of 7 voice lines for ep32 bike shop were made and saved in `reels/episodes/ep32-bikeshop-kanban/` with a TODO for the rest.
- → Ready ≈ 2 (estimated), enough for Dec 15 and Dec 16 posts. Stellan needs to top up or upgrade ElevenLabs credits so the next run can finish ep32.

## [2026-12-15] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep30 are out and ep31 was the only ready reel.
- ⚠️ ElevenLabs still out of credits (13 left; a 24-credit line failed, no charge). Following the playbook's fallback, ep32 uses the 3 voice lines made yesterday and on-screen text captions with a fuller music bed for the rest.
- + `reels/episodes/ep32-bikeshop-kanban/`: repair board (Dropped off · In repair · Ready), "Is my bike ready?" ×7, the board connected to automatic texts; poll in caption (A texts / B calls). 43 s.
- ~ `reels/queue.json` (ep32 ready), `reels/calendar.md` row 32 ready.
- → Ready ≈ 2 (estimated). Stellan needs to top up ElevenLabs; the ElevenLabs connector also needs reconnecting with account-usage permission.

## [2026-12-17] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep31 are out and ep32 was the only ready reel.
- ElevenLabs credits are back (a test line worked); `account_get_usage` still needs the connector reconnected.
- + `reels/episodes/ep33-musicteacher-comic/`: comic panels with the Count Tick-Tock metronome villain; the makeup bot offers three slots and books one. 8 voice lines (Ian, Cedric, Laura, Pilot). 43.6 s. CTA "Save this post".
- + `reels/episodes/ep34-moving-assemble/`: blueprint assembly bay; a robot builds a truck as items are listed from 3 photos, then a draft estimate goes to the team for review. 7 voice lines (Harry, Melissa, Pilot). 41.4 s. CTA DM "MOVE".
- ~ `reels/queue.json` (ep33, ep34 ready), `reels/calendar.md` rows 33–34 ready.
- → Ready ≈ 3 (estimated: ep32, ep33, ep34).

## [2026-12-18] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep04–ep32 are out and ep33, ep34 were ready.
- + `reels/episodes/ep35-daycare-pov/`: POV of a parent in a meeting getting calm nap, lunch and pickup notes; then the staff tablet's three taps feed the update bot. 6 voice lines (Bill as the parent, Pilot). 41.2 s. CTA "Send this to a daycare owner".
- ~ `reels/queue.json` (ep35 ready), `reels/calendar.md` row 35 ready.
- → Ready ≈ 3 (estimated: ep33, ep34, ep35), so one episode this run.

## [2026-12-19] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep33 went out 2026-12-18 and ep34, ep35 were ready.
- + `reels/episodes/ep36-optometrist-myths/`: myth vs fact flip cards on an eye-chart wall; myths stay out of focus, facts snap sharp, then the recall bot texts three example patients and they book. 6 voice lines (Callum as the Myth Buster, Pilot). 43.6 s. CTA "Follow for more myths, busted".
- ~ `reels/queue.json` (ep36 ready), `reels/calendar.md` row 36 ready.
- → Ready ≈ 3 (estimated: ep34, ep35, ep36), so one episode this run.

## [2026-12-20] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep34 went out 2026-12-19 and ep35, ep36 were ready.
- + `reels/episodes/ep37-painter-race/`: the paint-drying championship; two lanes send the same estimate, a shared dry-o-meter is the clock, lane 1 waits while lane 2's follow-up bot checks in on day 2 and day 5 and the customer books. 6 voice lines (Ian as live commentator, Pilot). 44.6 s. CTA Comment "PAINT".
- ~ `reels/queue.json` (ep37 ready), `reels/calendar.md` row 37 ready.
- → Ready ≈ 3 (estimated: ep35, ep36, ep37), so one episode this run.

## [2026-12-21] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read needs approval); estimate one post per Toronto day since ep03 on 2026-11-18, so ep35 went out 2026-12-20 and ep36, ep37 were ready.
- + `reels/episodes/ep38-salon-split/`: split screen of one new colour client; left has no patch test, consult or hair history and gets rescheduled, right ticks off booking, hair form, patch test and inspo photo and the plan is ready. 6 voice lines (Laura as the colourist, Melissa as the client, Pilot). 42.6 s. CTA DM "BOOK".
- ~ `reels/queue.json` (ep38 ready), `reels/calendar.md` row 38 ready.
- → Ready ≈ 3 (estimated: ep36, ep37, ep38), so one episode this run. 6 rows left planned: next run appends 14 new calendar rows.

## [2026-12-22] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep37 and ep38 ready before this run)
- ~ `reels/calendar.md`: appended rows 45–58 (only 6 were planned); row 39 set to ready
- + ep39-pool-map: pool and spa seasonal opening booking bot, F11 Town map as a movie-trailer parody, 96 BPM D minor to D major, voices Grav (trailer) and Brian (pilot), CTA "Save this for spring"
- ~ `reels/queue.json`: ep39 added (3 ready)

## [2026-12-23] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep38 and ep39 ready before this run)
- + ep40-foodtruck-dm: food truck location-of-the-day auto-poster with DM auto-replies, F2 Phone chat (DM look), 112 BPM A major, voices Harry (customer), Caliph (owner) and Brian (pilot), CTA "Follow for more bots"
- ~ `reels/queue.json`: ep40 added (3 ready); `reels/calendar.md` row 40 set to ready

## [2026-12-24] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep39 and ep40 ready before this run)
- + ep41-tattoo-receipt: tattoo studio deposit + aftercare bot, F12 Receipt printing with a deadpan read, 88 BPM E minor, voices Adam (artist) and Brian (pilot), CTA "Save this post for your studio"
- ~ `reels/queue.json`: ep41 added (3 ready); `reels/calendar.md` row 41 set to ready

## [2026-12-25] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep40 and ep41 ready before this run)
- + ep42-locksmith-noir: locksmith 24/7 emergency triage bot, F1-style noir night scene, 76 BPM C minor, voices Cedric (narrator), Melissa (customer) and Brian (pilot), CTA DM "PLAN"
- ~ `reels/queue.json`: ep42 added (3 ready); `reels/calendar.md` row 42 set to ready

## [2026-12-26] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep41 and ep42 ready before this run)
- + ep43-review-terminal: any business, Google review reply bot, F15 Retro terminal, 104 BPM D minor, voices Bill (owner), Lip (terminal) and Brian (pilot), CTA "Comment your niche"
- ~ `reels/queue.json`: ep43 added (3 ready); `reels/calendar.md` row 43 set to ready

## [2026-12-27] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep42 and ep43 ready before this run)
- + ep44-snow-route: snow-removal route + client alert bot, F6 Clock spin on a first-snowfall morning, 92 BPM F major, voices Callum (plow driver), Laura (customer) and Brian (pilot), CTA "Save this before the first snowfall"
- ~ `reels/queue.json`: ep44 added (3 ready); `reels/calendar.md` row 44 set to ready

## [2026-12-28] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep43 and ep44 ready before this run)
- + ep45-wedding-quest: wedding planner vendor + timeline reminder bot, F13 Game level-up / XP bar, 128 BPM C major, voices Harry (announcer), Melissa (planner) and Brian (pilot), CTA "Save this for wedding season"
- ~ `reels/queue.json`: ep45 added (3 ready); `reels/calendar.md` row 45 set to ready

## [2026-12-29] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep44 and ep45 ready before this run)
- + ep46-vet-comic: vet clinic vaccine reminder bot, F16 Comic panels with an unimpressed cat narrator, 84 BPM G major, voices Ian (cat), Laura (owner) and Brian (pilot), CTA "Tag a pet owner"
- ~ `reels/queue.json`: ep46 added (3 ready); `reels/calendar.md` row 46 set to ready

## [2026-12-30] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (ep45 and ep46 ready)
- ⚠️ ElevenLabs workspace out of credits: the ep47 (electrician, F9 POV text story) voice lines could not be generated, so no episode was built
- → Push alert sent to Stellan to top up ElevenLabs credits; ep47 stays `planned`. The queue covers 2 more posts (Toronto 2026-12-30 and 12-31)

## [2026-12-31] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval); the queue count is an estimate (only ep46 left, posting Toronto 2026-12-31)
- ⚠️ ElevenLabs is still out of credits (retest refused the generation; the usage check needs the connector reconnected with more permissions). No episode was built
- → Second push alert sent. With no top-up, the 2027-01-01 poster run will have nothing to post. ep47 stays `planned`

## [2027-01-01] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval). Estimated queue: 0 ready (ep46 posted Toronto 2026-12-31)
- ⚠️ ElevenLabs is still out of credits (third refusal). No episode was built; the 2027-01-01 morning post will be missed
- → Third push alert sent. ep47 stays `planned`; the next run after a top-up builds 2

## [2027-01-02] edit | Reel producer run (agent run, 7:37 PM)
- Instagram reconcile skipped (Composio read still needs approval). Estimated queue: 0 ready
- ⚠️ ElevenLabs is still out of credits (fourth refusal). No episode was built; the 2027-01-02 morning post will also be missed
- → Push alert sent. ep47 stays `planned`
