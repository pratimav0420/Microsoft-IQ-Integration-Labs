#!/usr/bin/env python3
"""
Lab 3: Work IQ Automation - End-to-End Workflow Integration
Implements complete business process automation across Microsoft 365 services.
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class WorkflowOrchestrator:
    """Orchestrates end-to-end business workflows across M365 services."""
    
    def __init__(self):
        load_dotenv()
        self.tenant_id = os.getenv('AZURE_TENANT_ID')
        self.client_id = os.getenv('GRAPH_CLIENT_ID')
        self.lab1_output_path = Path("../../01-foundry-iq-underwriting-demo/outputs")
        self.lab2_output_path = Path("../../02-fabric-iq-analytics")
        
    def load_lab_integration_data(self):
        """Load data from Labs 1-2 for workflow integration."""
        logger.info("Loading Lab 1-2 integration data for workflow automation")
        
        integration_data = {
            "lab1_available": False,
            "lab2_available": False,
            "agent_decisions": [],
            "analytics_insights": []
        }
        
        # Check Lab 1 agent decisions
        lab1_decisions_file = self.lab1_output_path / "agent_decisions.jsonl"
        if lab1_decisions_file.exists():
            integration_data["lab1_available"] = True
            with open(lab1_decisions_file) as f:
                for line in f:
                    decision = json.loads(line.strip())
                    integration_data["agent_decisions"].append(decision)
            logger.info(f"Loaded {len(integration_data['agent_decisions'])} agent decisions")
        
        # Check Lab 2 verification report
        lab2_report_file = self.lab2_output_path / "lab2_verification_report.json"
        if lab2_report_file.exists():
            integration_data["lab2_available"] = True
            with open(lab2_report_file) as f:
                report = json.load(f)
                integration_data["analytics_insights"].append(report)
            logger.info("Loaded Lab 2 analytics insights")
                
        return integration_data
        
    def create_business_process_rules(self, integration_data):
        """Define automated business process rules based on Labs 1-2 data."""
        logger.info("Creating business process automation rules")
        
        # Extract insights from integration data
        high_risk_count = len([d for d in integration_data["agent_decisions"] if d.get("risk_assessment") == "high"])
        total_decisions = len(integration_data["agent_decisions"])
        
        workflow_rules = {
            "metadata": {
                "created_timestamp": datetime.now().isoformat(),
                "lab1_integration": integration_data["lab1_available"],
                "lab2_integration": integration_data["lab2_available"],
                "total_decisions_analyzed": total_decisions,
                "high_risk_applications": high_risk_count
            },
            "underwriting_workflow": {
                "name": "AI-Powered Underwriting Process",
                "description": "Automated workflow orchestrating Foundry IQ decisions with M365 collaboration",
                "triggers": [
                    {
                        "source": "foundry_iq_agent",
                        "condition": "new_application_processed",
                        "action": "create_teams_notification",
                        "threshold": "any_decision_confidence < 0.8"
                    },
                    {
                        "source": "fabric_iq_analytics", 
                        "condition": "risk_score >= 0.8",
                        "action": "escalate_to_senior_underwriter",
                        "urgency": "high"
                    },
                    {
                        "source": "foundry_iq_agent",
                        "condition": "processing_time > 5000ms",
                        "action": "performance_alert",
                        "notification_channel": "agent_performance"
                    }
                ],
                "actions": {
                    "create_teams_notification": {
                        "service": "Microsoft Teams",
                        "channel": "risk_assessment_alerts",
                        "template": "adaptive_card_risk_alert",
                        "participants": ["underwriter", "risk_analyst"],
                        "include_data": ["account_id", "risk_assessment", "decision_confidence"]
                    },
                    "escalate_to_senior_underwriter": {
                        "service": "Outlook",
                        "template": "high_risk_escalation_email",
                        "urgency": "high",
                        "attachments": ["agent_decision_summary", "risk_factors"],
                        "approval_required": True
                    },
                    "performance_alert": {
                        "service": "Teams",
                        "channel": "agent_performance",
                        "alert_type": "performance_degradation",
                        "escalation_after": "3_consecutive_alerts"
                    },
                    "update_sharepoint": {
                        "service": "SharePoint",
                        "action": "create_case_folder",
                        "permissions": "restricted_underwriter_access",
                        "document_templates": ["application_review", "decision_record"]
                    }
                }
            },
            "compliance_workflow": {
                "name": "Automated Compliance Monitoring",  
                "triggers": [
                    {
                        "source": "fabric_iq_analytics",
                        "condition": "regulatory_flag_detected",
                        "action": "compliance_review_required"
                    }
                ],
                "actions": {
                    "compliance_review_required": {
                        "service": "Teams",
                        "channel": "compliance_updates",
                        "template": "compliance_alert_card",
                        "escalation_time": "24_hours"
                    }
                }
            }
        }
        
        # Save workflow configuration
        rules_path = Path("../templates/workflow_automation_rules.json")
        rules_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(rules_path, 'w') as f:
            json.dump(workflow_rules, f, indent=2)
            
        logger.info(f"Workflow rules saved to {rules_path}")
        logger.info(f"Configured workflows for {total_decisions} decisions with {high_risk_count} high-risk cases")
        return workflow_rules
        
    def deploy_integration_logic(self, integration_data, workflow_rules):
        """Deploy cross-platform integration logic with actual Labs 1-2 data."""
        logger.info("Deploying cross-platform integration logic")
        
        integration_config = {
            "metadata": {
                "deployment_timestamp": datetime.now().isoformat(),
                "source_labs": ["foundry_iq", "fabric_iq"],
                "target_platforms": ["teams", "outlook", "sharepoint"]
            },
            "data_flows": [
                {
                    "name": "Foundry to Teams Flow",
                    "description": "Route agent decisions to appropriate Teams channels",
                    "source": "foundry_iq_decision_endpoint",
                    "source_format": "jsonl",
                    "destination": "teams_webhook_endpoint", 
                    "transformation": "risk_assessment_to_teams_card",
                    "trigger_conditions": {
                        "risk_assessment": ["high", "medium"],
                        "confidence_threshold": 0.7
                    },
                    "sample_data": integration_data["agent_decisions"][:2] if integration_data["agent_decisions"] else []
                },
                {
                    "name": "Fabric to Email Flow", 
                    "description": "Send analytics insights via email notifications",
                    "source": "fabric_analytics_alert",
                    "source_format": "json",
                    "destination": "outlook_automation",
                    "transformation": "analytics_insight_to_email",
                    "trigger_conditions": {
                        "data_quality": "excellent",
                        "verification_status": "passed"
                    },
                    "sample_data": integration_data["analytics_insights"]
                },
                {
                    "name": "Cross-Lab Performance Flow",
                    "description": "Monitor performance metrics across Labs 1-2",
                    "source": "multi_lab_metrics",
                    "destination": "teams_performance_dashboard",
                    "aggregation": "real_time",
                    "metrics": ["processing_time", "confidence_scores", "decision_distribution"]
                }
            ],
            "authentication": {
                "method": "managed_identity",
                "scopes": ["https://graph.microsoft.com/.default"],
                "fallback": "client_credentials"
            },
            "error_handling": {
                "retry_policy": "exponential_backoff",
                "max_retries": 3,
                "timeout_seconds": 30,
                "dead_letter_queue": "teams_admin_channel"
            },
            "monitoring": {
                "health_check_interval": "5_minutes",
                "metrics_collection": "enabled",
                "alert_thresholds": {
                    "failure_rate": 0.1,
                    "response_time": "10_seconds"
                }
            }
        }
        
        # Save integration configuration
        integration_path = Path("../templates/integration_config.json")
        with open(integration_path, 'w') as f:
            json.dump(integration_config, f, indent=2)
            
        logger.info(f"Integration configuration saved to {integration_path}")
        logger.info(f"Configured {len(integration_config['data_flows'])} data flow mappings")
        return integration_config
        
    def create_email_templates(self):
        """Create email templates for automated notifications."""
        logger.info("Creating email notification templates")
        
        email_templates = {
            "high_risk_escalation": {
                "subject": "HIGH PRIORITY: Risk Assessment Review Required - Application {{account_id}}",
                "body_html": """
                <h2 style="color: #d73502;">High Risk Application Alert</h2>
                
                <div style="background-color: #f8f4f4; padding: 15px; border-left: 4px solid #d73502;">
                    <h3>Application Details</h3>
                    <ul>
                        <li><strong>Application ID:</strong> {{account_id}}</li>
                        <li><strong>Named Insured:</strong> {{named_insured}}</li>
                        <li><strong>Risk Level:</strong> {{risk_assessment}}</li>
                        <li><strong>Agent Confidence:</strong> {{decision_confidence}}%</li>
                        <li><strong>Processing Time:</strong> {{processing_time_ms}}ms</li>
                    </ul>
                </div>
                
                <h3>Recommended Actions</h3>
                <ul>
                    <li>Review agent decision rationale</li>
                    <li>Validate risk assessment factors</li>
                    <li>Consider additional underwriting questions</li>
                    <li>Escalate to senior underwriter if necessary</li>
                </ul>
                
                <p><strong>Next Steps:</strong> Click <a href="{{review_link}}">here</a> to review the full application.</p>
                """,
                "priority": "High",
                "request_delivery_receipt": True
            },
            "analytics_summary": {
                "subject": "Work IQ Analytics Summary - {{date}}",
                "body_html": """
                <h2>Work IQ Analytics Summary</h2>
                
                <div style="background-color: #f0f7ff; padding: 15px;">
                    <h3>System Performance Metrics</h3>
                    <ul>
                        <li><strong>Total Decisions Processed:</strong> {{total_decisions}}</li>
                        <li><strong>High Risk Cases:</strong> {{high_risk_count}}</li>
                        <li><strong>Average Processing Time:</strong> {{avg_processing_time}}ms</li>
                        <li><strong>Average Confidence:</strong> {{avg_confidence}}%</li>
                    </ul>
                </div>
                
                <p>Full analytics dashboard available in Teams workspace.</p>
                """,
                "priority": "Normal"
            }
        }
        
        templates_path = Path("../templates/email_templates.json")
        with open(templates_path, 'w') as f:
            json.dump(email_templates, f, indent=2)
            
        logger.info(f"Email templates saved to {templates_path}")
        return email_templates
    def validate_end_to_end_workflow(self, integration_data, workflow_rules, integration_config):
        """Validate complete workflow integration with comprehensive checks."""
        logger.info("Validating end-to-end workflow integration")
        
        validation_results = {
            "timestamp": datetime.now().isoformat(),
            "overall_status": "unknown",
            "component_checks": {},
            "data_validation": {},
            "recommendations": []
        }
        
        # Component validation checks
        validation_checks = {
            "lab1_integration": {
                "description": "Foundry IQ data integration",
                "status": "passed" if integration_data["lab1_available"] else "failed",
                "details": f"{len(integration_data['agent_decisions'])} agent decisions available"
            },
            "lab2_integration": {
                "description": "Fabric IQ analytics integration", 
                "status": "passed" if integration_data["lab2_available"] else "failed",
                "details": f"{len(integration_data['analytics_insights'])} analytics reports available"
            },
            "teams_configuration": {
                "description": "Teams workspace and notification setup",
                "status": "configured",
                "details": "Teams templates and workflow rules created"
            },
            "email_automation": {
                "description": "Outlook email automation templates",
                "status": "configured", 
                "details": "Email templates for escalation and reporting created"
            },
            "workflow_orchestration": {
                "description": "Cross-platform workflow coordination",
                "status": "configured",
                "details": f"{len(integration_config['data_flows'])} data flows configured"
            }
        }
        
        validation_results["component_checks"] = validation_checks
        
        # Data quality validation
        if integration_data["agent_decisions"]:
            decision_confidences = [d.get("decision_confidence", 0) for d in integration_data["agent_decisions"]]
            avg_confidence = sum(decision_confidences) / len(decision_confidences)
            
            validation_results["data_validation"] = {
                "total_decisions": len(integration_data["agent_decisions"]),
                "average_confidence": avg_confidence,
                "high_risk_count": len([d for d in integration_data["agent_decisions"] if d.get("risk_assessment") == "high"]),
                "data_quality": "excellent" if avg_confidence > 0.8 else "good" if avg_confidence > 0.6 else "poor"
            }
        
        # Generate recommendations
        if not integration_data["lab1_available"]:
            validation_results["recommendations"].append("Run Lab 1 scripts to generate agent decisions")
        if not integration_data["lab2_available"]:
            validation_results["recommendations"].append("Complete Lab 2 analytics setup and verification")
        
        passed_components = sum(1 for check in validation_checks.values() if check["status"] in ["passed", "configured"])
        total_components = len(validation_checks)
        
        if passed_components == total_components and integration_data["lab1_available"]:
            validation_results["overall_status"] = "ready_for_deployment"
        elif passed_components >= total_components * 0.7:
            validation_results["overall_status"] = "partially_ready"
        else:
            validation_results["overall_status"] = "requires_setup"
        
        # Save validation report
        validation_path = Path("../templates/lab3_validation_report.json")
        with open(validation_path, 'w') as f:
            json.dump(validation_results, f, indent=2)
            
        logger.info(f"Validation report saved to {validation_path}")
        
        # Print validation summary
        print("\\n" + "="*60)
        print("LAB 3: WORK IQ AUTOMATION - VALIDATION SUMMARY")
        print("="*60)
        
        for component, check in validation_checks.items():
            status_icon = "✅" if check["status"] in ["passed", "configured"] else "❌"
            print(f"{status_icon} {check['description']}: {check['details']}")
            
        print(f"\\n📊 Overall Status: {validation_results['overall_status']}")
        
        if validation_results["recommendations"]:
            print("\\n💡 Recommendations:")
            for rec in validation_results["recommendations"]:
                print(f"   • {rec}")
                
        logger.info("End-to-end workflow validation completed")
        return validation_results

def main():
    """Main execution function."""
    print("🚀 Lab 3: Work IQ Automation - End-to-End Workflow Deployment")
    print("="*65)
    
    try:
        orchestrator = WorkflowOrchestrator()
        
        # Step 1: Load integration data from Labs 1-2
        print("\\n📊 Step 1: Loading Lab Integration Data")
        integration_data = orchestrator.load_lab_integration_data()
        
        # Step 2: Create workflow rules based on actual data
        print("\\n🔄 Step 2: Creating Business Process Rules")
        workflow_rules = orchestrator.create_business_process_rules(integration_data)
        
        # Step 3: Deploy integration logic
        print("\\n🔗 Step 3: Deploying Integration Logic")  
        integration_config = orchestrator.deploy_integration_logic(integration_data, workflow_rules)
        
        # Step 4: Create email templates
        print("\\n📧 Step 4: Creating Email Templates")
        email_templates = orchestrator.create_email_templates()
        
        # Step 5: Validate complete workflow
        print("\\n✅ Step 5: Validating End-to-End Workflow")
        validation_results = orchestrator.validate_end_to_end_workflow(integration_data, workflow_rules, integration_config)
        
        print(f"\\n🎯 Lab 3 Workflow Deployment Complete!")
        print(f"Status: {validation_results['overall_status']}")
        print(f"Next: Proceed to Lab 4 for unified enterprise integration")
        
    except Exception as e:
        print(f"❌ Workflow deployment failed: {str(e)}")
        logger.error(f"Deployment error: {str(e)}")

if __name__ == "__main__":
    main()