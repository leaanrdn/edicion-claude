# TRANSICIONES-RITMO-SONIDO — reglas PISADAS (archivo)

Sacadas por `scripts/sistema/archivar_pisadas.py`. NO son vigentes: la vigente está en `reglas/TRANSICIONES-RITMO-SONIDO.md`.

### Sonido sobre el b-roll: tinnitus y ambiente (Leandro 08-10) — era la línea 194

(PISADO 24-10 → reglas/TRANSICIONES-RITMO-SONIDO.md § Sonido sobre el b-roll, viñeta «ZANJA las 4 versiones»: vale SÓLO para REF y cuerpo; los hooks FOUNDER llevan el tono en el b-roll o la pausa DESPUÉS de la palabra) (12-10, Leandro — PISA el tinnitus 4000 Hz del 08-10) NINGÚN video lleva SFX de tinnitus. `editar.py` (paso fx → `sonido_broll.py`) lo pasa APAGADO por defecto (`--sin-tinnitus`); sólo sonaría con `"sonido_broll": {"tinnitus": true}` explícito en `_edicion.json`, y eso no se usa. El ambiente sutil del b-roll sigue. Copia previa: `_backup-motor/2026-10-12-sin-tinnitus/editar.py`. Piezas ya entregadas con tinnitus: se le saca al re-correr fx (`editar.py <T> adN --desde fx --hasta fx`) o `sonido_broll.py … --sin-tinnitus` sobre el entregable, y se rearma el completo. (Leandro 12-10: «que ningun video tenga sonido de tinnitus»)
