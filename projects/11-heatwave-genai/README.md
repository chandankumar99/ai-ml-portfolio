[All projects](../../README.md) · [Python source](demo.py) · [Sample output](../../results.txt)

# Enterprise GenAI & Natural-Language Analytics PoC

**Professional experience**  
 Oracle | HeatWave GenAI proof-of-concept and NL2SQL design discussion

**How can users ask questions without submitting SQL?**

“Sales by location” returns North 220 and South 240. Requests outside the approved query list are refused.

## Business challenge

Business teams want governed natural-language access to data without arbitrary generated queries, inaccurate answers or exposure of sensitive records.

## Professional contribution

Supported enterprise adoption of HeatWave GenAI and analytics and worked on a GenAI PoC covering object storage, compute and performance/answer-quality evaluation. Natural-language-to-SQL use cases were discussed. The SQL example below illustrates the proposed controls.

## Reference architecture

1. Natural-language query
2. Resolve allowed analytical intent and schema
3. Generate or select bounded read-only query
4. Run with least privilege
5. Return results and evaluate correctness

## How the local demo works

A local SQLite natural-language analytics prototype selects only fixed read-only aggregate queries against synthetic sales data. It rejects unknown requests and never executes model-generated SQL. It demonstrates safety controls without claiming to connect to HeatWave or an LLM.

**Tools used at work**  
 HeatWave GenAI, OCI Object Storage, enterprise PoCs.

**Local example**  
Python standard library and SQLite.

From the repository root:

```bash
python projects/11-heatwave-genai/demo.py
```

Install the repository's requirements first for the projects that use scikit-learn.

## Evaluation and operational considerations

Check query correctness, execution success, answer fidelity, query safety, latency and access controls.

*This educational example uses synthetic data. Its metrics apply only to this demo.*
