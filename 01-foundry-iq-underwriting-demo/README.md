# Lab 1: Building Intelligent Knowledge Agents
**Foundation: Foundry IQ Knowledge Bases & Agent Integration**

This repository demonstrates Foundry IQ Knowledge Bases with Foundry Agent Service for SMB underwriting scenarios. It includes public reference documents, synthetic submissions, and MCP connection capabilities.

You can run everything from Python scripts and the Foundry portal.

## Overview

This demo showcases:
1. A knowledge base grounded in documents with citations
2. An underwriting agent that calls the KB tool for every answer
3. Underwriting tasks including risk assessment, missing information identification, and referral logic

The included guidelines are generic and meant for demonstration purposes only.

## Setup Options

Choose your preferred setup method:

**Programmatic Setup (Recommended for Automation)**
Follow the setup instructions below using Python scripts for automated deployment.

**UI-Based Setup (Recommended for Learning)**
For a visual step-by-step experience using the Microsoft Foundry Interface, see the [Lab Setup Guide](lab-setup-guide.md).

## Prerequisites

- Azure subscription with resource creation permissions
- Azure CLI installed and authenticated (az login)
- Python 3.10 or higher
- Microsoft Foundry Project with LLM deployment
- Azure AI Search service supporting knowledge bases

---

## Quickstart

### 1) Create a Python environment and install deps
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
```

> **Note:** If you encounter a "ModuleNotFoundError" when running scripts, ensure you have activated the virtual environment first. On Windows with Git Bash, use `source .venv/Scripts/activate`.

### 2) Download public reference docs
```bash
python scripts/01_download_public_docs.py
```

> **Note:** Some URLs may return 403 Forbidden errors due to access restrictions. The script includes error handling to continue downloading other available documents. Check the output to see which documents were successfully downloaded.

### 3) Generate synthetic submissions (safe demo data)
```bash
python scripts/02_generate_synthetic_submissions.py
```

### 4) Upload docs + submissions to Azure Blob Storage
Create a storage account/container (or use an existing one), then:
```bash
cp .env.example .env
# fill STORAGE_ACCOUNT and CONTAINER
python scripts/03_upload_to_blob.py
```

### 5) Create a Foundry IQ Knowledge Source + Knowledge Base
In Azure AI Search / Foundry IQ experience:
1. Create a **Knowledge Source** pointing to your blob container content.
   - Include both `docs/` and `submissions/`.
2. Create a **Knowledge Base** referencing that knowledge source.
3. Configure KB settings (recommended for agent integration):
   - `output_mode = EXTRACTIVE_DATA`
   - `retrieval_reasoning_effort = minimal` (start here; increase later)
4. Copy the KB MCP endpoint:

```
https://<search-endpoint>/knowledgebases/<kb-name>/mcp?api-version=2025-11-01-preview
```

### 6) Create the Foundry project connection to the KB MCP endpoint
```bash
# fill PROJECT_RESOURCE_ID, PROJECT_CONNECTION_NAME, KB_MCP_ENDPOINT in .env
python scripts/04_create_project_connection.py
```

### 7) Create the Underwriting agent with the KB MCP tool
```bash
# fill PROJECT_ENDPOINT and DEPLOYED_MODEL in .env
python scripts/05_create_agent.py
```

### 8) Run demo queries (no UI)
```bash
python scripts/06_run_demo_queries.py
```


## Configuration

Copy .env.example to .env and configure:
- PROJECT_ENDPOINT: From Foundry Project Endpoints
- PROJECT_RESOURCE_ID: From Foundry Project Properties
- KB_MCP_ENDPOINT: From your knowledge base
- DEPLOYED_MODEL: Your model deployment name

## Troubleshooting

### Environment Issues
Ensure virtual environment is activated before running scripts:
```bash
source .venv/Scripts/activate  # Windows Git Bash
source .venv/bin/activate      # Linux/Mac
```

### Authentication
Verify Azure CLI login with proper permissions for resource creation.


