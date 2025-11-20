#CLEANS USER ENTERED DATA(DATA NORMALIZATION)

from datetime import datetime
# ------------------------------------------------
# 1. Clean and normalize the name
# ------------------------------------------------
def clean_name(name):
    return name.strip().title()   # removes spaces + Title Case


# ------------------------------------------------
# 2. Standardize the email
# ------------------------------------------------
def clean_email(email):
    return email.strip().lower()  # lowercase + remove spaces

# ------------------------------------------------
# 3. Normalize request type
# ------------------------------------------------
def clean_request_type(req_type):
    return req_type.strip().lower()

# ------------------------------------------------
# 4. Add timestamp
# ------------------------------------------------
def add_timestamp(payload):
    payload["received_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return payload

# ------------------------------------------------
# 5. Main transformation function
# ------------------------------------------------
def transform_payload(payload):
    payload["name"] = clean_name(payload["name"])
    payload["email"] = clean_email(payload["email"])
    payload["request_type"] = clean_request_type(payload["request_type"])
    payload = add_timestamp(payload)

    return payload