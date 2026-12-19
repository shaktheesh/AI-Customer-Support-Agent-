# AI Customer Support Agent - HackwithHyderabad 4.0

## Project Description
AI customer support agent that remembers every interaction using Hindsight memory, getting progressively better over time. Built with Hindsight retain/recall/reflect memory loop to provide personalized, context-aware support.

## Problem
Support reps waste 3+ hours per week re-reading ticket history and forgetting customer contexts. Each new rep has to "re-learn" the customer. Customers feel frustrated when they have to repeat their story each time they contact support.

## Solution
AI agent with persistent memory that:
- **Retains** every conversation fact, issue, resolution
- **Recalls** relevant past interactions before each response
- **Reflects** to generate personalized, context-aware support

## Hindsight Integration
```python
from hindsight_client import Hindsight
client = Hindsight(base_url="http://localhost:8888")
# After each interaction: client.retain(bank_id="support-mem", content="...")
# Before each response: memories = client.recall(bank_id="support-mem", query="...")
# Generate: response = client.reflect(bank_id="support-mem", query="...")