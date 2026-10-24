import sys, json
sys.path.insert(0, 'C:/Users/user/Downloads/EdicionClaude')
import transcribir as T
r = T.transcribir('C:/Users/user/Downloads/_PRUEBA-SISTEMA-22-10/ad4/edit/_compose/voz.wav', T.cargar_modelo())
ws = r['words'] if isinstance(r, dict) else r
print([(w.get('word', w.get('text')), round(w['start'], 2), round(w['end'], 2)) for w in ws])
