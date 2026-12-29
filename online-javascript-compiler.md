---
title: Run JavaScript online
description: "Paste JavaScript into a page and run it, with the result printed underneath. No install, no account, no build step, and nothing sent to a server to be executed."
layout: page
permalink: /online-javascript-compiler.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler is an online JavaScript compiler and notebook that runs your code in the browser, prints the result under the cell and lets you keep the page as a file or a link."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> Scribbler is a JavaScript compiler that runs in your browser. Paste a snippet, press run, and the result appears under it. Nothing to install, no account, and the code never leaves your machine to be executed. <a href="https://app.scribbler.live/">Open the compiler</a> and paste something.
</div>

## Paste, run, read the result

The loop is the whole product. You type JavaScript in a cell, press play or Cmd/Ctrl-Enter, and the output prints underneath with the time it took. If the snippet evaluates to a value, that value is what you see; `console.log` also works, and so does `scrib.show(value)`.

That is enough for the things people actually paste into a compiler:

- a function from Stack Overflow you want to check before using it
- a regular expression you are not sure about
- a date calculation, an array transform, a rounding question
- a snippet from a library's documentation, to see what it returns before you wire it into a project

## What makes it a compiler and not a text box

`eval` in a console gives you a result. A compiler page that is useful for more than a throwaway line needs a few more things, and these are the ones Scribbler has:

- **Cells with separate output.** Paste the setup in one cell, the experiment in the next, and re-run only the part you changed.
- **Top-level await.** `const data = await fetch(url)` works at the top of a cell, without wrapping it in an async function.
- **Errors in place.** A thrown error appears under the cell that threw it, not in a console you have to open.
- **A file you can keep.** Download the page as `.jsnb`, save it to the browser, or push it to GitHub. The snippet becomes something you can find again.
- **Libraries on demand.** `scrib.loadScript("https://cdn.jsdelivr.net/npm/lodash")` and the next cell can use `_`.

## A cell to paste into

The notebook below is a real Scribbler notebook, running here in the page. The first cell is a hello world; type over it and run it.

<iframe id="sandbox" title="Hello world notebook" src="https://app.scribbler.live/sandbox.html#https://app.scribbler.live/examples/Hello-world.jsnb" style="width:100%;height:520px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fapp.scribbler.live%2Fexamples%2FHello-world.jsnb">Open it in the editor</a>, or read the <a href="/examples/">example notebooks</a> for something closer to what you are doing.</p>

## When a compiler page is the right tool

It is the right tool when the question is "what does this do". It is the wrong tool when the question is "why is my project broken": a browser page cannot see your files, your `package.json`, your Node version or your test runner. For that you want your editor.

The line is roughly: a snippet you can paste in under a minute belongs here. Anything with imports from your own project does not.

## Related

- [Online JavaScript notebook](/javascript-notebook.html) when you want cells, saving and sharing rather than one throwaway snippet.
- [JavaScript playground](/javascript-playground.html) when you want to try a library rather than a line.
- [Learn JavaScript interactively](/interactive-javascript-tutorial.html) if you are starting from the beginning.
- [Docs](/docs/) for the keyboard shortcuts and the file menu.

## Questions

**Does the code run on your servers?** No. It runs in your browser in a sandboxed frame. That also means the speed you get is your machine's.

**Can I use `require`?** No, there is no Node runtime. ES modules and UMD builds from a CDN both work.

**Can I share what I wrote?** Yes. Download the `.jsnb`, save it to the browser, or push it to a public repo and share the URL.

**Is there a console?** The output under each cell is the console, and `console.log` prints there.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Does the JavaScript run on a server?", "acceptedAnswer": {"@type": "Answer", "text": "No. It runs in your browser in a sandboxed frame, so nothing is sent anywhere to be executed and the speed is your machine's."}},
    {"@type": "Question", "name": "Can I use require or npm packages in an online JavaScript compiler?", "acceptedAnswer": {"@type": "Answer", "text": "There is no Node runtime, so require is not available. ES modules and UMD builds loaded from a CDN both work."}},
    {"@type": "Question", "name": "Can I save what I pasted?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Download the notebook as a .jsnb file, save it in the browser, or push it to GitHub and share the URL."}}
  ]
}
</script>
