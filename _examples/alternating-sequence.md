---
title: "Alternating Sequence: Mercator Series"
description: "Mercator series : Alternating Sequence The Mercator series, also known as the Mercator expansion or the logarithmic series, is a mathematical series expansion that..."
layout: example
category: "Scientific computing"
category_slug: "scientific-computing"
notebook: "https://examples.scribbler.live/Scientific%20Computation/Alternating-Sequence.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FAlternating-Sequence.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FAlternating-Sequence.jsnb"
source_site: "examples.scribbler.live"
source_path: "Scientific Computation/Alternating-Sequence.jsnb"
last_modified_at: 2026-03-25
related:
- agent-based-models
- phsyics-visualization
- cubic-spline-interpolation
headings: []
crumbs:
- name: Examples
  url: /examples/
- name: "Scientific computing"
  url: /examples/#scientific-computing
---

Mercator series : Alternating Sequence The Mercator series, also known as the Mercator expansion or the logarithmic series, is a mathematical series expansion that represents the natural logarithm of a complex number in terms of its imaginary part. It is named after Gerardus Mercator, the 16th-century Flemish cartographer and mathematician who introduced this series. The Mercator series is defined as follows: ln(z) = i∑[n=1 to ∞] ((-1)^(n+1) / n) * (z - 1)^n In this series, ln(z) represents the natural logarithm of a complex number z, and i represents the imaginary unit (√(-1)). The series involves powers of (z - 1), where z is the complex number whose logarithm is being computed. The coefficients (-1)^(n+1) / n alternate in sign and decrease in magnitude as n increases. The Mercator series is particularly useful for approximating the natural logarithm of complex numbers near the point z = 1. It converges for complex numbers with absolute value less than or equal to 1, but it may exhibit slow convergence for values far from 1. The series expansion provides a way to compute logarithms of complex numbers using elementary operations and is a fundamental tool in complex analysis and navigation calculations.
