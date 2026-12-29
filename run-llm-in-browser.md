---
title: Run an LLM in the browser
description: "Run Llama, Phi or Gemma locally with WebLLM and WebGPU, in a notebook. No API key, no server, nothing sent anywhere. What it costs in download and memory, and where it stops."
layout: page
permalink: /run-llm-in-browser.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler runs quantised language models locally in the browser with WebLLM and WebGPU, with no API key and no server."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> WebLLM loads a quantised model into the page and runs it on WebGPU. Llama, Phi and Gemma all work. The first load downloads the weights, after that the model runs on your GPU with no key, no account and no network. <a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fscribbler.live%2Fnotebooks%2Fwebllm-1b.jsnb">Open the notebook</a>.
</div>

## What actually happens when you press run

1. The page asks the browser for a GPU device through WebGPU.
2. WebLLM downloads the model shards and caches them, so the second run is local.
3. The weights are loaded into GPU memory and the model starts generating token by token, in the tab.

There is no hidden server in that sequence. You can disconnect the network after step 2 and the model keeps answering.

## What it costs

- **Download.** A 1B model is roughly 1 GB at 4-bit, which is what this page embeds. A 3B model is about 2.2 GB. A 7B model is around 4 GB and will not fit on many laptops.
- **Memory.** The model sits in GPU memory, alongside everything else the tab is doing. On a machine with 8 GB of shared memory, a 3B model is comfortable and a 7B one is not.
- **Speed.** On a laptop GPU, a 3B model generates a few tokens a second. That is readable, not fast. On a phone it is usually unusable.

None of these numbers are a bug. They are the reason browser LLMs are good for private, offline, small tasks and bad as a general chatbot replacement.

## What it is good for

- A private scratchpad: draft text that never leaves the machine.
- Classification, extraction and rewriting on documents the user would rather not upload.
- Offline demos where there is no network to rely on.
- Teaching: the whole pipeline is visible in a notebook, which is not true of a hosted API.

## The notebook

This runs a 1B model locally. Open the notebook, press Run, and it downloads about 0.7 GB of weights the first time; give it a minute, then it is cached and the next run is instant.

<div class="border rounded p-3 mb-3" style="max-width:620px">
  <div class="font-weight-bold mb-1">Run Llama 3.2 1B in the browser</div>
  <p class="mb-2">Loads a 1B parameter language model into a notebook and answers your prompt on the GPU, with nothing sent to a server.</p>
  <p class="mb-3 text-muted">Download: about 0.7 GB of weights the first time, then cached.</p>
  <a href="https://app.scribbler.live/sandbox.html#https://scribbler.live/notebooks/webllm-1b.jsnb" target="_blank" rel="noopener" style="display:inline-block;background:#fede02;color:#1a1a2e;padding:10px 18px;border-radius:6px;font-weight:600;text-decoration:none;">Open the notebook</a>
</div>

<p class="mt-2">This one loads Llama 3.2 1B, about 0.7 GB. <a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fscribbler.live%2Fnotebooks%2Fwebllm-1b.jsnb">Open it in the editor</a>, or try <a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2FWebLLM-Experiments.jsnb">the 3B notebook</a> if you have the memory for it.</p>

## Writing it yourself

The shape of the code is short. Load WebLLM, create an engine with a model id, then send messages:

```js
const { CreateMLCEngine } = await import("https://esm.run/@mlc-ai/web-llm");
const engine = await CreateMLCEngine("Llama-3.2-1B-Instruct-q4f32_1-MLC");
const reply = await engine.chat.completions.create({
  messages: [{ role: "user", content: "Explain a closure in one paragraph." }]
});
scrib.show(reply.choices[0].message.content);
```

`await` at the top level of a cell works, which is why that reads like ordinary code rather than a promise chain.

## When to use this and when not to

Use it when privacy, offline use or the absence of an API bill matter more than speed. Do not use it when the task needs a frontier model, when the user is on a phone, or when the first response has to arrive in under a second.

If you need a hosted model instead, the [OpenAI](/2025/08/08/Using-OpenAI-APIs-in-JanaScript.html) and [Gemini](/2024/11/29/Gemini-AI-Studio-API-in-Scribbler.html) articles cover calling them from the same notebook.

## Related

- [AI in the browser](/ai-in-browser.html), the map of what runs locally.
- [WebGPU examples](/webgpu-examples.html) for the GPU work underneath this.
- [ONNX Runtime Web examples](/onnx-runtime-web.html) if your model is already exported.
- [TensorFlow.js examples](/tensorflow-js-examples.html) for training rather than inference.

## Questions

**Which models can I run?** Anything WebLLM supports: Llama 3.2 in 1B and 3B, Phi, Gemma and a few others, in quantised builds. This page uses the 1B at about 0.7 GB; the 3B is about 2.2 GB.

**Is anything sent to a server?** The model download is a normal HTTPS fetch from a CDN. The prompts and answers never leave the tab.

**Why is the first run so slow?** It is downloading the weights. After that they are cached and the model loads from disk.

**Can I use my own fine-tune?** Yes, if you convert and quantise it to the format WebLLM expects. That is a separate pipeline, and not something to do in a notebook.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Which LLMs can I run in the browser?", "acceptedAnswer": {"@type": "Answer", "text": "The quantised models WebLLM supports, including Llama 3.2 in 1B and 3B, Phi and Gemma."}},
    {"@type": "Question", "name": "Is my prompt sent to a server?", "acceptedAnswer": {"@type": "Answer", "text": "No. The weights are downloaded once from a CDN; after that the prompt and the answer stay in the browser tab."}},
    {"@type": "Question", "name": "Why is the first run slow?", "acceptedAnswer": {"@type": "Answer", "text": "The model weights are being downloaded and cached. Later runs load them from the local cache."}}
  ]
}
</script>
