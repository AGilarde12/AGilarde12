# Alec Gilarde

I head up data science for growth at **Jane App** in New York, leading projects across four developers, two analysts and a product manager, and working with teams across the business.

Before that I led an 8-person AI and data team at **Roofr**, and spent 3+ years investing in startups at **FPV Ventures** and **Bullpen Capital**. MS in Applied Mathematics.

[LinkedIn](https://www.linkedin.com/in/alecgilarde/) · [Heuralabs](https://heuralabs.ai)

## What I've led

**Roofr: AI and data, team of 8**
- Built a sales copilot that cut deal prep from ~2 hours to ~5 minutes per account.
- Saved ~$200K a year by building datasets in-house instead of buying them.
- Tested a new supplier onboarding flow on ~4,700 users. First connections rose 63%, and it shipped to everyone.

**FPV Ventures: AI for investing**
- Built agents that read data rooms and drafted investment memos, taking days of work down to minutes.
- Tested them on ~200 labeled questions. Hallucinations fell ~80%, and cost per memo fell ~60%.
- Built win/loss modeling that supported a $1.5M deployment that produced $500K in annual contract value and 8 enterprise design partnerships in 120 days.

## How I decide if AI can be trusted

- **Agents don't grade their own facts.** In SignalDesk, code checked 1,022 agent claims against their sources and confirmed 788. The rest were left out.
- **A pass rate needs a range.** SignalDesk's chat agent passed 27 of 31 tests. That looks like 87%, but with so few tests the true rate is probably between 71% and 95%.
- **Backtests can lie.** If a model has already read the answer, [its forecasting score means little](https://arxiv.org/abs/2506.00723).

## Still hands-on

**SignalDesk** finds companies running open AI models, and works out which to contact and when. [Code](https://github.com/AGilarde12/signaldesk-explorer)

<a href="https://github.com/AGilarde12/signaldesk-explorer">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/signaldesk-dark.svg">
  <img src="assets/signaldesk-light.svg" width="100%" alt="Which companies should an AI vendor call this week, and why? Example: Mira, a Telegram AI assistant, replaced its main model in 3 days, grew daily usage about 70% in a month, and used 528B tokens in a month on OpenRouter.">
</picture>
</a>

**Kalshi pricing study** tests 4,136 prediction markets against what really happened. [Code](https://github.com/AGilarde12/kalshi-calibration)

**Local models:** I run Gemma 4 and Qwen on a Mac Studio, fine-tune image models on an AMD GPU, and use Claude where a frontier model does the job better.
