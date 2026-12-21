# Control-group design (draft, 2026-12-17)

Status: design only, nothing downloaded. For Dauren to review; discuss with Mark before running.

## Why

Placebo checks (status rows P1-P5) show the rise in answer similarity cannot be dated to 2022Q4
from the treated sites alone: they bend slowly, and other forces act on them in the same years.
A comparison group that AI tools reached **later or less** separates "AI" from "everything else
that happened to Stack Exchange". This is the design del Rio-Chanona et al. used for Stack Overflow
activity (reference verified, see below). Without it the paper can only say "consistent
with, not specific to" ChatGPT.

## Idea

Difference-in-differences on the paper's own measure (mean pairwise cosine of answers per quarter):

    change after 2022Q4 on treated sites  -  change after 2022Q4 on control sites

If similarity rises on both, the rise is not about ChatGPT. If it rises on treated sites but not
(or less) on controls, that supports an AI link.

## Candidate groups

| Group | Sites | Why |
|---|---|---|
| **Control A: restricted access** | ru.stackoverflow.com (Russian Stack Overflow) | ChatGPT was not officially offered in Russia (OpenAI unsupported country; access via VPN only). Strongest "less treated" group. |
| **Control B: other languages, later quality** | es.stackoverflow, pt.stackoverflow, ja.stackoverflow | ChatGPT was available but weaker in these languages early on; a dose-response check (some treatment, later). |
| **Treated, matched** | Our Software Engineering and Computer Science sites (already embedded) | Same subject (programming) as the controls, so the comparison is like with like. English Stack Overflow itself is a 66 GB archive: optional later. |
| **Control C: maths** (as del Rio-Chanona et al.) | mathoverflow.net (+ math.stackexchange) | ChatGPT was weak at maths early on; an English-language control. |

Our 26 English sites stay in the paper as they are; this is an extra, focused comparison on
programming Q&A, where matched non-English sites exist.

## Data (verified 2026-12-21)

All sites are in the same release we already use, `archive.org/download/stackexchange_20260630/`
(`src/add_sites.py` downloads from it; no login):

| Site | .7z size |
|---|---|
| ru.stackoverflow.com | 1,062 MB |
| es.stackoverflow.com | 523 MB |
| pt.stackoverflow.com | 444 MB |
| ja.stackoverflow.com | 81 MB (likely too few answers per quarter; check before use) |
| mathoverflow.net | 541 MB |
| stackoverflow.com (English) | **65,753 MB**, one file |

- English Stack Overflow is one 66 GB archive. Proposal: **don't use it**; the treated group is our
  existing English programming sites (Software Engineering, Computer Science), already embedded.
  If a reviewer asks for SO itself, stream the .7z and sample later.
- Same parser (`src/parse_posts.py` via `add_sites.py`), same cleaning, same quarters, up to 2026Q2.

## Reference (verified)

del Rio-Chanona, Laurentsyeva, Wachs (2024), "Large language models reduce public knowledge sharing
on online Q&A platforms", *PNAS Nexus* 3(9), pgae400 (arXiv 2307.07367). Difference-in-differences on
weekly posting volume: Stack Overflow fell ~25% relative to controls within 6 months of ChatGPT.
Their controls: **Russian Stack Overflow and SegmentFault** (Chinese; ChatGPT officially unavailable)
and **Mathematics SE and MathOverflow** (ChatGPT less capable at maths). They read 25% as a lower
bound because the controls were also somewhat affected.

Two lessons for us: (1) their maths controls suggest a **within-English** control too: our
corpora include high-load sites where ChatGPT was weaker early on; (2) they measured volume, we
measure similarity, so this extends their design to a new outcome.

## Encoder (the main technical change)

MiniLM is English-only, so it can't compare Russian and English texts. Use one **multilingual**
encoder for every site in this comparison, English included, e.g. `paraphrase-multilingual-MiniLM-L12-v2`
or `multilingual-e5-small` (to choose after a small test). Check first that it reproduces the English
result: on Software Engineering / CS the multilingual series should correlate with MiniLM (we did the
same check with BGE: median 0.66).

Similarity levels differ across languages and encoders, so compare **changes in slope, scaled by
each site's pre-2022 SD** (as in family 9), never raw levels.

## Analysis

1. Per site: the family-5/8 series, and the slope change at 2022Q4, scaled.
2. DiD: pooled panel (as `src/panel_break.py`) with site-specific curved trends and a
   treated x post interaction. Inference: joint placebo dates, as in P1.
3. Dose-response: treated > control B > control A expected, if AI drives the change.
4. Same check on question volume and question length (P2), which are language-independent.

## Risks

- **VPN use in Russia**: Russian developers did use ChatGPT, so control A is "less treated",
  not untreated. The test is still valid; the expected gap is smaller.
- **2022 war and emigration** changed the Russian developer community in the same year. That is a
  confounder of its own; control B helps here (no such shock in es/pt/ja).
- **Few control sites** (1-4): little power; report effect sizes and placebo ranks, not only p.
- **Compute**: a multilingual encoder is ~2x slower than MiniLM. Run on the Mac, not the VDI
  (the VDI can't install packages or download models).

## Effort (rough)

| Step | Time |
|---|---|
| Download dumps (~2.6 GB, archive.org), parse | 0.5 day |
| Pick encoder, check on English sites | 0.5 day |
| Embed (Mac, overnight) | 1-2 days of machine time |
| Analysis (reuse panel/placebo code) | 1 day |
| Paper section + figure | 1 day |

## Decisions needed

1. OK to add a programming comparison (our SE/CS vs RU/ES/PT Stack Overflow) plus a maths control (MathOverflow)?
2. Encoder choice after the small test.
3. Mention to Mark on the call: this is what could let the paper make a stronger claim.
