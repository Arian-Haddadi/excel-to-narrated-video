# Excel to Narrated Video

Turn a reviewed workbook into a presentation, a narrated script and a timed video. This skill helps a team keep track of sources, decisions and handoffs. It includes **English project templates** and the original **Persian annual general meeting (AGM) workflow**.

[Assistant instructions](SKILL.md) · [English project guide](assets/project-template-en/PROJECT.md) · [Persian project guide](assets/project-template/PROJECT.md) · [MIT license](LICENSE)

## What runs locally?

| Stage | Local tooling | Human decision |
| --- | --- | --- |
| Intake | Create a folder, review logs and a checklist | Approve scope and sources |
| Workbook → slides | Compare extracted figures with workbook values | Confirm cells, units and reporting periods |
| Slides → narration | Compare draft figures and prepare Persian speech text when applicable | Approve wording and pronunciation |
| Audio → cues | Estimate sentence starts and slide advances from MP3s | Listen and adjust timing |
| Export | Use the timing reports in PowerPoint | Watch the exported video and authorize release |

People create the deck, record or generate the voice, and export the video. The scripts do not call external AI services. The original Persian guide includes prompts for Grok and instructions for ElevenLabs. You can use your own approved tools or a human narrator.

## Quick start

Use Python 3.10+ and a fresh environment. Run the commands below from the repository root. The project goes into a sibling directory so its contents stay outside the checkout.

```sh
git clone https://github.com/Arian-Haddadi/excel-to-narrated-video.git
cd excel-to-narrated-video
python -m pip install -r requirements.txt
python scripts/new_project.py ../demo-report --name "Quarterly review" --year 2026 --language en
```

Open `../demo-report/PROJECT.md`. Fill in the intake and record which workbook was approved. Existing project files are skipped. Use a fresh folder for a different language. Omit `--language en` for the original Persian template.

### 1. Check a draft

For a small trial, create a workbook with **240** in cell A1 and a draft containing “The team processed 240 orders.” Save the files at the paths below. Change 240 to 987 in a separate draft to see a missing match.

```sh
python scripts/check_numbers.py ../demo-report/1-excel/approved.xlsx ../demo-report/3-script/draft.md -o ../demo-report/3-script/check.md
```

You can also pass a `.pptx` file as the second argument. Exit 1 means a figure needs review. A match only shows that a candidate value exists somewhere in the workbook. Look for unrelated cells, rounding, sign changes, dates, stale formula caches and conversions between units. Text inside images and some chart formats can be missed. Always review the source manually.

### 2. Prepare spoken text

For English, save one plain text file per slide in `../demo-report/3-script/tts/`, starting with `slide-01.txt`. Put a sentence on each line, spelling out the intended readings. Omit directions and scene tables. Record the corresponding `slide-01.mp3` in `../demo-report/4-audio/`.

For **Persian narration only**, the helper below converts digits to Persian words and applies a pronunciation lexicon. It does not synthesize audio.

```sh
python scripts/tts_prep.py ../demo-report/3-script/script-approved.md --lexicon ../demo-report/lexicon.md
```

Use that command with a Persian project and approved Persian script. Follow the [Persian speech guide](references/elevenlabs-persian.md) and [AGM checklist](references/listed-company-agm.md) where relevant.

### 3. Generate timing reports

Install FFmpeg and ffprobe on your PATH for this step. Use matching two-digit slide numbers in both folders. Optional scene tables go in `3-script/script-approved.md` as shown in the project guide.

```sh
python scripts/sync_plan.py ../demo-report --language en
```

Read `4-audio/timings.md` for slide advances and `4-audio/sync.md` for sentence cues. Exit 1 means missing recordings or estimated cues. Exit 2 indicates an input or usage problem. Check that the expected slides are all present. The tool starts from text files and cannot detect a slide omitted from that list. Review pauses and table alignment by ear before export.

## Use with an assistant

Keep the entire folder together under a trusted skill root, or point your project guidance at its `SKILL.md`. For example, add this instruction to your active `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` with the correct local path:

> For workbook-based narrated presentations, read excel-to-narrated-video/SKILL.md. Confirm the workflow language, identify the current stage and preserve approvals. Ask before sharing any material externally.

For [Skill Router](https://github.com/Arian-Haddadi/skill-router), map a custom intent such as `"narrated-report": ["excel-to-narrated-video"]` to the enabled skill ID and describe the intent in project guidance. Verify discovery in your own host.

## Verification

Run `python -m unittest -v` with the dependency installed. The timing test skips when FFmpeg or ffprobe is unavailable. Tests use fictional workbooks and a short synthetic test tone. They do not verify external narration services, PowerPoint export or compliance with reporting obligations.

[Contributing](CONTRIBUTING.md) · [Privacy and reporting](SECURITY.md)
