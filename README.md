<p align="center">
  <img width="100%" src="assets/banner-aloha.jpg" alt="Aloha, I'm Wei Cheng Chao. Full stack engineer who finds the real cause, then fixes it carefully. A surfer rides a large blue wave." />
</p>

<p align="center">
  <a href="https://chaolin99.github.io/wei_portfolio/"><img height="38" src="assets/link-portfolio.svg" alt="Portfolio" /></a>
  &nbsp;
  <a href="https://chaolin99.github.io/wei_portfolio/stories.html"><img height="38" src="assets/link-stories.svg" alt="Stories from production" /></a>
  &nbsp;
  <a href="https://linkedin.com/in/wei-cheng-chao"><img height="38" src="assets/link-linkedin.svg" alt="LinkedIn" /></a>
</p>

## Aloha

**Full Stack Engineer · LLM agents & ML evaluation · M.S. CS @ BYU (April 2027)**

I studied computer science at **BYU–Hawaii** in Laie, on O'ahu, and I still carry the islands with me.

Now I'm an **M.S. Computer Science** student at **Brigham Young University** (graduating April 2027) and this year I've been a **Full Stack Engineer Intern at Pattern**, working on a TypeScript/PostgreSQL API, multi-tenant access control, and LLM agent tools over MCP. I like finding the real cause of a problem, then fixing it carefully so the people who depend on the system aren't hurt.

