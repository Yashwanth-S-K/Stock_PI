# SimuTrader Presentation Notes

These notes are based on the original deck at `D:\23bce1176.pptx`. They are written as short speaker notes so you can present naturally without reading word for word.

## Slide 1: Title

Suggested speaking notes:

"Good morning everyone, my name is Yashwanth S K, and today I will be presenting my project, SimuTrader. SimuTrader is a financial simulation platform designed to help users create, test, and compare algorithmic investment strategies in a risk-free environment."

Transition:

"I will begin with a quick overview of what the project does and then move into its architecture and modules."

## Slide 2: Contents

Suggested speaking notes:

"This is the structure of my presentation. I will first explain the abstract and the motivation behind the project, then briefly discuss the background and literature survey, after that I will focus on the system modules, and finally I will conclude with the advantages and limitations of the system."

Transition:

"Let me start with the abstract and the core idea behind SimuTrader."

## Slide 3: Abstract Part 1

Suggested speaking notes:

"SimuTrader is a risk-free financial simulation platform for algorithmic trading. The main idea is that users can create what I call mini-ETFs by defining custom rules instead of directly writing code. For example, a user can exclude a sector, select companies based on market cap, or filter stocks using financial conditions."

"This makes the platform accessible to users who want to experiment with strategy design, but may not have strong programming skills."

Transition:

"Beyond rule-based ETF creation, the project also includes an AI-based optimization component."

## Slide 4: Abstract Part 2

Suggested speaking notes:

"The AI component uses a Genetic Algorithm. This algorithm evolves trading rules over time using concepts inspired by natural selection, such as mutation and crossover. The goal is to generate and refine strategies that align strongly with a chosen market benchmark."

"The outcome is a sandbox where users can test financial ideas, inspect portfolio composition, and visualize how a strategy would have performed using historical data."

Transition:

"That leads into the real-world motivation for the project."

## Slide 5: Brief Introduction

Suggested speaking notes:

"The motivation behind SimuTrader is that many retail investors do not have easy access to serious backtesting tools. Professional platforms can be expensive, and many advanced tools require programming knowledge in languages such as Python or R."

"So there is a gap between ordinary investors and the tools needed to rigorously test investment logic."

Transition:

"SimuTrader was designed as a practical solution to that gap."

## Slide 6: Solution

Suggested speaking notes:

"SimuTrader provides a graphical user interface where users can define trading logic without writing code. This means a user can build an ETF strategy visually through forms and rule selections."

"In that sense, the platform sits between passive investing and active algorithmic trading. It keeps the simplicity of ETFs, but introduces the customization of algorithmic rules."

Transition:

"From that solution, we can define the main objectives of the system."

## Slide 7: Key Objectives

Suggested speaking notes:

"The project has three key objectives. First, simulation: allowing users to create portfolios using historical market data. Second, optimization: allowing the system to refine strategies automatically using evolutionary computation. Third, analysis: giving users visual feedback through graphs and performance comparisons."

"Together, these objectives make the platform not just a portfolio builder, but also a strategy evaluation tool."

Transition:

"The next few slides cover the literature survey and conceptual background."

## Slides 8 to 10: Literature Survey

Suggested speaking notes:

"These slides summarize the literature survey and the systems or ideas that influenced the project. The main takeaway from this section is that existing financial analysis tools generally fall into two categories: either they are powerful but expensive, or they are flexible but require technical expertise."

"My project draws from algorithmic trading concepts, ETF portfolio construction, and evolutionary optimization methods. The literature survey helped justify why a GUI-based simulation platform with AI-assisted strategy generation is useful."

"So rather than replacing existing platforms, SimuTrader tries to make similar ideas more accessible for educational use and experimentation."

Transition:

"With that context in place, I will now move to the most important part of the presentation, which is the system modules."

## Slide 11: Proposed Methodology - Genetic Algorithm

Suggested speaking notes:

"Before discussing the software modules, it is useful to understand the methodology behind the AI part of the system. The Genetic Algorithm starts by generating an initial population of random mini-ETFs with random rules."

"Each ETF is then evaluated using a fitness function. In this project, the main fitness idea is based on how well the ETF's performance correlates with a benchmark, measured using R-squared."

"After that, the better-performing ETFs are selected as parents. Their rules are combined using crossover, and then slight random changes are introduced through mutation. This process is repeated to search for improved strategies."

"This methodology is important because it powers the AI ETF feature in the system."

Transition:

"Now I will explain how this idea is implemented through the main software modules."

## Slide 12: System Modules - User Interface

Suggested speaking notes:

"The first module is the User Interface, which is the frontend of the application. It is built using HTML, JavaScript, and Materialize CSS."

"This module is responsible for everything the user directly interacts with. That includes logging in, creating ETFs, adding rules, viewing ticker information, comparing portfolios, and interacting with the AI ETF page."

"Its main role is presentation and interaction. It captures user inputs and sends them to the backend through HTTP requests. It also receives processed data from the backend and displays that data as graphs, cards, and tables."

