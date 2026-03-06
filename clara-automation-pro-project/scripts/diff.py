
import json

def diff(old,new):

    changes=[]

    for k in new:
        if k not in old:
            changes.append(f"added {k}")
        elif old[k]!=new[k]:
            changes.append(f"{k} changed from {old[k]} -> {new[k]}")

    return changes
