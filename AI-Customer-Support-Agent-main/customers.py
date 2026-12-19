# customers.py — Realistic Customer Profiles
# Makes your project look professional and "real"

CUSTOMER_DB = {
    "ACC-001": {
        "name": "Acme Manufacturing",
        "type": "enterprise",
        "past_issues": ["shipping delays", "pricing negotiations"],
        "total_interactions": 23,
        "last_interaction": "2026-01-15"
    },
    "ACC-002": {
        "name": "TechStart Inc.", 
        "type": "small business",
        "past_issues": ["buggy releases", "setup help"],
        "total_interactions": 8,
        "last_interaction": "2026-01-10"
    },
    "ACC-003": {
        "name": "BlueSky Corp",
        "type": "mid market", 
        "past_issues": ["integration challenges", "downtime"],
        "total_interactions": 15,
        "last_interaction": "2026-01-12"
    }
}

def get_customer_context(customer_id):
    """
    Generate realistic context string from customer DB.
    Used by app.py's handle_query function.
    """
    if customer_id in CUSTOMER_DB:
        c = CUSTOMER_DB[customer_id]
        issues = ", ".join(c["past_issues"][:2])
        return f"Customer: {c['name']} ({c['type']}). Known issues: {issues}."
    return ""

def get_customer_name(customer_id):
    """Get customer display name"""
    if customer_id in CUSTOMER_DB:
        return CUSTOMER_DB[customer_id]["name"]
    return "Unknown Customer"

def get_customer_type(customer_id):
    """Get customer type for display"""
    if customer_id in CUSTOMER_DB:
        return CUSTOMER_DB[customer_id]["type"]
    return "unknown"