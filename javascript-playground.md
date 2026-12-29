---
title: JavaScript playground
description: "A JavaScript playground for trying libraries and browser APIs: load a script from a CDN, poke at it in a cell, keep the result as a notebook. No install, no build step."
layout: page
permalink: /javascript-playground.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler is a JavaScript playground in the browser where you can load libraries from a CDN, try browser APIs and keep the experiment as a notebook."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> A playground is for the half hour before you commit to a library: load it, call it, see what it actually returns. Scribbler gives you cells, a CDN loader and the browser's own APIs, with no install and no build step. <a href="https://app.scribbler.live/">Open a blank playground</a>.
</div>

## What you can try without a build step

The browser already has more than most people use. In a playground you can reach all of it from a cell:

- **Charts.** Plotly, Chart.js, D3, Leaflet for maps.
- **Data.** Parse a CSV, reshape it with Lodash or Arquero, compute statistics.
- **Media.** The Web Audio API for sound, the canvas for image work, `getUserMedia` for the camera.
- **Storage and networking.** `fetch`, IndexedDB, the clipboard, Web Workers for work off the main thread.
- **Models.** TensorFlow.js, ONNX Runtime Web, WebLLM, all in the same page.

Loading one is a line: `scrib.loadScript("https://cdn.jsdelivr.net/npm/chart.js")`, then use it in the next cell. No `package.json`, no bundler, no waiting for a lockfile.

## Cells are the point

A playground with one text box makes you delete your work to try the next thing. Cells let you keep the setup, keep the two approaches you compared, and keep the note about which one was faster, all in the same scroll.

- Run one cell at a time, and re-run only what changed.
- Put the question in a document cell above the code, so the experiment explains itself when you come back to it.
- Keep the output next to the code that produced it; a chart three cells down from its data is a puzzle.

The [docs](/docs/) cover the cell menu, and the [charting example](/examples/plotly-example/) is a small worked example of the whole loop.

## A library, loaded and used, in this page

The notebook below loads Chart.js from a CDN and draws with it. Change the numbers and run the cell again.

<iframe id="sandbox" title="Chart.js playground notebook" src="https://app.scribbler.live/sandbox.html#https://examples.scribbler.live/Libraries-APIs/Chart-js.jsnb" style="width:100%;height:520px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FLibraries-APIs%2FChart-js.jsnb">Open it in the editor</a>, or see <a href="/examples/#libraries-and-apis">the library examples</a>.</p>

## When a playground beats a project

Use it while the answer is still "I don't know if this library does what I need". Once you know, move to a real project with a package manager, tests and version control; a playground does not replace any of those.

Use it too for things that are awkward to run locally: a WebGL shader, a Web Audio patch, a camera-driven demo. Getting `npm run dev` and a build pipeline between you and a shader is a waste of an afternoon.

## Related

- [Run JavaScript online](/online-javascript-compiler.html) for a single snippet rather than an experiment.
- [Online JavaScript notebook](/javascript-notebook.html) when the experiment should be saved and shared.
- [AI in the browser](/ai-in-browser.html) for the model side of the playground.
- [Examples](/examples/) for 129 notebooks you can fork instead of starting blank.

## Questions

**Which libraries can I load?** Any that ship a browser build on a CDN: a UMD bundle, an ES module, or a plain script. `scrib.loadScript` takes the URL.

**Can I use a library that needs a bundler?** Not directly. If it needs a Node build step, look for a prebuilt browser bundle or a CDN that serves one.

**Will my playground be saved?** Only if you save it: to the browser, as a `.jsnb` file, or to GitHub. There is no account holding your work.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Which JavaScript libraries can I use in the playground?", "acceptedAnswer": {"@type": "Answer", "text": "Any library that ships a browser build on a CDN: a UMD bundle, an ES module or a plain script. Load it with scrib.loadScript and use it in the next cell."}},
    {"@type": "Question", "name": "Do I need a build step to try a library?", "acceptedAnswer": {"@type": "Answer", "text": "No. There is no package manager or bundler in the page. If a library needs a Node build, look for its prebuilt browser bundle."}},
    {"@type": "Question", "name": "Is my work saved automatically?", "acceptedAnswer": {"@type": "Answer", "text": "No. Save it to the browser, download it as a .jsnb file, or push it to GitHub if you want to keep it."}}
  ]
}
</script>
