# FinPilot AI – Mutual Fund Planner

An AI-assisted mutual fund planning application developed using Python, LangChain and Streamlit.

## Overview

FinPilot AI is designed to help users organize their financial information and explore a structured mutual fund investment plan based on their financial profile.

The application prioritizes emergency fund planning before allocating the remaining surplus towards investments.

## Key Features

- Financial profile input and assessment.
- Emergency fund calculation based on six months of essential expenses.
- Emergency fund allocation between bank/sweep-in FD and liquid mutual funds.
- Adjustable allocation preferences.
- Mutual fund planning using selected fund categories.
- AI-assisted workflow using LangChain.

## Technologies Used

- Python
- LangChain
- Streamlit
- Gemini API (where configured)
- Pandas

## Project Workflow

1. User enters financial details.
2. The application evaluates income, expenses and available savings.
3. Emergency fund requirements are calculated.
4. The remaining investment amount is determined.
5. A mutual fund allocation plan is generated.

## Installation and Setup

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd FinPilot-AI-Mutual-Fund-Planner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables in a local `.env` file if required.

Run the application:

```bash
streamlit run app.py
```

## Project Scope

This is an academic project and a simulated financial planning application. It does not execute real investments or financial transactions.

## Future Improvements

- Enhanced fund analysis.
- Improved financial recommendations.
- More comprehensive risk assessment.
- Additional AI-assisted planning capabilities.

## Author

Dhruva Ramesh Ghodke

GitHub: https://github.com/Dhruva-75
