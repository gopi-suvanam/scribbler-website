---
title: "Black-Scholes Option Pricing"
description: "Black-Scholes Example This notebook implements Black-Scholes formula in JavaScript including calculation of Greeks. The Black-Scholes model, also known as the..."
layout: example
category: "Finance"
category_slug: "finance"
notebook: "https://examples.scribbler.live/Finance/Black-Scholes.jsnb"
embed: "https://app.scribbler.live/sandbox.html?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FFinance%2FBlack-Scholes.jsnb"
open_url: "https://app.scribbler.live/?jsnb=https%3A%2F%2Fexamples.scribbler.live%2FFinance%2FBlack-Scholes.jsnb"
source_site: "examples.scribbler.live"
source_path: "Finance/Black-Scholes.jsnb"
last_modified_at: 2026-03-25
related:
- amm-simulation
- black-scholes-simulation
- financial-computations
headings: []
crumbs:
- name: Examples
  url: /examples/
- name: "Finance"
  url: /examples/#finance
---

Black-Scholes Example This notebook implements Black-Scholes formula in JavaScript including calculation of Greeks. The Black-Scholes model, also known as the Black-Scholes-Merton model, is a mathematical model used to calculate the theoretical price of options. It was developed by economists Fischer Black and Myron Scholes in collaboration with mathematician Robert C. Merton in 1973. The Black-Scholes model is widely used in finance to estimate the fair value of options, specifically European-style options. It assumes that the price of the underlying asset follows geometric Brownian motion and that markets are efficient and free of arbitrage opportunities. The model provides a formula to calculate the theoretical price of a call or put option. The Black-Scholes formula for calculating the price of a European call option is as follows: C = S * N(d1) - X * e^(-r * T) * N(d2) Where: C represents the price of the call option. S is the current price of the underlying asset. N is cummulative normal distribution function X is the strike price of the option. r is the risk-free interest rate. T is the time to expiration of the option. The Black-Scholes formula for a European put option is similar but with some adjustments. The Black-Scholes model assumes certain simplifying assumptions, such as constant volatility, risk-free interest rate, no transaction costs, and continuous trading, among others. While these assumptions may not hold in real-world scenarios, the Black-Scholes model provides a valuable framework for pricing options and understanding their sensitivity to various factors like the underlying asset price, strike price, time to expiration, volatility, and interest rates.
