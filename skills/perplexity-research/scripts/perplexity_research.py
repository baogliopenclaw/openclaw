#!/usr/bin/env python3
"""
Perplexity Deep Research API client
Usage: python perplexity_research.py "your research query"
"""

import os
import sys
import json
import argparse
from datetime import datetime

try:
    import requests
except ImportError:
    print("Error: requests library not installed. Run: pip install requests")
    sys.exit(1)

PERPLEXITY_API_URL = "https://api.perplexity.ai/chat/completions"

def load_env():
    """Load environment variables from ~/.openclaw/.env if it exists."""
    env_path = os.path.expanduser("~/.openclaw/.env")
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, value = line.split("=", 1)
                    os.environ[key.strip()] = value.strip().strip('"').strip("'")

def research(query: str, api_key: str = None, model: str = "sonar-deep-research") -> dict:
    """
    Send a research query to Perplexity Deep Research API.
    
    Args:
        query: The research question or topic
        api_key: Perplexity API key (or from PERPLEXITY_API_KEY env var)
        model: Model to use (default: sonar-deep-research)
    
    Returns:
        Dict with response data including answer and citations
    """
    if not api_key:
        load_env()
    api_key = api_key or os.environ.get("PERPLEXITY_API_KEY")
    
    if not api_key:
        raise ValueError(
            "API key required. Set PERPLEXITY_API_KEY environment variable "
            "or pass --api-key argument."
        )
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a thorough research assistant. Provide comprehensive, well-sourced answers with citations."
            },
            {
                "role": "user", 
                "content": query
            }
        ]
    }
    
    response = requests.post(PERPLEXITY_API_URL, headers=headers, json=payload, timeout=300)
    response.raise_for_status()
    
    data = response.json()
    
    # Extract useful fields
    result = {
        "query": query,
        "model": model,
        "timestamp": datetime.utcnow().isoformat(),
        "answer": None,
        "citations": [],
        "raw_response": data
    }
    
    if "choices" in data and len(data["choices"]) > 0:
        message = data["choices"][0].get("message", {})
        result["answer"] = message.get("content")
    
    if "citations" in data:
        result["citations"] = data["citations"]
    
    return result

def main():
    parser = argparse.ArgumentParser(description="Perplexity Deep Research")
    parser.add_argument("query", help="Research query or question")
    parser.add_argument("--api-key", help="Perplexity API key (or use PERPLEXITY_API_KEY env var)")
    parser.add_argument("--model", default="sonar-deep-research", help="Model to use")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    try:
        result = research(args.query, args.api_key, args.model)
        
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"\n{'='*60}")
            print(f"RESEARCH QUERY: {result['query']}")
            print(f"MODEL: {result['model']}")
            print(f"{'='*60}\n")
            
            if result["answer"]:
                print(result["answer"])
            
            if result["citations"]:
                print(f"\n{'='*60}")
                print("SOURCES:")
                print(f"{'='*60}")
                for i, citation in enumerate(result["citations"], 1):
                    print(f"[{i}] {citation}")
            
            print()
            
    except requests.exceptions.HTTPError as e:
        print(f"API Error: {e}", file=sys.stderr)
        if e.response is not None:
            print(f"Response: {e.response.text}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
