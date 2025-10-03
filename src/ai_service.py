"""
AI Service Module
Handles all AI-related operations including cluster labeling and business insights
"""

import google.generativeai as genai
from typing import Dict, Optional
import logging
import os
from prompts import AIPrompts

logger = logging.getLogger(__name__)

class AIService:
    """Handles AI operations for RFM analytics"""
    
    def __init__(self, api_key: str, model_name: str = 'gemini-2.0-flash-exp'):
        self.api_key = api_key
        self.model_name = model_name
        self._configure_ai()
    
    def _configure_ai(self) -> None:
        """Configure Gemini AI client"""
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            system_instruction="""You are a senior data scientist and business strategist with 10+ years of experience in customer analytics and e-commerce. 
            Your expertise includes customer segmentation, RFM analysis, business strategy, campaign development, customer retention, and data-driven marketing recommendations. 
            Provide detailed, actionable insights with specific business recommendations, campaign ideas, and retention strategies."""
        )
        logger.info(f"AI service initialized with model: {self.model_name}")
    
    def generate_cluster_labels(self, cluster_summary: str) -> Dict[int, str]:
        """Generate meaningful cluster labels using AI"""
        logger.info("Generating AI-powered cluster labels...")
        
        try:
            prompt = AIPrompts.get_cluster_labeling_prompt(cluster_summary)
            response = self.model.generate_content(prompt)
            
            # Parse the response
            cluster_labels = self._parse_cluster_labels(response.text)
            
            logger.info("AI cluster labels generated successfully")
            return cluster_labels
            
        except Exception as e:
            logger.error(f"Failed to generate AI cluster labels: {str(e)}")
            # Return fallback labels
            return self._get_fallback_labels()
    
    def generate_business_recommendations(self, data_summary: str, output_path: str) -> Optional[str]:
        """Generate comprehensive business recommendations"""
        logger.info("Generating AI-powered business recommendations...")
        
        try:
            prompt = AIPrompts.get_business_recommendations_prompt(data_summary)
            response = self.model.generate_content(prompt)
            
            # Save to file
            self._save_recommendations(response.text, output_path)
            
            logger.info("AI business recommendations generated successfully")
            return response.text
            
        except Exception as e:
            logger.error(f"Failed to generate AI recommendations: {str(e)}")
            return None
    
    def _parse_cluster_labels(self, response_text: str) -> Dict[int, str]:
        """Parse cluster labels from AI response"""
        cluster_labels = {}
        
        for line in response_text.strip().split('\n'):
            if ':' in line:
                parts = line.split(':', 1)
                if len(parts) == 2:
                    try:
                        cluster_id = int(parts[0].strip())
                        label = parts[1].strip()
                        cluster_labels[cluster_id] = label
                    except ValueError:
                        continue
        
        return cluster_labels
    
    def _get_fallback_labels(self) -> Dict[int, str]:
        """Get fallback cluster labels when AI fails"""
        return {
            0: "Customer Group A",
            1: "Customer Group B", 
            2: "Customer Group C",
            3: "Customer Group D",
            4: "Customer Group E"
        }
    
    def _save_recommendations(self, recommendations: str, output_path: str) -> None:
        """Save AI recommendations to file"""
        try:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(recommendations)
            logger.info(f"Recommendations saved to: {output_path}")
        except Exception as e:
            logger.error(f"Failed to save recommendations: {str(e)}")
    
    def health_check(self) -> bool:
        """Check if AI service is working"""
        try:
            test_response = self.model.generate_content("Hello")
            return bool(test_response.text)
        except Exception:
            return False