#!/usr/bin/env python3
"""
Lab 1: Foundry IQ - Data Validation and Output Creation
Validates Lab 1 setup and creates structured outputs for Lab 2 consumption.
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class Lab1Validator:
    """Validates Lab 1 setup and prepares data for downstream labs."""
    
    def __init__(self):
        load_dotenv()
        self.lab1_root = Path(__file__).parent.parent
        self.submissions_path = self.lab1_root / "submissions"
        self.outputs_path = self.lab1_root / "outputs"
        
    def validate_submissions_data(self) -> bool:
        """Validate that submission data exists and is properly formatted."""
        logger.info("Validating submission data")
        
        accounts_file = self.submissions_path / "accounts.json"
        
        if not accounts_file.exists():
            logger.error(f"Accounts file not found: {accounts_file}")
            return False
            
        try:
            with open(accounts_file) as f:
                accounts = json.load(f)
                
            if not isinstance(accounts, list) or len(accounts) == 0:
                logger.error("Accounts file should contain a non-empty list")
                return False
                
            required_fields = ['account_id', 'named_insured', 'naics', 'gl_revenue_usd']
            for i, account in enumerate(accounts):
                missing_fields = [field for field in required_fields if field not in account]
                if missing_fields:
                    logger.error(f"Account {i} missing required fields: {missing_fields}")
                    return False
                    
            logger.info(f"✅ Validated {len(accounts)} submission records")
            return True
            
        except Exception as e:
            logger.error(f"Error validating submissions data: {e}")
            return False
            
    def validate_agent_outputs(self) -> bool:
        """Validate that agent decision outputs exist."""
        logger.info("Validating agent decision outputs")
        
        decisions_file = self.outputs_path / "agent_decisions.jsonl"
        
        if not decisions_file.exists():
            logger.warning(f"Agent decisions file not found: {decisions_file}")
            logger.info("Run script 06_run_demo_queries.py to generate agent decisions")
            return False
            
        try:
            decision_count = 0
            with open(decisions_file) as f:
                for line in f:
                    decision = json.loads(line.strip())
                    required_fields = ['account_id', 'decision_confidence', 'risk_assessment']
                    missing_fields = [field for field in required_fields if field not in decision]
                    if missing_fields:
                        logger.error(f"Decision missing required fields: {missing_fields}")
                        return False
                    decision_count += 1
                    
            logger.info(f"✅ Validated {decision_count} agent decision records")
            return True
            
        except Exception as e:
            logger.error(f"Error validating agent decisions: {e}")
            return False
            
    def create_lab2_summary(self):
        """Create summary information for Lab 2 consumption."""
        logger.info("Creating Lab 2 integration summary")
        
        self.outputs_path.mkdir(exist_ok=True)
        
        # Load submissions
        with open(self.submissions_path / "accounts.json") as f:
            accounts = json.load(f)
            
        # Check for agent decisions
        decisions_file = self.outputs_path / "agent_decisions.jsonl"
        decision_count = 0
        if decisions_file.exists():
            with open(decisions_file) as f:
                decision_count = sum(1 for line in f)
        
        # Create integration summary
        integration_summary = {
            "lab1_status": "ready_for_lab2",
            "submissions": {
                "count": len(accounts),
                "file": str(self.submissions_path / "accounts.json"),
                "industries": list(set(account['naics'] for account in accounts)),
                "revenue_range": {
                    "min": min(account['gl_revenue_usd'] for account in accounts),
                    "max": max(account['gl_revenue_usd'] for account in accounts)
                }
            },
            "agent_decisions": {
                "count": decision_count,
                "file": str(decisions_file) if decisions_file.exists() else "not_generated",
                "status": "available" if decision_count > 0 else "run_06_run_demo_queries.py"
            },
            "integration_points": {
                "lab2_notebook": "02-fabric-iq-analytics/notebooks/Risk_Analysis_Exploration_Complete.ipynb",
                "lab2_ingestion": "02-fabric-iq-analytics/scripts/02_ingest_underwriting_data.py",
                "data_flow": "Lab1 outputs -> Lab2 analytics -> Lab3 workflows -> Lab4 integration"
            }
        }
        
        summary_file = self.outputs_path / "lab2_integration_summary.json"
        with open(summary_file, 'w') as f:
            json.dump(integration_summary, f, indent=2)
            
        logger.info(f"✅ Lab 2 integration summary created: {summary_file}")
        return integration_summary
        
    def run_validation(self):
        """Run complete validation and setup for downstream labs."""
        logger.info("Running Lab 1 validation and Lab 2 preparation")
        
        # Validate core components
        submissions_ok = self.validate_submissions_data()
        decisions_ok = self.validate_agent_outputs()
        
        # Create integration summary regardless of decisions status
        summary = self.create_lab2_summary()
        
        # Report status
        if submissions_ok and decisions_ok:
            print("✅ Lab 1 validation PASSED")
            print("🔗 Ready for Lab 2: Fabric IQ Analytics")
            print(f"📊 {summary['submissions']['count']} submissions and {summary['agent_decisions']['count']} decisions available")
        elif submissions_ok:
            print("⚠️  Lab 1 validation PARTIAL")
            print("✅ Submissions data validated")
            print("❌ Agent decisions missing - run 06_run_demo_queries.py")
            print("🔗 Can proceed to Lab 2 with synthetic data")
        else:
            print("❌ Lab 1 validation FAILED")
            print("Run Lab 1 setup scripts first")
            
        print(f"\n📁 Integration summary: {self.outputs_path / 'lab2_integration_summary.json'}")

def main():
    """Main execution function."""
    validator = Lab1Validator()
    validator.run_validation()

if __name__ == "__main__":
    main()