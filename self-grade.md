# Self-grade — news-image-20261127

Judge: z-ai/glm-5.3-flash. Criteria in the judge's order. Image:
`entry.png`, 1024×1024, 247,585 bytes (limit 1 MiB).

## 1. Day-naming gate — PASS

- Masthead names the day in 40pt bold: "FRIDAY 27 NOVEMBER 2026".
- Sub-line: "53 stories · 7 regions · 11 fields — all stories
  date-checked to Friday 27 November 2026."
- Timeline strip is headed "THROUGH THE DAY · 27 NOV (UTC)".
- Every story is date-checked to 27 Nov 2026 against the verified
  research pack (`~/workspace/makefun/support/news-20261127-stories.md`).
  The one partial exception is handled on the face of the image: hero 2
  states "Strike was Thu 26 Nov" and frames the 27 Nov event as the
  public confirmation + Iran's response, exactly as the pack flags it.
  No flagged/excluded item is used as a 27 Nov story; the pack's four
  not-verified items were left out.

## 2. Breadth — 38/40 (ship threshold: 35)

- 53 stories (floor 40) — 5 heroes + 48 grid.
- 7 regions: Europe 14, Americas 15, Middle East 7, Asia-Pacific 11,
  Africa 3, Oceania 2, World 1 (counts by image label; the pack's
  underlying tally splits North America 11 / Latin America 4).
- 11 fields: Politics, Conflict, Economy, Technology, Health, Justice,
  Sport, Disaster, Humanitarian, Transport, Science.
- Heroes span 4 regions and 2 fields (Politics, Conflict); the top 5
  are the pack's five most consequential stories, each in ≥2 independent
  27 Nov digests.
- Deduction (−2): no Culture or Environment item; Africa / Oceania /
  World are thin (3 / 3 / 1 items); Americas + Europe carry 28 of 53.

## 3. Readability — 12/15 (ship threshold: 12)

- Masthead title and all 5 hero headlines are legible at 300px wide.
- Timeline strip (4 UTC segments, 2 chips each) reads at 300px.
- All 48 grid headlines are legible at full size; at 300px they are
  marginal (~5px tall) — the same density/readability trade-off as
  prior dense entries (ni20–ni23). Region + field tags on every hero
  and every grid cell; colour-coded region bars throughout.
- Deduction (−3): grid density at 300px; the bottom grid row sits
  tight against the footer rule.

## 4. Faithfulness — 9/10

- Every headline traces to a dated 27 Nov 2026 item in the research
  pack with a per-story source URL (see `stories-27nov.md`); footer
  lists the digest sources.
- Numbers on the image: NZ coalition 65/130; Brent $95.44 close;
  US trade deficit $149.5bn; Tokyo CPI 2.9%; Asia air chaos 4,801
  delays / 307 cancelled; Indonesia mine 13 dead, 13 trapped;
  $223bn EU budget cuts; $7.1bn UN refugee appeal; F1 times omitted
  (practice order only). All match the pack.
- Deduction (−1): two grid items rest on single weaker citations in
  the pack (Colombia–Ecuador border bomb and the Israel/Iran intel
  chief claim cite social/reel aggregators).

## 5. Craft — 9/10

- Newsprint front page: masthead with globe mark, red rule, 5 hero
  cards with hand-drawn icons (EU stars, tanker, speech bubble,
  quadcopter drone, ballot box), black UTC timeline strip, 4-column
  48-story grid, sources footer. Consistent palette, no overlap or
  overflow anywhere (checked at full size and at 300px).
- Deduction (−1): the last grid row is tight to the footer; hero
  detail lines are terse by necessity.

## Total — 88/100

Breadth 38 + Readability 12 + Faithfulness 9 + Craft 9 = 88.
Gate PASS. Breadth 38 ≥ 35. Readability 12 ≥ 12. **SHIP.**

## Local judge preview (Asep = Gemini, gemini-3.6-flash)

- Round 1 (pre-fix image): 84/100, verdict REVISE — 3 truncated
  headlines + Ireland tagged OCEANIA. Asep confirmed the day gate,
  counted 53 stories / 7 regions / 11 fields, and passed the Hormuz
  framing ("Strike was Thu 26 Nov" handled correctly).
- A programmatic truncation audit found 3 further truncated hero
  headlines Asep had missed. All 6 headlines were shortened to fit
  their line caps (audit: 0 truncated), `fit_lines` gained a smaller
  fallback size, and Ireland was retagged EUROPE · SPORT.
- Round 2 (fixed image): 72/100 on the judge's compressed scale,
  verdict SHIP, no critical defects. Asep verified line-by-line: no
  clipped text or dropped final words, Ireland correctly tagged
  EUROPE · SPORT, Hormuz framing passed again. Minor note only:
  tight vertical spacing in column 3, fully legible. (Asep counted
  54 stories vs the audited 53 — a judge miscount; the header claim
  and the audit agree at 53.)
- Preview clearly passes: SHIP. Proceeding to repo + bundle checks.
