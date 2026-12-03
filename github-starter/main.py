import os

admin_id = os.environ.get("ADMIN_ID")
admin_password = os.environ.get("ADMIN_PASSWORD")

if not admin_id or not admin_password:
    raise SystemExit("Missing ADMIN_ID or ADMIN_PASSWORD secret")

print(f"Loaded credentials for: {admin_id}")
# TODO: put your actual task here
