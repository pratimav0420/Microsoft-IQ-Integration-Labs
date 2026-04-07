#!/usr/bin/env python3
"""
Lab 4: Integrated IQ Ecosystem - Super Underwriter Agent
Demonstrates unified intelligent agent leveraging all three IQ platforms.
"""

import os
import json
import asyncio
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SuperUnderwriterAgent:
    """Intelligent agent leveraging Foundry IQ, Fabric IQ, and Work IQ capabilities."""
    
    def __init__(self):
        load_dotenv()
        self.foundry_endpoint = os.getenv('PROJECT_ENDPOINT')
        self.fabric_workspace_id = os.getenv('FABRIC_WORKSPACE_ID')
        self.graph_client_id = os.getenv('GRAPH_CLIENT_ID')
        self.unified_api_endpoint = os.getenv('APIM_SERVICE_URL', 'https://apim-iq-integration.azure-api.net')
        
    async def comprehensive_assessment(self, application_data: dict) -> dict:
        """Perform comprehensive assessment using all three IQ platforms."""
        logger.info(f"Starting comprehensive assessment for application {application_data.get('id')}")
        
        # Step 1: Foundry IQ - Knowledge-based analysis
        knowledge_assessment = await self.foundry_knowledge_analysis(application_data)
        
        # Step 2: Fabric IQ - Analytics and risk scoring  
        analytics_assessment = await self.fabric_analytics_analysis(application_data)
        
        # Step 3: Work IQ - Workflow recommendations
        workflow_recommendations = await self.work_workflow_analysis(application_data)
        
        # Step 4: Unified decision synthesis
        unified_decision = self.synthesize_cross_platform_decision(
            knowledge_assessment, analytics_assessment, workflow_recommendations
        )
        
        logger.info("Comprehensive assessment completed")
        return unified_decision
        
    async def foundry_knowledge_analysis(self, application_data: dict) -> dict:
        """Analyze application using Foundry IQ knowledge capabilities."""
        logger.info("Performing Foundry IQ knowledge analysis")
        
        # Simulate Foundry IQ knowledge base query
        knowledge_result = {
            "platform": "Foundry IQ",
            "knowledge_sources_consulted": [
                "underwriting_guidelines.pdf",
                "industry_regulations.pdf", 
                "historical_claims_data.json"
            ],
            "risk_indicators": {
                "industry_compliance": 0.85,
                "regulatory_alignment": 0.92,
                "historical_precedent": 0.78
            },
            "citations": [
                "Section 4.2.1 of underwriting guidelines indicates moderate risk for this industry category",
                "Regulatory framework NAIC-2024 supports this application type"
            ],
            "confidence_score": 0.87
        }
        
        logger.info("Foundry IQ analysis completed")
        return knowledge_result
        
    async def fabric_analytics_analysis(self, application_data: dict) -> dict:
        """Analyze application using Fabric IQ analytics capabilities."""
        logger.info("Performing Fabric IQ analytics analysis")
        
        # Simulate Fabric IQ predictive analytics
        analytics_result = {
            "platform": "Fabric IQ", 
            "predictive_models": {
                "claims_probability": 0.23,
                "severity_score": 0.45,
                "profitability_index": 0.78
            },
            "comparative_analysis": {
                "industry_percentile": 65,
                "peer_group_ranking": "above_average",
                "market_segment_fit": 0.82
            },
            "trend_analysis": {
                "risk_trajectory": "stable",
                "market_conditions": "favorable",
                "seasonal_factors": "low_impact"
            },
            "recommendation": "approve_with_standard_terms"
        }
        
        logger.info("Fabric IQ analysis completed")
        return analytics_result
        
    async def work_workflow_analysis(self, application_data: dict) -> dict:
        """Determine workflow actions using Work IQ capabilities."""
        logger.info("Performing Work IQ workflow analysis")
        
        # Simulate Work IQ workflow recommendations
        workflow_result = {
            "platform": "Work IQ",
            "automated_actions": [
                {
                    "action": "create_teams_workspace",
                    "participants": ["underwriter", "risk_analyst"],
                    "timeline": "immediate"
                },
                {
                    "action": "schedule_review_meeting",
                    "attendees": ["senior_underwriter", "compliance_officer"],
                    "timeline": "within_24_hours"
                },
                {
                    "action": "generate_approval_documents",
                    "templates": ["standard_policy_template", "terms_conditions"],
                    "timeline": "after_approval"
                }
            ],
            "stakeholder_notifications": [
                {
                    "recipient": "applicant",
                    "method": "email",
                    "template": "application_received_confirmation"
                },
                {
                    "recipient": "underwriting_team",
                    "method": "teams_notification", 
                    "template": "new_application_alert"
                }
            ],
            "compliance_checks": {
                "required_approvals": 2,
                "documentation_complete": True,
                "regulatory_clearance": "approved"
            }
        }
        
        logger.info("Work IQ analysis completed")
        return workflow_result
        
    def synthesize_cross_platform_decision(self, foundry_result: dict, fabric_result: dict, work_result: dict) -> dict:
        """Synthesize unified decision from all three platforms."""
        logger.info("Synthesizing cross-platform unified decision")
        
        # Weighted decision algorithm
        knowledge_weight = 0.4
        analytics_weight = 0.4  
        workflow_weight = 0.2
        
        # Calculate composite scores
        composite_confidence = (
            foundry_result['confidence_score'] * knowledge_weight +
            (fabric_result['predictive_models']['profitability_index']) * analytics_weight +
            (1.0 if work_result['compliance_checks']['documentation_complete'] else 0.5) * workflow_weight
        )
        
        unified_decision = {
            "decision_id": f"unified_{hash(str(foundry_result) + str(fabric_result) + str(work_result)) % 10000}",
            "overall_recommendation": "approve" if composite_confidence > 0.75 else "review_required",
            "composite_confidence": round(composite_confidence, 3),
            "platform_contributions": {
                "foundry_iq": {
                    "weight": knowledge_weight,
                    "confidence": foundry_result['confidence_score'],
                    "key_insight": "Strong regulatory compliance and historical precedent support"
                },
                "fabric_iq": {
                    "weight": analytics_weight,
                    "confidence": fabric_result['predictive_models']['profitability_index'],
                    "key_insight": "Above-average profitability with stable risk profile"
                },
                "work_iq": {
                    "weight": workflow_weight,
                    "confidence": 1.0,
                    "key_insight": "All documentation complete, automated workflow ready"
                }
            },
            "next_actions": work_result['automated_actions'],
            "reasoning": f"Decision based on {len([foundry_result, fabric_result, work_result])} platform analysis with {composite_confidence:.1%} overall confidence",
            "timestamp": "2024-01-01T12:00:00Z"
        }
        
        logger.info(f"Unified decision: {unified_decision['overall_recommendation']} (confidence: {composite_confidence:.1%})")
        return unified_decision
        
    def save_decision_audit_trail(self, decision: dict, application_id: str):
        """Save complete audit trail of unified decision."""
        audit_path = Path(f"../monitoring/decision_audit_{application_id}.json")
        audit_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(audit_path, 'w') as f:
            json.dump(decision, f, indent=2)
            
        logger.info(f"Decision audit trail saved to {audit_path}")

async def main():
    """Demonstrate unified agent capabilities."""
    agent = SuperUnderwriterAgent()
    
    # Sample application for demonstration
    sample_application = {
        "id": "APP-DEMO-001",
        "applicant": "Demo Manufacturing Corp",
        "industry": "Manufacturing",
        "coverage_amount": 1000000,
        "location": "New York, NY"
    }
    
    # Perform comprehensive assessment
    decision = await agent.comprehensive_assessment(sample_application)
    
    # Save audit trail
    agent.save_decision_audit_trail(decision, sample_application['id'])
    
    print("✅ Lab 4 - Super Underwriter Agent demonstration completed")
    print(f"Decision: {decision['overall_recommendation']} (confidence: {decision['composite_confidence']:.1%})")
    print("Next: Run 03_validate_integration_health.py for complete system validation")

if __name__ == "__main__":
    asyncio.run(main())