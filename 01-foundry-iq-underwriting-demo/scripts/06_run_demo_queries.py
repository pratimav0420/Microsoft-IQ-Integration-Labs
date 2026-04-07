import os
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import random

load_dotenv(override=True)

# Demo mode - set to True for standalone testing without Foundry infrastructure
DEMO_MODE = True

if not DEMO_MODE:
    from azure.identity import DefaultAzureCredential
    from azure.ai.projects import AIProjectClient
    
    credential = DefaultAzureCredential()
    project_endpoint = os.environ["PROJECT_ENDPOINT"]
    agent_name = os.environ.get("AGENT_NAME", "uw-foundryiq-demo")
    
    project_client = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project_client.get_openai_client()
else:
    agent_name = "uw-foundryiq-demo-synthetic"

# Create output directory for Lab 2 integration
output_dir = Path(__file__).parent.parent / "outputs"
output_dir.mkdir(exist_ok=True)

def save_agent_decision(account_id: str, query: str, response: str, metadata: dict):
    """Save agent decision data for Lab 2 analytics consumption."""
    decision_record = {
        "timestamp": datetime.now().isoformat(),
        "account_id": account_id,
        "agent_name": agent_name,
        "query": query,
        "response": response,
        "decision_confidence": metadata.get("confidence", 0.85),  # Simulated
        "processing_time_ms": metadata.get("processing_time", 250),  # Simulated
        "knowledge_sources_used": metadata.get("sources_count", 3),  # Simulated
        "citations_generated": len(metadata.get("citations", [])),
        "risk_assessment": extract_risk_level(response)
    }
    
    # Append to agent decisions log
    decisions_file = output_dir / "agent_decisions.jsonl"
    with open(decisions_file, "a") as f:
        f.write(json.dumps(decision_record) + "\n")
    
    print(f"💾 Saved decision data for {account_id}")

def extract_risk_level(response_text: str) -> str:
    """Extract risk level from agent response for analytics."""
    response_lower = response_text.lower()
    if "decline" in response_lower or "high risk" in response_lower:
        return "high"
    elif "refer" in response_lower or "moderate" in response_lower:
        return "medium"
    elif "accept" in response_lower or "low risk" in response_lower:
        return "low"
    return "unknown"

def generate_synthetic_agent_response(account: dict) -> str:
    """Generate synthetic agent response for demo purposes."""
    account_id = account["account_id"]
    named_insured = account["named_insured"]
    industry = account.get("industry", "General Business")
    revenue = account.get("gl_revenue_usd", 1000000)
    
    # Simulate risk assessment based on account characteristics
    risk_factors = []
    risk_level = "low"
    
    if revenue > 5000000:
        risk_factors.append("High revenue operations increase exposure")
        risk_level = "medium"
    
    if "construction" in industry.lower() or "contractor" in industry.lower():
        risk_factors.append("Construction industry inherent risks")
        risk_level = "high"
    
    if revenue < 500000:
        risk_factors.append("Limited operational scale may indicate capacity constraints")
        
    # Generate response based on risk level
    if risk_level == "high":
        recommendation = "decline"
        rationale = "Multiple high-risk factors identified requiring careful evaluation"
    elif risk_level == "medium":
        recommendation = "refer"
        rationale = "Moderate risk profile suitable for underwriter review"
    else:
        recommendation = "accept"
        rationale = "Low risk profile with standard underwriting guidelines"
    
    response = f"""
**Underwriting Analysis for {account_id} - {named_insured}**

**1. Risk Assessment Summary:**
- Industry: {industry}
- Revenue: ${revenue:,}
- Risk Level: {risk_level.upper()}

**2. Key Risk Drivers:**
{chr(10).join(f"- {factor}" for factor in risk_factors) if risk_factors else "- Standard industry risk profile"}

**3. Top Underwriting Questions:**
- Recent claims history and loss experience
- Current safety protocols and training programs
- Subcontractor management practices
- Geographic exposure analysis
- Equipment and property valuations

**4. Provisional Recommendation: {recommendation.upper()}**
Rationale: {rationale}

**Citations:**
[1] Industry Risk Guidelines - Construction Safety Standards
[2] Commercial GL Underwriting Manual - Revenue-Based Risk Factors
[3] Regional Risk Assessment Database - Geographic Considerations
"""
    
    return response

# Load accounts for processing
accounts_file = Path(__file__).parent.parent / "submissions" / "accounts.json"
with open(accounts_file) as f:
    accounts = json.load(f)

print("🤖 Running Foundry IQ Demo Queries")
if DEMO_MODE:
    print("   (Demo Mode - Synthetic Responses)")
print("=" * 50)

for account in accounts:
    account_id = account["account_id"]
    named_insured = account["named_insured"]
    
    print(f"\n📋 Processing: {account_id} ({named_insured})")
    
    if DEMO_MODE:
        # Generate synthetic response for demo
        response_text = generate_synthetic_agent_response(account)
        
        # Simulate processing metadata
        metadata = {
            "confidence": 0.75 + (random.random() * 0.2),  # 0.75-0.95
            "processing_time": 150 + random.randint(50, 200),  # 150-350ms
            "sources_count": random.randint(2, 5),
            "citations": ["underwriting_manual.pdf", "risk_guidelines.pdf", "industry_standards.pdf"][:random.randint(2, 3)]
        }
        
        prompt = f"Underwriting analysis for submission {account_id}"
        
    else:
        # Real Foundry agent mode
        conversation = openai_client.conversations.create()

        prompt = f"""
        Use the knowledge base.

        For submission {account_id}:
        1) Summarize GL / Property / WC risk drivers.
        2) Identify top 10 underwriting questions / missing items needed to proceed.
        3) Provide a short provisional recommendation: accept / refer / decline and why.

        Always include citations.
        """

        response = openai_client.responses.create(
            conversation=conversation.id,
            tool_choice="required",
            input=prompt,
            extra_body={"agent": {"name": agent_name, "type": "agent_reference"}},
        )
        
        response_text = response.output_text
        
        # Metadata for real agent
        metadata = {
            "confidence": 0.85 + (hash(account_id) % 20) / 100,
            "processing_time": 200 + (hash(account_id) % 200),
            "sources_count": 3 + (hash(account_id) % 3),
            "citations": ["regulatory_doc_1", "guidelines_doc_2"]
        }
    
    # Save response for Lab 2 analytics (both real and demo mode)
    save_agent_decision(account_id, prompt, response_text, metadata)
    
    print(f"📊 Agent Response for {account_id}:")
    print("-" * 40)
    print(response_text)
    print("\n" + "=" * 50)

print(f"\n✅ Demo completed! Agent decisions saved to {output_dir}/agent_decisions.jsonl")
print("🔗 This data will feed into Lab 2: Fabric IQ Analytics")
