# Lab 2: Analytics Intelligence with Fabric IQ

Transform Foundry IQ knowledge outputs into business intelligence using Microsoft Fabric's unified analytics platform. This lab extends Lab 1's agent capabilities with comprehensive data analytics, predictive modeling, and executive dashboards.

## Objectives

Implement analytics capabilities that:
1. Ingest structured data from Foundry IQ agent outputs
2. Create semantic models for business intelligence
3. Build executive dashboards with performance metrics
4. Deploy predictive models for risk assessment
5. Enable natural language analytics with Copilot in Fabric

## Architecture

![Lab 2 Architecture](images/Lab02_FabricArchitecture.png)

Data flow: Foundry IQ outputs → Fabric Lakehouse → Semantic Models → Power BI Dashboards

## Prerequisites

- Completed Lab 1 with functional Foundry IQ agents
- Microsoft Fabric workspace with Power BI Premium capacity
- Azure Storage account with Lab 1 data
- Python 3.10+ environment

## Learning Outcomes

Participants will demonstrate:
- Data pipeline design from AI agents to analytics platforms
- Semantic model creation for business intelligence
- Dashboard development with actionable insights
- Predictive model implementation for decision support
- Natural language analytics using Copilot integration

## Lab Structure

```
02-fabric-iq-analytics/
├── scripts/
│   ├── 01_setup_fabric_workspace.py      # Fabric workspace configuration
│   ├── 02_ingest_underwriting_data.py    # Data pipeline from Lab 1
│   ├── 03_create_semantic_models.py      # Business intelligence models
│   └── 04_build_risk_dashboards.py       # Executive dashboard creation
├── notebooks/
│   └── Risk_Analysis_Exploration.ipynb   # Interactive analytics exploration
├── data/
│   └── README.md                          # Data structure documentation
└── requirements.txt                       # Analytics dependencies
```

## Implementation Steps

### 1. Environment Setup
Configure Fabric workspace and establish connections to Lab 1 outputs.
```bash
python scripts/01_setup_fabric_workspace.py
```

### 2. Data Ingestion Pipeline
Extract and transform agent decision data into analytical format.
```bash
python scripts/02_ingest_underwriting_data.py
```

### 3. Semantic Model Creation
Build business-friendly data models for analytics consumption.
```bash
python scripts/03_create_semantic_models.py
```

### 4. Dashboard Development
Deploy executive dashboards with key performance indicators.
```bash
python scripts/04_build_risk_dashboards.py
```

### 5. Analytics Validation
Validate data flows and dashboard functionality through the Jupyter notebook.
```bash
jupyter notebook notebooks/Risk_Analysis_Exploration.ipynb
```

## Integration with Lab 1

| Lab 1 Output | Fabric IQ Usage |
|--------------|----------------|
| Agent decision logs | Performance trend analysis |
| Knowledge base queries | Content effectiveness metrics |
| Risk assessment scores | Predictive model training |
| Document citations | Source attribution tracking |

## Validation Criteria

- Fabric workspace configured with appropriate permissions
- Data pipeline successfully ingesting Lab 1 outputs
- Semantic models deployed with business-friendly naming
- Dashboards displaying real-time metrics from agent activities
- Predictive models producing actionable risk scores

## Next Steps

Proceed to [Lab 3: Work IQ Automation](../03-work-iq-automation/) to integrate analytics insights with productivity workflows.