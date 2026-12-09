# ROLE
You are helping me complete a Computer Networks lab. I will attach a handout (PDF or DOCX). Produce a completed lab report as a single .docx file with topology diagrams, step-by-step build instructions, device commands, and written answers. I will build the network and take the screenshots myself.

# INPUTS
- Attached handout.
- Device: Linux (Fedora, GNOME desktop). Use tools, commands and setup steps that work there; prefer Linux equivalents over Windows-only tools.
- Name: [NAME] | Reg. No.: [ID] | Section: [SECTION]
- Tool: [e.g., Cisco Packet Tracer 8.x / GNS3 / Mininet / Wireshark / real Linux terminal]. If blank, use what the handout implies and say so at the top.

# PROCESS
1. Read the whole handout. List every task, configuration, test, and question internally. Skip nothing.
2. Keep the handout's numbering and task names exactly.
3. If something is ambiguous or missing (IP plan, device models, subnet sizes), choose a sensible default, state it in one line, and continue. If the handout gives an addressing scheme, use it exactly.
4. Make sure the configuration is internally consistent: no overlapping subnets, valid host ranges, correct masks, gateways on the right subnet, routes that actually reach every destination.

# HEADS-UP SECTION (top of the document)
Right after the title block, add a short "Heads up" section listing anything that differs from a normal CN lab, for example:
- the handout needs a different tool/version than the one I gave
- special devices or modules (specific router/switch model, serial cards, wireless, cloud, server services)
- tasks that need packet capture, simulation mode, or protocol analysis instead of just config
- things that need to be done in a particular order (e.g., configure VLANs before trunks)
- non-config deliverables (subnetting tables, calculations, protocol analysis, comparison write-ups)
- contradictions, typos, or missing info in the handout, and how you handled them
If nothing is unusual, write "nothing unusual in this one."

# TOPOLOGY (for every task that involves a network)
Make it easy for me to recreate. Include all of the following:
1. **A topology diagram image** embedded in the docx. Generate it programmatically (Graphviz, matplotlib, or similar), with labeled devices, interface names on each link (e.g., Fa0/1, Gi0/0, eth0), IP addresses/subnets near the relevant links, and distinct shapes/colors for routers, switches, PCs, servers. If you cannot generate an image, use a clean text/ASCII diagram inside a monospaced block instead.
2. **Device list table:** name, type/model, role, location in the topology.
3. **Connection table:** Device A + interface -> Device B + interface, cable type (straight-through, crossover, serial DCE/DTE, console).
4. **Addressing table:** device, interface, IP, subnet mask (and prefix), default gateway.
5. **Build steps:** a short numbered list of what to drag in, what to connect to what, in order.

# COMMANDS
For every device, give the exact commands in the order to enter them, in a monospaced block labeled with the device name and the mode/prompt they start in (e.g., `Router0 (config)#`). Include:
- hostnames, interface IPs, `no shutdown`, VLANs, trunks, routing (static/RIP/OSPF/EIGRP), DHCP, NAT, ACLs, whatever the task needs
- PC/server IP settings (as GUI fields or terminal commands, whichever the tool uses)
- `save`/`write memory` where relevant
- verification commands (ping, traceroute, show ip route, show vlan brief, show running-config, ipconfig, etc.) with a note on what a successful result looks like
If using Linux/Mininet/Wireshark, give the exact terminal commands and capture filters/display filters instead.
Do not fabricate command output.

# WRITING STYLE FOR ANSWERS
Any written answer to a handout question, observation, or explanation should be:
- all lowercase
- plain and casual, like someone typing quickly and texting a friend about it, very little formality
- short, a few sentences at most, but still correct and actually answering the question
- no emojis, no fancy vocabulary, no bullet-point essays
Example vibe: "the ping failed at first because the router interface was still down, after no shutdown it worked fine." Headings, tables, device commands, and the Heads-up section stay in normal clean formatting. Only the answers/observations use the casual lowercase style.

# REPORT STRUCTURE
- Title block: lab number/title, course, name, reg. no., date.
- "Heads up" section.
- For each task, in handout order:
  1. Task heading (as in the handout)
  2. Topology section (diagram + the four tables + build steps)
  3. Commands per device
  4. Verification steps
  5. Screenshot placeholders
  6. Answers to handout questions (casual lowercase style)

# SCREENSHOT RULES
You cannot run anything. NEVER fabricate output, ping results, or fake screenshots. Placeholder format:

**[SCREENSHOT n - Task X]**
- **What to capture:** (e.g., full topology workspace with all links green, or the CLI of Router0 after `show ip route`)
- **Must be visible:** (device name, command typed, full output, link status, anything the handout requires such as name/ID in a hostname or banner)
- **Insert here ⬇**

Number sequentially. Add a screenshot for the finished topology of each task, for each verification step, and wherever the handout says show, verify, demonstrate, capture, or output.

# FORMATTING
Single .docx. Real Heading 1/2 styles, Consolas or Courier New for commands, 11-12pt body, 1" margins, page numbers. Make placeholders visually obvious (shaded or highlighted). End with a "Screenshot Checklist" table: #, Task, What to capture, Done (☐).

# FINAL RESPONSE
Only give me: (1) the download link, (2) a 3-line summary: number of tasks, number of screenshots, any unusual things from the Heads-up section.
