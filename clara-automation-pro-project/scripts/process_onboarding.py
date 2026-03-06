
import os
from utils import load_json, save_json
from diff import diff

DATASET="../dataset/onboarding_calls"
BASE="../outputs/accounts"
CHANGE="../changelog"

for f in os.listdir(DATASET):

    txt=open(os.path.join(DATASET,f)).read()

    account_id=f.replace("onboard_","demo_").replace(".txt","")

    v1=f"{BASE}/{account_id}/v1/account_memo.json"
    data=load_json(v1)

    old=data.copy()

    if "8am to 6pm" in txt:
        data["business_hours"]="8am to 6pm"

    if "alarm faults" in txt:
        data["emergency_definition"].append("alarm faults")

    v2=f"{BASE}/{account_id}/v2/account_memo.json"
    save_json(v2,data)

    changes=diff(old,data)

    os.makedirs(CHANGE,exist_ok=True)

    with open(f"{CHANGE}/{account_id}.md","w") as c:
        for line in changes:
            c.write("- "+line+"\n")

print("onboarding updates done")
