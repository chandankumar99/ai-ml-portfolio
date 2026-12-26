[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# RAG & GenAI Alert Intelligence

**Professional experience**  
 Jio | Architecture and customization

**When does a question need a count instead of a search?**

“How many MongoDB alerts?” returns three exact records. A question about memory pressure retrieves relevant messages.

## Business challenge

Alert histories contain unstructured messages and structured numerical fields. An LLM-only answer may hallucinate counts or miss relevant context.

## Professional contribution

Customized AnythingLLM for natural-language exploration of uploaded Excel alerts, using document ingestion, Qdrant/vector retrieval, semantic and keyword search, and query routing between knowledge retrieval and structured analytics.

## Reference architecture

1. Upload sanitized alert records
2. Normalize metadata and document chunks
3. Route aggregate questions to structured computation
4. Retrieve relevant alert evidence for investigation
5. Return a grounded answer with evidence IDs

## How the local demo works

A synthetic alert dataset, TF-IDF similarity retrieval and exact aggregate routing. Optional LLM generation could be connected only after retrieval. The demo returns counts and source records directly.

**Tools used at work**  
 AnythingLLM, Qdrant, embeddings, hybrid retrieval.

**Local example**  
Python, scikit-learn TF-IDF, deterministic structured routing.

From the repository root:

```bash
python projects/02-rag-alert-intelligence/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Check exactness of counts, precision@k of retrieved evidence, citation correctness, unsupported-question handling and leakage of sensitive alert payloads.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
