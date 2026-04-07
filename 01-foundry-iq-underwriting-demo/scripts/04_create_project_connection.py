import os
import requests
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

load_dotenv(override=True)

credential = DefaultAzureCredential()

project_resource_id = os.environ["PROJECT_RESOURCE_ID"]
project_connection_name = os.environ["PROJECT_CONNECTION_NAME"]
mcp_endpoint = os.environ["KB_MCP_ENDPOINT"]

bearer_token_provider = get_bearer_token_provider(credential, "https://management.azure.com/.default")
headers = {"Authorization": f"Bearer {bearer_token_provider()}"}

url = f"https://management.azure.com{project_resource_id}/connections/{project_connection_name}?api-version=2025-10-01-preview"

payload = {
    "name": project_connection_name,
    "type": "Microsoft.MachineLearningServices/workspaces/connections",
    "properties": {
        "authType": "ProjectManagedIdentity",
        "category": "RemoteTool",
        "target": mcp_endpoint,
        "isSharedToAll": True,
        "audience": "https://search.azure.com/",
        "metadata": {"ApiType": "Azure"},
    },
}

r = requests.put(url, headers=headers, json=payload, timeout=60)
r.raise_for_status()
print(f"Connection '{project_connection_name}' created or updated successfully.")
