# {{PROJECT_NAME}} · {{YEAR}}

## Handoff and current status

Owner: unassigned
Stage: intake
Next action: confirm the audience, reporting period and approved sources.
Open questions: none recorded yet.

Use a new version for changes. Preserve approved inputs and record decisions in approvals.md. Record changes of ownership in handoff-log.md.

## Production checklist

- [ ] Complete company.md and settings.md. Confirm permission to use the logo and narration voice.
- [ ] Place the approved workbook in `1-excel/` and supporting documents in `1-excel/sources/`. Record the source sheet, cell, reporting period and unit for each figure.
- [ ] Create `2-deck/deck-v1.pptx`. Review each numeric match and the visual presentation. Record approval.
- [ ] Draft `3-script/script-v1.md` using the format below. Cross-check figures and obtain approval before saving `3-script/script-approved.md`.
- [ ] For English narration, put the exact spoken words for each slide into `3-script/tts/slide-01.txt`, `slide-02.txt`, etc. Omit headings, labels and tables. Use one sentence per line. Check pronunciations against lexicon.md.
- [ ] Record matching MP3 files in `4-audio/`. Run the timing helper. Listen to every slide and verify animation cues.
- [ ] Set PowerPoint transitions to advance after the reviewed duration. Use With Previous and the reviewed delay for each highlight. Export with recorded timings and narration to `5-video/review-v1.mp4`.
- [ ] Watch the export, verify sound, captions, slide order and final frame, then record the release decision separately.

## Deck brief

> Create a slide outline for the audience in company.md using only the approved sources. Keep one takeaway per slide. Include units and dates. Return a source reference for every figure and flag missing values. Never fill a gap with an invented number.

## Narration brief

> Write one short spoken paragraph per slide. Preserve units, signs and distinctions between actuals, proposals and forecasts. Include a separate scene table with one row per spoken sentence. Flag uncertain pronunciations.

## Script example with fictional data

### Slide 1

The team processed 240 orders.

| Sentence | Show | Highlight |
| --- | --- | --- |
| 1 | Order summary | Total orders |

Use a plain `Slide 1` heading or a Markdown heading. Keep the scene rows in spoken order. For a silent slide, review its timing manually.
