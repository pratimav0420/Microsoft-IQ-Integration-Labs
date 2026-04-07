#!/usr/bin/env python3
"""
Lab 2: Fabric IQ - Data Flow Verification
Verifies Lab 1 to Lab 2 data flow and analytics pipeline.
"""

import os
import json
from pathlib import Path
from dotenv import load_dotenv
import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class Lab2DataFlowVerifier:
    """Verifies that Lab 2 can properly consume Lab 1 outputs."""
    
    def __init__(self):
        load_dotenv()
        self.lab1_root = Path(__file__).parent.parent.parent / "01-foundry-iq-underwriting-demo"
        self.lab2_root = Path(__file__).parent.parent
        self.lab1_outputs = self.lab1_root / "outputs"
        self.lab1_submissions = self.lab1_root / "submissions"
        
    def verify_lab1_integration(self) -> dict:
        """Verify connection to Lab 1 outputs."""
        logger.info("Verifying Lab 1 integration")
        
        integration_status = {
            "lab1_accessible": False,
            "submissions_available": False,
            "agent_decisions_available": False,
            "data_quality": "unknown"
        }
        
        # Check Lab 1 accessibility
        if not self.lab1_root.exists():
            logger.error(f"Lab 1 directory not accessible: {self.lab1_root}")
            return integration_status
            
        integration_status["lab1_accessible"] = True
        
        # Check submissions
        accounts_file = self.lab1_submissions / "accounts.json"
        if accounts_file.exists():
            try:
                with open(accounts_file) as f:
                    accounts = json.load(f)
                integration_status["submissions_available"] = True
                integration_status["submissions_count"] = len(accounts)
                logger.info(f"Found {len(accounts)} submission records")
            except Exception as e:
                logger.error(f"Error reading submissions: {e}")
        
        # Check agent decisions
        decisions_file = self.lab1_outputs / "agent_decisions.jsonl"
        if decisions_file.exists():
            try:
                decision_count = 0
                with open(decisions_file) as f:
                    for line in f:
                        json.loads(line.strip())  # Validate JSON
                        decision_count += 1
                integration_status["agent_decisions_available"] = True
                integration_status["decisions_count"] = decision_count
                logger.info(f"Found {decision_count} agent decision records")
            except Exception as e:
                logger.error(f"Error reading agent decisions: {e}")
                
        # Determine data quality
        if integration_status["submissions_available"] and integration_status["agent_decisions_available"]:
            integration_status["data_quality"] = "excellent"
        elif integration_status["submissions_available"]:
            integration_status["data_quality"] = "good_synthetic_fallback"
        else:
            integration_status["data_quality"] = "poor"
            
        return integration_status
        
    def test_data_loading(self, integration_status: dict) -> bool:
        """Test that data can be loaded into pandas for analytics."""
        logger.info("Testing data loading capabilities")
        
        try:
            # Test submissions loading
            if integration_status["submissions_available"]:
                accounts_file = self.lab1_submissions / "accounts.json"
                df_submissions = pd.read_json(accounts_file)
                logger.info(f"Submissions loaded: {len(df_submissions)} rows, {len(df_submissions.columns)} columns")
            
            # Test decisions loading if available
            if integration_status["agent_decisions_available"]:
                decisions_file = self.lab1_outputs / "agent_decisions.jsonl"
                df_decisions = pd.read_json(decisions_file, lines=True)
                logger.info(f"Agent decisions loaded: {len(df_decisions)} rows, {len(df_decisions.columns)} columns")
                
                # Test join capability
                if integration_status["submissions_available"]:
                    merged_df = pd.merge(df_submissions, df_decisions, on='account_id', how='inner')
                    logger.info(f"Data join successful: {len(merged_df)} records")
            
            return True
            
        except Exception as e:
            logger.error(f"Data loading failed: {e}")
            return False
    
    def verify_notebook_compatibility(self) -> bool:
        """Verify that the Jupyter notebook can access the data."""
        logger.info("Verifying notebook compatibility")
        
        notebook_path = self.lab2_root / "notebooks" / "Risk_Analysis_Exploration_Complete.ipynb"
        
        if not notebook_path.exists():
            logger.error(f"Lab 2 notebook not found: {notebook_path}")
            return False
            
        # Test that required directories exist for notebook
        required_paths = [
            self.lab1_submissions,
            self.lab1_outputs
        ]
        
        for path in required_paths:
            if not path.exists():
                logger.warning(f"Notebook dependency missing: {path}")
                
        logger.info(f"Notebook found and dependencies checked: {notebook_path}")
        return True
        
    def generate_verification_report(self, integration_status: dict, data_loading_ok: bool, notebook_ok: bool):
        """Generate comprehensive verification report."""
        
        report = {
            "verification_timestamp": pd.Timestamp.now().isoformat(),
            "lab1_integration": integration_status,
            "data_loading_test": {
                "status": "passed" if data_loading_ok else "failed",
                "pandas_compatible": data_loading_ok
            },
            "notebook_compatibility": {
                "status": "passed" if notebook_ok else "failed",
                "notebook_accessible": notebook_ok
            },
            "recommendations": [],
            "next_steps": []
        }
        
        # Add recommendations based on findings
        if integration_status["data_quality"] == "excellent":
            report["recommendations"].append("Proceed with full Lab 2 analytics using actual agent decisions")
            report["next_steps"].append("Run Risk_Analysis_Exploration_Complete.ipynb notebook")
        elif integration_status["data_quality"] == "good_synthetic_fallback":
            report["recommendations"].append("Run 06_run_demo_queries.py in Lab 1 to generate agent decisions")
            report["next_steps"].append("Use synthetic data for initial Lab 2 exploration")
        else:
            report["recommendations"].append("Complete Lab 1 setup before proceeding")
            report["next_steps"].append("Run Lab 1 scripts 01-06 in sequence")
            
        if not notebook_ok:
            report["recommendations"].append("Verify notebook file exists and path is correct")
            
        # Save report
        self.lab2_root.mkdir(exist_ok=True)
        report_file = self.lab2_root / "lab2_verification_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
            
        logger.info(f"Verification report saved: {report_file}")
        return report
        
    def run_verification(self):
        """Run complete Lab 2 data flow verification."""
        logger.info("Starting Lab 2 data flow verification")
        
        # Run verification steps
        integration_status = self.verify_lab1_integration()
        data_loading_ok = self.test_data_loading(integration_status)
        notebook_ok = self.verify_notebook_compatibility()
        
        # Generate report
        report = self.generate_verification_report(integration_status, data_loading_ok, notebook_ok)
        
        # Print summary
        print("\n" + "="*60)
        print("LAB 2: FABRIC IQ - DATA FLOW VERIFICATION")
        print("="*60)
        
        print(f"\nLab 1 Integration:")
        print(f"   Accessible: {'PASSED' if integration_status['lab1_accessible'] else 'FAILED'}")
        print(f"   Submissions: {'PASSED' if integration_status['submissions_available'] else 'FAILED'}")
        print(f"   Agent Decisions: {'PASSED' if integration_status['agent_decisions_available'] else 'FAILED'}")
        print(f"   Data Quality: {integration_status['data_quality']}")
        
        print(f"\nAnalytics Pipeline:")
        print(f"   Data Loading: {'PASSED' if data_loading_ok else 'FAILED'}")
        print(f"   Notebook Ready: {'PASSED' if notebook_ok else 'FAILED'}")
        
        print(f"\nRecommendations:")
        for rec in report['recommendations']:
            print(f"   • {rec}")
            
        print(f"\nNext Steps:")
        for step in report['next_steps']:
            print(f"   • {step}")
            
        # Overall status
        if all([integration_status['lab1_accessible'], data_loading_ok, notebook_ok]):
            if integration_status['data_quality'] == 'excellent':
                print(f"\nSUCCESS: Lab 2 verification PASSED - Ready for full analytics!")
            else:
                print(f"\nWARNING: Lab 2 verification PARTIAL - Can proceed with synthetic data")
        else:
            print(f"\nFAILED: Lab 2 verification FAILED - Address issues before proceeding")

def main():
    """Main execution function."""
    verifier = Lab2DataFlowVerifier()
    verifier.run_verification()

if __name__ == "__main__":
    main()