**Open to:** full-time new-grad Software Engineer, Full Stack Engineer, Machine Learning Engineer and AI Engineer roles starting mid-2027 · based in Provo, UT · open to relocation · [get in touch on LinkedIn](https://linkedin.com/in/wei-cheng-chao).

**Featured projects**
- **[Face Studio](https://chaolin99.github.io/face_reco/):** face recognition that runs entirely in your browser. I distilled the model to 24 MB; it scores 97.9% on LFW, and photos never leave the device.
- **[Candle Compass](https://chaolin99.github.io/market-forecasting-lab/):** stock odds for beginners, shown only if a model beats the base rate on unseen data. Mine didn't, so the site says so.

## Reading the water

How I work, in four habits. The stories below show each one in practice.

<table>
  <tr>
    <td width="50%" valign="top">
      <b>01 · Look at the data first</b><br />
      Make the system tell me what's wrong before I change anything.
    </td>
    <td width="50%" valign="top">
      <b>02 · Roll out in small steps</b><br />
      Ship in pieces I can check, so a mistake stays small.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>03 · Fix it where it lives</b><br />
      Even when that's in another team's code.
    </td>
    <td width="50%" valign="top">
      <b>04 · Say when I'm wrong</b><br />
      Own it, clean it up, and change direction.
    </td>
  </tr>
</table>

## Waves I've ridden

Results from production, and the story behind each one.

| Result | What happened |
| :--- | :--- |
| **85% → 0** failed actions | [Thousands of failures with no explanation](https://chaolin99.github.io/wei_portfolio/stories.html#failures): my first PR fixed nothing. It made the errors record their real cause, and the fix after that was small. |
| **83% smaller** live table | [A big table that was mostly never read](https://chaolin99.github.io/wei_portfolio/stories.html#table): about 93% of rows were never read, so I stopped writing them and hash-partitioned the rest. |
| **100%** of sign-in errors fixed | [One error message, three different bugs, three teams](https://chaolin99.github.io/wei_portfolio/stories.html#three-bugs): found by grouping gateway logs by response size. |
| **100%** of deploys run the test gate | [A test suite that always passed](https://chaolin99.github.io/wei_portfolio/stories.html#tests): real runs take over a minute. The passing ones took a few seconds. |
| **My bug** duplicate jobs | [When the bug was mine](https://chaolin99.github.io/wei_portfolio/stories.html#my-bug): I traced it, cleaned it up, and now test for bursts. |

## Research

How large language models behave across cultures, in BYU's Social Technology & Privacy Lab. Co-author of a peer-reviewed scoping review in [*JAMIA Open* (2025)](https://academic.oup.com/jamiaopen/article/8/4/ooaf025/8206323).

## Projects

Each one links to the live demo and to the evidence behind its numbers.

| Project | What it does | Evidence |
| :--- | :--- | :--- |
| [**Face Studio**](https://chaolin99.github.io/face_reco/) | Face recognition that runs entirely in the browser, so photos never leave the device. I distilled an IResNet-50 into a 24 MB IResNet-18 that scores 97.9% on LFW (teacher: 98.5%), with 2 false accepts in 2,983 pairs at the shipped threshold. Trained on Slurm GPUs, shipped as INT8 ONNX in React/TypeScript, with 6 CI workflows. | [Code](https://github.com/CHAOLIN99/face_reco) · [LFW evaluation](https://github.com/CHAOLIN99/face_reco/blob/main/docs/evaluation/students-2026-12.md) |
| [**Candle Compass**](https://chaolin99.github.io/market-forecasting-lab/) | Stock odds for people new to investing, shown only if a model beats the base rate on unseen data. The current model doesn't (test AUC 0.47), so the site says so and shows the base rate. FastAPI + TypeScript, 500 US stocks and ETFs. | [Code](https://github.com/CHAOLIN99/market-forecasting-lab) · [Gate report](https://github.com/CHAOLIN99/market-forecasting-lab/blob/main/saved_models/kline/report.md) |
| [**Cross-Cultural Norm-Violation Probe**](https://github.com/CHAOLIN99/cross-cultural-norm-violation-probe) | A probe on GPT-2 embeddings that predicts a GPT model's cross-cultural violation judgements: 0.96 accuracy once the speakers' demographics are in the text, against 0.84 for a template lookup. It does not carry over to unseen scenarios, and the README says why. | [Results](https://github.com/CHAOLIN99/cross-cultural-norm-violation-probe#results-mlp-probe-on-gpt-2-embeddings) |
| [**Lantern Floating Hawaiʻi**](https://chaolin99.github.io/lantern-floating-hawaii/) | A sunset ocean with 200 floating paper lanterns, modeled on the Memorial Day ceremony at Ala Moana Beach. C++17 / OpenGL 4.1 compiled to WebAssembly: Gerstner waves, particle fire and smoke, GPU ripples and HDR bloom, built without image textures. | [Code](https://github.com/CHAOLIN99/lantern-floating-hawaii) · [Report](https://github.com/CHAOLIN99/lantern-floating-hawaii/blob/main/docs/report.md) |
| [**Chernoff Faces**](https://chaolin99.github.io/chernoff-faces/) | A browser game about Chernoff faces, a 1973 way to draw each data point as a cartoon face. Spot the odd face, match a face to its data, then turn a spending CSV into a crowd of faces. At the end it shows which facial features you noticed, the method's classic weakness. React + TypeScript; files never leave the browser. | [Code](https://github.com/CHAOLIN99/chernoff-faces) · [How it works](https://github.com/CHAOLIN99/chernoff-faces#how-it-works) |
| [**Why Hike?**](https://chaolin99.github.io/why-hike-game/) | A calm 2D hiking game for winding down before bed. Climb eight of the world's famous mountains, from Mount Fuji to Everest, on their real routes and at their real heights; nothing can make you fail. After 15 minutes the game dims, slows and guides you toward sleep. Phaser 3 + TypeScript, playable by keyboard or touch. | [Code](https://github.com/CHAOLIN99/why-hike-game) · [Game design doc](https://github.com/CHAOLIN99/why-hike-game/blob/main/docs/GDD.md) |

## Toolkit

<table>
  <tr><td><b>Core</b></td><td><b>TypeScript · PostgreSQL · Python · PyTorch · LLM agents over MCP</b></td></tr>
  <tr><td><b>Languages</b></td><td>Python · TypeScript/JavaScript · SQL · Swift · Kotlin</td></tr>
  <tr><td><b>AI &amp; ML</b></td><td>LLM agents over MCP · LLM evaluation · model evaluation &amp; calibration · computer vision · knowledge distillation · ONNX · PyTorch · prompt engineering</td></tr>
  <tr><td><b>Web &amp; APIs</b></td><td>React · Next.js · FastAPI · Flask · REST/GraphQL APIs</td></tr>
  <tr><td><b>Cloud &amp; infra</b></td><td>AWS · Docker · Terraform · PostgreSQL · CI/CD · Datadog · Slurm (multi-GPU training) · Git</td></tr>
  <tr><td><b>AI dev tools</b></td><td>Claude Code · Cursor</td></tr>
</table>

## Tide chart

My contributions for the last year, drawn as an ocean. Each column is a week; a swell rolls across them and a surfer rides the crest.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/CHAOLIN99/CHAOLIN99/output/ocean-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/CHAOLIN99/CHAOLIN99/output/ocean-light.svg" />
    <img alt="Wei's contributions for the last year, drawn as an ocean swell with a surfer riding the crest" src="https://raw.githubusercontent.com/CHAOLIN99/CHAOLIN99/output/ocean-light.svg" />
  </picture>
</p>

<p align="center">
  <img width="100%" src="assets/footer-swell.svg" alt="Ocean swells. Mahalo for stopping by." />
</p>

<!-- License: scripts/ is MIT (see LICENSE). Text and images are © Wei Cheng Chao, all rights reserved. -->
