---
title: AI in the browser
description: "What AI can actually run in a browser tab: language models, image generation, training and inference, with the trade-offs in model size and download time. No server, no API key."
layout: page
permalink: /ai-in-browser.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler runs AI models in the browser: language models through WebLLM, image generation through Stable Diffusion, training with TensorFlow.js and inference with ONNX Runtime Web."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> Your browser can run real models now, not demos: language models, image generation, small trained networks. The cost is a download and some of your machine's memory, and the benefit is that nothing leaves the tab. This page is the map; the four pages below it go into each runtime.
</div>

## What has changed

Two things. WebGPU gave web pages real access to the GPU, instead of the narrow path WebGL allowed. And the runtimes that sit on top of it, ONNX Runtime Web, WebLLM and TensorFlow.js, learned to run quantised models small enough to download in a minute.

The result is that a page can do work that needed a server three years ago. Not all of it, and not as fast, but enough that the question "does this need a backend?" now has a real answer of "often not".

## The honest trade-offs

| What you get | What it costs |
| --- | --- |
| Nothing leaves the tab, so no data leaves the machine | The model is a download, from a few hundred MB to a couple of GB |
| No API bill and no key to manage | Your user's battery, memory and GPU are the budget |
| Works offline once loaded | First load is slow, and slowest on the devices that need it most |
| No rate limits | Model choice is limited to what fits in a browser tab |

That last row is the one people skip. A browser will not hold the largest models, and a phone will struggle with the mid-sized ones. Designing for the browser means designing for the smallest device you support.

## Where to start, by what you want

**A language model in the page.** [Run an LLM in the browser](/run-llm-in-browser.html) covers WebLLM: Llama, Phi and Gemma running on WebGPU with no key and no server.

**Image generation.** [WebGPU examples](/webgpu-examples.html) shows Stable Diffusion generating images in the tab, and what that costs on a laptop.

**Training, not just inference.** [TensorFlow.js examples](/tensorflow-js-examples.html) trains small networks in the page and keeps the model as a file.

**Models you already exported.** [ONNX Runtime Web examples](/onnx-runtime-web.html) runs ONNX models with WebGPU or WebNN behind them.

## A small model, training in this page

The notebook below is not a large language model; it is a decision tree trained on a small dataset, in your browser, in under a second. It is the right place to start, because you can read all of it and see the whole loop: data, fit, predict.

<iframe id="sandbox" title="Decision trees notebook" src="https://app.scribbler.live/sandbox.html#https://examples.scribbler.live/AI-DataScience/Decision-Trees.jsnb" style="width:100%;height:520px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2FDecision-Trees.jsnb">Open it in the editor</a>, or browse <a href="/examples/#ai-and-data-science">all the AI examples</a>.</p>

## When browser AI is the right choice

It fits when the data is private, when you want the feature to work offline, when you are prototyping a model you will later move to a server, or when the model is small enough that a download is cheaper than a round trip.

It does not fit when you need the largest model, when your users are mostly on low-end phones, or when latency matters more than privacy. Those are server problems, and pretending otherwise produces a page that takes forty seconds to become useful.

## Related

- [Run a language model in the browser with WebLLM](/run-llm-in-browser.html)
- [WebGPU examples: compute on the GPU with no model at all](/webgpu-examples.html)
- [ONNX Runtime Web, for a model you already exported](/onnx-runtime-web.html)
- [TensorFlow.js examples, for training rather than inference](/tensorflow-js-examples.html)
- [Example: a WebLLM notebook you can open and run](/examples/webllm-experiments/)

## Questions

**Do I need an API key for any of this?** No. The models run locally, so there is nothing to authenticate against. Pages that call a hosted API are marked as such.

**How big are the downloads?** A small classifier is a few hundred KB. A quantised 3B language model is around 1.5 to 2 GB. Stable Diffusion is in the same range.

**Does it work on a phone?** Small models do. Large ones usually fail on memory, and the ones that load will drain the battery.

**Which browser?** Chrome and Edge have WebGPU today. Safari and Firefox support it in recent versions; without it, the WebGL and WASM paths still work but slower.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Do I need an API key to run AI in the browser?", "acceptedAnswer": {"@type": "Answer", "text": "No. WebLLM, TensorFlow.js and ONNX Runtime Web all run the model locally, so there is nothing to authenticate."}},
    {"@type": "Question", "name": "How large are the model downloads?", "acceptedAnswer": {"@type": "Answer", "text": "A small classifier is a few hundred kilobytes. A quantised 3B language model is around 1.5 to 2 GB, and Stable Diffusion is in the same range."}},
    {"@type": "Question", "name": "Does AI in the browser work on a phone?", "acceptedAnswer": {"@type": "Answer", "text": "Small models do. Large language models usually fail on memory on phones and drain the battery when they do load."}}
  ]
}
</script>
