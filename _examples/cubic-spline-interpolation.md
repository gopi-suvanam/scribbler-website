---
title: "Cubic Spline Interpolation Using Numeric.js"
description: "Interpolation is a technique used to estimate values between known data points. There are several methods of interpolation, each with its own advantages and characteristics."
layout: example
category: "Scientific computing"
category_slug: "scientific-computing"
notebook: "https://examples.scribbler.live/Scientific%20Computation/Cubic-Spline-Interpolation.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FCubic-Spline-Interpolation.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FCubic-Spline-Interpolation.jsnb"
source_site: "examples.scribbler.live"
source_path: "Scientific Computation/Cubic-Spline-Interpolation.jsnb"
last_modified_at: 2026-03-25
related:
- agent-based-models
- alternating-sequence
- phsyics-visualization
headings: []
crumbs:
- name: Examples
  url: /examples/
- name: "Scientific computing"
  url: /examples/#scientific-computing
---

Cubic Spline Interpolation Using Numeric.js Interpolation is a technique used to estimate values between known data points. There are several methods of interpolation, each with its own advantages and characteristics. Two popular interpolation techniques include linear interpolation and spline interpolation. Linear interpolation connects two adjacent data points with a straight line. The interpolated value is a weighted average of the values at the neighboring data points. Spline interpolation divides the data into smaller segments and constructs piecewise polynomials to interpolate between the points. Cubic spline interpolation is a widely used variant. The usage of spline from numeric.js is traight forward: For building the spline curve: spline=numeric.spline(x,y) For using the spline curve: y=spline.at(x) //x can be a single number or an array

Cubic Spline Interpolation Cubic spline interpolation is a commonly used method for smooth interpolation between data points.
