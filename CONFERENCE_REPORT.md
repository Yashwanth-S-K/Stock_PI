# SimuTrader: A Localized Rule-Based ETF Simulation Platform

## Abstract
SimuTrader is a web-based ETF simulation platform that enables users to construct custom ETF-style portfolios through rule-based stock selection, filtering, comparison, and AI-assisted strategy generation. The original system depended on legacy cloud infrastructure and outdated external API behavior, which made local execution unreliable. This report presents the process of adapting the platform into a stable local demonstration system. The work included replacing remote persistence with local storage, migrating market-data access to current SimFin bulk datasets, improving backend robustness, optimizing computational bottlenecks in ETF generation, simplifying the AI ETF engine, and rebranding the frontend for presentation use. The final system supports local user authentication, ETF creation, ETF comparison, ticker inspection, and AI ETF generation using real market data. The project demonstrates practical lessons in software maintenance, API migration, performance engineering, and demo-oriented system stabilization.

## 1. Introduction
Exchange-traded funds are widely used to provide diversified investment exposure. However, most retail users engage with prebuilt ETF products rather than exploring how portfolio rules influence composition and performance. SimuTrader was designed to address this gap by giving users a platform where they can define custom rules, simulate ETF-style portfolios, and inspect how those strategies would behave over time.

The system includes functionality for account management, ETF rule definition, historical portfolio visualization, ETF comparison, stock-level inspection, and AI-assisted ETF generation. While the original concept and codebase were functional in an earlier deployment environment, the system required substantial adaptation to operate reliably on a modern local machine.

This paper documents the conversion of the project from an infrastructure-dependent prototype into a working local application suitable for demonstration and evaluation.

## 2. System Objectives
The project was guided by the following objectives:

- provide a web interface for creating and managing custom ETF strategies
- allow users to define portfolio construction rules using company, sector, industry, revenue, earnings, and price filters
- simulate ETF performance over historical market data
- compare two user-defined ETFs side by side
- provide ticker-level information and associated price history
- support AI-assisted ETF generation
- enable local deployment independent of the original hosted infrastructure

## 3. Initial System Constraints
The inherited codebase presented multiple technical constraints that prevented reliable local use.

### 3.1 Legacy Infrastructure Dependence
The original application still assumed the presence of older AWS-backed infrastructure, particularly for persistence and data access. This made the project difficult to run outside its original hosted environment.

### 3.2 Outdated Market-Data Integration
The initial SimFin integration relied on older endpoints that no longer behaved as expected. As a result, multiple backend routes either stalled, returned invalid data, or failed outright.

### 3.3 High Computational Overhead
The ETF engine and AI ETF engine were both computationally expensive. Large stock universes, repeated recomputation, and inefficient allocation loops caused severe slowdowns on pages such as Home and Compare.

### 3.4 Fragile Frontend Rendering
Even when the backend returned valid data, some charts rendered incorrectly due to frontend filtering logic that removed legitimate points from plotted datasets.

### 3.5 Inconsistent Provider Response Formats
External provider responses did not always conform to the same conventions for date or metadata formats. This caused parsing errors in otherwise ordinary user flows.

## 4. Methodology and Technical Changes

### 4.1 Local Persistence Adaptation
The first major change was the removal of the original database dependence. A local JSON-backed storage layer was introduced to store:

- accounts
- ETF definitions
- cached AI ETF rules

This created a self-contained local environment that could be run without the original AWS RDS dependency.

### 4.2 Migration to Real Bulk Market Data
To replace the outdated API integration, the system was migrated to use SimFin bulk-download datasets. The backend now downloads, caches, and queries real company, price, and income statement data locally.

This migration enabled support for:

- company profile lookup
- historical price-series generation
- revenue-based ranking
- market-cap and earnings-based filtering

Importantly, the final system uses real market data rather than fabricated or synthetic fallback data.

### 4.3 Backend Hardening
Several defensive improvements were implemented to reduce runtime failure:

