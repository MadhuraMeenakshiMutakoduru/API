# TO VALIDATE DATA BEFORE ENTERING INTO SYSTEM.

import re

#VALIDATE EMAI USING REGEX(REGULER EXPRESION)
def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

#VALIDATE USER INPUT PAYLOAD
def validate_payload(payload):
    required_fields = ["name", "email", "request_type"]

     # Check missing fields
    for field in required_fields:
        if field not in payload or not payload[field].strip():
            return False, f"❌ Missing or empty field: {field}"
        
    # Check email
    if not is_valid_email(payload["email"]):
        return False, "❌ Invalid email format."
    
    
    # Check allowed request types
    valid_request_types = ["access", "issue", "update"]

    
    if payload["request_type"].lower() not in valid_request_types:
        return False, "❌ Invalid request_type. Allowed: access/issue/update"

    return True, "✅ Validation passed."