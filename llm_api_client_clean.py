#!/usr/bin/env python3
"""
Clean LLM API Client for ERGM Specification
No Unicode characters - R-compatible
"""

import os
import sys
import json
import requests
import time
from typing import Dict, List, Any, Optional

class OpenRouterClient:
    """Clean OpenRouter API client without Unicode characters"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
        if not self.api_key:
            raise ValueError("OpenRouter API key not found. Set OPENROUTER_API_KEY environment variable.")
        
        self.base_url = "https://openrouter.ai/api/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/your-repo/ergm-llm",
            "X-Title": "ERGM LLM Specification"
        }
    
    def call_llm(self, model: str, system_prompt: str, user_prompt: str, 
                 temperature: float = 0.0, max_tokens: int = 1000) -> Dict[str, Any]:
        """Call LLM API with clean error handling"""
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=self.headers,
                json={
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": temperature,
                    "max_tokens": max_tokens
                },
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data['choices'][0]['message']['content']
                return {
                    "success": True,
                    "content": content,
                    "model": model,
                    "usage": data.get('usage', {})
                }
            else:
                return {
                    "success": False,
                    "error": f"API error {response.status_code}: {response.text}",
                    "model": model
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}",
                "model": model
            }

class ERGMSpecificationClient:
    """Clean ERGM specification client"""
    
    def __init__(self):
        self.client = OpenRouterClient()
    
    def generate_library(self, model: str, network_description: str, 
                        node_attributes: str, temperature: float = 0.0) -> Dict[str, Any]:
        """Generate ERGM terms library"""
        system_prompt = """You are an expert network scientist specializing in ERGM specification. 
        Generate a comprehensive library of ERGM terms suitable for the given network type and attributes.
        Output a clean, comma-separated list of terms without any formatting or explanations."""
        
        user_prompt = f"""Network: {network_description}
        Attributes: {node_attributes}
        
        Generate a library of ERGM terms including:
        - Basic terms (edges, degree, gwdegree)
        - Homophily terms (nodematch, absdiff)
        - Structural terms (gwesp, gwdsp, triangles)
        - Attribute terms (nodefactor, nodecov)
        
        Return only the terms, comma-separated, no explanations."""
        
        return self.client.call_llm(model, system_prompt, user_prompt, temperature)
    
    def method_m7_llm_iterative(self, model: str, library_content: str, 
                               current_terms: List[str], aic: float, bic: float,
                               converged: bool, gof_feedback: str, 
                               avoid_terms: List[str] = None, tried_terms: List[str] = None,
                               temperature: float = 0.0) -> Dict[str, Any]:
        """M7: Iterative term selection with GOF feedback"""
        if avoid_terms is None:
            avoid_terms = []
        if tried_terms is None:
            tried_terms = []
            
        system_prompt = """You are an ERGM expert. Return PURE JSON (no code fences, no markdown), with:
{
  "new_formula": "<full ERGM RHS terms, e.g., edges + nodematch('Race') + gwesp(0.5, fixed=TRUE)>",
  "edit_type": "add|remove|substitute",
  "edit_term": "<the one term you changed>",
  "rationale": "<1-2 sentences>"
}
Rules:
- If suggesting gwdegree or gwesp, include fixed=TRUE.
- Prefer gwesp over triangles; do not include triangles when gwesp is present.
- If 'avoid_terms' contains a term, do NOT suggest it.
- Use only terms present in 'library' or plainly valid ERGM terms.
- Output must be valid JSON only."""
        
        avoid_str = f"AVOID these terms (do not suggest): {', '.join(avoid_terms)}" if avoid_terms else "No terms to avoid"
        tried_str = f"Previously tried: {', '.join(tried_terms)}" if tried_terms else "No previous attempts"
        
        user_prompt = f"""Current ERGM specification: {', '.join(current_terms)}

Model Performance:
- AIC: {aic:.2f}
- BIC: {bic:.2f}
- Converged: {converged}
- {gof_feedback}

Available terms library: {library_content}

{avoid_str}
{tried_str}

IMPROVEMENT GOAL: Reduce AIC and BIC while maintaining or improving model fit.

Based on these diagnostics, suggest the BEST improvement by providing a complete new formula.

Rules:
- If underfitting: suggest adding 1 term that addresses the most critical fit issue
- If overfitting: suggest removing 1 non-significant term
- If both: prioritize addressing underfitting first
- Consider iteration count: early rounds focus on adding, later rounds on refining
- Choose the improvement most likely to reduce AIC/BIC

Return JSON only, with the following fields:
{{
  "new_formula": "<full ERGM formula string with all terms>",
  "edit_type": "add|remove|substitute",
  "edit_term": "<the specific term changed>",
  "rationale": "<why this change improves fit>"
}}"""
        
        result = self.client.call_llm(model, system_prompt, user_prompt, temperature)
        
        # Strip code fences defensively
        if result["success"]:
            text = result["content"].strip()
            if text.startswith("```"):
                text = text.strip("`")
                if text.lower().startswith("json"):
                    text = text[4:].strip()
            result["content"] = text
        
        return result

def main():
    """Test the clean client"""
    # print("Testing Clean LLM API Client")
    # print("=" * 40)
    
    try:
        client = ERGMSpecificationClient()
        
        # Test library generation
        # print("Step 1: Generating ERGM terms library...")
        library_result = client.generate_library(
            model="openai/gpt-4o-mini",
            network_description="undirected school friendship network, ~200 high school students",
            node_attributes="Grade (9-12), Race (multiple categories), Sex (M/F)",
            temperature=0.0
        )
        
        if library_result["success"]:
            # print("Library generated successfully")
            # print("Content length:", len(library_result["content"]))
            pass
        else:
            # print("Library generation failed:", library_result["error"])
            return
        
        # Test M7 iterative
        # print("\nStep 2: Testing M7 Iterative...")
        m7_result = client.method_m7_llm_iterative(
            model="openai/gpt-4o-mini",
            library_content=library_result["content"],
            current_terms=["edges", "nodematch('Race')"],
            aic=1000.0,
            bic=1010.0,
            converged=True,
            gof_feedback="Basic model - needs structural terms",
            temperature=0.0
        )
        
        if m7_result["success"]:
            # print("M7 Iterative call successful")
            # print("Response:", m7_result["content"][:200] + "...")
            pass
        else:
            # print("M7 Iterative failed:", m7_result["error"])
            pass
        
        # print("\nClean client test completed!")
        
    except Exception as e:
        print(f"Error: {e}")

# Only run main when called directly, not on import
if __name__ == "__main__":
    main()
