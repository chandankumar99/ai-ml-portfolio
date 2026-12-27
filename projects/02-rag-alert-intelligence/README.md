[Portfolio](../../README.md) · [Python demo](demo.py) · [Results](../../results.txt)

# AnythingLLM customization for Excel incident and alert analytics

**“How many incidents happened last year?”**

I customized AnythingLLM so operations teams can upload an Excel workbook containing incidents and alerts, then ask questions about its contents in plain English. I integrated Qdrant for vector retrieval and added routing between structured analytics and hybrid search.

## What I built

- **Excel ingestion.** Bring incident and alert records into the same workspace and retain the fields needed for analysis.
- **Qdrant indexing.** Store embeddings with associated record metadata so a search can return the underlying incident or alert.
- **Question routing.** Use structured aggregation for counts over the matching records. Use semantic and keyword retrieval for questions about symptoms and similar events.

## Reference architecture

[![AnythingLLM incident analytics reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

The count path considers every matching incident ID. The search path ranks relevant messages.

[![AnythingLLM incident analytics workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Read workbook and index records |
| Read workbook and index records | — | Interpret the question |
| Interpret the question | — | Count or search? |
| Count or search? | Count | Filter by type and date |
| Filter by type and date | — | Count distinct IDs |
| Count distinct IDs | — | Return evidence and answer |
| Count or search? | Search | Rank relevant messages |
| Rank relevant messages | — | Return evidence and answer |
| Return evidence and answer | — | End |

</details>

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
