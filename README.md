# Microsoft IQ Integration Labs

A comprehensive training program demonstrating enterprise AI integration across Microsoft's intelligence ecosystem: Foundry IQ, Fabric IQ, and Work IQ.

## Overview

This repository provides hands-on labs that progressively build understanding of Microsoft's IQ technologies and their integration patterns. Each lab builds upon the previous one, culminating in a unified enterprise AI solution.

## Learning Path

| Lab | Technology Focus | Duration | Difficulty |
|-----|-----------------|----------|------------|
| [Lab 1](./01-foundry-iq-underwriting-demo/) | Foundry IQ - Knowledge Agents | 2-3 hours | Beginner |
| [Lab 2](./02-fabric-iq-analytics/) | Fabric IQ - Data Analytics | 3-4 hours | Intermediate |
| [Lab 3](./03-work-iq-automation/) | Work IQ - Productivity Automation | 4-5 hours | Advanced |
| [Lab 4](./04-integrated-iq-ecosystem/) | Multi-IQ Integration | 5-6 hours | Expert |

## Prerequisites

- Azure subscription with contributor permissions
- Microsoft 365 tenant (Labs 3-4)
- Microsoft Fabric workspace (Labs 2-4)
- Python 3.10 or higher
- Azure CLI installed and configured

## Architecture Overview

```
Lab 1: Foundry IQ → Knowledge Base + Intelligent Agents
                     ↓
Lab 2: Fabric IQ  → Business Intelligence + Analytics
                     ↓  
Lab 3: Work IQ    → Workflow Automation + Productivity
                     ↓
Lab 4: Integrated → Unified Enterprise AI Platform
```

## Business Scenario

These labs use an insurance underwriting scenario to demonstrate real-world AI applications:

- **Document Processing**: Intelligent analysis of policy applications and supporting documents
- **Risk Assessment**: Data-driven risk scoring and decision support
- **Workflow Automation**: Streamlined approval processes and stakeholder communication
- **Integrated Intelligence**: Unified decision-making across all business functions

## Quick Start

1. **Clone Repository**
   ```bash
   git clone https://github.com/pratimav0420/Microsoft-IQ-Integration-Labs.git
   cd Microsoft-IQ-Integration-Labs
   ```

2. **Environment Setup**
   ```bash
   cp .env.template .env
   # Configure environment variables per lab requirements
   ```

3. **Begin with Lab 1**
   ```bash
   cd 01-foundry-iq-underwriting-demo
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Lab Progression Logic

### Foundation (Lab 1)
Establishes core AI agent capabilities with knowledge retrieval, document analysis, and basic decision-making using Foundry IQ.

### Enhancement (Lab 2)
Extends foundation with analytics capabilities, transforming agent insights into business intelligence using Fabric IQ.

### Integration (Lab 3)
Connects AI capabilities to productivity workflows, enabling end-to-end business process automation using Work IQ.

### Unification (Lab 4)
Orchestrates all three IQ platforms into a cohesive enterprise AI ecosystem with monitoring, governance, and scalability.

## Success Criteria

Upon completion, participants will demonstrate:

- **Technical Proficiency**: Ability to implement and configure each IQ platform
- **Integration Understanding**: Knowledge of cross-platform data flow and orchestration
- **Business Application**: Practical implementation of AI in enterprise scenarios
- **Production Readiness**: Understanding of monitoring, security, and scalability requirements

## Support

- Review individual lab README files for detailed instructions
- Check troubleshooting sections for common issues
- Validate prerequisites before beginning each lab

## Contributing

This repository represents production-ready patterns for enterprise AI integration. Contributions should maintain professional standards and logical progression principles.