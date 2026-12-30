# Alec Gilarde

I head up data science for growth at **Jane App** in New York, leading projects across four developers, two analysts and a product manager, and working with teams across the business.

Before that I led an 8-person AI and data team at **Roofr**, and spent 2+ years investing in startups at **FPV Ventures** and **Bullpen Capital**. Earlier I worked in banking, as **Northeast Bank**'s first innovation hire and as a data scientist at **Santander**. MS in Applied Mathematics.

[LinkedIn](https://www.linkedin.com/in/alecgilarde/) · [Heuralabs](https://heuralabs.ai)

## What I've led

**Jane App: data science for growth**
- Designed an agentic experimentation system: Claude helps design A/B tests, and agents handle the follow-up analysis.
- Architected the data layer that lets people and AI agents query product behavior.

**Roofr: AI and data, team of 8**
- Built a sales copilot that cut deal prep from ~2 hours to ~5 minutes per account.
- Saved ~$200K a year by building datasets in-house instead of buying them.
- Tested a new supplier onboarding flow on ~4,700 users. First connections rose 63%, and it shipped to everyone.

**FPV Ventures: investing, and the AI behind it**
- Led 4 deals and supported 5 more, from sourcing through diligence to term sheet.
- Used agents to review hundreds of companies, and worked 20 to 30 of them end to end.
- Built agents that read data rooms and drafted investment memos, taking days of work down to minutes.
- Tested them on ~200 labeled questions. Hallucinations fell ~80%, and cost per memo fell ~60%.
- Built win/loss modeling that supported a $1.5M deployment, which produced $500K in annual contract value and 8 enterprise design partnerships in 120 days.

**Bullpen Capital: investing**
- Worked 20+ deals end to end.
- Reviewed thousands of companies, sourced through agents and relationships.

**Northeast Bank: Manager, Analytics & Innovation**
- Built the bank's first automation system and used it to overhaul how it handled Paycheck Protection Program loans.
- It took in $2B in loans and drove $20M in quarterly cash flow, competing nationally with firms 10x the bank's size.

## How I decide if AI can be trusted

- **Agents don't grade their own facts.** In SignalDesk, code checked 1,022 agent claims against their sources and confirmed 788. The rest were left out.
- **A pass rate needs a range.** SignalDesk's chat agent passed 27 of 31 tests. That looks like 87%, but with so few tests the true rate is probably between 71% and 95%.
- **Backtests can lie.** If a model has already read the answer, [its forecasting score means little](https://arxiv.org/abs/2506.00723).

## Still hands-on

**SignalDesk** finds companies running open AI models, and works out which to contact and when. [Code](https://github.com/AGilarde12/signaldesk-explorer)

<a href="https://github.com/AGilarde12/signaldesk-explorer">
<img src="assets/signaldesk.png" width="100%" alt="SignalDesk home screen: a ranked list of companies running open AI models, with each one's score, why it scored, who to contact and which team it goes to.">
</a>

| Which models each company uses | Why it scored |
|---|---|
| <img src="assets/usage.png" alt="Mira's daily tokens by AI model, showing it switch to a new model in late October"> | <img src="assets/fit.png" alt="Why Mira scored 92 out of 100 for fit, with evidence for each point"> |
| **Who is worth calling** | **An agent that answers with charts** |
| <img src="assets/field.png" alt="Companies plotted by fit and intent, with the sales cut shaded"> | <img src="assets/chat.png" alt="The chat agent answering whether the top spot depends on the scoring weights"> |

**Kalshi pricing study** tests 4,136 prediction markets against what really happened. [Code](https://github.com/AGilarde12/kalshi-calibration)

**Local models:** I run Gemma 4 and Qwen on a Mac Studio, fine-tune image models on an AMD GPU, and use Claude where a frontier model does the job better.
