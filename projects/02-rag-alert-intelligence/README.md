[Portfolio](../../README.md) · [Python demo](demo.py) · [Results](../../results.txt)

# AnythingLLM customization for Excel incident and alert analytics

**“How many incidents happened last year?”**

I customized AnythingLLM so operations teams can upload an Excel workbook containing incidents and alerts, then ask questions about its contents in plain English. I integrated Qdrant for vector retrieval and added routing between structured analytics and hybrid search.

## What I built

- **Excel ingestion.** Bring incident and alert records into the same workspace and retain the fields needed for analysis.
- **Qdrant indexing.** Store embeddings with associated record metadata so a search can return the underlying incident or alert.
- **Question routing.** Use structured aggregation for counts over the matching records. Use semantic and keyword retrieval for questions about symptoms and similar events.

```mermaid
flowchart TD
    A[Excel incidents and alerts] --> B[AnythingLLM ingestion]
    B --> C[Qdrant vectors and record metadata]
    D[User question] --> E{Question type}
    E -->|How many?| F[Filter records and count distinct IDs]
    E -->|What happened?| G[Hybrid search]
    C --> F
    C --> G
    F --> H[Answer with supporting records]
    G --> H
```

## Why the distinction matters

A similarity search might return the three most relevant records even if hundreds match. To answer a count question, the system needs to consider the entire requested period. The example below counts each incident ID once, even when several rows describe the same incident.

| Question | Result from synthetic workbook |
| --- | --- |
| How many incidents happened last year? | **3** distinct incidents in 2025, IDs I101, I102 and I103 |
| How many alerts happened last year? | **5** alerts in 2025 |
| How many MongoDB alerts? | **3** across all dates |
| MongoDB service memory pressure | Ranked messages and source IDs |

## Run the example

```bash
python -m pip install -r requirements.txt
python projects/02-rag-alert-intelligence/demo.py
```

The script creates and reads an Excel workbook in memory using openpyxl. It fixes the reference date at 27 December 2026 for reproducibility. “Last year” means the previous calendar year by opening date. The tests cover January and December boundaries, duplicate IDs, mixed record types and unsupported date ranges.

The offline example uses Python for aggregation and TF-IDF for retrieval. The professional implementation uses AnythingLLM and Qdrant. The demo requires no live services or customer data.

[Explore the database agents](../03-agentic-dba-assistant/)
