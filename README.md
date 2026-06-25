# Agentic AI System for Multi-Step Tasks

## System Design & Architecture
This system follows a **Pipeline Architecture** to process complex user requests without using "black-box" frameworks.

- **Planner Agent:** Uses Llama-3.1-8b to decompose a complex request into a 3-step ordered plan.
- **Specialized Agents:** Includes a **Retriever** for data fetching, an **Analyzer** for data interpretation, and a **Writer** for final report generation.
- **Manual Batching:** Implements custom logic to process sub-tasks in a batch to demonstrate under-the-hood control.
- **Real-time Streaming:** Uses Groq's streaming API to provide immediate feedback to the user.
- **Failure Handling:** Uses try-except blocks to catch API errors and allow the pipeline to continue gracefully.