- safe parsing of monetary amounts such as `$100000` and `1,000,000`
- safer handling of missing company profile fields
- safer handling of ticker lookup failures
- support for multiple date formats in news responses

These changes improved user-facing stability during demo and presentation scenarios.

### 4.4 Performance Optimization of ETF Generation
The original ETF allocation path incurred excessive CPU cost because stock purchases were simulated one share at a time across repeated loops. This logic was optimized to reduce redundant iteration and improve efficiency.

In addition:

- backend result caching was introduced so repeated Home and Compare requests could reuse computed ETF outputs
- share-price lookup was optimized using indexed date search over cached market data

These changes significantly reduced recomputation overhead for normal demonstration-sized ETF amounts.

### 4.5 Simplification of the AI ETF Engine
The initial AI ETF design used mutation and crossover loops resembling an open-ended genetic search. While conceptually interesting, this was too expensive for a lightweight demonstration environment.

The AI ETF pipeline was therefore simplified into a bounded candidate-generation and ranking process. Instead of continuously mutating strategies, the system now:

1. creates a small number of candidate rule sets
2. simulates each candidate
3. scores candidate performance
4. returns the best-performing candidate

This preserved the AI-assisted behavior while making the system more practical for local execution.

### 4.6 Frontend Graph Corrections
The charting layer was updated to improve correctness and reliability:

- adjusted historical prices are now used where appropriate
- comparison graphs now sort date-value pairs explicitly
- plotting code now coerces values safely to numbers
- invalid points are skipped without breaking the chart

This resolved cases where graphs appeared random, empty, or visually misleading.

### 4.7 Branding Refinement
For presentation purposes, the visible product identity was updated:

- the displayed application name was changed to `SimuTrader`
- EPI-USE Labs branding elements were removed from the frontend templates

This produced a cleaner and more coherent presentation interface.

## 5. Results
After the changes above, the localized version of SimuTrader was able to demonstrate the following successfully:

- user login and registration
- ETF creation and rule storage
- portfolio simulation and graph rendering
- side-by-side ETF comparison
- ticker lookup with company details and historical pricing
- AI-assisted ETF generation
- local operation without AWS or the original remote database

The system proved most stable when using moderate ETF amounts such as `1000`, `5000`, or `10000`, which are appropriate for live demonstration and avoid unnecessarily heavy local computation.

## 6. Discussion
The project illustrates a common challenge in software engineering: a system may appear complete in its original deployment context but become fragile when dependencies evolve or infrastructure disappears. In this case, the primary engineering effort was not new feature creation, but adaptation, maintenance, and controlled simplification.

The performance issues in the original ETF and AI logic also highlight an important design lesson. Algorithms that are acceptable in a prototype or research-style implementation may become unsuitable in user-facing software if they are not bounded by practical runtime constraints.

Additionally, this work reinforces that correctness alone is insufficient in interactive systems. Stability, responsiveness, and presentation quality are equally important, especially for demonstrations and evaluations.

## 7. Conclusion
This work transformed SimuTrader from an infrastructure-dependent prototype into a functional local demonstration platform. The project required migration away from outdated remote dependencies, correction of market-data integration, stabilization of backend routes, optimization of ETF computation, simplification of the AI strategy engine, and refinement of user-facing branding.

The final system demonstrates a complete end-to-end workflow for rule-based ETF simulation using real data. Beyond the functional outcome, the project provided practical insights into maintaining legacy codebases, adapting to changing APIs, controlling computational complexity, and preparing software for reliable live presentation.

## 8. Future Work
Several extensions would further strengthen the system:

- replace local JSON persistence with a more robust local database
- add stronger frontend validation and input limits for ETF amounts
- further redesign the ETF engine for scalability across larger universes
- expose clearer AI ETF scoring criteria to users
- improve loading indicators and user-facing error messages
- update the remaining repository documentation to align fully with SimuTrader branding

## References
- SimFin. Financial data and bulk market datasets.
- Finnhub. Market and company profile API services.
- COS301-SE-2022 TradeSim project repository and project documentation.
