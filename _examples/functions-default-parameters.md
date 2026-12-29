---
title: "Functions with Default Parameters"
description: "The code demonstrates the use of default parameters in JavaScript functions. Let's break down each example: **Example 1: `greet` function** The `greet` function takes two..."
layout: example
category: "JavaScript basics"
category_slug: "javascript-basics"
notebook: "https://examples.scribbler.live/Basic%20JavaScript/Functions-Default-Parameters.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FBasic%2520JavaScript%2FFunctions-Default-Parameters.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FBasic%2520JavaScript%2FFunctions-Default-Parameters.jsnb"
source_site: "examples.scribbler.live"
source_path: "Basic JavaScript/Functions-Default-Parameters.jsnb"
last_modified_at: 2026-03-25
related:
- array-functions
- arrays-every-function
- arrays-includes-examples
headings: []
crumbs:
- name: Examples
  url: /examples/
- name: "JavaScript basics"
  url: /examples/#javascript-basics
---

The code demonstrates the use of default parameters in JavaScript functions. Let's break down each example: **Example 1: `greet` function** The `greet` function takes two parameters: `name` and `message`. Both have default values: `name` defaults to "Guest", and `message` defaults to "Welcome!". * `greet();`: This call uses the default values for both parameters, resulting in the output "Hello, Guest! Welcome!". * `greet("Alice");`: This call provides a value for `name` ("Alice"), but uses the default value for `message` ("Welcome!"), resulting in "Hello, Alice! Welcome!". * `greet("Bob", "Good to see you!");`: This call provides values for both parameters, overriding the defaults, resulting in "Hello, Bob! Good to see you!". **Example 2: `calculateArea` function** The `calculateArea` function calculates the area of a rectangle and uses default parameters for `width` (10) and `height` (5). * `calculateArea();`: Uses default values for both `width` and `height`, calculating an area of 50 (10 * 5). * `calculateArea(20);`: Provides a value for `width` (20), but uses the default value for `height` (5), calculating an area of 100 (20 * 5). * `calculateArea(20, 15);`: Provides values for both `width` (20) and `height` (15), calculating an area of 300 (20 * 15). In both examples, the use of default parameters makes the functions more flexible and easier to use, as they can be called with fewer arguments than they are defined to accept. The missing arguments will simply use the default values provided in the function definition.
