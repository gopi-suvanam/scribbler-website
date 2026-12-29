---
title: Online JavaScript notebook
description: "A JavaScript notebook that runs in your browser: write code and notes in cells, run them one at a time, save to your browser and share with a link. No install, no signup."
layout: page
permalink: /javascript-notebook.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler is an online JavaScript notebook. Code and document cells, run in place, saved in your browser or pushed to GitHub, shareable with a single link."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> A JavaScript notebook is a page where code and the notes around it live in separate cells, and you run one cell at a time and see the result underneath it. Scribbler does that in the browser, with no install, no account and no server. <a href="https://app.scribbler.live/">Open a notebook now</a>, or read on for how the cells, saving and sharing work.
</div>

## What a JavaScript notebook is for

A console is fine for one line. A file is fine for a program you already understand. A notebook sits in between: it keeps a runnable record of what you tried, in order, with the reasoning written next to the code. That matters when you are exploring an API, checking a calculation, teaching, or coming back to a chart three weeks later and needing to know which numbers produced it.

The cell is the unit. Each cell is either code or a document cell, and each keeps its own output, so a later cell does not wipe out an earlier result.

## How it works in Scribbler

- **Code cells** run JavaScript in the page and print the last expression below the cell, with the run order and the time it took.
- **Document cells** hold HTML or Markdown. You write the explanation in the same notebook as the code, and it renders in place.
- **Cells move.** Add, delete, and reorder them from the cell menu; a notebook that grows in the wrong direction can be reshaped without starting over.
- **Top-level await works**, so you can `await fetch(...)` in a cell without wrapping it in a function.
- **Libraries load on demand** with `scrib.loadScript(url)`, which is how a notebook gets Plotly, Lodash or TensorFlow.js without a build step.
- **Everything runs client side.** The notebook is a static page, so it can be hosted anywhere, including your own GitHub Pages.

The [docs](/docs/) cover each of these in detail, and [the 10-lesson course](/learn/) teaches JavaScript itself through notebooks.

## A working notebook, in this page

This is a real Scribbler notebook, running in an iframe. Press play on a cell, change a number, run it again.

<iframe id="sandbox" title="Plotly example notebook" src="https://app.scribbler.live/sandbox.html#https://examples.scribbler.live/AI-DataScience/Plotly-Example.jsnb" style="width:100%;height:560px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2FPlotly-Example.jsnb">Open this notebook in the editor</a> or browse <a href="/examples/plotly-example/">the charting example</a>.</p>

## Saving and sharing

Saving is the part people ask about, so plainly:

- **In the browser.** Save a notebook to the browser's own storage and it is there next time, on that machine.
- **As a file.** Download the notebook as a `.jsnb` file, or as an HTML page with the output baked in. The file is plain JSON, so it diffs and reviews like any other file.
- **To GitHub or GitLab.** Push the notebook to a repo with an access token, and pull it back later. Once it is in a repo, the URL becomes shareable and the notebook has a history.
- **By link.** A notebook in a public repo can be loaded from a single URL, which is what the [example pages](/examples/) use.

There is no Scribbler account in the middle of this. The notebook belongs to wherever you saved it.

## When a notebook is the right tool

- Checking a calculation you will need to explain later, where the working matters as much as the answer.
- Trying a library before you commit to it in a project.
- Writing a chart or a simulation that someone else should be able to re-run.
- Teaching: the code, the output and the explanation sit in one scrollable page.

When a plain script is the better tool, it usually shows up fast: if nobody needs to read the working, a file and a terminal are quicker.

## Other ways in

- [Run JavaScript online](/online-javascript-compiler.html) when you just want to paste a snippet and see it run.
- [JavaScript playground](/javascript-playground.html) when you are experimenting with libraries and want room to poke at them.
- [AI in the browser](/ai-in-browser.html) for the notebooks that run models locally.

## Questions

**Do I need an account?** No. The app opens with a notebook already loaded. An account only matters if you use the Hub to publish.

**Where does the code run?** In your browser, in a sandboxed iframe. Nothing is sent to a server to be executed. That also means your machine's CPU and memory are the limit.

**Can I use npm packages?** You can load a UMD build from a CDN with `scrib.loadScript`, and ES modules are supported. There is no `npm install` step.

**Can I embed a notebook in my own page?** Yes, with one iframe. The [docs](/docs/) have the snippet, and the [video tutorials](/tutorials/) walk through it.

**Is it free?** Yes. Scribbler is open source under the MIT licence.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need an account to use Scribbler?", "acceptedAnswer": {"@type": "Answer", "text": "No. The app opens with a notebook already loaded. An account only matters if you publish through the Hub."}},
    {"@type": "Question", "name": "Where does the JavaScript run?", "acceptedAnswer": {"@type": "Answer", "text": "In your browser, in a sandboxed iframe. Nothing is sent to a server to be executed, so your machine's CPU and memory are the limit."}},
    {"@type": "Question", "name": "Can I use npm packages in a Scribbler notebook?", "acceptedAnswer": {"@type": "Answer", "text": "You can load a UMD build from a CDN with scrib.loadScript, and ES modules are supported. There is no npm install step."}},
    {"@type": "Question", "name": "Can I embed a Scribbler notebook in my own page?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with a single iframe pointing at sandbox.html with the notebook URL."}}
  ]
}
</script>

## Related

- [Online JavaScript compiler: the same page, run and share without the notebook cells](/online-javascript-compiler.html)
- [JavaScript playground for a quick snippet](/javascript-playground.html)
- [Interactive JavaScript tutorial, lesson by lesson in the browser](/interactive-javascript-tutorial.html)
- [Example: plotting with Plotly inside a notebook](/examples/plotly-example/)
- [Docs: what a cell is and how it runs](/docs/#cells)
