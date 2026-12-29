---
title: "Particle Flow Simulation with Obstacle Interaction"
description: "The application simulates particle movement in a 2D space, with randomly generated particles entering from the left side of the canvas and bouncing off the top and bottom..."
layout: example
category: "Scientific computing"
category_slug: "scientific-computing"
notebook: "https://examples.scribbler.live/Scientific%20Computation/Laminar-Flow.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FLaminar-Flow.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FScientific%2520Computation%2FLaminar-Flow.jsnb"
source_site: "examples.scribbler.live"
source_path: "Scientific Computation/Laminar-Flow.jsnb"
last_modified_at: 2026-03-25
related:
- agent-based-models
- alternating-sequence
- phsyics-visualization
headings:
- "Code Explanation"
crumbs:
- name: Examples
  url: /examples/
- name: "Scientific computing"
  url: /examples/#scientific-computing
---

Particle Flow Simulation with Obstacle Interaction The application simulates particle movement in a 2D space, with randomly generated particles entering from the left side of the canvas and bouncing off the top and bottom boundaries. The particles interact with a circular obstacle positioned in the center of the canvas, deflecting upon collision. The animation continues indefinitely, providing a visual representation of particle dynamics in the presence of an obstacle.

Code Explanation The JavaScript code utilizes the HTML5 Canvas API to create a particle simulation. It defines an animated loop that updates the particle positions, checks for collisions with the circular obstacle, and reflects the particles accordingly. The obstacle is drawn as a filled circle, and particles are represented as colored circles. Collision detection involves calculating the distance between particles and the obstacle, adjusting particle velocities upon collision. The application incorporates trigonometric functions to initialize particle velocities and maintains an array to store particle properties. The code structure includes functions for particle creation, animation, collision handling, and rendering.
