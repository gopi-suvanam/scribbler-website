---
title: WebGPU examples
description: "What a browser can do with WebGPU now: run a language model, generate an image, compute on the GPU. Real examples that run in the page, with the cost of each stated."
layout: page
permalink: /webgpu-examples.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler runs WebGPU examples in the browser, from Stable Diffusion image generation to language models and GPU compute, in runnable notebooks."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> WebGPU gives a web page real access to the graphics card, for compute as well as drawing. That is what made models in the browser practical. Below is a working example, plus what each kind of WebGPU workload costs. <a href="https://app.scribbler.live/">Open a notebook</a>.
</div>

## What WebGPU changed

WebGL was built for drawing triangles. You could compute with it by pretending your data was a texture, which is why the early browser ML demos were slow and strange. WebGPU exposes compute shaders properly, with storage buffers, workgroups and a real memory model.

For a notebook that means three things are now ordinary:

- **Matrix maths on the GPU**, which is what every neural network is.
- **Image work at texture speed**: filters, diffusion, upscaling.
- **Parallel computation** on arrays that are large enough to be worth the transfer.

## What each workload actually costs

| Workload | What it needs | Rough time on a laptop |
| --- | --- | --- |
| A quantised 1B language model | about 1 GB download, 2 GB of GPU memory | a few tokens a second |
| Stable Diffusion, 512px | about 2 GB download, 4 GB of GPU memory | 10 to 40 seconds an image |
| A small trained network | kilobytes | milliseconds |
| Array computation | nothing but the data | milliseconds to seconds, by size |

The first two are the ones that surprise people. They work, and they are not fast.

## A compute shader, running here

This one has nothing to download. It asks for a GPU device, runs a WGSL compute shader over an array and reads the result back, which is the same shape as the kernels under a neural network minus the weights. If you want the image-generation version instead, <a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2FWeb-SD-Testing.jsnb">open the Stable Diffusion notebook in the editor</a>; that one downloads a couple of gigabytes of weights before it draws anything.

<div class="border rounded p-3 mb-3" style="max-width:620px">
  <div class="font-weight-bold mb-1">WebGPU compute, no model</div>
  <p class="mb-2">Squares an array on the GPU with a WGSL compute shader, the same shape as the kernels under a neural network minus the weights.</p>
  <p class="mb-3 text-muted">Download: nothing. There are no weights to fetch.</p>
  <a href="https://app.scribbler.live/sandbox.html#https://scribbler.live/notebooks/webgpu-compute.jsnb" target="_blank" rel="noopener" style="display:inline-block;background:#fede02;color:#1a1a2e;padding:10px 18px;border-radius:6px;font-weight:600;text-decoration:none;">Open the notebook</a>
</div>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fscribbler.live%2Fnotebooks%2Fwebgpu-compute.jsnb">Open the compute notebook in the editor</a>, or see <a href="/examples/#ai-and-data-science">all AI examples</a>.</p>

## When WebGPU is the right choice

Use it when the work is parallel, the data is already in the page, and the alternative is a round trip to a server. Skip it when the computation is small: moving data to the GPU costs more than the calculation saves, and a plain loop in a cell will beat a badly sized workgroup every time.

Check for support before you rely on it. `navigator.gpu` is present in Chrome and Edge, and in recent Safari and Firefox. A page that assumes it will fail silently on the rest.

## Related

- [AI in the browser: the wider map](/ai-in-browser.html)
- [Run a language model in the browser](/run-llm-in-browser.html)
- [ONNX Runtime Web, which uses WebGPU as one backend](/onnx-runtime-web.html)
- [TensorFlow.js examples, training in the page](/tensorflow-js-examples.html)
- [Example: a WebLLM notebook that uses these kernels](/examples/webllm-experiments/)

## Questions

**Is WebGPU faster than WebGL for compute?** Yes, substantially, because it has compute shaders and real storage buffers rather than a texture workaround.

**Which browsers support it?** Chrome and Edge ship it. Safari and Firefox have it in current releases. Older browsers fall back to WebGL or WASM.

**Can I run Stable Diffusion on a phone?** Not usefully. The memory is not there, and the heat is real.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Is WebGPU faster than WebGL for computation?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. WebGPU has compute shaders and storage buffers, where WebGL made you encode data as textures."}},
    {"@type": "Question", "name": "Which browsers support WebGPU?", "acceptedAnswer": {"@type": "Answer", "text": "Chrome and Edge ship it, and Safari and Firefox support it in current releases. Older browsers fall back to WebGL or WASM."}},
    {"@type": "Question", "name": "Can Stable Diffusion run in a browser?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, on a laptop GPU with about 4 GB of graphics memory. It takes tens of seconds per image and is not practical on a phone."}}
  ]
}
</script>
