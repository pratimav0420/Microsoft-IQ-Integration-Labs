"""
Lab 2: Fabric IQ Analytics Setup
Script 1: Setup Fabric Workspace and Lakehouse

This script demonstrates how to:
1. Create or configure a Microsoft Fabric workspace
2. Set up a lakehouse for underwriting data
3. Prepare the analytics environment for Labs 1-2 integration

Prerequisites:
- Microsoft Fabric workspace with appropriate permissions
- Completed Lab 1 (Foundry IQ Underwriting Demo)
- Azure credentials configured
"""

import os
import json
from datetime import datetime
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class FabricWorkspaceManager:
    """Manages Microsoft Fabric workspace setup and configuration"""
    
    def __init__(self):
        self.credential = DefaultAzureCredential()
        self.workspace_id = os.getenv('FABRIC_WORKSPACE_ID')
        self.subscription_id = os.getenv('AZURE_SUBSCRIPTION_ID')
        
    def setup_workspace(self):
        """Setup or validate Fabric workspace configuration"""
        print(f\"🏗️  Setting up Fabric workspace: {self.workspace_id}\")\
        
        # TODO: Implement Fabric API calls when SDK is available
        # For now, provide setup instructions
        
        setup_instructions = {
            \"workspace_setup\": {
                \"1\": \"Navigate to Microsoft Fabric portal (app.fabric.microsoft.com)\",
                \"2\": \"Create or select workspace for underwriting analytics\",
                \"3\": \"Enable required Fabric experiences (Data Engineering, Data Science, Power BI)\",
                \"4\": \"Configure workspace permissions for development team\",
                \"5\": \"Record workspace ID in .env file\"
            },
            \"required_permissions\": [
                \"Workspace Admin (for full setup)\",
                \"Contributor (for development)\",
                \"Viewer (for read-only access)\"
            ],
            \"fabric_experiences\": [
                \"Data Factory (for data pipelines)\",
                \"Data Engineering (for lakehouse)\", 
                \"Data Science (for ML models)\",
                \"Power BI (for dashboards)\"
            ]
        }
        
        print(json.dumps(setup_instructions, indent=2))
        return setup_instructions
        
    def create_lakehouse(self, lakehouse_name=\"underwriting_analytics\"):
        \"\"\"Create lakehouse for underwriting data from Lab 1\"\"\"
        print(f\"🏠 Creating lakehouse: {lakehouse_name}\")\
        
        # Lakehouse configuration for underwriting data
        lakehouse_config = {
            \"name\": lakehouse_name,
            \"description\": \"Analytics lakehouse for insurance underwriting data from Foundry IQ\",
            \"tables\": {
                \"submissions\": \"Raw underwriting submissions from Lab 1\",
                \"decisions\": \"Agent decision logs and reasoning\",
                \"documents\": \"Processed document metadata and embeddings\",
                \"risk_factors\": \"External risk data (weather, geospatial, etc.)\",
                \"performance_metrics\": \"Agent and process performance tracking\"
            },
            \"data_sources\": {
                \"Lab_1_outputs\": \"Foundry IQ submission results\",
                \"external_apis\": \"Market data, regulatory info\",
                \"historical_data\": \"Claims history and patterns\"
            }
        }
        
        # TODO: Implement actual lakehouse creation via Fabric API
        print(\"📋 Lakehouse configuration:\")\
        print(json.dumps(lakehouse_config, indent=2))
        
        return lakehouse_config
        
    def configure_data_sources(self):
        \"\"\"Configure data source connections for Lab 1 integration\"\"\"
        print(\"🔗 Configuring data source connections...\")\
        
        connections = {
            \"azure_blob_storage\": {
                \"purpose\": \"Connect to Lab 1 document storage\",\
                \"required_credentials\": \"Storage account key or managed identity\",
                \"datasets\": [\"PDF documents\", \"JSON submissions\", \"Agent logs\"]
            },\
            \"foundry_iq_api\": {
                \"purpose\": \"Direct integration with Foundry knowledge bases\",\
                \"endpoint\": \"From Lab 1 MCP endpoint\",\
                \"authentication\": \"Foundry project credentials\"
            },\
            \"external_data\": {
                \"market_data\": \"Insurance market indicators\",\
                \"regulatory_updates\": \"Compliance document feeds\",\
                \"economic_indicators\": \"Risk factor data\"
            }
        }
        
        print(json.dumps(connections, indent=2))
        return connections
        
    def validate_setup(self):
        \"\"\"Validate that workspace is ready for analytics development\"\"\"
        print(\"✅ Validating Fabric workspace setup...\")\
        
        checklist = {
            \"workspace_access\": \"Can access Fabric workspace\",\
            \"lakehouse_created\": \"Lakehouse exists and is accessible\",\
            \"data_connections\": \"Can connect to Lab 1 data sources\",
            \"permissions\": \"Adequate permissions for development\",
            \"capacity\": \"Sufficient capacity for analytics workloads\"
        }
        
        # TODO: Implement actual validation checks
        print(\"📝 Setup validation checklist:\")\
        for check, description in checklist.items():
            print(f\"   □ {description}\")\
            
        return checklist

def main():
    \"\"\"Main execution function\"\"\"
    print(\"🚀 Lab 2: Fabric IQ Analytics Setup\")\
    print(\"=\" * 50)\
    
    try:
        # Initialize workspace manager
        fabric_manager = FabricWorkspaceManager()
        
        # Execute setup steps
        print(\"\\n📋 Step 1: Workspace Configuration\")\
        workspace_config = fabric_manager.setup_workspace()
        
        print(\"\\n🏠 Step 2: Lakehouse Creation\")\
        lakehouse_config = fabric_manager.create_lakehouse()
        
        print(\"\\n🔗 Step 3: Data Source Configuration\")\
        connections = fabric_manager.configure_data_sources()
        
        print(\"\\n✅ Step 4: Setup Validation\")\
        validation = fabric_manager.validate_setup()
        
        # Save configuration for Lab 2 scripts
        lab_config = {
            \"timestamp\": datetime.now().isoformat(),\
            \"workspace\": workspace_config,
            \"lakehouse\": lakehouse_config,
            \"connections\": connections,
            \"validation\": validation
        }
        
        with open(\"fabric_setup_config.json\", \"w\") as f:
            json.dump(lab_config, f, indent=2)
            
        print(\"\\n🎯 Setup Complete!\")\
        print(\"Next steps:\")\
        print(\"1. Review fabric_setup_config.json for your environment\")\
        print(\"2. Complete manual setup steps in Fabric portal\")\
        print(\"3. Run script 02_ingest_underwriting_data.py\")\
        
    except Exception as e:
        print(f\"❌ Setup failed: {str(e)}\")\
        print(\"Please check your Fabric workspace permissions and configuration.\")\

if __name__ == \"__main__\":
    main()