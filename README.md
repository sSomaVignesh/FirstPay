# FirstPay 💸
### AI-powered salary roadmap for first-time earners

> India produces 1.5 million engineering graduates every year.  
> Every single one of them has no idea what to do with their first salary.  
> FirstPay fixes that.

🔗 **[Live Demo](https://firstpay-2idejc9z3t7vveh2wxnyea.streamlit.app/)**

---

## The problem

When you get your first salary, generic advice fails you completely. The 50/30/20 rule 
was built for a US median income — it means nothing for a fresher earning ₹35,000 in 
Mumbai with a student loan. Budgeting apps track spending but never tell you what to do. 
Robo-advisors only care about investments, not rent or groceries or your travel goal.

**The result:** most young professionals spend reactively and save whatever is left — 
which is usually nothing. This single moment sets the trajectory of their entire 
financial life.

---

## The solution

FirstPay takes your salary, city, living situation, goals and obligations — and outputs 
a fully personalised, explainable financial roadmap in seconds.

Not just numbers. Reasons. A smart friend who knows finance, built specifically for 
young Indians.

---

## Features

- **Personalised allocation engine** — calibrated cost-of-living data across 8 Indian metros
- **Goal timeline estimator** — months to each financial goal with compounding
- **LLM explainability layer** — plain-English reasoning behind every number powered by Llama 3.1
- **What-if simulator** — see exactly how small spending changes affect your future
- **Clean fintech UI** — animated dashboard built for clarity and impact

---

## Demo

| Input your profile | Get your roadmap |
|---|---|
| Salary, city, living situation, goals | Allocation breakdown + goal timeline + AI explanation |

**Try it:** Enter ₹45,000 · Bengaluru · PG / shared room · Travel goal → hit Generate

---

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Allocation engine | Python — rule-based model with city cost weights |
| Goal estimator | Compound interest Monte Carlo |
| LLM explainability | Groq API — Llama 3.1 8B Instant |
| Deployment | Streamlit Cloud |

---

## Run locally

```bash
git clone https://github.com/YOUR_USERNAME/firstpay.git
cd firstpay
pip install -r requirements.txt
```

Create a `.env` file:
GROQ_API_KEY=your-key_here

Run:
```bash
streamlit run app.py
```

---

## Project structure

firstpay/
├── app.py                 # Streamlit UI
├── allocation_engine.py   # Core allocation + goal logic
├── explainer.py           # Groq LLM explainability layer
├── city_data.json         # Cost-of-living data for 8 Indian metros
├── requirements.txt
└── .env                   # API key (not committed)

---

## What I'd build next

- Bank API integration for real spending pattern analysis
- Nudge notifications when spending drifts from the plan
- Multilingual support for tier 2 city users
- Mutual fund recommendations matched to goal timelines

---

*FirstPay is for educational purposes only and does not constitute financial advice.*