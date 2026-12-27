[Portfolio](../../README.md) · [Python demo](demo.py) · [Results](../../results.txt)

# AnythingLLM agents for PostgreSQL, MongoDB and Redis

I customized AnythingLLM to help DBAs investigate database health and performance through natural-language questions. The assistant identifies the relevant database and selects a diagnostic tool that understands that engine. My broader database assistant work also covers MySQL and Cassandra.

## One interface, three different measurements

A DBA investigating connection pressure needs to know exactly what the answer measures. Active SQL sessions, open database connections and connected Redis clients describe different things.

| Engine | Question | Example tool output |
| --- | --- | --- |
| PostgreSQL | How many sessions are active? | `active_sessions = 21` |
| MongoDB | How many connections are open? | `connections = 38` |
| Redis | How many clients are connected? | `connected_clients = 11` |

These values come from synthetic adapters. The output includes the tool name and the underlying measurement so the DBA can trace each answer.

## Reference architecture

[![Database assistant reference architecture](architecture.svg)](architecture.svg)

## End-to-end workflow

The same interface dispatches each question to an engine-specific diagnostic. Unsupported requests stop before execution.

[![Database assistant workflow and decision paths](workflow.svg)](workflow.svg)

<details>
<summary>Read the workflow as text</summary>

| From | Condition | Next step |
| --- | --- | --- |
| Start | — | Identify database and intent |
| Identify database and intent | — | Allowed tool? |
| Allowed tool? | No | Decline request |
| Allowed tool? | Yes | Select engine |
| Select engine | PostgreSQL | Read active sessions |
| Select engine | MongoDB | Read connections |
| Select engine | Redis | Read client count |
| Read active sessions | — | Report metric and source |
| Read connections | — | Report metric and source |
| Read client count | — | Report metric and source |
| Report metric and source | — | End |
| Decline request | — | End |

</details>

## Try the read-only demo

```bash
python projects/03-agentic-dba-assistant/demo.py
```

The local example uses a fixed list of questions and mock tools. It accepts a PostgreSQL session question, declines that same question for Redis, and refuses requests to drop a database. It requires no credentials and runs no SQL or shell commands.

[Review routing tests](../../tests/test_anythingllm.py) · [Explore alert-triggered recovery](../01-agentic-self-healing/) · [Explore Excel analytics](../02-rag-alert-intelligence/)
