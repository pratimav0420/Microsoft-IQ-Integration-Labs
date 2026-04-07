#!/usr/bin/env python3
"""
Lab 3: Work IQ Automation - Teams Integration Configuration
Configures Microsoft Teams workspaces for AI-driven collaboration workflows.
"""

import os
import json
import asyncio
from pathlib import Path
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TeamsIntegration:
    """Handles Microsoft Teams workspace configuration for underwriting workflows."""
    
    def __init__(self):
        load_dotenv()
        self.tenant_id = os.getenv('AZURE_TENANT_ID')
        self.client_id = os.getenv('GRAPH_CLIENT_ID')
        self.default_team_name = os.getenv('TEAMS_WORKSPACE_NAME', 'AI Underwriting Hub')
        
        # Demo mode - generate templates without requiring credentials
        self.demo_mode = not all([self.tenant_id, self.client_id])
        
        if not self.demo_mode:
            self.credential = DefaultAzureCredential()
        else:
            logger.info("Running in demo mode - credentials not required for template generation")
        
    def create_team_workspace(self, team_name: str = None):
        """Create dedicated Teams workspace for AI underwriting operations."""
        team_name = team_name or self.default_team_name
        logger.info(f"Creating Teams workspace: {team_name}")
        
        team_config = {
            "displayName": team_name,
            "description": "AI-powered underwriting collaboration workspace with intelligent automation",
            "visibility": "Private",
            "memberSettings": {
                "allowCreateUpdateChannels": True,
                "allowAddRemoveApps": True
            },
            "messagingSettings": {
                "allowUserEditMessages": True,
                "allowUserDeleteMessages": True
            },
            "channels": [
                {
                    "displayName": "Risk Assessment Alerts",
                    "description": "Automated notifications for high-risk applications requiring immediate attention"
                },
                {
                    "displayName": "Agent Performance",
                    "description": "Real-time analytics and performance metrics from Foundry IQ agents"
                },
                {
                    "displayName": "Compliance Updates", 
                    "description": "Regulatory changes and compliance requirement notifications"
                },
                {
                    "displayName": "New Applications",
                    "description": "Intake channel for new underwriting submissions with AI analysis"
                }
            ]
        }
        
        # Save configuration for deployment
        config_path = Path("../templates/underwriting_team_config.json")
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(config_path, 'w') as f:
            json.dump(team_config, f, indent=2)
            
        logger.info(f"Team configuration saved to {config_path}")
        
        # Placeholder for actual Teams API call
        logger.info("Note: Actual Teams creation requires Graph API deployment")
        
    def configure_notification_webhooks(self):
        """Configure webhooks for AI agent notifications."""
        logger.info("Setting up Teams notification webhooks")
        
        webhook_configs = {
            "risk_alerts": {
                "name": "High Risk Application Webhook",
                "description": "Receives notifications when risk score exceeds threshold",
                "targetChannel": "Risk Assessment Alerts",
                "triggerConditions": {
                    "riskScore": ">= 0.8",
                    "responseTime": "immediate"
                }
            },
            "agent_performance": {
                "name": "Agent Performance Webhook", 
                "description": "Updates on agent decision confidence and processing metrics",
                "targetChannel": "Agent Performance",
                "triggerConditions": {
                    "confidence": "< 0.7",
                    "processingTime": "> 5000",
                    "responseTime": "hourly"
                }
            },
            "new_submissions": {
                "name": "New Application Webhook",
                "description": "Notifications for new underwriting submissions with initial AI analysis",
                "targetChannel": "New Applications", 
                "triggerConditions": {
                    "newSubmission": True,
                    "responseTime": "immediate"
                }
            }
        }
        
        # Save webhook configurations
        webhook_path = Path("../templates/notification_webhook_configs.json")
        webhook_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(webhook_path, 'w') as f:
            json.dump(webhook_configs, f, indent=2)
            
        logger.info(f"Webhook configurations saved to {webhook_path}")
        
    def setup_adaptive_cards(self):
        """Create adaptive card templates for rich notifications."""
        logger.info("Creating adaptive card templates")
        
        risk_alert_card = {
            "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "type": "AdaptiveCard",
            "version": "1.5",
            "body": [
                {
                    "type": "TextBlock",
                    "text": "🔴 High Risk Application Alert",
                    "size": "Large",
                    "weight": "Bolder",
                    "color": "Attention"
                },
                {
                    "type": "FactSet",
                    "facts": [
                        {"title": "Application ID:", "value": "${applicationId}"},
                        {"title": "Risk Score:", "value": "${riskScore}"},
                        {"title": "Industry:", "value": "${industry}"},
                        {"title": "Agent Confidence:", "value": "${confidence}"}
                    ]
                }
            ],
            "actions": [
                {
                    "type": "Action.OpenUrl",
                    "title": "Review Application",
                    "url": "${reviewUrl}"
                },
                {
                    "type": "Action.Submit",
                    "title": "Escalate to Senior Underwriter",
                    "data": {"action": "escalate", "applicationId": "${applicationId}"}
                }
            ]
        }
        
        # Save adaptive card templates
        cards_path = Path("../templates/risk_alert_adaptive_card.json")
        cards_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(cards_path, 'w') as f:
            json.dump(risk_alert_card, f, indent=2)
            
        logger.info(f"Adaptive card template saved to {cards_path}")
        
    def configure_bot_integration(self):
        """Configure Teams bot for interactive AI assistance."""
        logger.info("Configuring Teams bot integration")
        
        bot_config = {
            "botId": "underwriting-assistant-bot",
            "name": "AI Underwriting Assistant",
            "description": "Intelligent bot providing real-time underwriting insights and decision support",
            "capabilities": [
                "Risk assessment queries", 
                "Policy document search",
                "Compliance validation",
                "Performance analytics"
            ],
            "commands": [
                {
                    "command": "assess",
                    "description": "Get risk assessment for application ID"
                },
                {
                    "command": "search",
                    "description": "Search knowledge base for specific information"
                },
                {
                    "command": "status",
                    "description": "Get current system status and metrics"
                }
            ]
        }
        
        bot_path = Path("../templates/teams_bot_config.json")
        bot_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(bot_path, 'w') as f:
            json.dump(bot_config, f, indent=2)
            
        logger.info(f"Bot configuration saved to {bot_path}")
        
    def validate_integration(self):
        """Validate Teams integration configuration."""
        logger.info("Validating Teams integration setup")
        
        required_files = [
            "../templates/underwriting_team_config.json",
            "../templates/notification_webhook_configs.json", 
            "../templates/risk_alert_adaptive_card.json",
            "../templates/teams_bot_config.json"
        ]
        
        validation_results = {}
        for file_path in required_files:
            if Path(file_path).exists():
                validation_results[file_path] = "✅ Configuration file created"
            else:
                validation_results[file_path] = "❌ Configuration file missing"
                
        for file_path, status in validation_results.items():
            logger.info(f"{Path(file_path).name}: {status}")

def main():
    """Main execution function."""
    teams = TeamsIntegration()
    
    teams.create_team_workspace()
    teams.configure_notification_webhooks()
    teams.setup_adaptive_cards()
    teams.configure_bot_integration()
    teams.validate_integration()
    
    print("✅ Lab 3 - Teams integration configured successfully")
    print("Next: Run 03_deploy_sharepoint_workflows.py to set up document workflows")

if __name__ == "__main__":
    main()