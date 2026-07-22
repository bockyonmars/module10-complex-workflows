# Module 10: Complex Workflows

## Project Overview

This project demonstrates a multi-step document workflow. The script loads multiple text documents, cleans them, summarizes them, analyzes sentiment and risk, extracts action items, and exports both JSON and Markdown reports.

The project is dependency-free and runs with the Python standard library.

## Workflow Diagram

```mermaid
flowchart TD
    A[Load text documents] --> B[Clean and normalize text]
    B --> C[Summarize each document]
    C --> D[Analyze sentiment and risk]
    D --> E[Extract action items]
    E --> F[Create JSON results]
    F --> G[Create Markdown workflow report]
```

## Learning Goals

This project demonstrates:

- Multi-step workflow design
- Document loading
- Text cleaning
- Extractive summarization
- Risk and sentiment analysis
- Action-item extraction
- Report generation

## Project Structure

```text
module10-complex-workflows/
├── document_workflow.py
├── workflow_diagram.mmd
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── documents/
│       ├── product_launch.txt
│       ├── security_review.txt
│       └── support_feedback.txt
└── output/
```

## Setup

```bash
cd module10-complex-workflows
python3 -m venv .venv
source .venv/bin/activate
```

No third-party packages are required.

## Run the Workflow

```bash
python document_workflow.py --demo
```

This creates:

```text
output/analysis_results.json
output/workflow_report.md
```

## What to Submit

Run the workflow before pushing to GitHub.

Submit:

```text
document_workflow.py
workflow_diagram.mmd
README.md
requirements.txt
data/documents/
output/analysis_results.json
output/workflow_report.md
```

Do not upload `.venv`.
