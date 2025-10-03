"""
AI Prompts for RFM Analytics Pipeline
Centralized prompt management for easy maintenance and updates
"""

class AIPrompts:
    """Centralized AI prompt templates"""
    
    @staticmethod
    def get_cluster_labeling_prompt(cluster_summary: str) -> str:
        """Generate prompt for AI cluster labeling"""
        return f"""Based on these customer clusters from RFM analysis, provide meaningful business names for each cluster:

{cluster_summary}

Provide ONLY the cluster labels in this exact format:
0: [Label Name]
1: [Label Name]
2: [Label Name]
3: [Label Name]
4: [Label Name]

Use descriptive business terms like "High-Value Loyalists", "Bargain Hunters", "VIP Customers", "Occasional Buyers", etc."""

    @staticmethod
    def get_business_recommendations_prompt(data_summary: str) -> str:
        """Generate prompt for comprehensive business recommendations"""
        return f"""Based on the following customer segmentation and clustering analysis, provide comprehensive business recommendations:

{data_summary}

Do not include any introductory text or preamble. Start directly with the analysis.

Provide detailed analysis and recommendations covering:

1. CUSTOMER SEGMENT INSIGHTS:
   - Detailed characterization of each RFM segment
   - Business value and strategic importance of each segment
   - Customer behavior patterns and trends

2. CLUSTER ANALYSIS & LABELING:
   - Meaningful business names for each cluster
   - Detailed cluster characteristics and behaviors
   - Strategic value assessment for each cluster

3. TARGETED MARKETING STRATEGIES:
   - Specific campaign recommendations for each segment/cluster
   - Personalization strategies and messaging approaches
   - Channel recommendations (email, social, direct mail, etc.)
   - Budget allocation suggestions

4. CUSTOMER RETENTION PROGRAMS:
   - Retention strategies for high-value segments
   - Win-back campaigns for at-risk customers
   - Loyalty program recommendations
   - Churn prevention tactics

5. REVENUE OPTIMIZATION:
   - Cross-selling and upselling opportunities
   - Pricing strategies for different segments
   - Product recommendations by segment
   - Customer lifetime value improvement tactics

6. IMPLEMENTATION ROADMAP:
   - Priority actions for next 3, 6, and 12 months
   - Resource allocation recommendations
   - Key performance indicators (KPIs) to track
   - Success metrics and monitoring strategies

7. BUSINESS IMPACT PROJECTIONS:
   - Expected revenue impact of recommendations
   - Customer retention improvement estimates
   - ROI projections for marketing investments

Provide specific, actionable recommendations that can be immediately implemented by the business team."""