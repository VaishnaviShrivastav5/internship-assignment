# Post-Mortem Report

- **Scaling Issue:** As the task volume increases, we would hit API rate limits. To scale, I would implement a message queue (like RabbitMQ) and a caching layer for frequent queries.
- **Design Change in Hindsight:** I would move from a linear pipeline to a "State Machine" design. This would allow the system to loop back to a previous step if the Analyzer finds the Retrieved data is insufficient.
- **Trade-off 1 (Performance vs. Logic):** I chose the 8b model for speed and cost-efficiency. While it is fast, a larger 70b model would handle more complex reasoning better.
- **Trade-off 2 (Control vs. Speed):** I built the orchestration manually rather than using LangChain. This took more code but ensures "No Black-Box" logic, which was a core requirement.
