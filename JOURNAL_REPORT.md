# SimuTrader Journal Report

## Student Reflection and Project Journal

### Project Title
SimuTrader: A Rule-Based ETF Simulation Platform

### Introduction
SimuTrader is a web-based investment simulation platform that allows users to build and test custom ETF-style portfolios using user-defined trading and filtering rules. The purpose of the platform is to help users understand how different stock selection rules influence portfolio composition and performance over time. Instead of only relying on existing ETFs in the market, users can define their own strategy, simulate it, compare it against other strategies, and inspect stock-specific information before making investment decisions.

This journal report summarizes the work completed to make the project run locally, the technical challenges encountered, the fixes implemented, and the final state of the system for demonstration purposes.

### Project Goals
The main goals of the project were:

- Build a working full-stack web application for ETF simulation.
- Allow users to register, log in, create ETFs, and manage rule sets.
- Provide historical portfolio performance graphs.
- Support comparison between two custom ETF strategies.
- Provide ticker-level stock information and news.
- Include an AI-assisted ETF generation feature.
- Prepare the system to run locally for presentation and demonstration.

### Initial State of the Project
The original project was designed to run in an older hosted environment and still depended on infrastructure that was no longer available in the current setup. The application had originally been connected to AWS and also depended on an old database and older SimFin API behavior. Because of this, the system could not be started locally in a reliable way without several changes.

The main issues identified at the start were:

- dependence on the original AWS/RDS-backed data flow
- broken or outdated SimFin API integrations
- slow backend routes that recomputed ETF results repeatedly
- fragile frontend graph rendering
- inconsistent data parsing across external API responses
- branding and presentation elements that were not suitable for the final demo

### Main Work Completed

#### 1. Local project setup
The project was adapted so that it could run on a local machine without the original AWS database. A local JSON-backed data store was used in place of the remote dependency, allowing account information, ETF definitions, and cached AI ETF rules to be stored locally.

This made the system self-contained and suitable for local demonstration.

#### 2. Real market data integration
The old SimFin request flow was no longer reliable. To solve this, the market-data integration was moved to SimFin bulk download datasets, which are cached locally and then queried by the backend.

This allowed the application to use real market data for:

- company information
- price history
- revenue-based queries
- market-cap and earnings-based filtering

The system now works with real data instead of depending on unavailable legacy endpoints.

#### 3. Backend stability fixes
Several backend problems were fixed to make the app stable during live usage:

- routes that crashed on malformed or unexpected values were patched
- amount parsing was updated so values like `$100000` and `1,000,000` do not break compare or ETF generation
- the news parser was updated to handle both Unix timestamps and `YYYY-MM-DD` date strings
- ticker lookup was made more defensive when provider fields were missing

These changes reduced crashes during navigation and demo flows.

#### 4. Performance improvements
One of the biggest challenges was performance. The original ETF generation and AI ETF logic used a large amount of CPU and memory, especially when high investment amounts or repeated recomputation were involved.

To improve this:

- the share-allocation logic in the ETF engine was optimized
- repeated ETF results were cached in the backend
- SimFin bulk data lookup was improved with indexed date searching
- AI ETF generation was simplified from an expensive mutation/crossover loop into a smaller bounded candidate-ranking process

These changes made the system significantly more suitable for live demo use on a laptop.

#### 5. Frontend graphing fixes
Some graphs appeared empty or incorrect even when valid data existed. This turned out to be caused by frontend plotting logic that filtered points in a way that distorted the results.

The graphing logic was updated so that:

- ticker graphs display adjusted historical prices properly
- compare graphs plot sorted numeric data consistently
- invalid points are skipped safely instead of breaking rendering

This improved the reliability of Home, Compare, and Ticker visualizations.

#### 6. Branding updates
To make the application look consistent for presentation, visible product branding was updated from the older project identity to the final demo identity:

- the visible product name was changed to `SimuTrader`
- EPI-USE Labs branding elements were removed from the frontend templates

This made the presentation cleaner and more appropriate for recording.

### Key Challenges Encountered

#### Outdated infrastructure assumptions
The project was built around services and APIs that had changed over time. A major part of the work was not implementing new features, but restoring compatibility with current provider behavior and replacing unavailable dependencies.

#### Heavy ETF/AI calculations
The most serious technical issue during demo preparation was computational overhead. Some ETF creation paths recalculated large stock universes inefficiently, and the original AI ETF feature behaved more like an experimental search routine than a lightweight production feature.

This caused:

- extremely slow Home and Compare pages
- system freezing during intensive testing
- poor suitability for screen recording on a laptop

#### Data consistency issues
Different providers and responses did not always use the same format for fields like dates, prices, and company metadata. Fixing these inconsistencies was necessary to prevent runtime crashes.

### Final Demonstration State
At the end of the setup and debugging process, the platform is able to demonstrate the following core functionality locally:

- user registration and login
- ETF creation and rule management
- portfolio simulation and graph display
- ETF comparison
- ticker search with price history and company details
- AI ETF generation
- local persistence without AWS dependency

For the smoothest live demonstration, smaller investment values such as `1000`, `5000`, or `10000` are recommended, since these are less demanding during live recording and still clearly demonstrate the system’s functionality.

### Lessons Learned
This project highlighted several important lessons:

- A system that works in one hosted environment may fail completely when infrastructure assumptions change.
- Real-world software maintenance often involves debugging integrations and technical debt rather than only adding features.
- Performance matters just as much as correctness, especially when preparing a live demo.
- AI or algorithmic components must be bounded carefully if they are expected to run in a user-facing application.
- Good demo preparation requires both technical fixes and presentation improvements.

### Future Improvements
Although the current system is functional for demonstration, several future improvements would make it stronger as a production-quality platform:

- move from local JSON storage to a more robust local database
- add clearer validation and limits on ETF amounts in the frontend
- further simplify or redesign the ETF generation engine for scalability
- improve AI ETF strategy generation with more transparent scoring criteria
- add better loading states and error messages throughout the frontend
- update the README and project documentation to fully match the current SimuTrader branding

### Conclusion
SimuTrader successfully demonstrates a rule-based ETF simulation platform that allows users to construct custom portfolios, visualize strategy performance, compare ETFs, inspect stock data, and explore AI-assisted strategy generation. Considerable effort was required to adapt the project from its original environment into a stable local system, but the final result is a working demonstration-ready application.

Overall, this project provided valuable experience in full-stack debugging, API integration, performance optimization, system adaptation, and demo-focused product refinement.