"So in simple terms, the frontend handles user experience, but it does not perform the core financial calculations itself."

Transition:

"Once the frontend sends a request, the next module takes control."

## Slide 13: System Modules - Backend Controller

Suggested speaking notes:

"The second module is the Backend Controller, implemented in Python using Flask. This acts as the central coordinator of the whole application."

"Its role is to receive API requests from the frontend, validate and process user inputs, call the required business logic, and then return results back to the frontend. For example, routes such as `/createName`, `/AI`, and `/compare` belong to this backend layer."

"This module also handles user session flow and acts as the bridge between the interface, the data layer, and the AI logic. So if the frontend is the visible part of the application, the backend controller is the traffic manager that routes every operation to the correct component."

Transition:

"The backend then relies on a dedicated module to obtain financial data."

## Slide 14: System Modules - Data Acquisition Module

Suggested speaking notes:

"The third module is the Data Acquisition Module. This is responsible for bringing financial data into the system."

"It integrates API calls and data-loading logic using services such as SimFin and Finnhub. Through this module, the system can retrieve stock price history, company fundamentals, and sector or industry information."

"This module is very important because the quality of the ETF simulation depends directly on the quality of the underlying market data. Without this module, the platform would not be able to build portfolios, fetch ticker information, or evaluate strategy performance."

"So this module can be thought of as the data provider layer of the platform."

Transition:

"Once the data is available, the AI engine can use it to generate and optimize strategies."

## Slide 15: System Modules - AI Engine

Suggested speaking notes:

"The fourth module is the AI Engine. This is the part of the system that implements the Genetic Algorithm in Python."

"Its responsibilities include creating an initial population of ETF candidates, applying mutation and crossover, calculating fitness values, and selecting the better-performing candidates across iterations."

"This module is what makes the project more than a standard ETF builder. Instead of only allowing manual rule entry, it introduces automated strategy discovery. In other words, it helps the system search for combinations of rules that a human user may not think of immediately."

"So the AI engine adds intelligence and optimization to the platform."

Transition:

"All of these operations need persistent storage, which is handled by the database module."

## Slide 16: System Modules - Database

Suggested speaking notes:

"The fifth module is the Database. In the original system design, this was described as MySQL hosted on AWS RDS, and its purpose was to store user records, ETF definitions, and AI-related outputs."

"Conceptually, the database module is responsible for persistence. It keeps user profiles, ETF names, user-created rules, and saved results so that the application can load them again later."

"This module ensures that the platform is not just performing temporary calculations in memory. It gives continuity to the user's work by storing strategies and related information for future sessions."

Transition:

"So to summarize the architecture, the frontend captures user actions, the backend processes them, the data module supplies financial information, the AI engine performs optimization, and the database stores the results."

## Slide 17: Pros and Advantages

Suggested speaking notes:

"One major advantage of SimuTrader is that it reduces financial risk because users can experiment in a simulated environment before investing real money."

"Another advantage is systematic decision-making. Since the strategies are rule-based, the system avoids emotional or impulsive trading behavior."

"A further advantage is the AI component, which can identify rule combinations that may not be obvious to a human user. Finally, the platform provides immediate empirical feedback through graphs and comparison tools, helping users understand how a strategy performs over time."

Transition:

"At the same time, the system also has some practical limitations."

## Slide 18: Limitations

Suggested speaking notes:

"The first limitation is dependency on third-party financial data providers. If APIs are slow, limited, or unavailable, the system performance is affected."

"The second limitation is execution latency. Fitness calculations and portfolio generation can be computationally expensive, especially when many ETFs or large search populations are involved."

"Another limitation is historical bias. Since the optimization is based on past data, strong historical performance does not guarantee future success."

"Finally, the rebalancing and market assumptions are simplified. Real markets include transaction costs, liquidity constraints, and slippage, which are not fully represented in the current model."

Transition:

"Despite these limitations, the project still demonstrates the main concept effectively."

## Slide 19: Conclusion

Suggested speaking notes:

"In conclusion, SimuTrader demonstrates how evolutionary computation can be applied in financial technology to support strategy discovery and portfolio experimentation."

"The system combines a user-friendly interface, real financial data, backend processing, and AI-based optimization into a single platform."

"Overall, the project shows that algorithmic ETF simulation can be made more accessible, educational, and interactive."

"Thank you."

## Quick Module Summary Cheat Sheet

Use this if your evaluator asks you to explain the modules very quickly:

- Frontend: collects user inputs and displays graphs/results.
- Backend Controller: receives requests and coordinates the whole system.
- Data Acquisition Module: fetches stock prices, fundamentals, and classifications.
- AI Engine: runs the Genetic Algorithm to generate and optimize ETF strategies.
- Database: stores users, ETF rules, and saved results.

## Shorter Module Explanation

If you want a more concise explanation during the presentation, say:

"The system is divided into five main modules. The frontend handles interaction, the backend coordinates application logic, the data module provides market information, the AI engine performs strategy optimization using a Genetic Algorithm, and the database stores user and ETF data. Together these modules make the platform complete, from user input to final portfolio analysis."
