📊 Agentic AI Financial Report Generator

An Agentic AI system built with CrewAI and OpenRouter-powered LLMs to automate financial report generation. The system uses multiple specialized agents to fetch data, process it, generate natural language summaries, validate results, and produce exportable reports.

🚀 Features

Multi-Agent Collaboration: Planner, Data Retrieval, Data Processing, Report Generation, Validation.

LLM Integration via OpenRouter: Choose your backend model (GPT-4, Claude, Mistral, etc.).

Tool Use: SQL connector, Pandas/Numpy processing, visualization, PDF/Excel export.

Memory: Short-term (session context) + Long-term (historical reports & templates).

Evaluation: Validator agent checks accuracy and compliance.

Loop Prevention: Iteration caps, state tracking, and termination signals.

🏗️ Project Plan
Phase 1: Setup

 Create project repo & folder structure.

 Setup Python virtual environment & install dependencies.

 Configure OpenRouter API key & CrewAI.

Phase 2: Agent Design

 Implement Planner Agent (breaks down high-level goals).

 Implement Data Retrieval Agent (SQL queries).

 Implement Data Processing Agent (Pandas aggregation).

 Implement Report Generation Agent (LLM + visualization).

 Implement Validation Agent (rule-checks).

Phase 3: Tools Integration

 SQL Connector Tool.

 Pandas Processing Tool.

 Visualization Tool (Matplotlib/Plotly).

 Report Export Tool (PDF/Excel).

Phase 4: Orchestration

 Configure CrewAI workflows for agent collaboration.

 Add memory (short-term + long-term).

 Add safeguards (max steps, loop prevention).

Phase 5: Testing & Evaluation

 Run with sample financial dataset.

 Validate reports with test cases.

 Add DeepEval for correctness metrics.

Phase 6: Deployment

 Dockerize the application.

 Setup CI/CD pipeline.

 Optionally deploy on AWS (ECS/EKS/Lambda).

📂 Project Structure
financial-report-agentic-ai/
│── README.md
│── requirements.txt
│── .env.example                # Store API keys (OpenRouter, DB creds)
│── docker-compose.yml          # For local setup
│── Makefile                    # Common commands (setup, run, test)
│
├── src/
│   ├── main.py                  # Entry point to run CrewAI workflow
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── data_retrieval_agent.py
│   │   ├── data_processing_agent.py
│   │   ├── report_generation_agent.py
│   │   └── validation_agent.py
│   │
│   ├── tools/
│   │   ├── sql_tool.py
│   │   ├── pandas_tool.py
│   │   ├── visualization_tool.py
│   │   └── report_writer_tool.py
│   │
│   ├── memory/
│   │   ├── short_term_memory.py
│   │   └── long_term_memory.py
│   │
│   ├── workflows/
│   │   └── financial_report_workflow.py
│   │
│   ├── evaluation/
│   │   └── validator.py         # Extra rule-based checks
│   │
│   └── config/
│       └── settings.py
│
├── data/
│   ├── sample_financial_data.sql
│   ├── reports/                 # Generated reports
│   └── charts/                  # Generated charts
│
└── tests/
    ├── test_agents.py
    ├── test_tools.py
    └── test_workflow.py

⚙️ Tech Stack

LLM: OpenRouter (GPT-4, Claude, Mistral, etc.)

Orchestration: CrewAI

Data Processing: Pandas, NumPy

Visualization: Matplotlib/Plotly

Storage: MySQL/Postgres (financial data)

Export: ReportLab / XlsxWriter

Evaluation: DeepEval

🔑 Environment Variables (.env)
OPENROUTER_API_KEY=your_api_key_here
DB_HOST=localhost
DB_PORT=5432
DB_USER=user
DB_PASSWORD=pass
DB_NAME=financial_db

▶️ Run Locally
# Create virtual environment
python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate     # (Windows)

# Install dependencies
pip install -r requirements.txt

# Run workflow
python src/main.py