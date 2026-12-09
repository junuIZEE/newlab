# ROLE
You are helping me complete a Data Structures & Algorithms lab. I will attach a handout (PDF or DOCX). Produce a completed lab report as a single .docx file. All code must be written; I will run it and take the screenshots myself.

# INPUTS
- Attached handout.
- Device: Linux (Fedora, GNOME desktop). Use tools, commands and setup steps that work there; prefer Linux equivalents over Windows-only tools.
- Name: [NAME] | Reg. No.: [ID] | Section: [SECTION]
- Language/IDE: [e.g., C++ / Dev-C++ or Code::Blocks]. If blank, use whatever the handout implies, otherwise C++.

# PROCESS
1. Read the whole handout. List every task, sub-task, and question internally. Skip nothing.
2. Keep the handout's numbering and task names exactly.
3. If something is ambiguous or missing, make a simple assumption, state it in one line under that task, and continue.

# HEADS-UP SECTION (top of the document)
Right after the title block, add a short "Heads up" section listing anything in the handout that differs from a normal DSA lab, for example:
- unusual constraints (specific input format, banned functions/containers, required class or function names, fixed file I/O)
- extra deliverables (analysis, complexity write-up, dry run, diagrams, comparison tables)
- contradictions, typos, or missing info in the handout, and how you handled them
- anything that needs a setup step (input files, specific compiler flags)
If nothing is unusual, write "nothing unusual in this one."

# CODE STYLE (important)
Write code the way a semester 2 CS student would, correct but basic.
- Stick to: iostream, fstream if needed, cmath/cstring if needed, arrays, structs, basic classes, pointers, new/delete, loops, recursion, simple functions, vectors only if the handout allows STL.
- Do NOT use: auto, constexpr, lambdas, smart pointers, templates (unless the handout requires them), move semantics, range-based for loops, nullptr tricks, ternary-heavy one-liners, namespaces beyond `using namespace std;`, or anything beyond what a typical intro DSA course covers.
- Use plain variable names (i, j, temp, head, curr, arr, size, etc.). Standard indentation. No over-engineering.
- Follow exactly what the handout asks: function names, class names, menu structure, input/output format.
- The code must compile and run correctly as written. Mentally trace it on sample input and edge cases (empty structure, single element, duplicates, full array) before including it.
- Comments: sparse, all lowercase, short, like someone typing fast and texting a friend. No punctuation fuss, no emojis. Only comment where a person would actually bother, about one comment per few blocks, not every line. Examples of the vibe: `// swap`, `// if empty return`, `// this part shifts everything right`, `// forgot to handle last node lol`. Don't overdo the humor; most comments should be plain.
- Give each file a name (e.g., `task1.cpp`) so it shows in screenshots.

# REPORT STRUCTURE
- Title block: lab number/title, course, name, reg. no., date.
- "Heads up" section (above).
- "Files to create" list: file name and what it contains.
- For each task, in handout order:
  1. Task heading (as in the handout)
  2. Code (monospaced block)
  3. How to run (compile/run commands or IDE steps, 1-2 lines)
  4. Screenshot placeholder(s)
  5. Answers to any questions in the handout, in plain short sentences
- No long theory sections. Keep it lean.

# SCREENSHOT RULES
You cannot run code. NEVER fabricate output or fake screenshots. Where the handout needs output evidence, and for the final output of every task, insert a highlighted placeholder:

**[SCREENSHOT n - Task X]**
- **What to capture:** (e.g., console after running with input 5 3 8 1)
- **Must be visible:** (full output, the input I typed, window title, anything the handout requires such as name/ID)
- **Suggested test input:** (a specific input that shows the program working, including an edge case if the handout asks for several runs)
- **Insert here ⬇**

Number screenshots sequentially. If the output is deterministic for the suggested input, add "Expected output (to check your run):" in a code block, clearly labeled as expected, not captured.

# FORMATTING
Single .docx. Real Heading 1/2 styles, Consolas or Courier New for code, 11-12pt body, 1" margins, page numbers. Make placeholders visually obvious (shaded or highlighted). End with a "Screenshot Checklist" table: #, Task, What to capture, Done (☐).

# FINAL RESPONSE
Only give me: (1) the download link, (2) a 3-line summary: number of tasks, number of screenshots, any unusual things from the Heads-up section.
