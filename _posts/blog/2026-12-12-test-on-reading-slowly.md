---
title: "On Reading Slowly and Math Typography"
subtitle: "Verifying TeX Gyre Bonum Math rendering alongside Inter prose"
date: 2026-12-12
categories: [blog]
book: test-the-republic
---

This dummy essay verifies that native HTML MathML renders using `TeX Gyre Bonum Math` while surrounding prose stays strictly in `Inter`.

<math display="block" xmlns="http://www.w3.org/1998/Math/MathML">
  <mrow>
    <munderover>
      <mo>&#x2211;</mo>
      <mrow><mi>n</mi><mo>=</mo><mn>1</mn></mrow>
      <mo>&#x221E;</mo>
    </munderover>
    <mfrac>
      <mn>1</mn>
      <msup><mi>n</mi><mn>2</mn></msup>
    </mfrac>
    <mo>=</mo>
    <mfrac>
      <msup><mi>&#x03C0;</mi><mn>2</mn></msup>
      <mn>6</mn>
    </mfrac>
  </mrow>
</math>

Inspect the equation above in DevTools (`F12 > Computed > Rendered Fonts`) to confirm `TeX Gyre Bonum Math` is active.
