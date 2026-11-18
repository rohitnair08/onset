# Onset

Find your film crew the way you find a date.

Onset is a product concept and a clickable HTML prototype: early-career filmmakers post a passion project, match a small crew, lock a shoot date, and stay together through the cut and a screening. It was built for the design competition *The Search for Top Young Design Talent* (due Monday, October 19, 2026). Copyright is held by Rohit Satish Nair.

It is a concept, with a prototype you can click. The repository holds the prototype, a 20-slide deck, a sourced research memo, a proposed user flow, a who-can-join note, a survey draft, an earlier visual pass, and a short-film script. It does not hold survey answers, a waitlist, or a competition result.

People, projects, and places inside the prototype are fictional. The fairness rules, including the **$5K** budget example, are proposed product rules.

## The problem

Young filmmakers have scripts. Assembling a crew is the hard part, especially when they cannot pay full rates and asking for free help feels unfair. The deck states the stall in one line: the film never gets a date, so it never gets made.

The October 18, 2026 research memo treats that as a question to test, not as a proven cause. Published work supports a large student and indie film world, widespread unpaid film work, and hiring through personal contacts. It does not contain a study that counts how many U.S. films die because a crew could not be assembled, and it does not contain a published study of no-shows on indie or student sets. Those limits are written out in [What the research made clear](#what-the-research-made-clear) and in [docs/research.md](docs/research.md).

## The solution

Onset is for one small crew and one passion project. The bet, named in the research memo and still untested, is the combination of four things: a rate shown up front, calendars that sync, a date that locks, and a crew chat that is created with the call sheet.

From the [user-flow note](docs/user-flow.md) (October 17, 2026) and the clickable prototype:

1. A filmmaker posts a project with a genre, the roles they need, and when they want to shoot. Someone who wants to crew browses projects that fit their role and genre.
2. Each role shows people who match. A swipe is connect or skip. When both people say yes, that role is filled.
3. When every role is filled, calendars sync and the app suggests a weekend that works.
4. Everyone confirms. The date locks. Confirming is free. A no-show fee is charged only if someone misses the shoot and the organizer confirms it.
5. A group chat and a call sheet are created together.
6. After the shoot there is an edit deadline, an upload, a screening, a credit on each profile, and ratings in both directions. The loop returns to a new project.

The written flow also says there are no sponsors, and Onset is for passion projects only. Nobody pays a deposit to join a shoot.

The current prototype ([prototype/index.html](prototype/index.html)) is the short version of that path. It opens with two choices, **Make a film** and **Join a crew**, and the line “No sign-up. Just pick one.” A profile sheet asks for a name, a role, and a minimum day rate from **$0 to $500** before you continue. The project feed carries the give-and-get line: crew one project to unlock posting your own. An earlier nine-screen pass ([prototype/index-v1.html](prototype/index-v1.html)) starts with a school or regular email instead.

Sample projects, names, and places in the prototype are fiction. The horror short used through the demo is *Basement Tapes*. The call sheet’s street address and the screening cafe are labeled as part of that sample.

## Who it’s for

Two notes in the files describe the audience. They agree on where a pilot would start, and they differ on the wall around it.

The deck’s audience slide: early-career indie filmmakers, including writer-directors, editors, cinematographers, and actors, starting with U.S. film students at USC.

The [who-can-join note](docs/who-can-join.md) (October 17, 2026) recommends a wider door. Open Onset to anyone early in their creative work, not only students, and block exploitation with rules instead of a students-only wall. The pilot still starts at USC.

That note compares three paths:

| Path | Idea | Why it was set aside, or kept |
| --- | --- | --- |
| A. Students only | A school email is easy to check, budgets are similar, and film clubs already exist. | The group is small, graduates lose access, and freelancers and career-switchers are shut out. |
| B. Open to anyone | More people, and a wider mix of skills. | Harder to know who someone is. A person with money could take a free crew for paid work. |
| C. Open, with fairness rules | Recommended. | The rules below are the concept’s own proposals. |

Proposed fairness rules in that note:

1. **Budget cap.** Projects over a set budget, for example **$5K**, cannot post. The prototype uses “under $5K” as a default on the sample post.
2. **No paid-out work.** No commercials, client shoots, or projects someone is being paid to deliver.
3. **Pay up front for anyone paid.** If the director makes money from the film later, the crew’s rates have to be paid.
4. **Give and get.** You earn the right to post by crewing on someone else’s project first.
5. **Credit and ratings.** Everyone gets a credit. Crews rate the director. A director with low ratings cannot post anymore.
6. **One project at a time** per director.

The same note says no published research was found on keeping creative volunteer work from being exploitative, so those rules would be tested with a survey. The questions were drafted. Answers were not.

Roles in the current prototype: Writer-Director, DP, Editor, Gaffer, Actor, Sound. Genres on the sample post: Horror, Drama, Comedy, Sci-fi.

## Prototype

The prototype is one static page, with no build and no network calls. Screenshots below are the 390×844 captures in [prototype/shots-v2](prototype/shots-v2). The same screens were also captured at 375×667 and 430×932. Every person, project, and place in them is fictional.

### Start

Choose a side of the exchange: post an idea and find crew, or browse projects that need you.

![Start screen. Make a film, or join a crew. The screen says it is a sample prototype.](prototype/shots-v2/390x844-start.png)

### Post a project

One step: title, genre, and the roles still open. The sample defaults are any weekend in November and a budget under $5K.

![Post your idea. Basement Tapes, horror, with DP, gaffer, sound, and editor selected.](prototype/shots-v2/390x844-post.png)

### Browse open projects

The feed is filtered to Horror and Drama in the sample. Each card shows genre, open roles, a window, and a budget or rate line.

![Open projects: Basement Tapes, Salt Flats, and Late Shift.](prototype/shots-v2/390x844-feed.png)

Joining asks for a ten-second profile: name, role, and a minimum day rate on a $0 to $500 slider.

![Quick profile sheet over the project feed. Sample name Maya Reyes, role Writer-Director, minimum rate $0 a day.](prototype/shots-v2/390x844-feed-sheet.png)

### Match a role

The crew board shows four open roles. A card suggests a person for one role, with genre, rate, and a line of work. Connect or skip. When both sides say yes, the prototype shows a match and that role fills.

![Match card. Jordan, suggested for DP, horror, $0 minimum, four shorts and an FX3. Skip or Connect.](prototype/shots-v2/390x844-match.png)

### Lock a date

Four sample calendars are marked synced for November 2026. The shared free day in the demo is Saturday, November 14, with a call at 8:00 AM and a wrap by 8:00 PM. Locking stamps the date. The screen says nobody pays to confirm.

![Date locked stamp over Saturday, November 14, with four synced calendars.](prototype/shots-v2/390x844-date-lock.png)

### Crew chat and call sheet

The group is created with the lock. The sample call sheet lists the date, the call time, a fictional basement address, and the crew. Messages in the thread are sample copy.

![Crew chat with a call sheet and four sample messages.](prototype/shots-v2/390x844-chat.png)

### After the shoot

The wrap screen shows an edit deadline, a screening night, a credit, and stars for the crew. The sample director rating is a filled row of stars at 4.9. The note under it says ratings appear once both sides submit. That number is interface copy in a prototype, not a measured rating.

![Wrap screen with an edit countdown, a screening, credits, and crew ratings.](prototype/shots-v2/390x844-wrap.png)

### Earlier passes

[prototype/index-v1.html](prototype/index-v1.html) is a nine-screen pass in a fixed phone frame: email, profile, intent, post, match, crew board, date, chat, wrap. Its screenshots are in [prototype/shots](prototype/shots). The email on that screen is `maya.r@fakeschool.edu`.

![Earlier prototype, screen 1 of 9, asking for a school or regular email.](prototype/shots/01.png)

[prototype/look-test](prototype/look-test) is a separate visual study: a paper ground, a serif wordmark, and film stills. It is not the primary flow. The line “38 shoots casting crew this week” on that screen is sample interface copy. It is not a count of projects.

![Look test start screen. Sample copy includes a shoot count that is not a real total.](prototype/look-test/01-start.png)

[figma](figma) holds five frames from an earlier direction. A larger set of Figma frames was not part of this package. Those frames explore a different first impression: faces stay hidden until both people agree to meet, a location share is described as nearby-only, and a connection expires without shared activity. One frame reads, “You don’t need film school to make films, you need people.” The who-can-join note is the later audience recommendation: a USC pilot, then a door that is wider than students, with the fairness rules above.

![Figma frame. On Set. You don’t need film school to make films, you need people.](figma/intro.png)

Deep links on the current prototype, useful while clicking through:

| Hash | Screen |
| --- | --- |
| `#feed` | Open projects |
| `#feed+sheet` | Profile sheet over the feed |
| `#post` | Post an idea |
| `#match` | First crew card |
| `#match+pop` | Match overlay |
| `#match+full` | All four roles filled |
| `#date` | Calendar suggestion |
| `#date+lock` | Date stamped locked |
| `#chat` | Call sheet and chat |
| `#wrap` | Deadline, screening, ratings |

## User flow

This is the 15-step flow from [docs/user-flow.md](docs/user-flow.md), updated October 17, 2026. The clickable prototype shortens the opening: it skips the school-email step and asks for a profile when you first post or join.

```mermaid
flowchart TD
  signup["1. Sign up with a school email"]
  profile["2. Profile: role, genres, reel, minimum rate from 0 to 500 dollars"]
  choice{"3. Have a script, or want to crew?"}
  post["Post the project: genre, roles, when to shoot"]
  browse["Browse projects that match role and genre"]
  see["4. See the people who match each role"]
  swipe["5. Swipe to connect or skip"]
  mutual{"6. Both people say yes?"}
  filled["That role is filled"]
  all{"Every role filled?"}
  cal["7. Calendars sync. The app suggests a weekend"]
  lock["8. Everyone confirms. The date locks. Confirming is free"]
  chat["9. Group chat and call sheet are created"]
  shoot["10. Shoot day. Everyone checks in"]
  noshow{"11. Someone does not show up?"}
  review["Organizer reviews it. The fee is charged only if the no-show is confirmed"]
  edit["12. Edit deadline countdown"]
  upload["13. The film is uploaded"]
  screen["14. Screening night. Everyone gets a credit"]
  rate["15. Everyone rates each other"]

  signup --> profile --> choice
  choice -->|I have a script| post --> see
  choice -->|I want to crew| browse --> see
  see --> swipe --> mutual
  mutual -->|Not yet| swipe
  mutual -->|Yes| filled --> all
  all -->|Keep matching| see
  all -->|Crew is full| cal --> lock --> chat --> shoot --> noshow
  noshow -->|Yes| review --> edit
  noshow -->|No| edit
  edit --> upload --> screen --> rate --> post
```

## Research highlights

**These are industry citations from the memo dated October 18, 2026. They are not Onset traction.** There is no user count, waitlist, or revenue figure for Onset in these files. The memo’s own bottom line, which the highlights follow:

- **Market size is partly supported.** Counts of graduates, festival submissions, and freelance jobs are available. No source counts “early-career indie and student filmmakers in the U.S.” directly.
- **Unpaid work and “who you know” hiring are well supported, mostly by UK data.**
- **Scheduling, no-shows, and projects falling apart are weakly supported.** The memo found no published study of no-shows or flaking on indie film sets.
- **Many competitors already exist.** A place to find crew is not a new category. The memo’s proposed edge has not been tested by any data in the file.

### Market, partly supported

| Citation | Figure | Source, as named in the memo |
| --- | --- | --- |
| U.S. cinematography and film/video production degrees | **9,910** in the cited IPEDS year, inside a wider 19,222 film, video, and photographic arts degrees and certificates at 593 colleges | College Factual, built on federal IPEDS 2025 data. The memo labels this a commercial site republishing NCES/IPEDS data. |
| One school’s output | USC School of Cinematic Arts film and production students make roughly **1,500** films a year | USC School of Cinematic Arts admissions brochure, 2017 |
| U.S. shorts sent to one festival in one year | **4,914** U.S. shorts, out of 11,480 submissions. The program showed 54 shorts. | Sundance Institute, December 15, 2025, for the 2026 festival |

The memo’s own arithmetic, labeled there as “my math,” is separate from those citations: about 15,500 people a year graduate in film production or film studies (9,910 + 5,629, photography excluded), and about 61,000 self-employed workers across three Bureau of Labor Statistics occupations (camera operators, film and video editors, producers and directors). That estimate leaves out sound, grip, art department, and students, and it includes stage, television, and advertising work among producers and directors. Early pay on the same College Factual page, citing College Scorecard, is a median of $25,545 one year after completion.

### Unpaid work and hiring, mostly UK

| Citation | Figure | Source, as named in the memo |
| --- | --- | --- |
| Film workers who had worked unpaid | **94%** in the film column of the survey (1,099 respondents; 148 film-only) | Percival and Hesmondhalgh, *European Journal of Communication*, 2014. Peer-reviewed. **UK.** |
| Unpaid jobs on one indie filmmaker board | **78%** of 2,531 jobs in one year were unpaid. **87%** of short-film jobs were unpaid. | Stephen Follows, analysis of the Shooting People bulletin, 2014. **UK.** |
| How film production workers found work | **71%** through any informal method. **4%** through an advert. | Creative Skillset Workforce Survey, 2014. **UK.** |

The memo says to name the UK origin of the 94%, 78%, and 71% figures whenever they are used. Several of those studies are from 2014. The memo says no recent, U.S.-specific, published survey of unpaid indie or student crew work was found.

The deck’s proof slide uses some additional percentages, including a 59% figure attributed to Siebert and Wilson, 2013, and a 56% informal-hiring figure. Those two are not the figures in the sourced memo. For citations, use [docs/research.md](docs/research.md). The deck itself says the proof slide is mostly UK data and that a U.S. study had not been done yet.

### Competitors the memo checked

The memo lists platforms that already help people find work or collaborators, and it labels which numbers are self-reported: Stage 32, Staff Me Up, ProductionHUB, Mandy (owned by Backstage), Shooting People, Backlot, IndieCrew, and FILMD. The large boards lean toward paid professional work. Smaller apps already speak to micro-budget, passion, and student projects. On the platforms checked, the memo did not find one that advertised all of: visible $0–$500 rates, calendar sync, a locked shoot date, and an automatic crew chat. The memo says that was not a full feature audit, and that the combination has not been tested.

The deck names a further set of products and two shutdown stories. Those claims live on the slides. They are not re-checked in the research memo, so they are not repeated here as citations.

Full tables, quotes, and URLs: [docs/research.md](docs/research.md).

## Open the prototype

The page is static. From the repository root:

```bash
python3 -m http.server 8080
```

Then open [http://localhost:8080/prototype/](http://localhost:8080/prototype/). The root [index.html](index.html) only forwards to that page, so [http://localhost:8080/](http://localhost:8080/) lands in the same place.

Opening `prototype/index.html` directly in a browser also works. Nothing is installed and nothing is fetched.

### GitHub Pages

The prototype is ready to publish as a static site. [index.html](index.html) at the repository root forwards to [prototype/index.html](prototype/index.html). A `.nojekyll` file is included so Pages serves the files as they are. Paths are relative, so a project site under a subpath still finds the prototype.

To turn it on: **Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/` (root)**. This repository is private. Publishing Pages from a private repository depends on the GitHub plan; the visibility of the repository was left private. Until Pages is enabled, use the local server above.

## The deck

[deck/deck.pdf](deck/deck.pdf) is a 20-slide product deck. Slide images are in [deck/slides](deck/slides). The tagline on the title slide is the line at the top of this README.

![Problem slide. Young filmmakers have scripts. They don’t have a crew.](deck/slides/slide-02.png)

| Slides | What they cover |
| --- | --- |
| 1 | Title. “Find your film crew the way you find a date.” |
| 2 | The problem: scripts without a crew, no way to pay, and a film that never gets made. |
| 3 | Proof slides of unpaid work and informal hiring. Mostly UK, as the slide says. Prefer the [research memo](docs/research.md) when citing a number. |
| 4 | Who it’s for: early-career indie filmmakers, starting with U.S. film students at USC. |
| 5–6 | The solution and five steps: match, schedule, shoot, edit deadline, screen. |
| 7 | An analogy slide about groups and deadlines. Those two outside figures are on the slide; they are not part of the sourced memo. |
| 8 | A fictional walkthrough: Maya, a USC student, posts a horror script and ends at a screening. |
| 9–11 | Other products, a note on products that closed, and the proposed edge: launch one campus at a time, stay useful after the match, charge per project, take no cut of crew pay. |
| 12 | Market sizing is marked in progress. The slide says no guesses, and only published numbers. |
| 13–14 | A price sketch. The slides say the prices are proposals and have not been tested: $15 to post, no deposit to confirm, a $50 example paid directly to an editor for food and travel, $0 taken from crew pay, an optional $5 a month with $1 to a fund, and schools paying to run weekend challenges. |
| 15 | A funding path: a USC pilot, then Los Angeles, then New York, Atlanta, and Austin, then the UK. This is the deck’s proposal. |
| 16 | “Every story gets a crew. Where indie films start.” |
| 17–19 | Next steps the deck lists as still to do: a survey of 15–20 USC film students, a clickable prototype, three test crews, one weekend pilot, then a conversation with the film school and student venture grants. |
| 20 | The ask: help run the USC pilot, with a small amount of funding and film-school partners. |

The deck’s prices and the user-flow note are not the same proposal. The user flow says nobody pays a deposit and confirming a date is free. The deck explores a small fee to post and an optional membership, and it labels those prices untested. Both are in the files. Neither is a live price.

## Roadmap

Nothing in this list is recorded as done, except the artifacts that are actually in the repository: the prototype, the deck, the memos, and a survey draft. The draft is [docs/survey-draft.txt](docs/survey-draft.txt), a one-minute anonymous form (a script idea, a blocker, whether someone would crew for $0 if the favor is returned, a 1-to-5 likelihood, what they do, and an optional question about what would make a free shoot feel unfair). Responses are not in the files.

Two proposed plans are written down, and they are not the same plan.

### Test plan in the who-can-join note (October 17, 2026)

1. **This week.** Survey 20 USC film students and 20 people who are not students (corporate workers and freelancers). Same questions: Would you join? Would you work for $0 on someone else’s idea? What would make it feel unfair?
2. **Pilot.** Run 3 to 5 real shoots at USC with students only, to test whether the date lock, the group chat, and the deadline get films finished.
3. **Pilot 2.** Let in about 10 non-students from Los Angeles meetups and online film groups, under the fairness rules.
4. **Measure.** The percentage of matched crews that finish a film, no-show rates, and whether crew members would work with that director again.

The research memo adds the questions that would fill its own gaps: how many projects were started, shot, or dropped in the last 12 months, and the top reason; how crew was found; how many roles were filled and how long it took; drop-offs and no-shows; what was paid; whether guilt stopped someone from asking; the crew’s minimum day rate; and whether a calendar lock is something they would use. The memo’s aim, stated there, is 30 or more survey responses and 8 to 10 interviews, reported even when the answers cut against the concept.

### Path sketched in the deck

- **Now.** USC pilot. Free to join. One or two weekend shoot challenges, with school funds and small grants.
- **Year 1.** Los Angeles. Project fees and membership turned on, with a goal of covering costs.
- **Year 2.** New York, Atlanta, and Austin. School programs, membership, and a seed round.
- **Year 3 and after.** The UK and beyond. Showcase nights, festivals, and crews scouted for paid work.
- **The week of the deck.** Survey 15 to 20 USC film students, have one clickable prototype, and recruit three test crews.
- **The pilot weekend.** One shoot challenge. Measures on the slide: the share of matched crews who finish, the show-up rate, and the share who would use it again.
- **After that.** Talk to the USC film school about programs, and apply for student venture grants.

The deck’s “this week” list is a plan on the slide. This repository has the prototype and the unfilled survey. It does not have recruited test crews or survey results.

## What the research made clear

The October 18 memo is the record of what the research changed in the concept. Eight conclusions are stated in the files:

1. **The market has to be built from parts.** Graduates, festival submissions, and freelance jobs are real counts. No source directly counts early-career indie and student filmmakers in the United States. The memo marks its combined figures as its own math.

2. **Unpaid work is the documented half of the problem, and the best studies are British.** 94%, 78%, and 71% are UK findings, and several are from 2014. A recent U.S. survey of unpaid indie crew work was not found. Using those numbers means saying where they come from.

3. **The no-show story is the weak one.** Event no-show rates and volunteer drop-off are the closest proxies in the memo. They are not film sets. The memo treats them as a reason to ask the question, not as proof.

4. **Finding crew is a crowded category.** Demand is visible because companies already charge for it, and because small apps keep appearing for the no-budget niche. The opening Onset can claim, on the memo’s reading, is the combination of a visible rate, a synced calendar, a locked date, and an automatic chat. That combination was not found advertised together on the platforms checked, the check was not a full audit, and nothing in the memo tests whether people want it.

5. **Dropping out is not the same as a crew problem.** A reported finding that few first-time UK directors make more films shows that people stop. The memo says it does not show why.

6. **A token rate may not buy commitment.** The memo cites Gneezy and Rustichini (2000) as a warning for a $0 to $500 range: a small payment can fail to raise effort above unpaid work. That is left as a design question.

7. **The fairness rules are untested proposals.** The who-can-join note says no published research was found on keeping volunteer creative work from being exploitative. The survey is how those rules would be tested. The questions exist. The answers do not.

8. **Price was left unresolved on purpose.** Free confirmation and no deposit are in the user flow and in the prototype. A $15 post and a $5 membership are in the deck, on slides that say the prices are not tested. The concept does not yet have one business model.

The pitch line the memo suggests asking a room, and not answering for them: is crew, not money, what stops the first film?

## Story script

[film/script-v2.md](film/script-v2.md) is the later draft of a short film, *Is Anyone There?*, written for the storytelling theme of the same competition. The target runtime is about 5:30, with a hard cap of 7:00. [film/script-v1.md](film/script-v1.md) is the earlier draft.

Logline, from the v2 draft: a film student has kept a horror script in her drafts for two years. Everyone said yes, and nobody said when. On the night she almost deletes it, she stops asking for favors and gives it a date.

The scripts are screenplays and a shoot plan for that story. They are not a released film, and the prototype’s sample people are the same kind of fiction.

## What is in this repository

| Path | What it is |
| --- | --- |
| [prototype/index.html](prototype/index.html) | Current clickable prototype |
| [prototype/index-v1.html](prototype/index-v1.html) | Earlier nine-screen prototype |
| [prototype/shots-v2](prototype/shots-v2) | Screenshots of the current prototype at three phone sizes |
| [prototype/shots](prototype/shots) | Screenshots of the earlier prototype |
| [prototype/look-test](prototype/look-test) | Visual study and the stills used to build it |
| [figma](figma) | Five frames from an earlier Figma direction |
| [deck/deck.pdf](deck/deck.pdf) | 20-slide deck, with PNGs in [deck/slides](deck/slides) |
| [docs/research.md](docs/research.md) | Sourced industry memo, October 18, 2026 |
| [docs/user-flow.md](docs/user-flow.md) | 15-step flow, October 17, 2026 |
| [docs/who-can-join.md](docs/who-can-join.md) | Audience options and proposed fairness rules |
| [docs/survey-draft.txt](docs/survey-draft.txt) | Draft form script. Questions only. |
| [film](film) | Two drafts of the short *Is Anyone There?* |
| [LICENSE](LICENSE) | MIT License, Copyright 2026 Rohit Satish Nair |

## License

[MIT](LICENSE). Copyright (c) 2026 Rohit Satish Nair.
