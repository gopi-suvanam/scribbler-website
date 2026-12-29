---
title: "Arrow Functions in JavaScript"
description: "Arrow functions can also be defined without any arguments. The empty parentheses `()` indicate this."
layout: example
category: "JavaScript basics"
category_slug: "javascript-basics"
notebook: "https://examples.scribbler.live/Basic%20JavaScript/Arrow-Functions.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FBasic%2520JavaScript%2FArrow-Functions.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FBasic%2520JavaScript%2FArrow-Functions.jsnb"
source_site: "examples.scribbler.live"
source_path: "Basic JavaScript/Arrow-Functions.jsnb"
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

Arrow functions can also be defined without any arguments. The empty parentheses `()` indicate this. **Example 5: Arrow function and `this` keyword**

In the above example `this` inside the traditional function will not refer to `obj`. However, inside an arrow function `this` will retain its lexical `this` binding. These examples illustrate the flexibility and conciseness of arrow functions. They are a valuable addition to the JavaScript language, simplifying code and making it more readable, especially when dealing with shorter, more functional-style programming constructs. Remember that arrow functions do not have their own `this` binding and inherit the `this` value from their surrounding lexical scope.
