"""
Lab 3: Work IQ Automation
Script 1: Setup Microsoft Graph API Permissions

This script demonstrates how to:
1. Configure Microsoft Graph API app registration
2. Set up required permissions for M365 integration
3. Test authentication and basic Graph API calls
4. Prepare Work IQ automation environment

Prerequisites:
- Azure AD/Entra ID tenant with admin permissions
- Completed Labs 1-2 for data integration
- Microsoft 365 Business/Enterprise licenses
"""

import os
import json
import asyncio
from datetime import datetime
from azure.identity import ClientSecretCredential, DefaultAzureCredential
from microsoft.graph.sdk import GraphServiceClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class GraphPermissionsManager:
    """Manages Microsoft Graph API setup and permissions for Work IQ integration"""
    
    def __init__(self):
        self.tenant_id = os.getenv('M365_TENANT_ID')
        self.client_id = os.getenv('M365_CLIENT_ID')
        self.client_secret = os.getenv('M365_CLIENT_SECRET')
        
        # Initialize Graph client
        if self.client_secret:
            credential = ClientSecretCredential(
                tenant_id=self.tenant_id,
                client_id=self.client_id,
                client_secret=self.client_secret
            )
        else:
            credential = DefaultAzureCredential()
            
        self.graph_client = GraphServiceClient(
            credential=credential,
            scopes=['https://graph.microsoft.com/.default']
        )
    
    def get_required_permissions(self):
        """Define required Graph API permissions for Work IQ scenarios"""
        
        permissions_config = {
            "application_permissions": {
                "Mail.Read": "Read mail in all mailboxes",
                "Mail.Send": "Send mail as any user", 
                "Mail.ReadWrite": "Read and write mail in all mailboxes",
                "Calendars.ReadWrite": "Read and write calendars in all mailboxes",
                "Files.ReadWrite.All": "Read and write files in all site collections",
                "Sites.ReadWrite.All": "Read and write items in all site collections",
                "Team.ReadBasic.All": "Read the names and descriptions of teams",
                "TeamMember.ReadWrite.All": "Add and remove members from teams",
                "Channel.ReadBasic.All": "Read the names and descriptions of channels",
                "ChannelMessage.Send": "Send channel messages",
                "User.Read.All": "Read all users' full profiles",
                "Group.ReadWrite.All": "Read and write all groups"
            },
            "delegated_permissions": {
                "User.Read": "Sign in and read user profile",
                "Mail.ReadWrite": "Read and write user mail",
                "Calendars.ReadWrite": "Have full access to user calendars",
                "Files.ReadWrite": "Have full access to user files",
                "Sites.ReadWrite.All": "Have full access to all site collections",
                "Team.ReadBasic.All": "Read basic team information",
                "offline_access": "Maintain access to data you have given it access to"
            }
        }
        
        print("📋 Required Microsoft Graph API Permissions:")
        print(json.dumps(permissions_config, indent=2))
        return permissions_config
    
    async def test_graph_connection(self):
        """Test Graph API connectivity and basic operations"""
        print("🔗 Testing Microsoft Graph API connection...")
        
        try:
            # Test basic user profile access
            me = await self.graph_client.me.get()
            print(f"✅ Successfully connected as: {me.display_name} ({me.user_principal_name})")
            
            # Test Teams access
            teams = await self.graph_client.me.joined_teams.get()
            if teams and teams.value:
                print(f"✅ Teams access verified - found {len(teams.value)} teams")
            else:
                print("⚠️  No teams found or limited Teams access")
                
            # Test SharePoint access
            sites = await self.graph_client.sites.get()
            if sites and sites.value:
                print(f"✅ SharePoint access verified - found {len(sites.value)} sites")
            else:
                print("⚠️  Limited SharePoint access")
                
            return True
            
        except Exception as e:
            print(f"❌ Graph API connection failed: {str(e)}")
            print("Please verify app registration and permissions")
            return False
    
    def setup_app_registration_instructions(self):
        """Provide step-by-step app registration setup instructions"""
        
        setup_steps = {
            "app_registration": {
                "1": "Go to Azure Portal > Azure Active Directory > App registrations",
                "2": "Click 'New registration'",
                "3": f"Name: 'Work IQ Automation - {datetime.now().strftime('%Y%m%d')}'",
                "4": "Supported account types: Single tenant",
                "5": "Redirect URI: Web - http://localhost:8000/auth/callback",
                "6": "Click 'Register'"
            },
            "api_permissions": {
                "1": "Go to 'API permissions' in your app",
                "2": "Click 'Add a permission' > Microsoft Graph",
                "3": "Add all Application permissions from the required list",
                "4": "Add all Delegated permissions from the required list", 
                "5": "Click 'Grant admin consent' (requires admin privileges)"
            },
            "client_secret": {
                "1": "Go to 'Certificates & secrets'",
                "2": "Click 'New client secret'",
                "3": "Description: 'Work IQ Lab Secret'",
                "4": "Expires: 12 months (adjust as needed)",
                "5": "Copy the secret value to your .env file immediately"
            },
            "configuration": {
                "M365_TENANT_ID": "Copy from app overview page",
                "M365_CLIENT_ID": "Application (client) ID from overview",
                "M365_CLIENT_SECRET": "Generated secret value"
            }
        }
        
        print("🏗️  Microsoft Graph App Registration Setup:")
        print(json.dumps(setup_steps, indent=2))
        return setup_steps
    
    def create_teams_workspace_config(self, workspace_name="Underwriting Agents"):
        """Generate Teams workspace configuration for underwriting workflows"""
        
        teams_config = {
            "workspace": {
                "name": workspace_name,
                "description": "AI-powered underwriting collaboration workspace",
                "privacy": "Private",  # Private, Public
                "template": "Standard"
            },
            "channels": [
                {
                    "name": "General",
                    "description": "General team discussions",
                    "type": "standard"
                },
                {
                    "name": "Risk Assessment",
                    "description": "High-risk application discussions",
                    "type": "standard"
                },
                {
                    "name": "Agent Insights", 
                    "description": "AI agent outputs and decisions",
                    "type": "standard"
                },
                {
                    "name": "Compliance Alerts",
                    "description": "Regulatory and compliance notifications",
                    "type": "standard"
                }
            ],
            "apps": [
                {
                    "name": "Power BI",
                    "purpose": "Fabric IQ dashboards integration"
                },
                {
                    "name": "SharePoint",
                    "purpose": "Document collaboration"
                },
                {
                    "name": "Custom Bot",
                    "purpose": "Foundry IQ agent interface"
                }
            ],
            "automation_scenarios": [
                "New high-risk submission alerts",
                "Agent decision broadcasting", 
                "Compliance deadline reminders",
                "Weekly performance summaries"
            ]
        }
        
        print(f"🏢 Teams Workspace Configuration for '{workspace_name}':")
        print(json.dumps(teams_config, indent=2))
        return teams_config
    
    def validate_work_iq_readiness(self):
        """Validate readiness for Work IQ automation scenarios"""
        print("✅ Validating Work IQ automation readiness...")
        
        checklist = {
            "authentication": "Graph API app registration and authentication working",
            "permissions": "Required Graph API permissions granted and consented", 
            "teams_access": "Can create and manage Teams workspaces",
            "sharepoint_access": "Can access and modify SharePoint sites",
            "outlook_integration": "Can send and receive emails programmatically",
            "lab_integration": "Can access data from Labs 1-2 for automation triggers"
        }
        
        # TODO: Implement actual validation checks
        print("📝 Work IQ readiness checklist:")
        for check, description in checklist.items():
            print(f"   □ {description}")
            
        return checklist

