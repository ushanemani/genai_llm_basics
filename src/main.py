#!/usr/bin/env python3
"""
Project: gen-ai-llm-basics
Description: Multi-model LLM comparison and prompt engineering
"""

import os
import json
from anthropic import Anthropic

class Project:
    def __init__(self):
        self.name = "gen-ai-llm-basics"
        self.description = "Multi-model LLM comparison and prompt engineering"
        self.api_key = os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY required")
        self.client = Anthropic()
    
    def load_sample_data(self):
        return {
            "project": self.name,
            "description": self.description,
            "data_points": [{"id": i, "value": 100*i, "status": "active"} for i in range(1,11)],
            "timestamp": "2024-01-15"
        }
    
    def process_data(self, data):
        points = data.get("data_points", [])
        return {
            "input_records": len(points),
            "total_value": sum(d.get("value", 0) for d in points),
            "average_value": sum(d.get("value", 0) for d in points) / max(1, len(points)),
        }
    
    def analyze_with_claude(self, data):
        prompt = f"""Analyze this data and provide insights:
        
{json.dumps(data, indent=2)}

Provide: 1) Key insights 2) Recommendations 3) Implementation steps 4) ROI/Impact"""
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except Exception as e:
            return f"Error: {str(e)}"
    
    def run(self):
        print("\n" + "="*80)
        print(f"{self.name.upper()}: {self.description}")
        print("="*80)
        
        print("\n📊 Loading sample data...")
        data = self.load_sample_data()
        print(f"✓ Loaded {len(data['data_points'])} data points")
        
        print("\n⚙️  Processing data...")
        processed = self.process_data(data)
        print(f"✓ Total value: {processed['total_value']}")
        print(f"✓ Average value: {processed['average_value']:.2f}")
        
        print("\n🤖 Analyzing with Claude...")
        analysis = self.analyze_with_claude(data)
        
        results = {
            "project": self.name,
            "raw_data": data,
            "processed_data": processed,
            "analysis": analysis,
            "status": "completed"
        }
        
        print("\n" + "="*80)
        print("RESULTS")
        print("="*80)
        print(analysis)
        
        with open("results.json", "w") as f:
            json.dump(results, f, indent=2)
        
        print("\n✅ Complete!")
        return results

def main():
    try:
        project = Project()
        project.run()
    except ValueError as e:
        print(f"Error: {str(e)}")
        print("Set: export ANTHROPIC_API_KEY=sk-ant-...")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
