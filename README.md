# SimuTrader

SimuTrader is a full-stack financial simulation platform that allows users to create custom ETF-style portfolios, apply rule-based stock filters, compare strategies over time, inspect individual tickers, and generate AI-assisted ETF suggestions.

The project is designed as a web application with a Python backend and a browser-based frontend. It uses real market and company data to simulate how user-defined portfolio strategies would behave historically.

## What This Project Does

SimuTrader helps a user:

- create custom ETF strategies using financial and ticker-based rules
- simulate portfolio performance using historical market data
- compare two strategies on the same timeline
- inspect company-level ticker information and price history
- generate AI-assisted ETF strategies based on candidate ranking logic

This makes the project useful as a financial analysis, backtesting, and educational exploration platform.

## Main Features

- User authentication with signup and login flows
- Custom ETF creation and rule management
- Historical ETF performance graphs
- ETF-to-ETF comparison
- Ticker search with company details and charting
- AI ETF generation
- Local persistence for accounts, ETF definitions, and cached results

## How It Works

The application is split into several core parts:

### 1. Frontend

The frontend is built with:

- `HTML`
- `JavaScript`
- `Materialize CSS`

It provides the user interface for:

- creating ETFs
- adding rules
- viewing performance graphs
- comparing portfolios
- searching stock tickers
- exploring AI ETF output

### 2. Backend

The backend is built with:

- `Python`
- `Flask`

It is responsible for:

- receiving API requests from the frontend
- validating ETF and rule input
- constructing portfolios from user-defined logic
- returning graph-ready data
- coordinating ticker, news, compare, and AI ETF endpoints

### 3. Market Data Layer

The project uses external financial data providers:

- `SimFin` for historical market and financial data
- `Finnhub` for company profile and related market information

These sources are used to retrieve:

- share price history
- company fundamentals
- industry and sector metadata
- ticker-related details

### 4. ETF Engine

The ETF engine is the core business-logic layer of the project.

It:

- reads the user’s rules
- filters the available stock universe
- builds a portfolio
- calculates holdings and value over time

This is the part that powers the Home and Compare pages.

### 5. AI ETF Engine

The AI ETF module creates a set of candidate strategies, evaluates them, and returns the best one according to its scoring flow.

This gives users a way to explore automatically generated ETF ideas instead of manually entering every rule.

## Typical User Flow

1. A user signs up or logs in.
2. The user creates a new ETF name.
3. The user adds rules such as ticker inclusion, exclusion, revenue filters, price filters, or earnings limits.
4. The backend constructs the ETF portfolio using those rules.
5. The application plots the ETF’s historical value over time.
6. The user can compare it with another ETF, inspect stock tickers, or request an AI-generated ETF.

## Project Structure

```text
Stock_PI/
├── apps/
│   ├── Backend/
│   │   ├── Backend.py
│   │   ├── ETF.py
│   │   ├── AiFactor.py
│   │   ├── apiCalls.py
│   │   ├── info.py
│   │   ├── local_db.py
│   │   └── simfin_bulk.py
│   └── client/
│       ├── static/
│       └── templates/
├── main.py
├── run_demo.py
├── requirements.txt
└── .env.example
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Yashwanth-S-K/Stock_PI.git
cd Stock_PI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create your environment file

Create a `.env` file in the project root and add:

```env
APIKEY=your_simfin_key
FINNHUBAPI=your_finnhub_key
```

You can copy from:

```text
.env.example
```

### 5. Run the application

```bash
python run_demo.py
```

Then open:

- Frontend: `http://127.0.0.1:8080`
- Backend: `http://127.0.0.1:6969`

## Why This Project Is Useful

This project is useful because it combines:

- financial strategy experimentation
- historical backtesting
- portfolio comparison
- rule-based investing
- AI-assisted strategy generation

It allows a user to explore how investment logic affects portfolio outcomes without placing real trades.

## Notes

- API keys are required for full market-data functionality.
- Local storage is used for project data and ETF definitions.
- Smaller ETF sizes are generally faster to evaluate than extremely large simulated amounts.

## Tech Stack

- `Python`
- `Flask`
- `JavaScript`
- `HTML/CSS`
- `Materialize CSS`
- `SimFin API / datasets`
- `Finnhub API`

## Author

Yashwanth S K
