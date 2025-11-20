from api_service import call_external_api   
from db import save_request
from notify import log_message, notify_console
from transform import transform_payload
from validation import validate_payload

# ------------------------------------------------
# 1. Sample user input (This simulates your form)
# ------------------------------------------------
def get_user_input():
    return {
        "name": input("Enter your name: "),
        "email": input("Enter your email: "),
        "request_type": input("Enter request type (access/issue/update): ")
    }

# ------------------------------------------------
# 2. Main workflow logic
# ------------------------------------------------
def main_workflow():

    print("\n🚀 Starting Workflow...\n")

    # Step 1: Collect user input
    payload = get_user_input()
    print("📥 Input Received:", payload)

    # Step 2: Validate data
    is_valid, message = validate_payload(payload)
    print(message)

    if not is_valid:
        notify_console("❌ Workflow stopped due to validation failure.")
        log_message("Workflow stopped: validation failed.")
        return

    # Step 3: Transform/Clean the data
    transformed_payload = transform_payload(payload)
    print("✨ Transformed Payload:", transformed_payload)

    # Step 4: Call external API
    api_success, api_response = call_external_api(transformed_payload)

    if api_success:
        print("🌐 API Response:", api_response)
        status = "success"
        notify_console("✅ Workflow completed successfully.")
    else:
        print("❌ API Error:", api_response)
        status = "failed"
        notify_console("⚠ Workflow completed with errors.")

    # Step 5: Save results to MySQL
    save_request(transformed_payload, api_response, status)

    # Step 6: Log final message
    log_message(f"Workflow ended with status: {status}")

    print("\n🎉 Workflow Finished!\n")


# ------------------------------------------------
# Run the workflow
# ------------------------------------------------
if __name__ == "__main__":
    main_workflow()