import json, sys
B = "C:/Users/user/Downloads/"
for p, c in [("FOUNDER/FOUNDER-H46-TRES-RAZONES/ad2", "01"), ("FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1", "03"),
             ("FOUNDER/FOUNDER-R4-JOACO/ad6", "03"), ("FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1", "04"),
             ("FOUNDER/FOUNDER-CUERPO-ESCEPTICOS/ad1", "02")]:
    try:
        d = json.load(open(f"{B}{p}/edit/transcripts/{c}.json", encoding="utf8"))
        ws = d["words"] if isinstance(d, dict) else d
        print(p, c, [(w.get("word", w.get("text")), round(w["start"], 2), round(w["end"], 2)) for w in ws])
    except Exception as e:
        print(p, c, "ERR", e)
