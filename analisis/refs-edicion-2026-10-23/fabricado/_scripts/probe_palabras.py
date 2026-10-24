import json, sys
B = "C:/Users/user/Downloads/FOUNDER/"
for p in ["FOUNDER-H46-TRES-RAZONES/ad8/edit/transcripts/01.json", "FOUNDER-R4-JOACO/ad6/edit/transcripts/03.json"]:
    d = json.load(open(B + p, encoding="utf8", errors="replace"))
    w = d["words"]
    print(p, len(w), w[-1]["end"])
    print([(x.get("word") or x.get("text"), round(x["start"], 2)) for x in w])
