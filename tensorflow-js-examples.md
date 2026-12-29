---
title: TensorFlow.js examples
description: "Train and run neural networks in the browser with TensorFlow.js: small models, real data, the model saved as a file. Runnable notebooks with the code in the page."
layout: page
permalink: /tensorflow-js-examples.html
show_in_menu: false
schema: SoftwareApplication
schema_description: "Scribbler runs TensorFlow.js notebooks in the browser: define a model, train it on data in the page, predict and save the weights."
last_modified_at: 2026-12-29
---

<div class="border rounded p-3 mb-4">
<strong>Short version.</strong> TensorFlow.js trains and runs models in the page. Small networks train in seconds, the weights stay in the tab, and the model is a file you can download. <a href="https://app.scribbler.live/">Open a notebook</a>.
</div>

## What it is good at

TensorFlow.js is the training option in the browser. The models are small, the datasets are small, and that is the point: a network you can train in a cell while you read it is a network you can understand.

Typical work: a classifier over a few thousand rows, a regression on a CSV, a small image model, a gesture or pose model on the webcam. Not a language model; for that, see the WebLLM page.

## The loop, in four cells

1. Build the data as tensors. `tf.tensor2d(rows)` from an array, or parse a CSV in a cell above.
2. Define the model: `tf.sequential()` with a couple of dense layers is enough for tabular data.
3. Compile and fit: an optimizer, a loss, and a number of epochs. Watch the loss fall in the output.
4. Predict, then save: `await model.save("downloads://my-model")` writes the weights out.

Every step prints something, which is what makes a notebook better than a script for this.

## A model training in this page

The notebook below trains a small network on data generated in the page. Run the cells in order; the loss is printed as it fits.

<iframe id="sandbox" title="TensorFlow.js notebook" src="https://app.scribbler.live/sandbox.html#https://examples.scribbler.live/AI-DataScience/Tensorflow-ML-Example.jsnb" style="width:100%;height:560px;border:1px solid #dee2e6;border-radius:6px;" loading="lazy"></iframe>

<p class="mt-2"><a href="https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FAI-DataScience%2FTensorflow-ML-Example.jsnb">Open it in the editor</a> or see <a href="/examples/tensorflow-ml-example/">the example page</a>.</p>

## When to train in the browser

It fits when the data is small and the point is to see the training happen, when the data cannot leave the machine, or when you want a model that ships with the page and needs no inference server.

It does not fit when you need a large model, a long training run, or reproducibility across machines. Training on a user's GPU means training on whatever they have, and two users will not get the same result in the same time.

## Related

- [AI in the browser: the wider map](/ai-in-browser.html)
- [ONNX Runtime Web, for deploying a model you trained elsewhere](/onnx-runtime-web.html)
- [Run a language model in the browser](/run-llm-in-browser.html)
- [Example: a TensorFlow.js model in a notebook](/examples/tensorflow-ml-example/)
- [Example: a pretrained model loaded in the page](/examples/tensorflow-pretrained/)

## Questions

**Can I train a large model with TensorFlow.js?** Not in a browser tab. Training here is for small networks over small datasets.

**Where do the trained weights go?** Wherever you save them: a download, browser storage, or a push to GitHub.

**Does it need WebGPU?** No. It runs on WebGL and WASM too; WebGPU is faster where it is available.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "Can TensorFlow.js train large models in a browser?", "acceptedAnswer": {"@type": "Answer", "text": "No. Browser training is for small networks over small datasets; large training runs belong on a server or a workstation."}},
    {"@type": "Question", "name": "Where are the trained weights saved?", "acceptedAnswer": {"@type": "Answer", "text": "Wherever you put them: a download, the browser's storage, or a repository you push to."}},
    {"@type": "Question", "name": "Does TensorFlow.js need WebGPU?", "acceptedAnswer": {"@type": "Answer", "text": "No. It runs on WebGL and WASM as well, and uses WebGPU where the browser supports it."}}
  ]
}
</script>
