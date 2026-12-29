---
title: Learn JavaScript interactively
description: "A free 10-lesson JavaScript course where every lesson is a notebook you can run and change as you read. No install, no account, no video to sit through."
layout: page
permalink: /interactive-javascript-tutorial.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler is an interactive JavaScript tutorial: ten lessons, each a runnable notebook where you change the code and see the result immediately."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> Ten lessons, each one a notebook you run in the page. You read a line, change the code under it, and see what happens. It is free, needs no account, and starts at variables. <a href="https://app.scribbler.live/?jsnb=https://scribbler.live/learn/intro-lesson-1.jsnb">Start with lesson 1</a>.
</div>

## Why a notebook and not a video

Watching someone type is not the same as typing. A notebook lesson puts the code and the explanation in the same scroll, and gives you the run button. When a lesson says "try changing 5 to 10", the 5 is right there, one line above.

That matters most for the things beginners get wrong silently: what a variable holds after reassignment, why a loop ran one time too many, what `this` is at that moment. You cannot see those from a video. You can see them by running a cell and looking at the output.

## What the ten lessons cover

1. Introduction to JavaScript: writing and running statements
2. Variables and data types
3. Control flow: if, else, loops
4. Functions, parameters, scope
5. Objects and their methods
6. Arrays, in two parts
7. The DOM: selecting and changing elements
8. Events and event handlers
9. Errors and asynchronous JavaScript
10. Scripts, modules and APIs

Plus a bonus lesson that builds a small app end to end: an input, a public API and a chart.

The full lesson list, with a one-line summary of each, is on the [Learn page](/learn/). If you already write JavaScript, the article tracks there go further, into AI and scientific computing.

## Lesson one, running here

This is the first lesson notebook. Run a cell, change something, run it again.

<iframe id="sandbox" title="Lesson 1 notebook" src="https://app.scribbler.live/sandbox.html#https://scribbler.live/learn/intro-lesson-1.jsnb" style="width:100%;height:520px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fscribbler.live%2Flearn%2Fintro-lesson-1.jsnb">Open lesson 1 in the editor</a> or <a href="/learn/">see all ten lessons</a>.</p>

## How to actually get through it

- Do one lesson per sitting. They build, and skipping lesson 4 makes lesson 9 painful.
- Type the examples rather than running the ones provided. Typing is where the syntax sticks.
- Break things on purpose: rename a variable, remove a bracket, call a function with no arguments. Read the error. Learning to read the error is half of JavaScript.
- Keep your own notebook of the bits you got wrong. It becomes the revision sheet you actually need.

## When this is the right way to learn

It suits people who learn by doing and who already have a reason to want JavaScript: a page to build, a chart to draw, a notebook habit from Python. It does not suit someone who wants a certificate, or a structured curriculum with an instructor and deadlines. There is a [teacher's guide](/learn/teach-with-scribbler.html) for the classroom version.

## Related

- [JavaScript playground](/javascript-playground.html) once you want to try things beyond the lessons.
- [Online JavaScript compiler](/online-javascript-compiler.html) for a quick check of one snippet.
- [Example notebooks](/examples/) to see what the language is for, once you have the basics.
- [Docs](/docs/) for how the notebook itself works.

## Questions

**Do I need to know anything first?** No. Lesson 1 assumes you have used a browser.

**Is it really free?** Yes, and there is no account. The course is a set of notebooks served as static files.

**Can I use it to teach a class?** Yes. There is a [guide for teachers](/learn/teach-with-scribbler.html), and the lessons can be opened directly by URL.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need any programming experience to start the JavaScript course?", "acceptedAnswer": {"@type": "Answer", "text": "No. Lesson one assumes only that you have used a web browser. The lessons build from variables and loops up to modules and APIs."}},
    {"@type": "Question", "name": "Is the interactive JavaScript tutorial free?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. There is no account and no payment. The lessons are notebooks served as static files."}},
    {"@type": "Question", "name": "Can a teacher use these lessons in a class?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Each lesson opens from a plain URL, and there is a teacher's guide on the site."}}
  ]
}
</script>
