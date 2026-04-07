#!/usr/bin/env python3
"""
Lab 2: Fabric IQ Analytics - Risk Analytics Dashboard Creation
Builds Power BI dashboards with executive-level risk assessment insights.
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RiskDashboardBuilder:
    """Creates Power BI dashboards for risk analytics visualization."""
    
    def __init__(self):
        load_dotenv()
        self.powerbi_workspace_id = os.getenv('POWERBI_WORKSPACE_ID')
        self.fabric_workspace_id = os.getenv('FABRIC_WORKSPACE_ID')
        
    def create_executive_dashboard(self):
        """Create executive-level risk assessment dashboard."""
        logger.info("Creating executive risk assessment dashboard")
        
        dashboard_config = {
            "name": "Executive Risk Assessment Dashboard",
            "description": "High-level risk metrics and KPIs for executive decision making",
            "pages": [
                {
                    "name": "Risk Overview",
                    "visuals": [
                        {
                            "type": "Card",
                            "title": "Total Applications",
                            "measure": "Total Decisions"
                        },
                        {
                            "type": "Card", 
                            "title": "Average Risk Score",
                            "measure": "Average Risk Score"
                        },
                        {
                            "type": "DonutChart",
                            "title": "Risk Distribution",
                            "dimension": "risk_category",
                            "measure": "Count of Applications"
                        },
                        {
                            "type": "LineChart",
                            "title": "Risk Trends Over Time",
                            "x_axis": "assessment_date",
                            "y_axis": "Average Risk Score"
                        }
                    ]
                },
                {
                    "name": "Agent Performance",
                    "visuals": [
                        {
                            "type": "Card",
                            "title": "Average Confidence",
                            "measure": "Average Decision Confidence"
                        },
                        {
                            "type": "Card",
                            "title": "Average Processing Time", 
                            "measure": "Average Processing Time"
                        }
                    ]
                }
            ]
        }
        
        # Save dashboard configuration
        dashboard_path = Path("../powerbi/dashboards/executive_risk_dashboard.json")
        dashboard_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(dashboard_path, 'w') as f:
            json.dump(dashboard_config, f, indent=2)
            
        logger.info(f"Dashboard configuration saved to {dashboard_path}")
        
    def create_operational_dashboard(self):
        """Create operational dashboard for daily risk monitoring."""
        logger.info("Creating operational risk monitoring dashboard")
        
        operational_config = {
            "name": "Operational Risk Monitoring",
            "description": "Real-time operational metrics for underwriting teams",
            "refreshSchedule": "Every 15 minutes",
            "pages": [
                {
                    "name": "Real-time Metrics",
                    "visuals": [
                        {
                            "type": "Table",
                            "title": "Recent High-Risk Applications",
                            "columns": ["application_id", "risk_score", "industry_code", "assessment_timestamp"]
                        },
                        {
                            "type": "BarChart",
                            "title": "Risk by Industry",
                            "x_axis": "industry_code",
                            "y_axis": "Average Risk Score"
                        }
                    ]
                }
            ]
        }
        
        operational_path = Path("../powerbi/dashboards/operational_monitoring_dashboard.json")
        operational_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(operational_path, 'w') as f:
            json.dump(operational_config, f, indent=2)
            
        logger.info(f"Operational dashboard saved to {operational_path}")
        
    def deploy_dashboards(self):
        """Deploy dashboards to Power BI workspace."""
        logger.info("Deploying dashboards to Power BI workspace")
        
        # Placeholder for actual Power BI deployment
        logger.info("Note: Dashboard deployment requires Power BI REST API integration")
        logger.info("Dashboard configurations are ready for manual import or API deployment")

def main():
    """Main execution function."""
    builder = RiskDashboardBuilder()
    
    builder.create_executive_dashboard()
    builder.create_operational_dashboard()
    builder.deploy_dashboards()
    
    print("✅ Lab 2 - Risk dashboards created successfully")
    print("Next: Run 05_deploy_predictive_models.py to implement ML models")

if __name__ == "__main__":
    main()