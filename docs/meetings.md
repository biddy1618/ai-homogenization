# Meeting Log — Mark Nomellini

Running log of client meetings, newest entry first.

---

## 2026-12-28 to 2026-12-29 (email replies from Mark, thread "Space Between Title and Graph")

Replies to the 2026-12-28 update. "This is excellent." Times are UTC+5. Items 1, 2, 4 and 5 done 2026-12-29
on the Mac; item 3 open.

### What he wants
| # | When | Request | State when he wrote |
|---|------|---------|------------------------|
| 1 | 12-28 22:42, again 23:45 and 12-29 16:13 | Move "Started October 4, 2026. Updated every Monday." below the graph | Still above it |
| 2 | 12-28 22:42 | Change "How we measure this" to "How this is measured" | Old wording in two places: the link and the heading |
| 3 | 12-28 22:46 | "If possible, let's keep non-public for now, so nobody can copy it" | Page and repo are both public |
| 4 | 12-29 16:00 | Avenir Next as the font (replaces the Google font he chose on 12-25) | Google Sans |
| 5 | 12-29 16:13 | Robots and "Where AI is leading us" to the right of the .77, not above; robots can be smaller | Right of it on wide screens; above it at 760 px and narrower (phone layout) |

### Notes
- I told him on 12-28 (23:34) that his changes were already live and to clear his cache. That was wrong:
  his screenshot shows the "Started..." line, which is still above the graph. At 00:25 I wrote "Will fix that".
- Item 5: he most likely looks at the phone layout (phone or narrow window). Fix that layout; on wide
  screens also line the robots up with the .77.
- He writes about the robots, so the images seem to load for him now. Not confirmed for his office PC.
- Avenir Next is a commercial font: it is installed on Apple devices, not normally on Windows, and embedding
  it needs a web license. Without one: name it first in the font list (Apple devices show it) and embed a
  similar free font for everyone else.
- Non-public: GitHub Pages on a free plan needs a public repo, and a Pages site from a private repo is
  still open to anyone with the link. Real privacy needs a private repo plus hosting with a login or password.

### Done 2026-12-29
- "Started..." line under the graph; "How this is measured" in the link and the heading.
- Robots and label right of the latest value and level with it, on laptop and phone. On a phone they are
  smaller, the label takes two lines, and there is no dotted line (no room).
- Font: Avenir Next where the device has it (Apple), otherwise Nunito Sans (free, embedded). Same on the
  dashboard; the share image uses Nunito Sans. Google Sans files removed.

### Reply sent (2026-12-29, about 20:35, to Mark and Emmett)
Dauren sent it himself; the exact text is in his mailbox. It says items 1, 2, 4 and 5 are done. Waiting for:
- non-public: OK to put the page behind a password and make the code private?
- robot picture: buy the iStock license, or make our own image?
- domain: OK to buy theconvergencemonitor.com (about $12 a year; Dauren can pay)?
- credit line: "A project by Mark Nomellini and Emmett Nomellini"?
- Avenir Next on Windows too? Needs a paid web license.
- paper: headline, author order, affiliations (asked on 2026-12-28; he was told a paper update comes soon).
Do not start the password / private repo work before his answer: it changes how the weekly run publishes the page.

### Mark's answers (2026-12-29, 20:44, written in capitals inside our email)
| Topic | His words | Meaning |
|-------|-----------|---------|
| Password on the page, private code | "SOUNDS GOOD" | Approved. Not started |
| Robot picture | "HOW MUCH DOES THE LICENSE COST?" | Open: he needs the price (below). No own image until he decides |
| Domain | "YES SOUNDS GOOD." | Buy theconvergencemonitor.com; Dauren pays, can transfer it later. First check USPTO and the checkout price |
| Credit line | "EMMETT NOMELLINI ONLY" | Credit Emmett only, not Mark. Not on the page yet |
| Paper | "HOLD OFF ON PAPER FOR NOW. MAKING SOME REVISIONS." | Do not edit `paper/main.tex`. When he sends his revision, compare it with our version in git |

- No answer on a paid Avenir Next license: keep the current fonts. Nothing separate from Emmett seen.
- Not clear if the paper hold also covers the control-group comparison (analysis for the paper). Dauren decides.

### Robot photo license (iStock, checked 2026-12-29, US dollars, before tax)
- Photographer: ThomasVogel. Closest listing found: "Marching tin toy robots", 168438617,
  https://www.istockphoto.com/photo/marching-tin-toy-robots-gm168438617-17742394
- **$33 one time** (3 credits; "Premium: iStock exclusive"). The $7 price on the page needs a $70/month plan
  (10 images a month, annual contract).
- The standard license covers websites, has no end date and allows cropping and resizing. The extended license
  (18 more credits) is for resale, over 500,000 prints or several users: not needed for the page.
- Same robots and scene as our picture, but the spacing looks slightly different, so it may be another frame
  from the same shoot. Compare before paying: either find the exact frame or buy this one and swap the file.
  Another Premium photo costs the same $33.
- The photographer also sells a very similar frame on his own site for 20 EUR plus VAT (web size, 1620x1080):
  https://thomasvogel.art/photo/38300912/line-of-light-blue-vintage-tin-robots-with-red-feet-and-retro-control-panels
  (license terms not checked).
- The original photo file must not be in a public repo, even after buying: do the private repo first or together.

---

## 2026-12-25 (11 emails from Mark — feedback on the redesigned page)

