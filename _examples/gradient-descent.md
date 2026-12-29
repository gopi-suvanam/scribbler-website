---
title: "Gradient Descent in JavaScript"
description: "Gradient Descent for Minimizing a Generic Function (Two Variables) - We define a `gradientDescent2D` function that takes a generic function `f(x, y)` as input and performs..."
layout: example
category: "General JavaScript"
category_slug: "general-javascript"
notebook: "https://examples.scribbler.live/Gradient-Descent.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FGradient-Descent.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FGradient-Descent.jsnb"
source_site: "examples.scribbler.live"
source_path: "Gradient-Descent.jsnb"
last_modified_at: 2026-03-25
related:
- 10-one-liners
- csv-analysis-example
- array-destructuring
headings: []
crumbs:
- name: Examples
  url: /examples/
- name: "General JavaScript"
  url: /examples/#general-javascript
---

Gradient Descent for Minimizing a Generic Function (Two Variables) - We define a `gradientDescent2D` function that takes a generic function `f(x, y)` as input and performs gradient descent to minimize it. - The `exampleFunction` represents the function _f(x, y)_ that we want to minimize (e.g., _f(x, y) = (x-3)^2 + (y-5)^2_ for a simple quadratic function). - Inside the loop, the gradients ∂f/∂x and ∂f/∂y are calculated using finite differences. - The parameters _x_ and _y_ are updated using the gradient descent update rule. - Convergence is checked based on the magnitude of the gradient. - The process continues until convergence or a maximum number of iterations is reached
