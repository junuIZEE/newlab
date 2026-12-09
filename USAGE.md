# newlab quick start

```bash
newlab <course> [-co | -cl] [-low | -mid | -high] [-f <handout>]
```

The course comes first. Everything after it is a hyphen flag, and the flags can go in any order.

## Common commands

```bash
newlab DSA                       # newest PDF/DOCX in Downloads, Codex default
newlab DSA -cl                   # solve with Claude (Sonnet low)
newlab DSA -cl -high             # Claude Opus, medium effort
newlab DSA -high -co             # Codex Astra, low effort (order doesn't matter)
newlab DBS -mid -f ~/Desktop/Lab\ 4.pdf   # specific handout
newlab DSA -x                    # file the handout only, no solved report
newlab                           # interactive: asks for course and handout
newlab set Documents/NUST        # where the course folders live (made if missing)
newlab set                       # show where they live now
```

## Flags

| Flag | Meaning |
|------|---------|
| `-co` | Solve with Codex. This is the default. |
| `-cl` | Solve with Claude. |
| `-x` | No solved report. Only makes the lab folder and moves the handout (and the template, if the course has one) in. Works for courses with no template. Tier flags are ignored. |
| `-low` `-mid` `-high` | Tier preset. It picks the model and effort for the engine, as in the table below. |
| `-f`, `--file <path>` | Handout to use. Default: the newest PDF or DOCX in `~/Downloads`. |
| `-h`, `--help` | Show help. |

`-co`, `-cl` and `-x` are alternatives, so use at most one. Use at most one tier too.

## Courses folder and lab numbers

- `newlab set <dir>` stores the folder that holds your course folders. A relative path starts at your home folder, and the folder is made if missing. If a saved folder later disappears (say, an unplugged drive), newlab stops with an error instead of recreating it. The default is `~/Documents/NUST`. Templates stay in `~/Templates/NUST`.
- A course folder that doesn't exist yet is made on first use. Solving needs its template, except CN. `-x` works without one.
- The lab number is the first "Lab N" in the handout's first two pages, else in the file name. PDFs need `pdftotext` (poppler-utils) for the first part. If nothing is found, it is the highest existing lab plus one.
- If that folder number is already taken, the number goes up until one is free, and the folder is tagged with the number it should have had: `Lab6 (Lab 5)`.

## Tiers

| Tier | `-co` (Codex) | `-cl` (Claude) |
|------|---------------|----------------|
| *(none)* | terra, low effort | sonnet, low effort |
| `-low` | terra, medium effort | sonnet, low effort |
| `-mid` | sol, medium effort | sonnet, high effort |
| `-high` | astra, low effort | opus, medium effort |

Codex models are `gpt-6.1-terra`, `gpt-6.2-sol` and `gpt-6.2-astra`. Claude models are `claude-sonnet-5-5` and `claude-opus-5-5`. To change a preset, edit the `TIERS` table near the top of `newlab`.

## Good to know

- Only DSA, DBS and CN get a solved report. They are the courses with a file in `prompts/`. Other courses get the lab folder and template.
- The result is `Lab<N>-<COURSE>-solved.docx` in the new lab folder. Review it and add your screenshots.
- If the solver fails, the lab folder and handout are still created. The error is printed.
- Both engines need network access and use your signed-in Codex or Claude Code account.
- The Claude engine's shell commands run in a sandbox. They can write only in the temporary working copy and have no network access. If the sandbox can't start, the run fails.
- Install and design notes are in `README.md`. `python3 test_newlab.py` runs the self-test.