No call. Replies to my 2026-12-21 update. Overall positive ("Great work on the sections", "Good work
on this also"). Nothing implemented yet. Items marked (AI) are AI-tool suggestions he pasted in.

### Files (`deliverables/2026-12-25-mark-inputs/`)
- `sections-1.png` to `sections-7.png`: his section screenshots, same numbers as the Sections list below.
- `space-title-graph.png`, `ribbon.png`: the gap above the graph; the top bar to delete.
- `font.png`: Google S&P 500 phone screenshot, the font reference (looks like Google Sans; confirm).
- Robot photo: not in the repo (public repo, iStock photo). Download it on the VDI, do not commit:
  `curl -L -A "Mozilla/5.0" -o robots-usc-original.jpg https://dornsife.usc.edu/news/wp-content/uploads/sites/7/2026/04/toy-robots-ai-homogenization-top.jpg`

### Requirements: summary page (`tracker/designs/concordance/build.py`)

| # | Email | What Mark wants |
|---|-------|-----------------|
| 1 | Title | First line, centred: "The Convergence Monitor". Second line: "The world's first real-time tracker of the AI-driven homogenization of human expression." Replaces the title he gave on 12-14 |
| 2 | Ribbon At Top | Delete the top bar (logo, week/date, Methodology, All 100 questions); move what is needed below the graph. The title is the first thing on the page |
| 3 | Let's add a line | Add: "Started [add start date]. The world's first real-time ai-driven homogenization-of-expression tracker." Placement not given |
| 4 | Space Between Title and Graph | Less space between title and graph; try the robots to the right of the graph; shorten the label to "Where AI is leading us". (AI) dotted line from the last point to the front robot |
| 5 | Two Questions | Robot image: use the one at https://dornsife.usc.edu/news/stories/ai-may-promote-cultural-homogenization/ (same tin robots) |
| 6 | Font | Whole site in the font of "Disclaimer" / "Prev close" in his Google S&P 500 phone screenshot; black, not grey |
| 7 | Methodology | Link to the methodology below the graph. (AI) strip under the graph: "Top results across 100 fixed queries • How we measure this ↓", then a rewritten methodology block (text in the email) |
| 8 | Suggestions for Y Axis | (AI) Title, graph, robots and method link on one screen, laptop and phone; small label at the top of the y-axis, "↑ More Identical (1.0)"; details below the fold |
| 9 | Sections | See the order below |

Sections:
1. "Scan the ranks": "I REALLY like this section" - move to the top.
2. "Five sectors, all above 0.7": second.
3. "This week, in brief" (scrolling text): keep the content, drop the Star Wars-style crawl.
4. "Five answers. 1.92 voices.": keep, but explain what it means.
5. "The same answer / One distinct voice" band: delete.
6. "The record": keep.
7. "Measured live, not argued": keep.

### Requirements: methodology page (`tracker/README.md`)
- Remove references to my name / "biddy"; remove all bold; rename "Secrets & quotas"; remove dollar
  amounts; remove "Week-to-week movement per query is still large; read trends only after several months."

### New idea: Reddit line
- Second line on the graph: the same 100 questions, top 5 Reddit threads (`site:reddit.com` or Reddit's
  API), against the top 5 Google results. "Great to discuss."

### Bug seen in his screenshots
- On Mark's PC every page image shows as broken (robot photo, small robots) and the fonts look like the
  fallback, so he has not seen the robots on the page. The files load normally from here (HTTP 200).
  Cause not confirmed; possibly his office network blocks the .webp/.woff2 files. Try embedding images
  (JPG/PNG) and fonts in the HTML, then ask him to check.

### Watch out for
- USC original: 2000 x 1150 px,
  https://dornsife.usc.edu/news/wp-content/uploads/sites/7/2026/04/toy-robots-ai-homogenization-top.jpg,
  credited to iStock: a stock photo that needs a licence.
- "No queries are ever added" (AI methodology text) is wrong: 55 were added on 2026-10-26.
- "Real-time" is a weekly run, and "world's first" is not verified.
- The y-axis is zoomed (top about 0.85), so "(1.0)" at its top would be wrong. Use e.g. "↑ More alike (1 = identical)".
- A dotted line to the robot can read as a forecast.
- Removing the README caveat: keep the similar note in "The record" unless Mark objects.
- The live URL and README links contain "biddy1618", so removing the name fully needs a custom domain
  or another GitHub account.
- Reddit: the scraper currently gets only stubs from Reddit, so test access first; +100 searches a week.

### To confirm with Mark
1. Graph first, then "Scan the ranks"? (assumed: items 7 and 8 need the graph at the top)
2. Item 3 repeats the second title line: use one sentence plus "Started 4 October 2026"?
3. Licence for the iStock photo: does he have one, or do we buy it?
4. Still unanswered: is aihomogenization.com his or Emmett's? Does the new name change the domain choice?
5. Not mentioned: author order, headline, affiliations, search stats.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Images and fonts that load on Mark's PC | Done 2026-12-28: embedded in the HTML; Mark to confirm on his PC |
| 2 | Dauren | Page items 1-9 | Done 2026-12-28 |
| 3 | Dauren | README edits | Done 2026-12-28 |
| 4 | Dauren | Reddit line: test access on a few questions, then discuss | Access tested 2026-12-28: works; discuss with Mark |
| 5 | Dauren | Reply to Mark with the questions above | Sent 2026-12-28 to Mark and Emmett |
| 6 | Dauren | Replace the robot stock photo with our own generated image | Open |
| 7 | Dauren | Robot crop: the front robot is cut off on its right side (desktop and phone) | Done 2026-12-28 on the Mac |
| 8 | Dauren | Domain: check names thoroughly, then choose what to suggest to Mark | Checked 2026-12-28, see "Domain check"; USPTO and a checkout page still to do by hand |

### Next on the VDI (checked on the Mac 2026-12-28, live page at `83c2c88`)
The page matches Mark's list. Left to do, in order:
1. Done on the Mac 2026-12-28 (Impeccable audit, 16/20 before the fixes): robots re-cropped from the clean
   USC original, share image updated; the number animation removed (it showed random wrong digits for about
   half a second); red slightly darker, `#d32d22`, so small text on grey passes 4.5:1. The robot photo is
   still a stopgap (item 6). Can wait: bigger tap areas for text links.
2. Domain: aihomogenization.com is not Mark's (Dauren confirmed), so we need another name. Do not suggest
   one to Mark until this is checked:
   - registered or not, at the registry and at a registrar's checkout; first-year and renewal price;
   - earlier use of the name (Wayback Machine, search results);
   - other products, companies or trademarks with the same or a similar name (USPTO search);
   - fit with the title "The Convergence Monitor", easy to say and spell; .com against .org / .ai;
   - setup with GitHub Pages, and a methodology page on the domain so no link shows biddy1618.
   First look only (registry lookup 2026-12-28, not registered): theconvergencemonitor.com / .org,
   convergencemonitor.com / .org / .ai, aiconvergencemonitor.com, convergencetracker.com,
   aihomogenization.org / .ai, homogenizationtracker.com, marknomellini.com.
3. Reply to Mark: draft after the domain check. Cover: page updated; ask him to check the images on the same PC;
   own robot image instead of the iStock photo; domain suggestion; Reddit and the paper questions
   (headline, author order, affiliations) for a call.
4. Reddit line: after the update is sent and discussed with Mark. Do not build it before that.

### Reply sent (2026-12-28, email to Mark and Emmett)
Dauren sent it himself; the exact final text is in his mailbox. It lists each of Mark's remarks as done.
Waiting for answers on:
- do the images load on Mark's PC now;
- our own AI-made robot image instead of the iStock photo;
- the domain: theconvergencemonitor.com (our pick), convergencemonitor.com, aiconvergencemonitor.com,
  homogenizationtracker.com or marknomellini.com;
- should the page say who made it;
- the paper: headline, order of authors, affiliations (the last draft asked these directly).

No call was asked for. Reddit: Dauren plans a separate chart first, not a second line on the main graph.

### Decisions and open points (2026-12-28, evening)
- The repo stays public for now. Once we have the domain, make the project details private (these notes are
  readable by anyone today, also through the "Code and data" link). GitHub Pages from a private repo needs a
  paid plan; the other way is moving the notes to a private repo and cleaning the history.
- Methodology and "Code and data" links still open the biddy1618 GitHub. Proposed, not decided: a methodology
  page on our own site, and no "Code and data" links on the public pages. Can be done before the domain.
- To ask Mark later: should the page say who made it (Mark and Emmett Nomellini; Dauren's credit)?

### Domain check (2026-12-28, nothing bought)
Pick: **theconvergencemonitor.com** (exact title). Backup: **convergencemonitor.com** (shorter, same name).

| Name | Registry | Archived earlier use | Price/year | Note |
|---|---|---|---|---|
| theconvergencemonitor.com | not registered | none | about $12 | exact title |
| convergencemonitor.com | not registered | 2005, only robots.txt saved | about $12 | shorter |
| theconvergencemonitor.org / convergencemonitor.org | not registered | none / redirect 2005-2011 | $8, then $12 | second choice to .com |
| convergencemonitor.ai | not registered | none | about $83 | costs more, no gain |
| aiconvergencemonitor.com | not registered | none | about $12 | does not match the title |
| convergencetracker.com | not registered | 2007, only robots.txt saved | about $12 | does not match the title |
| aihomogenization.org / .ai | not registered | none | $8 then $12 / $83 | too close to aihomogenization.com |
| homogenizationtracker.com, marknomellini.com | not registered | none | about $12 | old title / personal |

- Prices: Porkbun's public price list, standard names. A premium price would only show at checkout.
- aihomogenization.com (registered 2026-12-02) is an article by Steve Hargadon, "AI and the Homogenization
  of Human Thought".
- Same name in use: exmxc.ai has a "Convergence Monitor" page about AI investment signals (one reading,
  2026-06-15, now marked historical). HMA Group sells a "Convergence Monitor" geotechnical instrument.
- Trademarks: CONVERGENCE is registered to Covius Services (5837604, business-process software). No
  "Convergence Monitor" mark turned up in web search. That is not a USPTO search.
- Not checked: USPTO search, a registrar's checkout page.
- Setup: verify the domain on GitHub; add it in repo Settings > Pages; DNS A records 185.199.108-111.153 and
  CNAME www > biddy1618.github.io; Enforce HTTPS. The page would sit at /tracker/, so the root needs its own
  page or redirect. Then change PAGE_URL and MAIN_URL in concordance/build.py, host the methodology page on
  the site, and replace the METHODOLOGY_URL, REPO_URL and dashboard GitHub links.

### Done 2026-12-28 (Dauren's decisions)
- Polish pass with the Impeccable design skill (after the list above): two-column methodology, brief beside
  its heading, rounded controls, one US date style, robot scene in the last section instead of 18 drawn
  robots, dashboard charts side by side, Chart.js embedded (it came from a CDN before).
- "World's first", "real-time" and "no queries are ever added" stay. The page words the last one as fixed
  since October 26, 2026, which is true.
- Y-axis label: "↑ More identical (1.0 = identical)", because the axis itself stops at 0.85.
- Item 3 merged with the subtitle: "Started October 4, 2026. Updated every Monday."
- Dotted line to the robots included, drawn level; the methodology block says it is not a forecast.
- Font: Google Sans (SIL Open Font License), embedded. Text is black on the page and the dashboard.
- Name: Mark wants it out of the URL, not off the page. The page, dashboard and "Full methodology" links
  still go to biddy1618 addresses; that needs the custom domain and a methodology page hosted on it.
- Robot photo: still the crop of Mark's picture, as a placeholder. Plan: generate our own image. Same idea
  (a row of identical tin robots), but our own robot design: a near-copy of the stock photo can still
  infringe it.
- Reddit test: 3 questions, 2 threads each. Google `site:reddit.com` gave 9-10 threads per question and
  ScrapingRobot returned 6 of 6 threads with 1,350-2,900 words (www.reddit.com pages; old.reddit.com and
  .json do not work). Our extractor currently gets stubs from Reddit, so it needs a Reddit-specific parser.

---

## 2026-12-18 (phone call with Mark — held; images by text and email)

Mark texted "Any time this am?" and called. No recording; from my notes and the texts. Before the
call he had sent two images: a Google Finance S&P 500 chart (text), and a photo of a row of blue tin
toy robots (email 2026-12-17, to me and Emmett: "let's put this image in the top right").

### What was said
- **Chart style:** Mark wants the chart to look like Google's S&P 500 chart on a phone: red line,
  light-red fill from the line down to the x-axis, white/black. In his text: "Just the graph part.
  Nothing at or above the 1d, 5d, 1M etc, and nothing at or below the 10 am, 2pm, etc."
- **Robot image:** top right, the high end of the scale (replaces the clone figures). After the
  call he texted: "Would use the exact robot image I sent. Would just cut and paste that specific
  one."
- **Paper:** look into where and how to submit; include **Emmett Nomellini** as a co-author ("just
  a note").
- **Domain:** find available names, something like aihomogenization.com or a name with his
  (e.g. marknomellini.ai). He asked what it costs.
- **Emmett and the site:** Mark asked if the domain can be linked to Emmett, "maybe not in the
  title but some other way". I said page metadata can do it, so a search for his name can bring up
  the page, in any search engine, not only Google. Spelling: **Emmett**.

### Decisions
- Colour scheme: red, white and black, as on the Google chart.
- Chart: line with the area under it filled down to the x-axis.
- Top right: Mark's robot photo (the exact image).
- Emmett Nomellini is a co-author of the paper.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Page: red/white/black colour scheme, as the Google chart | Done 2026-12-21 (local, not pushed) |
| 2 | Dauren | Page: fill under the line down to the x-axis | Done 2026-12-21 (local, not pushed) |
| 3 | Dauren | Page: Mark's robot image top right; check how it fits | Done 2026-12-21 from the email screenshot; swap in the original attachment |
| 4 | Dauren | Paper: research the submission path; add Emmett Nomellini as co-author | Open |
| 5 | Dauren | Domain: available names and prices (aihomogenization.*, marknomellini.*) | Open |
| 6 | Dauren | How to link the site to Emmett Nomellini in search (metadata) | Open |
| 7 | Dauren | Send Mark phone + desktop screenshots (carried from 12-14, item 2) | Open; due 2026-12-21 with the updated page |
| 8 | Dauren | Verify Mark's AI Mode stats against primary sources (SparkToro, DataForSEO, Google) before using them | Open |

### Follow-up texts
- **2026-12-20, 18:48:** "when do you think you will be able to send the latest?" I asked: the
  updated dashboard? Mark: "Focused on the graph with the x and y axis, and the coloring,
  presentation and robots." I said I'd send it tomorrow (2026-12-21).
- **2026-12-21, 03:24:** "Interesting stats below": two screenshots of a Google AI Mode answer
  ("the homogenization of search is set to accelerate"): zero-click searches 68% of US Google
  searches in early 2026 (SparkToro), AI Overviews on 61% of US searches by Aug 2026 (DataForSEO),
  AI Mode +478% in 2026 and over 1 billion monthly users, AI summaries cut click-through to top
  links by ~58%. These are an AI summary: check each against its primary source before any of them
  goes into the paper or onto the page.

### Note to self
- The robot photo looks like a stock photo. Decision 2026-12-21: Mark sent it himself, so use it
  as supplied and deal with it only if a claim or takedown request arrives (fallback: the drawn
  robot, `robot-unit.webp`).
- aihomogenization.com is already registered (2026-12-02, GoDaddy, private, points to Vercel).
  Check whether Mark or Emmett bought it before suggesting other names.
- Headline (a/b/c) and affiliation from the 12-14 questions: not in my notes. Confirm with Mark.

---

## 2026-12-12 to 2026-12-14 (async — update sent, page notes, call requested)

No call. Mark had been hard to reach since mid-November.

### What I sent (2026-12-12/14)
- **Update:** tracker 0.77 on 7 Dec, only 77/100 questions readable (fetch problem, fixing);
  one public page (Concordance) instead of five options; twice-a-week runs ~$1-2/month; custom
  domain ~$10-15/year optional; paper v0.3 with the Methods fix, clean tables, and the placebo
  result ("consistent with, not specific to" ChatGPT); proposed headline (b); next steps
  (placebo on other tests, control group, preprint arXiv/SSRN, journal).
- **Three questions:** headline wording, co-authorship (Mark first; me second, or his name only),
  affiliation.

### Mark's reply (2026-12-14)
"Good work." Seven page notes, all done the same day (commit `95d8321`): chart first under the
title "Real-Time AI-Driven-Homogenization-Of-Ideas Tracker" (exactly as he wrote it), keep the
flashing dot, top-right label "WHERE AI IS LEADING - HOMOGENIZATION OF IDEAS", no axis note, no
Einstein / "distinct voices" / "no data before" labels, MM/DD/YY dates, Methodology bullets under
the chart. Asked whether to bring in a designer: replied that a designer friend helps me and is
OK with it, so no one else for now.

On the three paper questions: "Let's discuss the 1-3 points." Offered Tue/Wed 12 pm his time,
~15 min. Prep: `deliverables/2026-12-14-mark-call-prep.md`.

### Also done
- Fetch fix (`6907048`): Google results 11-20 for questions short of 5 readable pages, one retry,
  `fetch_log.csv`. First live run 2026-12-14.
- Crawl now starts inside the visible box (`5c41248`).

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Page changes from Mark's 7 notes | Done 2026-12-14 |
| 2 | Dauren | Send Mark phone + desktop screenshots after the 12-14 run | Open |
| 3 | Both | 15-min call on headline / authorship / affiliation | Waiting for Mark |
| 4 | Dauren | Placebo check on families 11/13/14 | Open (after go) |

---

## 2026-11-09 (live call with Mark — held)

Recording: tl;dv transcript "AI Project - update". The 2026-11-08 slot didn't happen (I couldn't
join), so we met Monday morning his time. Mark joined from his computer; his screen froze a few
times.

### What I showed / said
- **The three one-pager drafts** (A: trend chart with figures on the axis, B: "two of five" cards,
  C: question grid), plus the main dashboard behind them. Placeholders, not final design.
- **Mark picked A.** "All of them are good ideas ... but I really like this one." He liked
  everything except "the stuff on the left" (the figures on the axis) — we need to work on what
  that means.
- **Last Monday's run (2026-11-02):** a bit down, 0.78 → 0.77. Mark: "that's okay."
- **Designer friend:** told Mark I've set up a meeting with a friend who's a designer (ex-director
  of a design company; graphic, web and UI design). Mark: "Perfect."

### Changes to draft A
- **Images (Mark emailed them during the call):** Stormtroopers in the **top right** (high end,
  "where we're heading"); **Einstein** at the **lower left**, just right of where the axes meet
  ("everybody will recognize Einstein"). Only these two, so it doesn't get crowded.
- **Start of the line:** move 2026-10-04 a little to the right of the y-axis, to show the period
  we have no data for. Gap about the width of the Einstein picture.
- **Remove the "search provider changed" line** from the one-pager. Details like that go in the
  methodology page (one-pager links: "Methodology and data", "Full dashboard").
- **Title on one line:** "AI-driven homogenization of expression — real-time tracker".

### Other
- **Update more often?** Mark asked if it could update more frequently (e.g. twice a week). I said
  it's possible; the limit is the Serper free quota (enough for 100 queries a week). Twice a week
  probably needs a paid plan, likely under $5/month. To research.
- Mark is working on feedback on the paper, and will give Toptal good feedback on my work.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Revise draft A: Stormtroopers top right, Einstein lower left, gap before 2026-10-04, no provider-change line, one-line title | Open |
| 2 | Dauren | Meet the designer friend, brainstorm, send Mark a summary midweek | Open |
| 3 | Dauren | Research cost/options for running the tracker more often (twice a week) | Open |
| 4 | Dauren | Send Mark a calendar invite for Wednesday (2026-11-11) | Open |
| 5 | Mark | Feedback on the paper | Open (Mark) |

### Note to self
- Stormtroopers are Disney/Lucasfilm IP, and Einstein's likeness is commercially licensed (see
  `tracker/onepager/HANDOFF.md`). Fine for a draft; raise with Mark before the page goes public.
- The biggest step in the line sits on the provider change. Taking the marker off the one-pager is
  fine, but the methodology page must say it.

---

## 2026-11-07 (async — meeting moved to 2026-11-08; Mark's sketch)

No call. Mark texted the pencil sketch on Monday 2026-11-02, 06:38. On 2026-11-07, ~20:18, he
asked whether we were meeting that day and for a short methodology write-up. I had not moved the
dashboard, so we moved the call to **tomorrow, same time** (2026-11-08). He agreed.

### His sketch
One chart, not the four-panel dashboard. Title, still rough: a real-time tracker of AI-driven
homogenization.

- **Y-axis:** "Homogenization (measured by ___)" — the blank is the metric, left for us to name.
- **X-axis:** time, from 2026-10-04 to "latest current date." Points drift slightly up. Most of
  the plot is empty, so the movement is visible.
- **Low end (bottom left):** portraits of different people — Aristotle, Shakespeare, Leonardo da
  Vinci, Einstein, Marie Curie. He said two is enough (Da Vinci and Marie Curie). "Just
  brainstorming."
- **High end (top right):** identical stormtroopers.
- **Caption:** "Based on 100 queries in finance, health, law, and science." Tech is missing; the
  live panel has tech too.
- **Methodology** is a link under the chart, not on the chart.

The pictures are scale anchors, not data. Low = many distinct voices; high = one repeated face.
Same idea as the October 31 ask: one number over time, methodology one click away.

### What he asked for now
A couple of paragraphs on how the tracker was designed, to put in the paper. I said I would send
them within 30 minutes. The chart design is later, not part of this send.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Send Mark two paragraphs on the tracker methodology, for the paper | Open |
| 2 | Dauren | Chart design (his sketch) | In progress — Mark picked draft A on 2026-11-09 |
| 3 | Both | Call 2026-11-08, same time | Held 2026-11-09 instead |

---

## 2026-10-31 (live call with Mark — held, ~17 min)

Recording: tl;dv transcript "AI Project - update" (36:25; Mark joined at ~19:22). Halloween.
Mark had still not read paper v0.2.

### What I showed / said
- **Tracker v2, live.** 100 queries (20 each in finance, health, law, science, tech). Headline is
  the paper's measure: mean pairwise cosine similarity of Google's top 5 pages. Vendi kept as the
  second score. Mark: "I love this" and "100 is a nice round number."
- **By domain:** most alike in health, then finance, science, tech; least alike in law.
- **Source mix:** top results mostly government and university sites, then banks and finance, then
  forums and social media.
- **By question:** highest similarity on "is intermittent fasting healthy?"; lowest on "what
  happens during a divorce proceeding?" (law).
- **Week-to-week:** the all-questions line, five snapshots since 2026-10-04. I said it looks like
  a real rise, each week a fresh search, and that it feels "too good." Mark: it may fall back in a
  couple of weeks — "whatever it is, it is." Too early to conclude.

### Decisions
- **Substance stands.** Mark likes the 100-query panel, the paper's similarity measure, the domain
  split, and the source buckets. The dashboard may stay as it is.
- **Next design question, not a rebuild:** one public page with a single overall homogenization
  line over time, scaled so week-to-week movement is visible, plus a methodology link. Look at how
  Bloomberg, the Wall Street Journal, and the New York Times present an index. The stormtroopers
  image is still an open maybe.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Tell Mark how the Monday tracker run goes | Done — told him on the 2026-11-09 call |
| 2 | Dauren | During the week, send design ideas for a single public chart (methodology one click away) | Later — design deferred on 2026-11-07 |
| 3 | Mark | Pencil sketch of that page; text a photo | Done (texted 2026-11-02) |
| 4 | Mark | Ask Emmett for design ideas | Open (Mark) |
| 5 | Mark | Read paper v0.2 next Tuesday (2026-11-03) and send ideas during the week | Open (Mark) |

### Not covered (carry to the paper read)
The 2026-10-27 reframing: similarity curved upward in recent years, more on high-load sites, but
the ChatGPT launch date is a pre-chosen reference, not a break the tests can pin down. Mark will
hit this when he reads the paper.

---

## 2026-10-25 (live call with Mark — held, ~18 min)

Recording: tl;dv transcript "AI Project – update". Mark had not yet read paper v0.2.

### What I showed / said
- **Paper v0.2** (sent 2026-10-19): after the whole-text fix, the rise in similarity is clearly
  stronger in high-cognitive-load communities. Mark: "extremely interesting". Paper is 13 pages, PDF.
- **Tracker:** the latest drop is not apples-to-apples: the switch from SerpAPI to Serper.dev
  returned more pages per query, and "% distinct" falls with page count. Mark agreed it can't be
  compared with earlier points.

### Decisions
- **More queries approved**, even if it costs ~$1/month later ("that's okay, let's do that").
- **Open-ended work approved:** Mark is fine with me setting the direction — more tracker plots,
  testing other scores, mirroring the paper's similarity measure on the tracker so the two can be
  compared, and testing my own hypotheses for the paper ("I like that idea").

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Email Mark a summary of the call, incl. the two additions (tracker plots/metrics, paper hypotheses) | Open |
| 2 | Dauren | Calendar invite: same time next week | Open |
| 3 | Dauren | Tracker: comparable weeks (fixed page count), more queries, paper's similarity measure, new plots | Done (shown 2026-10-31) |
| 4 | Mark | Read paper v0.2 and send feedback | Open (Mark) — on 2026-10-31 he said next Tuesday (2026-11-03) |

---

## 2026-10-15 (live call with Mark + Emmett — held, 07:00, 50 min)

Mark joined from the car, and his connection dropped around 26:00–29:10. **New participant: Emmett
Nomellini** (Mark's son, sophomore in economics at the University of Michigan). He'll be on the
email chain and review the drafts.
Recording/notes: tl;dv meeting `6ad03383ea34c80013a98639`.

### What I showed / said
- **Told Mark about the 128-token issue.** The embedding model only read the first ~80–90 words of
  each text, so the embedding results need redoing on whole text, and that's in progress. Mark
  accepted it: "go ahead and do that tweaking of the data" before the next meeting. **No
  whole-text numbers were shared.**
- For Emmett, Mark restated the big picture: is human output homogenizing because of AI, and more
  so on **high-cognitive-load** sites, where AI saves more work?
- Screen-shared the Cross Validated similarity trend and the slope-change idea (decline before
  ChatGPT, rise after), and listed the data sources (Stack Exchange, arXiv CS/math, Hacker News,
  Philosophy, …).
- **Demoed the tracker proof of concept:** weekly Monday run, Google top 10 → filter → full pages
  → embeddings → similarity. Mark: "I really like where you're going with that." He likes that it
  all goes through Google, since that's what most people use.

### Corrections to send with the follow-up email
- **"High cognitive load is stronger."** I said this on the call. On whole text it is partly
  supported: 11 of 14 high-load sites vs 4 of 12 low-load sites have a significant slope change
  (delivered results: 11 of 14 vs 7 of 12). But the average changes are close (Δ similarity
  +0.0070 high vs +0.0052 low), and the delivered family-9 conclusion was "no clean split".
  Needs a proper whole-text family-9 read before we claim it.
- **"A text = the question plus its top answer."** Wrong. Each text is a single **answer** (all
  answers, not just the top one), sampled up to 800 per quarter.
- **Tracker numbers:** it has **45 queries** (5 domains × 9) and **3 snapshots**, not "28–30
  queries" or "four weeks". Search now goes through Serper.dev, not SerpAPI.
- **Emmett's question exposed a gap:** every external source (HN, PubMed, arXiv) is high load, so
  **low load is Stack Exchange only.** A non-SE low-load source would strengthen the high- vs
  low-load comparison.

### New ideas discussed
- **Homogenization of *ideas*** (from an academic friend): count the number of distinct ideas in a
  text. The hypothesis is that AI stays tightly on-topic while humans wander across sub-points.
  **Mark's condition: it must be an objective, quantitative measure**, otherwise "it's a Rorschach
  test". Look for papers that quantify the number of ideas or claims in a text.
- **Does Google fight AI content?** Mark wonders what Google does to filter AI-generated pages
  (possible context for the tracker). I speculated about an internal AI-content index, like
  Instagram/Threads labels. Unverified.
- **Dashboard visual:** Mark (half-joking) suggested a row of stormtroopers at the "most
  homogenized" end of the scale.
- Mark asked about week-to-week movement in the tracker. **Too early to say:** 3 points, and the
  apparent drop is likely noise.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Mark | **Start an email chain** with Dauren + Emmett | Open (Mark) |
| 2 | Dauren | **Reply with the paper draft link** (say it's stale: numbers pending the whole-text re-run) **and the tracker link** | Open |
| 3 | Dauren | **Finish the whole-text re-run** before the next meeting | In progress |
| 4 | Dauren | **Research quantitative "number of ideas" measures** (papers, objective metrics) | Open |
| 5 | Emmett | Review the drafts (paper + tracker) and send ideas | Open (Emmett) |
| 6 | Dauren | (Optional) Look into how Google handles AI-generated content in ranking | Open |

**Next meeting:** tentatively the same time next week (Thu 2026-10-22, ~07:00 Almaty).

### Not covered (carry into the email or next call)
From the prep notes:
- the whole-text headline: 15 of 26 Stack Exchange sites (was 18), externals hold, PubMed
  stronger;
- that "topic, not style" is provisional until the topic controls finish;
- the weaker old length control (~128 vs ~100 tokens).

Open questions for Mark: the headline wording ("long decline turned upward"), the control-corpus
question, the timeline for the paper rewrite, and which tracker domains and cadence he wants.

---

## 2026-09-14 (live call with Mark — held, 07:00)

Status update on the three external (non-Stack-Exchange) sources.
Recording/notes: <https://tldv.io/app/meetings/6aa755071fda0f00134fc840>

### What I showed / findings
- **Homogenization signal replicates across all three external platforms** — PubMed cancer
  abstracts, arXiv Computer Science, and Hacker News comments — matching the Stack Exchange
  pattern. Abstract similarity **accelerates significantly after the ChatGPT launch**.
- Analysis is on the **abstract portion only** (not full papers) for PubMed/arXiv; HN uses
  comment text.
- Both **scientific terminology and stylistic patterns** trend the same way.
- Consistent with the 26 SE corpora shown on 2026-09-07.

### New direction — two workstreams opened
1. **Academic paper.** Mark wants a paper drafted covering **motivation → methodology → results
   → criticisms (self-critical analysis)**. Mark will review the data and send ideas for the paper.
2. **Homogenization tracker (new product idea).** A live/ongoing tool that measures homogenization
   on **key websites**, likely **daily or weekly** depending on workload:
   - Measure via **information-gain scores across the top search results** for a query.
   - Use **randomized, domain-specific queries** to sample homogenization over time.
   - **Google top search results** proposed as the primary measurement source.
   - Ideally **open source** so the trend is publicly verifiable.
   - Context for *why Google*: search favours optimized/keyword-rich (often AI-generated)
     content, crowding out original human perspectives, and Google increasingly synthesizes
     sources into one standard answer — all plausibly diversity-reducing.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | **Email the homogenization results** (3 externals) to Mark for review | Open |
| 2 | Dauren | **Add more external data sources** beyond the current three (HN/PubMed/arXiv) | Open |
| 3 | Dauren | **Develop a paper outline** — motivation, methodology, results, criticisms | Open |
| 4 | Dauren | **Brainstorm the homogenization-tracker implementation** for key websites | Open |
| 5 | Dauren | **Propose solutions for computing homogenization metrics across Google search results** | Open |
| 6 | Mark | **Review the data + send Dauren ideas** for paper development | Open (Mark) |

### Side discussion (context, not action)
AI safety/goals (models lack goals unless given; guardrails limit dangerous behaviour; an
internet-connected agent *could* attempt attacks if tasked), benchmark chatter (Chinese models
reportedly leading recent benchmarks), and the AI-investment-bubble risk. No deliverable.

### Note to self
The three externals ran **families 5 + 8 only** (aggregate similarity + ITS significance). **No
topic control** (families 6/10/11/13) has been run off Stack Exchange yet — so when emailing
results (item 1), keep the same honest hedge: this is the *aggregate* rise; the within-topic /
topic-composition question is still untested on the externals.

---

## 2026-09-07 (live call with Mark — held)

Screen-shared the 26-corpus expansion with the family-8 significance forest plot and the family-9
cognitive-load comparison. Mark wants the plots + methodology emailed to review.

### What I showed
- **26 Stack Exchange corpora** now (up from 5), each gated for sufficient recent volume and
  aligned time range (all end 2026Q2). Noted SE is trending *less* active over time, so I kept
  only sites with enough posts/quarter. External sources (arXiv, Reddit) not yet in — downloading
  + volume/timeframe vetting takes time.
- **Family 8 forest plot** — per-site post-ChatGPT slope change in semantic pairwise cosine;
  blue = high cognitive load, orange = low; filled marker = statistically significant.
- **Family 9** — high vs low cognitive-load bucket means: both rise slightly, indistinguishable.

### Mark's takeaways
- Most sites show a significant upward slope-change (answers getting more alike after ChatGPT).
- **No** high- vs low-cognitive-load difference — indistinguishable.

### ⚠️ Correction for the follow-up material
On the call I eyeballed "5 sites don't show a significant increase," so Mark concluded **21/26**
significant. The actual count from `artifacts/8_significance_all.csv` is **18/26 significant (raw)**
— i.e. **8 do not**: Seasoned Advice, Gardening, Board Games, Personal Finance & Money, Photography,
Physics, Astronomy, English L&U. Under length control it's **20/26**. Use the correct numbers in the
methodology notes. (Reminders to include: significance ≠ magnitude — effects are small ~0.001–0.003
cosine/qtr; and the topic-composition caveat from families 6/10/11 still stands.)

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | **Email Mark the plots** (to Gmail), as self-explanatory as possible | ✅ Done — sent zipped bundle 2026-09-07 |
| 2 | Dauren | **Send methodology notes** with the plots — use the correct 18/26 count | ✅ Done (2026-09-07) |
| 3 | Dauren | **List which sources are high vs low cognitive load** (for Mark) | ✅ Done — in the notes (2026-09-07) |
| 4 | Dauren | **Try arXiv** as the next data source (high-cog scientific papers) — Mark endorsed | Next (tentatively Fri) |
| 5 | Dauren | Check if companies object to data usage for research | Pending (carried) |
| 6 | Dauren | Review papers for data-sharing / referencing best practices | Pending (carried) |

### Deliverable sent (2026-09-07)
- Emailed Mark's Gmail a **zipped bundle**: 26 family-5 similarity-trend plots + 26 family-8
  per-site slope plots (split high/low cognitive load), the significance forest, and the
  cognitive-load comparison, plus plain-English methodology notes (how-to-read + high/low list).
- Framing softened per Dauren to an affirmative stance: **"ChatGPT may be driving a real,
  topic-level homogenization"** (topical/subject-matter, not a uniform writing style), keeping the
  "timing, not proof" and "significant ≠ big" caveats. Correct **18/26 raw (20/26 length-controlled)**
  count used. Committed + pushed (`be1d7cb`, reframed in `c110328`).


### Steer
- Stack Exchange breadth is essentially exhausted; next is **external corpora**, starting with
  **arXiv** (easiest high-cog after SE — they publish paper dumps). Mark reviews the emailed plots
  + notes, then comes back with questions.

---

## 2026-08-29 (live call with Mark — held)

*Reconstructed from memory (no transcript/recording).* Set the breadth sprint that led to the
26-corpus expansion.

### What we agreed
- **Expand family 5 to ~20 corpora total** — **10 high** + **10 low** cognitive load — to test the
  homogenization signal at breadth. (This drove the 20-site expansion; now **26 total**.)
- **If time: investigate how topic drift occurs** — characterize *how* the topic mix shifts over
  time, not just detect that it does.
- **Explain the family-5 increase.** The topic controls (families 6/10) and the same-question
  control (family 11) did **not** show a within-topic rise — but that alone does **not** prove the
  aggregate rise is *caused* by topic drift; it remains a hypothesis. Dig deeper to positively
  attribute the mechanism.
- **Mark's emphasis (key framing):** AI may homogenize **which topics** people write about
  (across/between topics) **without** homogenizing **style within a topic** — and that is exactly
  our signal: aggregate/among-answer cosine rises while within-question cosine stays flat → a
  topic-composition effect, not within-topic style convergence. This is the reading to carry forward.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Run **family 5 on ~20 corpora** (10 high + 10 low cog) | ✅ Done (26 total, 2026-09-07) |
| 2 | Dauren | **Significance + cognitive-load** plots across all sites (families 8/9) | ✅ Done (2026-09-07) |
| 3 | Dauren | If time: **investigate the topic-drift mechanism** (e.g. family 13 within/between decomposition) | Open |
| 4 | Dauren | **Explain the family-5 increase** — positively attribute (topic-composition vs other), not just infer | Open |

### Steer / reading to carry forward
"AI homogenizes topics, not within-topic style" is the working interpretation — supported by
within-question being flat while the aggregate rises. Keep hedging: the topic-drift mechanism is a
**hypothesis** until positively shown (family 13 is the intended tool).

---

## 2026-08-26 (interim work — pre-call)

Work done on our side since the Aug-20 call, ahead of the Aug-26/27 call. No client contact.

### Progress on the action items
- **Item 1 (more sites) — done.** Added Economics, Seasoned Advice, Travel → **5 corpora**.
- **Item 2 (significance) — done.** ITS/segmented regression + Mann-Kendall + bootstrap (family 8).
- **Item 3 (cognitive load) — done.** High vs low compare (family 9): the rise is **widespread**
  (4/5 sites, incl. low-cog Travel) — no clean high/low split.
- **New topic controls.** Overall-vs-within MK-post (family 10) and the gold-standard
  **same-question** control (family 11, `ParentId`, zero dropped outliers): within-topic rise is
  **ns in 4/5 corpora** → the aggregate rise is **topic-composition**, not style homogenization.
  **Philosophy** is the lone exception (within-question up-trend) — flagged to probe, not claim.

### Decision — next sequence
1. **GPT-generated-answer anchor test (item 4) first** — generate AI answers for the same
   questions, measure whether human answers drift toward the AI centroid over time.
2. **Then** an orthogonal-metrics pass (predictability/perplexity, compression, n-gram diversity,
   Vendi) for convergent validity — see `docs/research/homogenization-metrics-literature.md`.

### Reminder to self
Re-hedge with Mark: metrics **indicate**, and the aggregate rise now looks like a topic-mix effect
— don't let "homogenization confirmed" get ahead of the evidence.

---

## 2026-08-20 (live call with Mark — held)

The confirmed Wednesday 9 PM (Mark's time) call happened — Aug 19 Mark's time / Aug 20 mine.
Walked Mark through the interim Bucket A analysis; he zeroed in on the semantic pairwise-cosine
result and set the direction for the next sprint.

### What I showed
- **Surface/lexical** (answer count, avg length, TF-IDF, lexical diversity) — still "opposite of
  expected": no surface homogenization.
- **Semantic pairwise cosine + centroid variance** — upward trend = *indication* of
  homogenization, on **both** Cross Validated and Philosophy SE.
- **Bootstrap 95% CIs** — trend is not statistical noise. Flagged the caveat myself: the y-axis is
  zoomed (0.05–0.10), so the magnitude is small — don't overstate.
- **Length control** (first 100 tokens) — results unchanged.
- **Topic-share over time** — no single topic dominating (only a minor "hazard" bump).
- **Within-topic vs overall cosine** — convergence is **across** topics, not within → a
  topic-composition effect.
- **Score split** — high- and low-score answers homogenize similarly (not a low-effort artifact).

### My framing (kept consistent)
Metrics **indicate** homogenization but do **not prove** it; still checking whether it's an
artifact / some other cause. Mark leaned more affirmative ("this is showing homogenization as we
hypothesized") — worth re-hedging next time so the claim doesn't get ahead of the evidence.

### Action items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Run the semantic pairwise-cosine analysis on **2+ more sites** (beyond CV + Philosophy) | ✅ Done (5 corpora) |
| 2 | Dauren | Add a **statistical-significance** test for the increase, across all sites | ✅ Done (family 8) |
| 3 | Dauren | **Bucket sources into high vs low cognitive load** and compare the degree of homogenization | ✅ Done (family 9) |
| 4 | Dauren | **Older-GPT generated-text comparison** (generate replies w/ early GPT, check similarity) — my idea, Mark endorsed | Next (up now) |
| 5 | Dauren | Pursue other hypotheses at discretion, but prioritize 1–4 | Ongoing |
| 6 | Dauren | Check if companies object to data usage for research | Pending (carried) |
| 7 | Dauren | Review papers for data-sharing / referencing best practices | Pending (carried) |

### Candidate sources (raised on the call)
- **Low cognitive load:** Twitter, Reddit, Yelp, TripAdvisor, Goodreads book reviews, movie reviews.
- **High cognitive load:** Stack Exchange network (CV + Philosophy done; more SE sites available).

### Decisions / steer
- **Primary metric going forward:** semantic pairwise cosine similarity across distinct answer
  pairs (MiniLM embeddings).
- Headline Mark wants: **expand breadth** (more sites) + **add rigor** (significance) + the
  **high- vs low-cognitive-load** comparison.

### Next call
- **Aug 26 (Mark's time) / Aug 27 (mine), ~9 PM Mark's time.**

---

## 2026-08-20 (reschedule + interim work)

Monday call didn't happen (timezone back-and-forth). Rescheduled and **confirmed for
Wednesday 9 PM Mark's time**. Doing extra analysis on our side in the meantime.

- **Next call:** Google Meet, **Wed 9 PM Mark's time** (confirmed).
- **New hypotheses raised to Mark (to investigate before the call):** group answers by
  **score/votes** — do low-scored answers homogenize differently than high-scored ones? — plus
  a couple of related segmentation tests.
- **Plan (from brainstorm, see `docs/research/next-steps.md`):**
  - *Bucket A (defensible, cheap, before the call):* P1 length-controlled within-topic;
    P3 bootstrap CIs; P2 segment by score + author tenure.
  - *Bucket B (bigger, to align on with Mark):* known-AI anchor, perplexity/burstiness,
    per-tag parsing, third corpus.

---

## 2026-08-16 (async update — no live meeting)

Tried to meet Thu; Mark was stuck in transit, so we agreed to a Monday call and I sent an
email update in the meantime.

- **Next call:** Google Meet, **Mon 9 PM Mark's time (7 AM mine)** — offered to push to 6 AM.
- **Sent:** short email + 2 plots (Sentence-BERT semantic similarity over time for **Cross
  Validated** and **Philosophy SE**, ChatGPT launch marked) + repo link.
- **Framing:** "semantic *similarity* trends" (softened from "homogenization"); trends point to
  answers becoming more similar over time; flagged one nuance to discuss on Monday. Asked Mark
  to form his own read from the plots first.
- **Held back for the call:** the within-topic plot (the topic-composition caveat).

### Monday agenda (sent)

- New data source — Philosophy SE — homogenization-trend plots
- Semantic metrics applied to both sources — what they tell us
- Topic drift — is there any within-source topic drift

---

## 2026-08-12 (async — analysis + repo delivery)

- Pushed the full analysis to `github.com/biddy1618/ai-homogenization` (main): dynamic BERTopic
  + within-topic confound test, semantic (LSA + Sentence-BERT) metrics, artifacts reorganized
  per corpus, docs added (status, oral-briefing, next-steps), week-1 docs archived, plot-title
  fixes. Nothing outstanding to send.

---

## 2026-07-22

### Action Items

| # | Owner | Item | Status |
|---|-------|------|--------|
| 1 | Dauren | Send three Stack Exchange prototype candidates to Mark | ✅ Done (07/22) |
| 2 | Mark | Review three candidates and email Dauren feedback | ✅ Done — picked Cross Validated |
| 3 | Dauren | Set up GitHub repository with research files and scripts for Mark | ✅ Done |
| 4 | Dauren | Check if companies will object to data usage for research | Pending |
| 5 | Dauren | Review papers for data sharing and referencing best practices | Pending |
| 6 | Dauren | Build Cross Validated prototype (download dump, parse, analyze) | **Next** |

### Key Decisions

- **Primary platform**: Stack Exchange (available data dumps)
- **Approach**: Start simple (TTR + cosine similarity), sophisticate later
- **Content scope**: Start with articles/posts first, then incorporate comments
- **Temporal framing**: Measure trends over time, with pre-ChatGPT baseline for comparison

### Data Sources

**High expertise**: Stack Overflow, Stack Exchange network, Hacker News, academic journals (PubMed data dumps available)  
**Low expertise**: Amazon reviews, YouTube comments, general review platforms  
**Dropped**: Quora (crawling challenges, no data dumps)

### Metrics (Agreed)

- **First iteration**: Type-token ratio (TTR) + cosine similarity
- **Later**: Centroid distance, divergence, perplexity
- Simple heuristics first → sophisticated embeddings later

### Platform Categorization

- Categorize by posting difficulty and required domain expertise
- High cognitive load = significant domain knowledge required
- Comments vary by platform (Stack Exchange comments are substantive vs YouTube which are low-content)

### Research Context

- Internet homogenization affects Google search utility and academic research quality
- Homogenization trends should be visible in post data if properly measured

---

## 2026-07-14 (kickoff)

### Questions to Ask Mark

1. What's the target publication venue / format? (Academic journal, working paper, report?)
2. Amazon reviews — does he have a preferred dataset already, or do I source from scratch?
3. Stack Exchange — any specific communities prioritized (Stack Overflow vs. others)?
4. "Technical/complex areas" — how does he define complexity? By topic? By required expertise?
5. Pre/post cutoff date — strictly Nov 30, 2022 (ChatGPT release) or flexible?
6. Reddit scope — when would we bring this in? What subreddits?
7. Does he want raw code deliverables, or packaged notebooks/reports?
8. Collaboration tools — GitHub? Shared drive? How to share interim results?
9. How much latitude on the analytics approach? (e.g., can I propose additional measures beyond TTR?)
10. Any IRB or ethical review considerations given this is academic research?

### Initial Technical Approach Proposed

1. **Stack Exchange Data Dump** as primary clean dataset (freely available, well-structured, clear timestamps)
2. **Sentence embeddings** (via sentence-transformers) to compute pairwise/centroid cosine similarity within topic-timeframe buckets
3. **Type-Token Ratio** as complementary lexical diversity metric
4. **Differences-in-Differences**: pre/post ChatGPT × high-complexity/low-complexity topics
5. **Robustness**: alternative cutoff dates, placebo tests with pre-period fake cutoffs, multiple embedding models

### Key Distinction Mark Raised

- **de Rooij's "task constraints"** = how semantically constrained the task is (tight problem framing → more homogenization)
- **Samuelson & Zeckhauser's "number of options"** = more available alternatives → stronger status quo bias
- These are **different mechanisms** — both predict homogenization but through different cognitive pathways
- de Rooij does NOT test "number of options" — this is a gap our research could address

### Open Questions Raised

- Can we operationalize "number of options" in our observational data?
  - SE: # of competing answers per question? # of AI-generated candidate responses?
  - Amazon: # of existing reviews (templates people might default to)?
- Is Mark's thesis that the *status quo bias mechanism* (number of options) explains homogenization BETTER or ADDITIONALLY to task constraints?
- Would this be a novel contribution — testing S&Z's "number of options" hypothesis in the AI-generated content domain?
