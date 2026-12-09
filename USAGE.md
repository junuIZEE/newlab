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
newlab                           # interactive: asks for course and handout
```

## Flags

| Flag | Meaning |
|------|---------|
| `-co` | Solve with Codex. This is the default. |
| `-cl` | Solve with Claude. |
| `-low` `-mid` `-high` | Tier preset. It picks the model and effort for the engine, as in the table below. |
| `-f`, `--file <path>` | Handout to use. Default: the newest PDF or DOCX in `~/Downloads`. |
| `-h`, `--help` | Show help. |

`-co` and `-cl` can't be combined. Neither can two tiers.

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
- The Claude engine can run shell commands as you, but only in a temporary working copy. See the README for more.
- Install and design notes are in `README.md`. `python3 test_newlab.py` runs the self-test.