async def main():
    """Main execution function"""
    print("🚀 Lab 3: Work IQ Automation Setup")
    print("=" * 50)
    
    try:
        # Initialize Graph permissions manager
        graph_manager = GraphPermissionsManager()
        
        # Show required permissions
        print("\\n📋 Step 1: Required Permissions")
        permissions = graph_manager.get_required_permissions()
        
        # Provide setup instructions
        print("\\n🏗️  Step 2: App Registration Setup")
        setup_instructions = graph_manager.setup_app_registration_instructions()
        
        # Test Graph connection (if credentials exist)
        print("\\n🔗 Step 3: Connection Test")
        if graph_manager.client_id and graph_manager.client_secret:
            connection_ok = await graph_manager.test_graph_connection()
        else:
            print("⚠️  No credentials found - complete app registration first")
            connection_ok = False
        
        # Generate Teams workspace config
        print("\\n🏢 Step 4: Teams Workspace Configuration")
        teams_config = graph_manager.create_teams_workspace_config()
        
        # Validate readiness
        print("\\n✅ Step 5: Readiness Validation")
        validation = graph_manager.validate_work_iq_readiness()
        
        # Save configuration
        lab_config = {
            "timestamp": datetime.now().isoformat(),
            "permissions": permissions,
            "setup_instructions": setup_instructions,
            "teams_config": teams_config,
            "validation": validation,
            "connection_status": connection_ok
        }
        
        with open("work_iq_setup_config.json", "w") as f:
            json.dump(lab_config, f, indent=2)
        
        print("\\n🎯 Setup Configuration Complete!")
        print("Next steps:")
        if not connection_ok:
            print("1. Complete app registration in Azure Portal")
            print("2. Update .env file with app credentials")
            print("3. Re-run this script to test connection")
        else:
            print("1. Review work_iq_setup_config.json")
            print("2. Run script 02_configure_teams_integration.py")
            print("3. Continue with SharePoint and workflow setup")
            
    except Exception as e:
        print(f"❌ Setup failed: {str(e)}")
        print("Please check your Azure AD permissions and configuration.")

if __name__ == "__main__":
    asyncio.run(main())