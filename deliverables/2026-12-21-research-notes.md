# Research notes — 2026-12-21

Prepared while waiting for Mark. Nothing here is published or sent.

## 1. Submission path

### Preprint first

| Option | Gate | Fit | Notes |
|---|---|---|---|
| **arXiv** (cs.CY Computers and Society, cross-list cs.SI / cs.CL) | **Endorsement** for first-time submitters (verified, info.arxiv.org/help/endorsement). Paths: (a) an institutional email + claimed papers, or (b) a personal endorser who has published in that category within 3 months-5 years. | Default for computational work; where our comparison papers live (del Rio-Chanona et al. is arXiv 2307.07367, cs.SI). | Emmett has a University of Michigan email: as **submitting author** he may get faster endorsement (not guaranteed; arXiv says some institutional accounts still need a personal endorser). Endorser must see/know the work; no mass emails. |
| **SSRN** | No endorsement; light screening | Law / economics / social science: Mark's and Emmett's network | Free; citable; fast. Can be done in parallel with arXiv. |

Suggested: **SSRN now-ish (no gate), arXiv once an endorser or Emmett's institutional account works.**
Both are allowed by all the journals below (they accept preprints; check each at submission).

### Journals (realistic, not top tier)

| Journal | Fit | Cost (to confirm at submission) |
|---|---|---|
| EPJ Data Science (Springer, OA) | Computational social science; our methods fit well | APC ~1,490 EUR (third-party listing; confirm on journal site) |
| Journal of Computational Social Science (Springer, hybrid) | Same | Subscription route free; OA optional |
| Big Data & Society (SAGE, OA) | "Narrowing public conversation" framing | APC: confirm |
| PNAS Nexus (stretch) | Where del Rio-Chanona et al. published | APC: confirm (PNAS Nexus is separate from PNAS; PNAS fees are not its fees) |

A hybrid journal (JCSS) has no mandatory fee. Fully open-access ones charge an APC; that is a
question for Mark (who pays) before choosing them.

### What Mark/Emmett need to decide

Author order (Mark / Emmett / Dauren), affiliations, who is the submitting author (affects arXiv),
SSRN yes/no, and whether a fee is acceptable.

## 2. Mark's AI Mode stats (2026-12-21 screenshots) — checked against sources

| Claim (as in the AI summary) | Source found | Verdict |
|---|---|---|
| Zero-click searches 68% of US Google searches, early 2026 (SparkToro) | SparkToro / Similarweb, published 2026-06-09 (via Search Engine Land): **68.01%**, Jan-Apr 2026, up from 60.45% in 2024 | **Confirmed.** Caveat: browser clickstream only, excludes Google app; "zero-click" includes follow-up searches (29%). |
| AI Overviews on 61% of US searches by Aug 2026 (DataForSEO) | DataForSEO blog: **61.43%** in Aug 2026, up from 5.93% in Sep 2024 | **Confirmed with wording fix:** it is 61% of the results pages in DataForSEO's keyword panel, not 61% of all searches. |
| AI Mode +478% in 2026 | Nectiv analysis of Similarweb data (Search Engine Land, 2026-12-02): +478% **year over year in October**; AI Mode 6.8% of Google searches in the dataset | **Confirmed with wording fix:** year-over-year in one month, from a third-party panel; not "in 2026". |
| AI Mode over 1 billion monthly users | Google at I/O 2026; Alphabet Q2 2026 earnings (>1B monthly active users, July 2026), via secondary sites | **Plausible**: Google's own claim. Quote from the Alphabet transcript before using. |
| AI summaries cut click-through to top links by ~58% | Ahrefs (Dec 2025 data, 300k keywords): position-1 CTR **58% lower** when an AI Overview is present | **Confirmed.** Caveat: desktop CTR, correlation, Ahrefs' own keyword sample. |

Use: these support the tracker's motivation (search answers concentrate into one AI summary),
but they are industry panels, not peer-reviewed. If used in the paper, cite the primary source and
the panel; keep them in the Motivation, not as evidence for our findings.

## 3. Linking the site to Emmett in search — draft, not published

Needs Mark's OK on wording and Emmett's role. Two parts; metadata alone does not make Google show
the page for a name, a visible credit helps more.

**Visible credit line** (footer of `tracker/index.html` and the dashboard), e.g.:

> Created by Mark Nomellini and Emmett Nomellini. Built and maintained by Dauren Baitursyn.

**schema.org JSON-LD** in the page head (same names as the credit line):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "Real-Time AI-Driven-Homogenization-Of-Ideas Tracker",
  "description": "Weekly measure of how alike Google's top pages are for 100 everyday questions.",
  "url": "https://biddy1618.github.io/ai-homogenization/tracker/",
  "creator": [
    {"@type": "Person", "name": "Mark Nomellini"},
    {"@type": "Person", "name": "Emmett Nomellini", "sameAs": ["<Emmett's LinkedIn or university page>"]}
  ],
  "contributor": [{"@type": "Person", "name": "Dauren Baitursyn"}],
  "temporalCoverage": "2026-10-04/.."
}
</script>
```

`sameAs` links (Emmett's LinkedIn / university profile) are what tie the name to the right person.
Once a domain is chosen, update `url`, and submit the site in Google Search Console.
To confirm with Mark: names and order, roles ("created by" vs "contributors"), Emmett's profile
link, and a licence (the repo has no LICENSE file yet; add one before declaring a licence here).
