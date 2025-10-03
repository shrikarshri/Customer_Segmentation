#!/usr/bin/env python3
"""
Main execution script for Refactored RFM Analysis Pipeline
Run this file to execute the complete pipeline
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rfm_pipeline import RFMPipeline

def main():
    """Run the complete RFM analysis pipeline"""
    print("=" * 80)
    print("REFACTORED RFM ANALYSIS & CLUSTERING PIPELINE")
    print("=" * 80)
    
    # Initialize and run pipeline
    pipeline = RFMPipeline()
    
    # Run complete pipeline
    results = pipeline.run_complete_pipeline()
    
    # Display executive summary
    if results.get('executive_summary'):
        summary = results['executive_summary']
        print(f"\n✓ Analysis Summary:")
        print(f"  - Total Customers: {summary['total_customers']:,}")
        print(f"  - Total Revenue: ${summary['total_revenue']:,.2f}")
        print(f"  - Segments Created: {summary['segments_created']}")
        print(f"  - Clusters Identified: {summary['clusters_identified']}")
        print(f"  - Top Segment: {summary['top_segment']}")
    
    print("\n✓ Results saved to: output/rfm_clustering_results.csv")
    if results.get('ai_recommendations'):
        print("✓ AI recommendations saved to: output/ai_recommendations.md")
    
    return results

if __name__ == "__main__":
    main()