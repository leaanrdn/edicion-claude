# `_archivo/` — lo que salió de la raíz el 2026-09-22

Nada acá está en uso por el pipeline. Se movió para despejar la raíz, **no se borró**:
si algo hace falta, se devuelve a la raíz y funciona igual (ninguna ruta interna cambió).

⛔ **Lo que NO se tocó, y por qué:** los ~50 scripts del pipeline (`qa_*.py`, `armar_*.py`,
`fonemas.py`, `variedad.py`, `texto_pantalla.py`, `pegar_comentario.py`…) y los `.md` de
referencia siguen **en la raíz**, porque `CLAUDE.md`, `TOOLING.md` y `RUNBOOK-EDITAR-ADN.md`
los invocan por nombre desde ahí (`python qa_reno.py guiones/R<NN>-<DIA>/`). Moverlos rompe
los comandos documentados en silencio.

## `scripts-de-un-uso/`
Scripts de una tanda puntual, sin una sola referencia en `CLAUDE.md`, `TOOLING.md`,
`RUNBOOK-EDITAR-ADN.md`, las skills ni la memoria (verificado por grep antes de mover):

| script | qué era |
|---|---|
| `_falta_c10.py` | parche del c10 de una tanda de agosto |
| `build_c7_animado.py` | build a mano del c7 animado de R40 |
| `rehacer_r40.py` | rehacer R40, ya entregada |
| `icono_bocina.py` | generador de un ícono suelto |
| `muestra_transiciones.py` | muestra de `xfade` — **obsoleto**: desde el 2026-08-23 sólo hay dos transiciones (luz + whip espejo) |

⚠ `revisar_fix.py` **se quedó en la raíz**: lo nombra `RUNBOOK-EDITAR-ADN.md`.

## `salidas-scratch/`
Salidas regenerables, 52 MB. `ct_ad1`…`ct_ad14` son contact sheets de comparación del
1-2 de septiembre; `cartel.png` es el **default de `--out` de `texto_pantalla.py`** (se
vuelve a escribir solo en la próxima corrida).

## `vintti/`
`VO G2.mp3` y `VO G4.mp3` — VOs de julio del otro cliente (ver `indice-vintti`).

---

También se consolidó bajo **`_backups/`** lo que estaba suelto en la raíz:
`_auditoria-cortes/` y `_backup-pre-mfa/`.

Y se borró lo regenerable o basura: `__pycache__/`, los directorios vacíos
`_cmp/ _fd/ _ref/`, y el archivo `NUL` (un `> NUL` que en Git Bash crea un archivo
de verdad en vez de descartar la salida — la trampa de Windows de
[[imprevistos-edicion-windows-ffmpeg]]).
