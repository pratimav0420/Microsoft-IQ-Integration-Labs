#!/usr/bin/env python3
"""
Lab 2: Fabric IQ Analytics - Semantic Model Creation
Creates business-friendly semantic models for Power BI consumption.
"""

import os
import json
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SemanticModelBuilder:
    """Builds semantic models for business intelligence consumption."""
    
    def __init__(self):
        load_dotenv()
        self.fabric_workspace_id = os.getenv('FABRIC_WORKSPACE_ID')
        self.lakehouse_name = os.getenv('FABRIC_LAKEHOUSE_NAME', 'underwriting-analytics')
        
    def create_underwriting_model(self):
        """Create semantic model for underwriting operations."""
        logger.info("Creating underwriting semantic model")
        
        model_definition = {
            "name": "UnderwritingAnalytics",
            "description": "Comprehensive underwriting performance and risk assessment analytics",
            "tables": [
                {
                    "name": "AgentPerformance",
                    "source": "agent_decision_logs",
                    "measures": [
                        {
                            "name": "Average Decision Confidence",
                            "expression": "AVERAGE(agent_decision_logs[decision_confidence])",
                            "formatString": "0.0%"
                        },
                        {
                            "name": "Average Processing Time",
                            "expression": "AVERAGE(agent_decision_logs[processing_time_ms])",
                            "formatString": "0\" ms\""
                        },
                        {
                            "name": "Total Decisions",
                            "expression": "COUNT(agent_decision_logs[agent_id])",
                            "formatString": "#,0"
                        }
                    ]
                },
                {
                    "name": "RiskAssessment",
                    "source": "risk_assessments",
                    "measures": [
                        {
                            "name": "Average Risk Score",
                            "expression": "AVERAGE(risk_assessments[risk_score])",
                            "formatString": "0.00"
                        },
                        {
                            "name": "High Risk Applications",
                            "expression": "COUNTROWS(FILTER(risk_assessments, risk_assessments[risk_category] = \"high\"))",
                            "formatString": "#,0"
                        }
                    ]
                }
            ],
            "relationships": [
                {
                    "fromTable": "AgentPerformance",
                    "fromColumn": "timestamp",
                    "toTable": "RiskAssessment", 
                    "toColumn": "assessment_timestamp",
                    "cardinality": "ManyToMany"
                }
            ]
        }
        
        output_path = Path("../fabric/semantic_models/underwriting_model.json")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(model_definition, f, indent=2)
            
        logger.info(f"Underwriting semantic model saved to {output_path}")
        
    def create_knowledge_performance_model(self):
        """Create semantic model for knowledge base performance."""
        logger.info("Creating knowledge performance semantic model")
        
        model_definition = {
            "name": "KnowledgePerformance",
            "description": "Knowledge base effectiveness and retrieval performance analytics",
            "tables": [
                {
                    "name": "KnowledgeMetrics",
                    "source": "knowledge_base_metrics",
                    "measures": [
                        {
                            "name": "Average Relevance Score",
                            "expression": "AVERAGE(knowledge_base_metrics[relevance_score])",
                            "formatString": "0.0%"
                        },
                        {
                            "name": "Average Retrieval Time",
                            "expression": "AVERAGE(knowledge_base_metrics[retrieval_time_ms])",
                            "formatString": "0\" ms\""
                        },
                        {
                            "name": "Total Citations",
                            "expression": "SUM(knowledge_base_metrics[citation_count])",
                            "formatString": "#,0"
                        }
                    ]
                }
            ]
        }
        
        output_path = Path("../fabric/semantic_models/knowledge_performance_model.json")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(model_definition, f, indent=2)
            
        logger.info(f"Knowledge performance semantic model saved to {output_path}")
        
    def validate_models(self):
        """Validate semantic model definitions."""
        logger.info("Validating semantic model configurations")
        
        model_files = [
            "../fabric/semantic_models/underwriting_model.json",
            "../fabric/semantic_models/knowledge_performance_model.json"
        ]
        
        for model_file in model_files:
            if Path(model_file).exists():
                with open(model_file, 'r') as f:
                    model = json.load(f)
                    logger.info(f"✅ {model['name']}: {len(model['tables'])} tables, "
                              f"{sum(len(t.get('measures', [])) for t in model['tables'])} measures")
            else:
                logger.warning(f"❌ Model file not found: {model_file}")
                
    def deploy_to_fabric(self):
        """Deploy semantic models to Fabric workspace."""
        logger.info("Deploying semantic models to Fabric workspace")
        
        # Placeholder for actual Fabric deployment
        # In practice, this would use Fabric APIs to deploy semantic models
        logger.info("Note: Actual Fabric deployment requires Fabric SDK integration")
        logger.info("Models are prepared and ready for manual deployment through Fabric portal")

def main():
    """Main execution function."""
    builder = SemanticModelBuilder()
    
    builder.create_underwriting_model()
    builder.create_knowledge_performance_model()
    builder.validate_models()
    builder.deploy_to_fabric()
    
    print("✅ Lab 2 - Semantic models created successfully")
    print("Next: Run 04_build_risk_dashboards.py to create Power BI dashboards")

if __name__ == "__main__":
    main()