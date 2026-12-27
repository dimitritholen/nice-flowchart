> **Archived.** Built in December 2026 as a Claude Code plugin with one skill that draws flowcharts and user flows as hand-laid SVG instead of Mermaid. No longer developed.

# nice-flowchart

A Claude Code plugin with one skill, `flowchart`. With it Claude draws flowcharts, user flows, process and decision diagrams as hand-laid SVG instead of Mermaid.

![Sample chart with every node type](skills/flowchart/template.svg)

- A calm UX-flow style: pills, dashed decision diamonds, screen placeholders, check and cross badges, rounded orthogonal edges.
- Light, dark or `auto` (follows the system theme), and a light/dark pair for a GitHub README.
- Left to right (the default) or top to bottom.

## Install

Requirements:

- Claude Code and Git, which Claude Code uses to fetch the plugin from GitHub.
- Python 3 for the layout helper `fc.py` (standard library only).
- A headless Chromium for the render check the skill does before it hands over a chart.

In a terminal session of Claude Code, type at the prompt:

```
/plugin install nice-flowchart --marketplace dimitritholen/nice-flowchart
```

Or run this in a shell:

```bash
claude plugin install nice-flowchart --marketplace dimitritholen/nice-flowchart
```

Update and uninstall:

```bash
claude plugin update nice-flowchart
claude plugin uninstall nice-flowchart
```

To try it from a clone for one session:

```bash
git clone https://github.com/dimitritholen/nice-flowchart
claude --plugin-dir nice-flowchart
```

## Use

Ask for a flowchart in your own words, or call the skill:

```
/nice-flowchart:flowchart vertical, dark: sign up with email or Google, verify the email, sign in
```

| You say | You get |
|---|---|
| "dark", "for a dark background" | the dark theme |
| "for a README" | a light and a dark file for a `<picture>` element |
| "vertical", "top to bottom", "TB" | the main flow from top to bottom |
| "horizontal", "left to right", "LR", or nothing | the main flow from left to right |

Claude writes a small scratch script that places the nodes and edges with `fc.py`, renders the result and looks at it before handing it over.
