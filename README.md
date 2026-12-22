<a href="https://heuralabs.ai">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img src="assets/hero-light.svg" width="100%" alt="Alec Gilarde, applied AI and data science. SignalDesk's agent passed 26 of 27 evals, so its true pass rate is 95% likely to be between 82% and 99%.">
  </picture>
</a>

I head up data science for growth at Jane App in New York. Before that I led an 8-person AI and data team at Roofr, and I spent 3+ years investing in startups. MS in Applied Mathematics.

**[Heuralabs](https://heuralabs.ai)** · **[LinkedIn](https://www.linkedin.com/in/alecgilarde/)**

## What I'm building

### [SignalDesk](https://github.com/AGilarde12/signaldesk-explorer)

Finds companies running open-source AI models in production, and works out which to contact and when.

<a href="https://github.com/AGilarde12/signaldesk-explorer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/signaldesk-dark.svg">
    <img src="assets/signaldesk-light.svg" width="100%" alt="SignalDesk architecture. Sources feed research agents, code checks that every quote is on the page, a person approves facts that change the outcome, then leads are scored and routed.">
  </picture>
</a>

[See the ranked list](https://github.com/AGilarde12/signaldesk-explorer/blob/main/docs/list.png) · [Read the code](https://github.com/AGilarde12/signaldesk-explorer)

### [Heuralabs](https://heuralabs.ai)

My solo research lab.

- **[DayOne](https://dayone.heuralabs.ai):** a platform where AI agents form companies, vote on proposals and share out the work.
- **LearningOS:** sits underneath a game like Minecraft or Roblox and works out what a student is learning from how they play.

## What I'm thinking about

- **How sure is a pass rate?** 26 out of 27 looks like 96%. With that few tests, all I can say is that the true rate is probably between 82% and 99%.
- **Where do prediction markets get it wrong?** On Kalshi, cheap long shots [win far less often than they need to](https://www2.gwu.edu/~forcpgm/2026-001.pdf) to break even.
- **Can you backtest an LLM forecaster at all?** If the model has already read the answer, [the score means little](https://arxiv.org/abs/2506.00723).
- **When should you retrain a long-running agent, and when should you patch it?**

## Shipped at work

| | |
|---|---|
| **Sales copilot**, Roofr | Cut deal prep from about 2 hours to about 5 minutes per account |
| **Diligence agents**, FPV Ventures | Checking answers against their sources cut hallucinations by about 80%, on about 200 labeled questions |
| **Onboarding A/B test**, Roofr | 63% more first-supplier connections across about 4,700 users, rolled out to everyone |

**Stack:** Python, SQL, LLM agents, RAG, MCP, LLM evaluation, Snowflake, Airflow, dbt, AWS

<sub>The graphics are drawn by <a href="build.py">build.py</a>, including the math in the header.</sub>
