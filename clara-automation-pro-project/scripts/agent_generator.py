
import os
import json
from utils import save_json, load_json

BASE = "../outputs/accounts"

def generate_prompt(data):

    return f"""You are a receptionist for {data.get("company_name")}.

Business hours: {data.get("business_hours")}.

If caller reports emergency such as {data.get("emergency_definition")}:

collect name, phone, and address immediately.

Attempt transfer to dispatch.

If transfer fails:
apologize and assure quick follow-up.

During office hours:
collect caller details then transfer.

After hours:
confirm if emergency before routing.
"""


for acc in os.listdir(BASE):

    v1 = f"{BASE}/{acc}/v1/account_memo.json"

    if os.path.exists(v1):

        data = load_json(v1)

        agent = {
            "agent_name": f"{data['company_name']} Agent",
            "voice_style":"professional",
            "system_prompt": generate_prompt(data),
            "version":"v1"
        }

        save_json(f"{BASE}/{acc}/v1/agent_spec.json",agent)

print("agent generation complete")
