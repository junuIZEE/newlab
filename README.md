# newlab

Create a numbered lab under `<courses folder>/<course>` (default `~/Documents/NUST`, change it with `newlab set`) with the handout and, for courses other than CN, a fresh copy of the course report template. Runs on Fedora with Python 3 and its standard library.

## Use

Search for **New NUST Lab** in Applications, or run one of these commands.

```bash
newlab                                   # Prompt for course and handout
newlab DSA                               # Use the newest PDF or DOCX in Downloads
newlab DBS -f "$HOME/Downloads/Lab 12.pdf"  # Use this specific handout
```

Flags after the course can go in any order. `-x` files the handout without generating a solved report. `newlab set DIR` changes where the course folders live. The full list is in `USAGE.md`.

Interactive mode shows the selected file and waits for confirmation. With a course argument, the command creates the lab immediately and prints the destination. At the interactive path prompt, enter a path without shell quotes.

With the Bash integration installed, a successful run takes your current terminal into the new lab. The Applications launcher leaves a Bash prompt open there too.

## Solved reports

DSA, DBS and CN automatically run a solver after the handout is filed. Each run uses the course instructions in `prompts/`, and the solver processes a working copy of the handout and, for DSA and DBS, the template. Review the generated file (for example `Lab12-DSA-solved.docx`) and add your screenshots. If generation fails, the command reports the error and the handout stays in the numbered lab.

The solver defaults to the installed, signed-in Codex CLI (`gpt-6.1-terra`, low effort). Use `-cl` for Claude, and `-low`, `-mid` or `-high` to choose a model tier. See `USAGE.md` for all flags and tiers.

```bash
newlab DSA -cl -high   # Claude Opus, medium effort
newlab DBS -mid -co    # Codex Sol, medium effort
```

The Claude engine runs the installed, signed-in Claude Code CLI (`claude -p`) with edit and Bash permissions. Because the handout is untrusted input, Bash runs in Claude Code's sandbox (bubblewrap). Commands can write only in the temporary working copy and have no network access. If the sandbox is unavailable, the run fails instead of running unconfined. Both engines need network access and use your own account.

## How it works

1. The default courses folder is made if missing, and so is a course folder (once its template check passes). `newlab set Documents/NUST` stores the courses folder in `~/.config/newlab/root`; a relative path starts at your home folder. If a saved folder disappears, newlab stops with an error instead of recreating it. Course names and template matching are case-insensitive. For DSA the expected template is `~/Templates/NUST/Lab-x-DSA.docx`. CN skips the report template, and so does `-x` for a course without one. To enable another template-based course, place its matching template there.
2. Automatic selection looks only at files directly inside `~/Downloads`, using modification time. Hidden files and Office lock files are skipped. An explicit path may point anywhere.
3. The lab number is the first "Lab N" in the handout's first two pages (DOCX text, or PDF text through `pdftotext` from poppler-utils), else in the file name. If that folder number is taken, the number goes up until one is free, and the folder is tagged with the number it should have had, for example `Lab6 (Lab 5)`. With no number found anywhere, the next number after the highest existing lab is used, starting at Lab1.
4. After the finished lab folder is in place, newlab removes the selected handout from Downloads. This also applies to explicit paths inside Downloads and its subfolders. Handouts selected elsewhere are copied. For DSA Lab12 the template copy is named `Lab-12-DSA.docx`. Its contents are preserved. If the handout has that same name, its copy gets a `Handout-` prefix.
5. Concurrent launches lock the course directory while assigning numbers. The finished folder appears after all required files have been copied.

## Install on another Fedora machine

From the project directory, with `~/.local/bin` on PATH, run the following. Keep the checkout in place because the command links to it.

```bash
mkdir -p ~/.local/bin ~/.local/share/applications ~/.bashrc.d
ln -s "$PWD/newlab" ~/.local/bin/newlab
ln -s "$PWD/newlab.bash" ~/.bashrc.d/newlab.bash
source ~/.bashrc.d/newlab.bash
install -m 644 newlab.desktop ~/.local/share/applications/
```

Run `python3 test_newlab.py` for a smoke test with temporary sample files.
