# Recetas nuevas — fix-resto (22-10)
- Bajar carpeta de Drive CON Google Docs (→ .docx + .md) y subcarpetas recursivo: `python scripts/drive/bajar_con_docs.py <url_o_id_carpeta> <destino>` (envuelve `bajar_carpeta_drive`, que no se toca).
- Analizar el texto de una referencia (4 ejes): `python scripts/analisis/analizar_texto_referencia.py --help` (con `.venv-voz`); datos en `analisis/texto_ref/<id>/texto_ref.json`.
- Biblioteca del corpus de texto de referencias: `python scripts/analisis/biblioteca_texto_referencias.py [--dir analisis/texto_ref]` → `BIBLIOTECA-TEXTO-REFERENCIAS.md/.json`.
- Zona segura fuera (T1): `SAFE` en ugc_dinamico.py = (0,0,1080,1920), render_ugc.py `SAFE=(0,1920)`/`SAFE_X=(0,1080)`; `textos_renglones.MAX_BOT=1920`. El gate «safe zone» de ugc_dinamico sigue existiendo pero ahora sólo salta si la caja se sale del cuadro.
