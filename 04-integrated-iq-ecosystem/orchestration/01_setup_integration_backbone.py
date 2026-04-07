#!/usr/bin/env python3
"""
Lab 4: Integrated IQ Ecosystem - Integration Backbone Setup
Establishes enterprise-grade infrastructure for cross-platform communication.
"""

import os
import json
import asyncio
from pathlib import Path
from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient
from azure.mgmt.eventhub import EventHubManagementClient
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class IntegrationBackbone:
    """Establishes enterprise-grade infrastructure for multi-IQ integration."""
    
    def __init__(self):
        load_dotenv()
        self.subscription_id = os.getenv('AZURE_SUBSCRIPTION_ID')
        self.resource_group = os.getenv('INTEGRATION_RESOURCE_GROUP', 'rg-iq-integration')
        self.location = os.getenv('AZURE_LOCATION', 'East US 2')
        self.environment = os.getenv('DEPLOYMENT_ENVIRONMENT', 'production')
        
        if not self.subscription_id:
            raise ValueError("Azure subscription ID required for integration backbone deployment")
            
        self.credential = DefaultAzureCredential()
        self.resource_client = ResourceManagementClient(self.credential, self.subscription_id)
        
    def create_resource_group(self):
        """Create dedicated resource group for integration infrastructure."""
        logger.info(f"Creating resource group: {self.resource_group}")
        
        rg_params = {
            'location': self.location,
            'tags': {
                'project': 'Microsoft-IQ-Integration',
                'environment': self.environment,
                'lab': 'Lab-4-Integrated-Ecosystem'
            }
        }
        
        try:
            result = self.resource_client.resource_groups.create_or_update(
                self.resource_group, rg_params
            )
            logger.info(f"Resource group created: {result.name}")
        except Exception as e:
            logger.error(f"Failed to create resource group: {str(e)}")
            raise
            
    def deploy_event_streaming_infrastructure(self):
        """Deploy Event Hub infrastructure for real-time data streaming."""
        logger.info("Deploying event streaming infrastructure")
        
        event_hub_config = {
            "namespace": f"eh-iq-integration-{self.environment}",
            "location": self.location,
            "sku": {
                "name": "Standard",
                "tier": "Standard", 
                "capacity": 2
            },
            "eventHubs": [
                {
                    "name": "foundry-iq-events",
                    "partitionCount": 4,
                    "messageRetentionInDays": 7,
                    "description": "Events from Foundry IQ agents and knowledge processing"
                },
                {
                    "name": "fabric-iq-events",
                    "partitionCount": 4,
                    "messageRetentionInDays": 7,
                    "description": "Analytics events and insights from Fabric IQ platform"
                },
                {
                    "name": "work-iq-events",
                    "partitionCount": 4,
                    "messageRetentionInDays": 7,
                    "description": "Productivity workflow events from Work IQ automation"
                },
                {
                    "name": "integration-events",
                    "partitionCount": 8,
                    "messageRetentionInDays": 14,
                    "description": "Cross-platform integration and orchestration events"
                }
            ]
        }
        
        # Save Event Hub configuration
        config_path = Path("../deployment/event-hub-config.json")
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(config_path, 'w') as f:
            json.dump(event_hub_config, f, indent=2)
            
        logger.info(f"Event Hub configuration saved to {config_path}")
        
    def setup_api_management(self):
        """Configure API Management for unified gateway."""
        logger.info("Setting up API Management for unified gateway")
        
        apim_config = {
            "serviceName": f"apim-iq-integration-{self.environment}",
            "location": self.location,
            "sku": {
                "name": "Developer",
                "capacity": 1
            },
            "apis": [
                {
                    "name": "foundry-iq-api",
                    "path": "/foundry",
                    "protocols": ["https"],
                    "description": "Unified access to Foundry IQ agent and knowledge capabilities"
                },
                {
                    "name": "fabric-iq-api", 
                    "path": "/fabric",
                    "protocols": ["https"],
                    "description": "Analytics and business intelligence API endpoints"
                },
                {
                    "name": "work-iq-api",
                    "path": "/work",
                    "protocols": ["https"], 
                    "description": "Productivity automation and workflow API endpoints"
                },
                {
                    "name": "unified-intelligence-api",
                    "path": "/unified",
                    "protocols": ["https"],
                    "description": "Cross-platform intelligent decision API"
                }
            ],
            "policies": [
                {
                    "name": "rate-limiting",
                    "scope": "global",
                    "config": {
                        "calls": 1000,
                        "renewal-period": 60,
                        "retry-after-header-name": "Retry-After"
                    }
                },
                {
                    "name": "authentication",
                    "scope": "api",
                    "config": {
                        "type": "oauth2",
                        "authority": f"https://login.microsoftonline.com/{os.getenv('AZURE_TENANT_ID')}"
                    }
                }
            ]
        }
        
        # Save API Management configuration
        apim_path = Path("../deployment/apim-config.json")
        with open(apim_path, 'w') as f:
            json.dump(apim_config, f, indent=2)
            
        logger.info(f"API Management configuration saved to {apim_path}")
        
    def configure_monitoring_stack(self):
        """Set up comprehensive monitoring and observability."""
        logger.info("Configuring monitoring and observability stack")
        
        monitoring_config = {
            "logAnalyticsWorkspace": f"law-iq-integration-{self.environment}",
            "applicationInsights": f"ai-iq-integration-{self.environment}",
            "dashboards": [
                {
                    "name": "IQ Integration Health Dashboard",
                    "description": "Overall health and performance metrics across all three IQ platforms",
                    "widgets": [
                        "Cross-platform response times",
                        "Error rates by service",
                        "Data flow throughput",
                        "Agent performance metrics"
                    ]
                },
                {
                    "name": "Business Impact Dashboard",
                    "description": "Business KPIs and ROI metrics from integrated intelligence",
                    "widgets": [
                        "Decision accuracy improvements",
                        "Process efficiency gains", 
                        "User adoption rates",
                        "Cost optimization metrics"
                    ]
                }
            ],
            "alertRules": [
                {
                    "name": "Cross-Platform Integration Failure",
                    "condition": "Failed integration attempts > 5 per minute",
                    "severity": "Critical",
                    "actions": ["Email admin team", "Create incident"]
                },
                {
                    "name": "Performance Degradation",
                    "condition": "Average response time > 5 seconds for 10 minutes",
                    "severity": "Warning",
                    "actions": ["Email operations team"]
                }
            ]
        }
        
        # Save monitoring configuration
        monitoring_path = Path("../deployment/monitoring-config.json")
        with open(monitoring_path, 'w') as f:
            json.dump(monitoring_config, f, indent=2)
            
        logger.info(f"Monitoring configuration saved to {monitoring_path}")
        
    def setup_security_infrastructure(self):
        """Configure security and compliance infrastructure."""
        logger.info("Setting up security and compliance infrastructure")
        
        security_config = {
            "keyVault": f"kv-iq-integration-{self.environment}",
            "managedIdentity": f"mi-iq-integration-{self.environment}",
            "secrets": [
                "foundry-iq-api-keys",
                "fabric-iq-connection-strings",
                "work-iq-graph-credentials"
            ],
            "rbacRoles": [
                {
                    "role": "IQ Integration Administrator",
                    "permissions": ["Full access to all integration resources"]
                },
                {
                    "role": "IQ Integration Operator", 
                    "permissions": ["Read/write access to operational resources"]
                },
                {
                    "role": "IQ Integration Reader",
                    "permissions": ["Read-only access to monitoring and logs"]
                }
            ]
        }
        
        # Save security configuration
        security_path = Path("../deployment/security-config.json")
        with open(security_path, 'w') as f:
            json.dump(security_config, f, indent=2)
            
        logger.info(f"Security configuration saved to {security_path}")
        
    def validate_infrastructure_readiness(self):
        """Validate infrastructure deployment readiness."""
        logger.info("Validating infrastructure deployment readiness")
        
        required_configs = [
            "../deployment/event-hub-config.json",
            "../deployment/apim-config.json",
            "../deployment/monitoring-config.json",
            "../deployment/security-config.json"
        ]
        
        validation_results = {}
        for config_file in required_configs:
            if Path(config_file).exists():
                with open(config_file, 'r') as f:
                    config = json.load(f)
                    validation_results[config_file] = f"✅ Configuration ready ({len(config)} components)"
            else:
                validation_results[config_file] = "❌ Configuration missing"
                
        for config_file, status in validation_results.items():
            logger.info(f"{Path(config_file).name}: {status}")
            
        # Check environment variables
        required_env_vars = [
            'AZURE_SUBSCRIPTION_ID',
            'AZURE_TENANT_ID', 
            'INTEGRATION_RESOURCE_GROUP'
        ]
        
        missing_vars = [var for var in required_env_vars if not os.getenv(var)]
        if missing_vars:
            logger.warning(f"Missing environment variables: {', '.join(missing_vars)}")
        else:
            logger.info("✅ All required environment variables configured")

def main():
    """Main execution function."""
    backbone = IntegrationBackbone()
    
    backbone.create_resource_group()
    backbone.deploy_event_streaming_infrastructure()
    backbone.setup_api_management()
    backbone.configure_monitoring_stack()
    backbone.setup_security_infrastructure()
    backbone.validate_infrastructure_readiness()
    
    print("✅ Lab 4 - Integration backbone setup completed successfully")
    print("Next: Run 02_deploy_unified_api_gateway.py to establish centralized API access")

if __name__ == "__main__":
    main()