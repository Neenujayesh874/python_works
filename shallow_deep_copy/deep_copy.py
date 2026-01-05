from copy import deepcopy

arun_fvt_foods=[
    ["dosa","tea"],
    ["meals","lime juice"],
    ["chapathi","lime tea"]
]

resin_fvt_foods=deepcopy(arun_fvt_foods)

resin_fvt_foods[0][0]="idli"

print("arun fvt foods=",arun_fvt_foods)

print("resin fvt foods=",resin_fvt_foods)