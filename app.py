#!/usr/bin/env python3
"""Minimal Support Agent — Local Memory Fallback (No Server Required)"""

from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_KEY:
    raise RuntimeError("❌ OPENAI_API_KEY not set. Please set it in your environment.")

# Initialize OpenAI client
openai = OpenAI(api_key=OPENAI_KEY)
BANK_ID = "support-memory-hack"

# Simple local memory store (replaces localhost:8888 Hindsight server)
MEMORY_STORE = []

def handle_query(query, interaction_num, customer_id="ACC-001"):
    """
    Core Memory Loop:
    1. RECALL what we remember about this customer
    2. Build context from memories
    3. REFLECT: Generate response with memory context
    4. RETAIN: Store this interaction for future recall
    """
    
    # 1. RECALL: Get the last 3 interactions for this customer
    memories = [
        m["content"] for m in MEMORY_STORE if m["customer_id"] == customer_id
    ][-3:]
    
    # 2. Build context string from top memories
    context_parts = [f"- {m}" for m in memories]
    context = "\n".join(context_parts) if context_parts else ""
    
    # 3. REFLECT: Generate response with memory context
    system_prompt = f"""You are a helpful support agent.
{context if context else ""}
Always be helpful and concise. If you have context from past interactions, reference it naturally."""
    
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query}
        ]
    )
    assistant_response = response.choices[0].message.content
    
    # 4. RETAIN: Store this interaction locally for future recall
    MEMORY_STORE.append({
        "customer_id": customer_id,
        "content": f"Interaction {interaction_num}: Query='{query[:80]}...' Response='{assistant_response[:150]}...'"
    })
    
    return assistant_response