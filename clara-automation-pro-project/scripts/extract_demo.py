
import os
import re
from utils import save_json

DATASET = "../dataset/demo_calls"
OUTPUT = "../outputs/accounts"

def extract(text):

    data = {
        "services_supported":[],
        "emergency_definition":[],
        "notes":"generated from demo"
    }

    name = re.search(r"Company:\s*(.*)", text)
    if name:
        data["company_name"] = name.group(1)

    hours = re.search(r"(\d+am.*\d+pm)", text)
    if hours:
        data["business_hours"] = hours.group(1)

    addr = re.search(r"address is (.*)", text, re.I)
    if addr:
        data["office_address"] = addr.group(1)

    if "sprinkler" in text.lower():
        data["services_supported"].append("sprinkler service")

    if "fire alarm" in text.lower():
        data["emergency_definition"].append("fire alarm")

    if "leak" in text.lower():
        data["emergency_definition"].append("sprinkler leak")

    return data


for f in os.listdir(DATASET):

    text = open(os.path.join(DATASET,f)).read()

    account_id = f.replace(".txt","")

    info = extract(text)
    info["account_id"] = account_id

    out = f"{OUTPUT}/{account_id}/v1/account_memo.json"
    save_json(out, info)

print("demo extraction complete")
