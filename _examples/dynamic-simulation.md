---
title: "Dynamic System Simulation"
description: "Run the next cell to define the simulation and the subsequent cells to run it. This simulation uses native JavaScript function setInterval."
layout: example
category: "Scientific computing"
category_slug: "scientific-computing"
notebook: "https://examples.scribbler.live/Scientific%20Computation/Dynamic-Simulation.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FDynamic-Simulation.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FDynamic-Simulation.jsnb"
source_site: "examples.scribbler.live"
source_path: "Scientific Computation/Dynamic-Simulation.jsnb"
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

Dynamic System Simulation Run the next cell to define the simulation and the subsequent cells to run it. This simulation uses native JavaScript function setInterval. This example demonstrates a simulation of a bouncing ball. The ball bounces off the edges of a rectangle but the right edge of the rectangle is also moving to and fro. This creates a chaotic behaviour (I think).

Scatter plot and heatmaps Next we plot the evolution of the ball as a graph than as an animation. We take 1000 steps of simulation.
