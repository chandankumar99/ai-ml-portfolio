# Chandan Kumar · AI/ML portfolio

**Agentic AI, database reliability and predictive modeling**

I design AI systems for database operations at Jio Platforms. Previously, I built production ML solutions at Oracle. These eleven case studies pair my professional experience with small, runnable Python examples using synthetic data.

[All projects](#project-directory) · [Run locally](#run-locally) · [Technical blog](https://mysqlsolutionsarchitect.blogspot.com/)

## AnythingLLM customization

### [Excel incident analytics with Qdrant](projects/02-rag-alert-intelligence/)

**“How many incidents happened last year?”** I customized AnythingLLM so operations teams can upload Excel incident and alert histories, index the records in Qdrant and ask questions in plain English. The workflow routes counts to structured analytics and uses hybrid search to find similar incidents.

### [AI agents for PostgreSQL, MongoDB and Redis](projects/03-agentic-dba-assistant/)

I built database-specific assistants into AnythingLLM so DBAs can investigate performance through conversation. The examples show how the agents distinguish active PostgreSQL sessions, open MongoDB connections and connected Redis clients.

## More featured work

### [When should an AI agent restart a database?](projects/01-agentic-self-healing/)

A crash alert can be stale. In the MongoDB example, the agent checks the target and current service state before it considers recovery. The demonstration simulates the decision and never changes a live system.

| Evidence | Response |
| --- | --- |
| The process is already running | Collect diagnostics and leave the process alone |
| The target is uncertain or storage checks fail | Escalate to a DBA |
| The service is stopped and recovery is authorized after checks | Simulate startup and verify the result |
| The health check fails | Escalate with the failed check recorded |

[Read the decision logic](projects/01-agentic-self-healing/demo.py) · [Inspect the tests](tests/test_guardrails.py)

### [Forecasting demand against a seasonal baseline](projects/08-demand-forecasting/)

The local experiment forecasts one month ahead using 120 months of simulated sales. On the final 22 months, mean absolute error was **3.22 units** for the linear model and **12.18 units** for the seasonal baseline. Those figures describe the synthetic run only.

## Project directory

### AI for database operations

| Case study | Design question | Diagrams | Python |
| --- | --- | --- | --- |
| [Self-healing for databases](projects/01-agentic-self-healing/) | When should an agent leave a service alone? | [Architecture](projects/01-agentic-self-healing/architecture.svg) · [Workflow](projects/01-agentic-self-healing/workflow.svg) | [Code](projects/01-agentic-self-healing/demo.py) |
| [AnythingLLM Excel analytics](projects/02-rag-alert-intelligence/) | When does a question need a count instead of a search? | [Architecture](projects/02-rag-alert-intelligence/architecture.svg) · [Workflow](projects/02-rag-alert-intelligence/workflow.svg) | [Code](projects/02-rag-alert-intelligence/demo.py) |
| [AnythingLLM database agents](projects/03-agentic-dba-assistant/) | How can one assistant respect different database capabilities? | [Architecture](projects/03-agentic-dba-assistant/architecture.svg) · [Workflow](projects/03-agentic-dba-assistant/workflow.svg) | [Code](projects/03-agentic-dba-assistant/demo.py) |
| [Database anomaly detection](projects/04-database-anomaly-detection/) | Which combinations of metrics merit an investigation? | [Architecture](projects/04-database-anomaly-detection/architecture.svg) · [Workflow](projects/04-database-anomaly-detection/workflow.svg) | [Code](projects/04-database-anomaly-detection/demo.py) |
| [Incident timeline and RCA](projects/05-ai-assisted-rca/) | What happened before a database went offline? | [Architecture](projects/05-ai-assisted-rca/architecture.svg) · [Workflow](projects/05-ai-assisted-rca/workflow.svg) | [Code](projects/05-ai-assisted-rca/demo.py) |

### Applied ML and analytics

| Case study | Design question | Diagrams | Python |
| --- | --- | --- | --- |
| [Mule account risk detection](projects/06-mule-account-detection/) | Which accounts should a human analyst review first? | [Architecture](projects/06-mule-account-detection/architecture.svg) · [Workflow](projects/06-mule-account-detection/workflow.svg) | [Code](projects/06-mule-account-detection/demo.py) |
| [Telecom fault prediction](projects/07-network-fault-prediction/) | How many faults can a team catch within an alert budget? | [Architecture](projects/07-network-fault-prediction/architecture.svg) · [Workflow](projects/07-network-fault-prediction/workflow.svg) | [Code](projects/07-network-fault-prediction/demo.py) |
| [Automotive demand forecasting](projects/08-demand-forecasting/) | Does a forecast beat last year’s demand? | [Architecture](projects/08-demand-forecasting/architecture.svg) · [Workflow](projects/08-demand-forecasting/workflow.svg) | [Code](projects/08-demand-forecasting/demo.py) |
| [Customer churn prediction](projects/09-customer-churn-prediction/) | Who is most likely to leave a telecom service? | [Architecture](projects/09-customer-churn-prediction/architecture.svg) · [Workflow](projects/09-customer-churn-prediction/workflow.svg) | [Code](projects/09-customer-churn-prediction/demo.py) |
| [Automated model selection](projects/10-heatwave-automl/) | Which model performs best on unseen examples? | [Architecture](projects/10-heatwave-automl/architecture.svg) · [Workflow](projects/10-heatwave-automl/workflow.svg) | [Code](projects/10-heatwave-automl/demo.py) |
| [Natural-language analytics](projects/11-heatwave-genai/) | How can users ask questions without submitting SQL? | [Architecture](projects/11-heatwave-genai/architecture.svg) · [Workflow](projects/11-heatwave-genai/workflow.svg) | [Code](projects/11-heatwave-genai/demo.py) |

## Run locally

With Python 3.10 or newer, try the self-healing example first. It uses only the standard library.

```bash
git clone https://github.com/chandankumar99/ai-ml-portfolio.git
cd ai-ml-portfolio
python projects/01-agentic-self-healing/demo.py
```

For the full collection, install dependencies in a virtual environment.

```bash
python -m venv .venv
# Windows PowerShell users can run .venv/Scripts/Activate.ps1
# On macOS or Linux run the next line
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_all.py
```

[Review sample output from all eleven demos](results.txt)

## Scope

The case studies describe professional work at a high level. The examples use synthetic records and local models. Agent examples use deterministic logic and mock tools. No cloud account, model API key or database credentials are required. Production results, client records and internal playbooks are excluded.
