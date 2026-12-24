---
name: study-visuals
description: >-
  Generate clean, token-efficient inline study diagrams (Typst auto-layout DSL,
  TikZ, or direct SVG) placed directly inside explanations using render_diagram
  and <agent-embed>. Use during study explanations when a visual clarifies a
  structure, protocol, timeline, layer stack, or function curve.
---

# Study Visuals (Inline Diagrams)

Use a diagram only when it clarifies a relationship, flow, protocol, timeline,
or curve better than a short formula or sentence. Never leak an exercise
solution or decisive hint inside a diagram.

## Using `render_diagram` (`study-kit_mcp`)

1. Call `render_diagram` passing `outputHtmlPath` inside the current
   conversation's `<Artifact Directory Path>` (for example,
   `<Artifact Directory Path>/diagram-<slug>.html`).
2. Insert the returned `<agent-embed src="file:///..."></agent-embed>` tag
   **directly at the exact spot in your explanation** (e.g., between two
   paragraphs).
3. Do not print the raw source code in chat unless the user asks for it (the
   viewer already includes a `</>` toggle, zoom, light/dark canvas switch, PNG
   clipboard copy, and SVG download).

### Choosing the Format

- **`format: "typst"` (first choice if `typst` CLI is installed — ~150 ms,
  auto-layout with zero manual `y` coordinates):** `study-diagrams.typ` is
  auto-imported (`tone`: `"blue"`, `"teal"`, `"amber"`, `"rose"`, `"indigo"`):
  - **Protocols / reductions / sequences:**
    `#reduction(title:, actors: ((name:, tone:), ...), steps: ((phase: [...], steps: (...)), (from: 0, to: 1, label: [...], dashed: false), (at: 1, note: [...])), verdict: [...])`
  - **Process timelines / concurrency / distributed traces:**
    `#timeline(title:, procs: ($p_1$, $p_2$), events: ((id: "e1", proc: 0, t: 0.2, label: [...]), ...), msgs: ((from: "e1", to: "e2", label: [...]), ...), crashes: ((proc: 0, t: 0.8), ...))`
  - **Layered architectures / stacks:**
    `#layers(title:, items: ((name: [...], desc: [...], tone: "blue"), ...), note: [...])`
  - **Analytical function curves:**
    `#func-plot(title:, x-label:, y-label:, x-max:, y-max:, x-ticks:, y-ticks:, curves: ((fn: x => ..., name: [...], tone: "teal", end-label: [...]), ...))`
- **`format: "tikz"` (if LaTeX/MiKTeX is installed):** for arbitrary custom
  topologies, trees, graphs, or LaTeX-heavy figures (preloaded `sk*` palette
  and macros).
- **`format: "svg"` (works everywhere with zero external tools):** automatic
  fallback if neither `typst` nor `pdflatex` is installed, or for free-form
  vector illustrations.
