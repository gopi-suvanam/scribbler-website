---
title: ONNX Runtime Web examples
description: "Run ONNX models in the browser with ONNX Runtime Web, on WebGPU, WebNN or WASM. For models you trained or exported elsewhere and want to run in a page."
layout: page
permalink: /onnx-runtime-web.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler runs ONNX Runtime Web notebooks in the browser, executing ONNX models on WebGPU, WebNN or WASM with no server."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> ONNX Runtime Web runs a model you exported from PyTorch or scikit-learn, in the page, on whichever backend the browser has: WebGPU, WebNN or WASM. It is the shortest path from a model you already have to something a web page can run. <a href="https://app.scribbler.live/">Open a notebook</a>.
</div>

## Why ONNX rather than a JavaScript framework

If the model already exists in Python, retraining it in TensorFlow.js is wasted work. Export it to ONNX, load it in the page, and the browser becomes a deployment target rather than a rewrite.

That is the whole argument. The model stays in the framework it was built in, and the web page gets a runtime that speaks the same file format.

## Three backends, one file

- **WebGPU** executes the graph on the GPU. Fastest where it is supported, and what to use for anything convolutional.
- **WebNN** targets the platform's own neural network API, which can reach NPUs on some hardware. Availability is narrower.
- **WASM** runs on the CPU with SIMD. Slowest, and the one that always works.

Choosing is a line of configuration, not a different build, which is why ONNX is a reasonable default when you do not know what your users are on.

## A model, loaded and run here

The notebook turns sentences into vectors you can compare, small enough to load in seconds on a phone. It opens in its own page. If you want the large version, <a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2Fonnx-llm.jsnb">the 1B ONNX language model is in the editor</a>, at about 1.2 GB of weights.

<div class="border rounded p-3 mb-3" style="max-width:620px">
  <div class="font-weight-bold mb-1">ONNX embedding model in the browser</div>
  <p class="mb-2">Turns sentences into vectors with all-MiniLM-L6-v2 through ONNX Runtime Web, then compares them.</p>
  <p class="mb-3 text-muted">Download: about 23 MB of weights the first time, then cached.</p>
  <a href="https://app.scribbler.live/sandbox.html#https://scribbler.live/notebooks/onnx-embedding.jsnb" target="_blank" rel="noopener" style="display:inline-block;background:#fede02;color:#1a1a2e;padding:10px 18px;border-radius:6px;font-weight:600;text-decoration:none;">Open the notebook</a>
</div>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fscribbler.live%2Fnotebooks%2Fonnx-embedding.jsnb">Open the embedding notebook in the editor</a>, or read <a href="/examples/onnx-experiments/">the ONNX example page</a>.</p>

## Exporting a model to ONNX

The export happens in Python, once:

```python
torch.onnx.export(model, dummy_input, "model.onnx", opset_version=17)
```

Then in the notebook: load `onnxruntime-web`, create a session with the backend you want, and feed it a tensor of the right shape. The shape is the part that goes wrong; check the model's input signature before blaming the runtime.

## When ONNX Runtime Web is the right choice

Use it when the model exists outside JavaScript, when you want one artefact that runs on several backends, or when you are deploying a model to a page and want the smallest runtime.

It is the wrong choice when you want to train in the page (that is TensorFlow.js) or when the model is a large language model that WebLLM already handles well.

## Related

- [AI in the browser: the wider map](/ai-in-browser.html)
- [Run a language model in the browser, without ONNX](/run-llm-in-browser.html)
- [TensorFlow.js, if you are training rather than deploying](/tensorflow-js-examples.html)
- [Example: a trained model running in a notebook](/examples/tensorflow-ml-example/)
- [Docs: how a notebook runs code in the page](/docs/)

## Questions

**Can I run any ONNX model in the browser?** Only if it fits in memory and its operators are implemented by the runtime. Check the operator coverage before you promise it works.

**Which backend should I pick?** WebGPU for speed, WASM for reliability. Detect and fall back rather than assuming.

**Do I need to convert my model?** If it is not already ONNX, yes. PyTorch and scikit-learn both have exporters.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Can any ONNX model run in a browser?", "acceptedAnswer": {"@type": "Answer", "text": "Only models that fit in browser memory and whose operators the runtime implements. Check operator coverage before relying on one."}},
    {"@type": "Question", "name": "Which ONNX Runtime Web backend should I use?", "acceptedAnswer": {"@type": "Answer", "text": "WebGPU where it is available for speed, WASM as the reliable fallback. Detect support and fall back rather than assuming."}},
    {"@type": "Question", "name": "How do I get my model into ONNX?", "acceptedAnswer": {"@type": "Answer", "text": "Export it once in Python. PyTorch has torch.onnx.export and scikit-learn models can be converted with skl2onnx."}}
  ]
}
</script>
