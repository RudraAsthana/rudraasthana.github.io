---
title: "Sample Typeset Monograph"
subtitle: "Testing A4 layout specs, 50/50 split spread, and Tufte margin notes"
category: "Typesetting"
date: 2026-12-19
stack: "XeLaTeX / 36pp"
featured: true
format: a4
summary: "Dummy specimen testing vertical card framing, specification cells, and split code-versus-output layout."
specs:
  - label: "Engine"
    value: "XeLaTeX (TeX Live)"
  - label: "Margins"
    value: "1.2in asymmetric"
  - label: "Output"
    value: "A4 PDF (300 DPI)"
---

This entry stress-tests the work dossier layout.{% include marginnote.html id="1" text="On desktop widths above 1050px, this note floats cleanly beside the sentence it cites. On phones, tapping [1] expands it inline." %}

<div class="process-split">
  <div>
    <h3>Output Rationale</h3>
    <p>Asymmetric inner and outer margins allow running citations and footnotes to sit close to the paragraph they annotate without compressing line length below readable limits.</p>
  </div>
  <div>
    <pre><code>\usepackage[a4paper,
  inner=1.1in, outer=1.4in,
  top=1in, bottom=1.1in]{geometry}
\usepackage{fontspec}</code></pre>
  </div>
</div>
