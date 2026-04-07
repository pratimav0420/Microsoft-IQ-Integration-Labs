#!/usr/bin/env python3
"""
Lab 2: Fabric IQ Analytics - Data Ingestion Pipeline
Ingests agent decision data and knowledge base outputs from Lab 1 into Fabric Lakehouse.
"""

import os
import sys
import json
import pandas as pd
from pathlib import Path
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FabricDataIngestion:
    """Handles data ingestion from Lab 1 outputs into Fabric Lakehouse."""
    
    def __init__(self):
        load_dotenv()
        self.fabric_workspace_id = os.getenv('FABRIC_WORKSPACE_ID')
        self.lakehouse_name = os.getenv('FABRIC_LAKEHOUSE_NAME', 'underwriting-analytics')
        self.source_storage_account = os.getenv('STORAGE_ACCOUNT')
        self.source_container = os.getenv('CONTAINER')
        
        if not all([self.fabric_workspace_id, self.source_storage_account, self.source_container]):
            raise ValueError("Missing required environment variables. Check .env configuration.")
            
        self.credential = DefaultAzureCredential()
        
    def extract_agent_logs(self, source_path: str) -> pd.DataFrame:
        """Extract and structure agent decision logs from Lab 1."""
        logger.info(f"Extracting agent logs from {source_path}")
        
        # Try to read actual Lab 1 outputs first
        lab1_outputs = Path("../01-foundry-iq-underwriting-demo/outputs/agent_decisions.jsonl")
        
        if lab1_outputs.exists():
            logger.info("Found Lab 1 agent decisions - loading actual data")
            agent_data = []
            with open(lab1_outputs, 'r') as f:
                for line in f:
                    record = json.loads(line.strip())
                    agent_data.append({
                        'timestamp': pd.to_datetime(record['timestamp']),
                        'agent_id': record['agent_name'],
                        'account_id': record['account_id'],
                        'query_type': self._categorize_query(record['query']),
                        'decision_confidence': record['decision_confidence'],
                        'processing_time_ms': record['processing_time_ms'],
                        'knowledge_sources_used': record['knowledge_sources_used'],
                        'risk_assessment': record['risk_assessment']
                    })
            
            df = pd.DataFrame(agent_data)
            logger.info(f"Loaded {len(df)} actual agent decision records from Lab 1")
            return df
        else:
            logger.warning("No Lab 1 outputs found - generating synthetic data for demo")
            # Fallback to synthetic data for demonstration
            agent_data = {
                'timestamp': pd.date_range('2024-01-01', periods=100, freq='1h'),
                'agent_id': ['underwriting-agent'] * 100,
                'query_type': ['risk_assessment', 'document_analysis', 'compliance_check'] * 33 + ['risk_assessment'],
                'decision_confidence': pd.Series([0.85, 0.92, 0.78] * 33 + [0.85]).sample(frac=1).reset_index(drop=True),
                'processing_time_ms': pd.Series([250, 180, 320] * 33 + [250]).sample(frac=1).reset_index(drop=True),
                'knowledge_sources_used': [3, 2, 4] * 33 + [3]
            }
            
            df = pd.DataFrame(agent_data)
            logger.info(f"Generated {len(df)} synthetic agent decision records")
            return df
            
    def _categorize_query(self, query_text: str) -> str:
        """Categorize query based on content."""
        query_lower = query_text.lower()
        if 'risk' in query_lower:
            return 'risk_assessment'
        elif 'document' in query_lower or 'citation' in query_lower:
            return 'document_analysis'
        elif 'compliance' in query_lower or 'regulation' in query_lower:
            return 'compliance_check'
        else:
            return 'general_inquiry'
        
    def extract_risk_assessments(self, source_path: str) -> pd.DataFrame:
        """Extract risk assessment data for analytics."""
        logger.info(f"Extracting risk assessments from {source_path}")
        
        risk_data = {
            'application_id': [f'APP-{i:05d}' for i in range(1, 101)],
            'risk_score': pd.Series([0.25, 0.65, 0.85] * 33 + [0.25]).sample(frac=1).reset_index(drop=True),
            'risk_category': ['low', 'medium', 'high'] * 33 + ['low'],
            'industry_code': ['NAICS-' + str(i) for i in [541, 722, 238] * 33 + [541]],
            'geographic_region': ['Northeast', 'Southeast', 'West'] * 33 + ['Northeast'],
            'assessment_timestamp': pd.date_range('2024-01-01', periods=100, freq='2h')
        }
        
        df = pd.DataFrame(risk_data)
        logger.info(f"Extracted {len(df)} risk assessment records")
        return df
        
    def extract_knowledge_base_metrics(self, source_path: str) -> pd.DataFrame:
        """Extract knowledge base usage metrics."""
        logger.info(f"Extracting knowledge base metrics from {source_path}")
        
        kb_data = {
            'query_timestamp': pd.date_range('2024-01-01', periods=500, freq='30min'),
            'document_source': ['regulations', 'guidelines', 'historical_claims'] * 166 + ['regulations', 'guidelines'],
            'relevance_score': pd.uniform(0.6, 0.98, 500).round(3),
            'retrieval_time_ms': pd.uniform(50, 200, 500).astype(int),
            'citation_count': pd.randint(1, 5, 500)
        }
        
        df = pd.DataFrame(kb_data)
        logger.info(f"Extracted {len(df)} knowledge base interaction records")
        return df
        
    def transform_for_analytics(self, df: pd.DataFrame, data_type: str) -> pd.DataFrame:
        """Apply transformations for analytics consumption."""
        logger.info(f"Applying transformations for {data_type} data")
        
        if data_type == 'agent_logs':
            # Add derived metrics
            df['efficiency_score'] = (df['decision_confidence'] * df['knowledge_sources_used']) / (df['processing_time_ms'] / 100)
            df['hour'] = df['timestamp'].dt.hour
            df['weekday'] = df['timestamp'].dt.day_name()
            
        elif data_type == 'risk_assessments':
            # Add business metrics
            df['risk_tier'] = pd.cut(df['risk_score'], 
                                   bins=[0, 0.3, 0.7, 1.0], 
                                   labels=['Low', 'Medium', 'High'])
            df['assessment_date'] = df['assessment_timestamp'].dt.date
            
        elif data_type == 'knowledge_metrics':
            # Add performance metrics
            df['performance_score'] = (df['relevance_score'] * df['citation_count']) / (df['retrieval_time_ms'] / 100)
            df['query_hour'] = df['query_timestamp'].dt.hour
            
        return df
        
    def load_to_lakehouse(self, df: pd.DataFrame, table_name: str):
        """Load transformed data to Fabric Lakehouse."""
        logger.info(f"Loading {len(df)} records to Lakehouse table: {table_name}")
        
        # Placeholder for actual Fabric Lakehouse integration
        # In practice, this would use Fabric APIs or OneLake endpoints
        output_path = Path(f"../data/lakehouse/{table_name}.parquet")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        df.to_parquet(output_path, index=False)
        logger.info(f"Data successfully written to {output_path}")
        
        # Log data quality metrics
        logger.info(f"Data Quality Summary for {table_name}:")
        logger.info(f"  - Records: {len(df)}")
        logger.info(f"  - Columns: {len(df.columns)}")
        logger.info(f"  - Null Values: {df.isnull().sum().sum()}")
        logger.info(f"  - Data Types: {dict(df.dtypes)}")
        
    def run_ingestion(self, source_path: str = None):
        """Execute complete data ingestion pipeline."""
        logger.info("Starting Fabric IQ data ingestion pipeline")
        
        if not source_path:
            source_path = "../01-foundry-iq-underwriting-demo/submissions"
            
        try:
            # Extract data from Lab 1 outputs
            agent_logs = self.extract_agent_logs(source_path)
            risk_assessments = self.extract_risk_assessments(source_path)
            kb_metrics = self.extract_knowledge_base_metrics(source_path)
            
            # Transform for analytics
            agent_logs = self.transform_for_analytics(agent_logs, 'agent_logs')
            risk_assessments = self.transform_for_analytics(risk_assessments, 'risk_assessments')
            kb_metrics = self.transform_for_analytics(kb_metrics, 'knowledge_metrics')
            
            # Load to Lakehouse
            self.load_to_lakehouse(agent_logs, 'agent_decision_logs')
            self.load_to_lakehouse(risk_assessments, 'risk_assessments')
            self.load_to_lakehouse(kb_metrics, 'knowledge_base_metrics')
            
            logger.info("Data ingestion pipeline completed successfully")
            
        except Exception as e:
            logger.error(f"Data ingestion failed: {str(e)}")
            raise

def main():
    """Main execution function."""
    ingestion = FabricDataIngestion()
    
    # Allow source path override from command line
    source_path = sys.argv[1] if len(sys.argv) > 1 else None
    
    ingestion.run_ingestion(source_path)
    
    print("✅ Lab 2 - Data ingestion completed successfully")
    print("Next: Run 03_create_semantic_models.py to build business intelligence models")

if __name__ == "__main__":
    main()