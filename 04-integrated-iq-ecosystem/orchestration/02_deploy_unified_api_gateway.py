#!/usr/bin/env python3
"""
Lab 4: Integrated IQ Ecosystem - Unified API Gateway Deployment
Deploys centralized API management for all three IQ platforms.
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class UnifiedAPIGateway:
    """Deploys and configures unified API gateway for multi-IQ integration."""
    
    def __init__(self):
        load_dotenv() 
        self.subscription_id = os.getenv('AZURE_SUBSCRIPTION_ID')
        self.resource_group = os.getenv('INTEGRATION_RESOURCE_GROUP')
        self.apim_service_name = os.getenv('APIM_SERVICE_NAME')
        
    def create_gateway_configuration(self):
        """Create unified API gateway configuration."""
        logger.info("Creating unified API gateway configuration")
        
        gateway_config = {
            "serviceName": self.apim_service_name,
            "apis": [
                {
                    "name": "foundry-intelligence-api",
                    "displayName": "Foundry IQ Intelligence API",
                    "path": "/foundry",
                    "serviceUrl": "${FOUNDRY_BACKEND_URL}",
                    "protocols": ["https"],
                    "operations": [
                        {
                            "name": "query-knowledge-base",
                            "method": "POST",
                            "urlTemplate": "/knowledge/query"
                        },
                        {
                            "name": "assess-risk",
                            "method": "POST", 
                            "urlTemplate": "/agents/assess-risk"
                        }
                    ]
                },
                {
                    "name": "fabric-analytics-api",
                    "displayName": "Fabric IQ Analytics API", 
                    "path": "/fabric",
                    "serviceUrl": "${FABRIC_BACKEND_URL}",
                    "protocols": ["https"],
                    "operations": [
                        {
                            "name": "get-risk-insights",
                            "method": "GET",
                            "urlTemplate": "/analytics/risk-insights"
                        },
                        {
                            "name": "get-performance-metrics",
                            "method": "GET",
                            "urlTemplate": "/analytics/performance"
                        }
                    ]
                },
                {
                    "name": "work-productivity-api",
                    "displayName": "Work IQ Productivity API",
                    "path": "/work",
                    "serviceUrl": "${WORK_BACKEND_URL}",
                    "protocols": ["https"],
                    "operations": [
                        {
                            "name": "create-workflow",
                            "method": "POST",
                            "urlTemplate": "/workflows/create"
                        },
                        {
                            "name": "notify-stakeholders",
                            "method": "POST",
                            "urlTemplate": "/notifications/send"
                        }
                    ]
                },
                {
                    "name": "unified-intelligence-api",
                    "displayName": "Unified Intelligence API",
                    "path": "/unified", 
                    "serviceUrl": "${UNIFIED_BACKEND_URL}",
                    "protocols": ["https"],
                    "operations": [
                        {
                            "name": "comprehensive-assessment",
                            "method": "POST",
                            "urlTemplate": "/assess/comprehensive"
                        }
                    ]
                }
            ],
            "policies": {
                "global": [
                    {
                        "name": "cors",
                        "allow-origins": ["*"],
                        "allow-methods": ["GET", "POST", "PUT", "DELETE"],
                        "allow-headers": ["*"]
                    },
                    {
                        "name": "rate-limit",
                        "calls": 1000,
                        "renewal-period": 60
                    }
                ],
                "api-level": [
                    {
                        "name": "authentication",
                        "type": "oauth2",
                        "authority": f"https://login.microsoftonline.com/{os.getenv('AZURE_TENANT_ID')}"
                    }
                ]
            }
        }
        
        # Save gateway configuration
        config_path = Path("../monitoring/api_gateway_config.json")
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(config_path, 'w') as f:
            json.dump(gateway_config, f, indent=2)
            
        logger.info(f"Gateway configuration saved to {config_path}")
        
    def setup_cross_platform_routing(self):
        """Configure intelligent routing between IQ platforms."""
        logger.info("Setting up cross-platform intelligent routing")
        
        routing_rules = {
            "intelligent_routing": {
                "rules": [
                    {
                        "condition": "request.path.startswith('/unified/assess')",
                        "action": "route_to_all_platforms",
                        "aggregation": "weighted_decision"
                    },
                    {
                        "condition": "request.headers['x-priority'] == 'high'",
                        "action": "prioritize_processing",
                        "timeout": 30
                    }
                ]
            },
            "load_balancing": {
                "strategy": "weighted_round_robin",
                "health_check": {
                    "interval": 30,
                    "timeout": 10,
                    "unhealthy_threshold": 3
                }
            }
        }
        
        routing_path = Path("../monitoring/routing_config.json")
        with open(routing_path, 'w') as f:
            json.dump(routing_rules, f, indent=2)
            
        logger.info(f"Routing configuration saved to {routing_path}")
        
    def deploy_gateway(self):
        """Deploy the unified API gateway."""
        logger.info("Deploying unified API gateway")
        
        # Placeholder for actual Azure deployment
        deployment_status = {
            "status": "configured",
            "message": "Gateway configuration ready for Azure API Management deployment",
            "next_steps": [
                "Deploy through Azure Portal or ARM template",
                "Configure backend service URLs",
                "Set up authentication policies",
                "Validate cross-platform connectivity"
            ]
        }
        
        status_path = Path("../monitoring/deployment_status.json")
        with open(status_path, 'w') as f:
            json.dump(deployment_status, f, indent=2)
            
        logger.info("Gateway deployment configuration completed")

def main():
    """Main execution function."""
    gateway = UnifiedAPIGateway()
    
    gateway.create_gateway_configuration()
    gateway.setup_cross_platform_routing()
    gateway.deploy_gateway()
    
    print("✅ Lab 4 - Unified API gateway configured successfully")
    print("Next: Deploy super underwriter agent with unified-agents/super_underwriter_agent.py")

if __name__ == "__main__":
    main()