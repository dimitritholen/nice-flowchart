---
name: flowchart
description: Draw flowcharts, user flows, process and decision diagrams as clean hand-laid SVG in a calm UX-flow style (pills, dashed decision diamonds, screen placeholders, check/cross badges, rounded orthogonal edges), in light, dark or auto mode, laid out left to right or top to bottom. Use instead of Mermaid whenever a flow diagram goes in a page, README, doc, slide or chat image.
---

# Flowchart

Build the chart with a scratch Python script that imports `fc.py` from this skill's directory (`sys.path.insert(0, "<skill dir>"); from fc import *`). You place the nodes and edges; `fc.py` writes the markup with the style from `template.svg`:

- nodes: `screen(cx, y, captions, ui=None|"snackbar"|"popup", caption="below"|"right")`, `option(x, y, text, w=None, num=None)`, `action(x, y, text)`, `system(cx, cy, lines)`, `decision(cx, cy, r, lines)`, `end_ok(x, y, text)`, `end_err(x, y, text)`; widths default to the text width + padding;
- `edge("M.. H.. Q.. V..", dashed=False)`, `tag(cx, cy, text)`, `ok(x, y)`, `err(x, y)`;
- `write(stem, width, height, nodes, edges, labels, modes=("light",))` writes `<stem>.svg`, or `<stem>-<mode>.svg` per mode when there are several (`light`, `dark`, `auto`).

Keep the script in the scratchpad, not next to the output. `template.svg` shows every node type in one sample chart.

## Theme

- The user's words win: "dark mode", "donker", "for a dark background" → `class="fc dark"`; "light" → `fc light`.
- Otherwise match where it will be shown:
  - an HTML page or artifact with one theme → that theme; a page that follows the system theme → `fc auto`;
  - a GitHub README → two files (`*-light.svg`, `*-dark.svg`) in a `<picture>` with `prefers-color-scheme` sources;
  - Slack, email, slides, docs → PNG, light unless the target is dark.
- Unknown → light.

## Direction

- The user's words win: "horizontaal", "links naar rechts", "left to right", "LR" → horizontal; "verticaal", "van boven naar onder", "top to bottom", "top-down", "TB" → vertical.
- Not stated → horizontal.

## Node types

| Meaning | Element (class) |
|---|---|
| Screen or page | small rounded rect `screen` (34×60) with a `caption` below (to its right in a vertical flow); add a `screen-ui` bar at the bottom for a snackbar, a square in the middle for a popup |
| User choice / option | white pill `option` with a numbered `num` circle when options are siblings |
| System action or event | filled pill `action` |
| Actor or system (email, API, cron) | circle `system`, r 30 |
| Decision | dashed diamond `decision`; half-diagonal ≥ half the longest line + 20 |
| Edge label | small `tag` pill on the line |
| Outcome of a decision | `badge-ok` / `badge-err` circle on the edge, right after the diamond |
| End state | `end-ok` (green) or `end-err` (red) pill |

Use only the types the flow needs. Labels: 1-4 words, sentence case, bold for nodes, regular muted for captions and tags.

## Layout

- Horizontal: main flow left to right; branches fan out vertically from one trunk with rounded corners (`Q` with radius 8), alternatives or loops go down or right. Rows about 80-120 px apart, columns by content.
- Vertical: main flow top to bottom; branches fan out horizontally from one trunk with the same rounded corners, into columns spaced by content. Centre each node on its column's x: pills take a left `x`, so pass `w` and use `x = cx - w/2`. A decision's main outcome continues down, the other leaves from its side; alternatives or loops go right. 40-60 px between one node's bottom and the next node's top, 56 or more when a tag sits on that edge. Screens get `caption="right"`: a caption below would sit on the outgoing edge.
- Both: 24-40 px canvas margin, viewBox cropped to the content.
- Edges are orthogonal (`H`/`V` only), start at a node's edge with `marker-start="url(#dot)"` and end exactly on the target's edge with `marker-end="url(#arrow)"`. Dashed (`edge dashed`) for indirect or later steps (email links, redirects). Never cross a node; avoid crossing edges.
- Draw order: nodes, then edges, then tags and badges.
- Text width at 12 px bold is about 7 px per character (11 px regular about 6); size pills to text + 28 px and center the text with `text-anchor="middle"` and `dy="0.35em"`.

## Check before handing over

Render to PNG at 2× with a headless Chromium (`--screenshot --force-device-scale-factor=2 --window-size=<viewBox w>,<viewBox h>`), look at it, and fix overflowing text, half-hidden dots, and lines that touch labels. Check both themes when the output is `auto` or a light/dark pair.
