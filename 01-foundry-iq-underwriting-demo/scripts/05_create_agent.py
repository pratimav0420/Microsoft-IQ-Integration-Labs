import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition, MCPTool

load_dotenv(override=True)

credential = DefaultAzureCredential()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
agent_name = os.environ.get("AGENT_NAME", "uw-foundryiq-demo")
agent_model = os.environ["DEPLOYED_MODEL"]

mcp_endpoint = os.environ["KB_MCP_ENDPOINT"]
project_connection_name = os.environ["PROJECT_CONNECTION_NAME"]

instructions = """
You are an Underwriting Assistant for SMB Commercial GL/Property and Workers Comp.

Hard rules:
- You MUST use the knowledge base tool to answer every user question.
- You must NEVER answer from your own knowledge.
- Every answer must provide citations/annotations from the knowledge base tool.
- If you cannot find the answer in the knowledge base, respond with: I don't know.

Output format:
1) Submission recap (only from KB)
2) Key risk drivers (GL, Property, WC)
3) Underwriting questions / missing info checklist
4) Practical risk controls (where supported by sources)
5) Provisional recommendation (accept / refer / decline) and why (with citations)
"""

project_client = AIProjectClient(endpoint=project_endpoint, credential=credential)

mcp_kb_tool = MCPTool(
    server_label="knowledge-base",
    server_url=mcp_endpoint,
    require_approval="never",
    allowed_tools=["knowledge_base_retrieve"],
    project_connection_id=project_connection_name,
)

agent = project_client.agents.create_version(
    agent_name=agent_name,
    definition=PromptAgentDefinition(
        model=agent_model,
        instructions=instructions,
        tools=[mcp_kb_tool],
    ),
)

print(f"AI agent '{agent_name}' created/updated. Current version: {agent.version}")
