# PARCHE `editar.py` — réplica: entregable `-PROVISORIO` + gate `edicion_vs_referencia` en el cierre (03-10)

> ✅ APLICADO 03-10 ~16:55 por el coordinador (editar.py + cierre_pieza.py); probado: `editar.py R68 ad2 --solo cierre`
> → cierre limpio + `edicion_vs_referencia` VERDE. ⚠ Correr con `.venv-voz/Scripts/python.exe` o Python312: el `python`
> del PATH es `video-use/.venv`, sin cv2 (IMPREVISTOS §11), y `qa_caption_face` sale rojo por eso.
> (Texto original:) NO aplicado (un agente `editor` usaba `editar.py` en R68 ad1). Lo aplica el coordinador, **junto con el cambio de
> `scripts/verificar/cierre_pieza.py` (paso 4)**: `cierre_pieza` llama a `editar.entregable`, que sólo existe con el parche.
> Origen: RETRO 02-10 E3 (R68-ad1 fue a `FINAL CLAUDE/` con el hook «provisorio», faltaban 4 planos) y E1-E2
> (b-rolls repartidos, 11 luces contra 0). Números de línea = `editar.py` de 897 líneas (03-10).

## Diseño
- **Qué es «falta material»**: `scripts/verificar/estructura_referencia.py::faltan_planos(T, folder)` (ya existe).
  Manda `<pieza>/edit/faltan_planos.json` si está (lista de str o `{plano, motivo}`; `[]` = completo y apaga el conteo);
  si no, el conteo de la ficha (b-roll del spec `c<n>-…` contra archivos en `b-roll/` y la raíz). Sólo piezas con
  `winner` en el spec (réplicas). El coordinador escribe el `.json` cuando la ficha dice «FALTAN N» o Leandro avisa.
- **Con faltantes**: el entregable sale a `Downloads/<T>/<pieza>/<T>-<pieza>-PROVISORIO.mp4` (no a `FINAL CLAUDE/`,
  que es lo que `estado_tanda.py` cuenta como editado) y `fx` lo dice con la lista. Una versión vieja en
  `FINAL CLAUDE/` NO se borra: se avisa.
- **Cierre**: en una réplica, `--solo cierre` corre además `edicion_vs_referencia.py <entregable> <T> <ref> --pieza <folder>`;
  su rojo suma al rc del paso (rojo = no se entrega; diferencias a propósito → `<pieza>/edit/diferencias_declaradas.json`).

## 1. Función nueva — después de `def ruta(x, base):` (línea 281-287), antes de `def paso_listar` (línea 289)
```python
def entregable(tanda, folder, cfg):
    """⛔ RÉPLICA (03-10, RETRO 02-10 E3): con planos de la referencia SIN material el entregable es PROVISORIO y no
    va a FINAL CLAUDE. -> (Path, faltan[str], ref|None). La usan `fx`, `qa_final`, `cierre` y `cierre_pieza.py`."""
    pieza = cfg.pieza_nombre(folder)
    final_dir = ruta(cfg.get(folder, "entrega", ENTREGA), EDIC)
    try:
        sys.path.insert(0, str(EDIC / "scripts" / "verificar"))
        import estructura_referencia as er
        faltan, ref = er.faltan_planos(str(tanda), folder), er.winner_de(str(tanda), folder)
    except Exception as ex:  # noqa: BLE001
        print(f"   ⚠ estructura_referencia no cargó ({ex}): sin chequeo PROVISORIO")
        faltan, ref = [], None
    if faltan:
        return tanda / folder / f"{tanda.name}-{pieza}-PROVISORIO.mp4", faltan, ref
    return final_dir / f"{tanda.name}-{pieza}.mp4", [], ref
```

## 2. `fx` — línea 572
Reemplazar
```python
        out = final_dir / f"{tanda.name}-{pieza}.mp4"
```
por
```python
        out, faltan, _ = entregable(tanda, folder, cfg)
        if faltan:
            print(f"   ⛔ RÉPLICA SIN TODO EL MATERIAL → PROVISORIO, NO va a FINAL CLAUDE: {out}")
            for x in faltan:
                print(f"      - falta: {x}")
            if (final_dir / f"{tanda.name}-{pieza}.mp4").exists():
                print(f"      (hay una versión anterior en {final_dir}: queda como está; decidir con Leandro)")
```

## 3. `qa_final` (línea 589) y `cierre` (línea 609)
En los dos, reemplazar
```python
        out = final_dir / f"{tanda.name}-{pieza}.mp4"
```
por
```python
        out, _, ref = entregable(tanda, folder, cfg)
```
y en `cierre` reemplazar la línea 613
```python
        return [py(EDIC / "scripts" / "verificar" / "cierre_pieza.py", str(tanda), folder) + o.get("cierre", [])]
```
por
```python
        cs = [py(EDIC / "scripts" / "verificar" / "cierre_pieza.py", str(tanda), folder) + o.get("cierre", [])]
        # ⛔ RÉPLICA (03-10): la edición contra SU referencia — cortes/luces, tramos b-roll vs persona sola, largo de
        # b-roll, primer plano, carteles (OCR), altura del subtítulo. ~1-2 min CPU (OCR + 1 decodificación).
        if ref:
            cs.append(py(EDIC / "scripts" / "verificar" / "edicion_vs_referencia.py", str(out), str(tanda), ref,
                         "--pieza", folder))
        return cs
```
(El bucle de la línea 842 corre TODOS los comandos de la lista y suma el rc: el gate corre aunque `cierre_pieza` dé rojo.)
`edicion_vs_referencia.py` se re-lanza solo con `.venv-voz` (necesita cv2 + rapidocr); fuerza `OCR_GPU=0`.
Sin verdad ni `_analisis/<ref>.json` sale con código 2 («sin verdad ni análisis») → cuenta como rojo: correr
`analizar_referencias.py` antes, o quitar el `winner` si la pieza no es réplica.

## 4. `scripts/verificar/cierre_pieza.py` — línea 274 (mismo commit)
Reemplazar
```python
    ent = editar.ruta(cfg.get(folder, "entrega", editar.ENTREGA), EDIC) / f"{tanda.name}-{pieza_nombre}.mp4"
```
por
```python
    ent = editar.entregable(tanda, folder, cfg)[0]     # réplica sin todo el material → <T>/<pieza>/<T>-<pieza>-PROVISORIO.mp4
```

## Prueba después de aplicar
1. `python editar.py R68 ad2 --solo cierre` → corre `cierre_pieza` + `edicion_vs_referencia` (03-10 sobre el ad2 del 02-10: VERDE).
2. Crear `Downloads/R68/ad2/edit/faltan_planos.json` con `["prueba"]`, `python editar.py R68 ad2 --desde fx --hasta fx`
   → debe escribir `Downloads/R68/ad2/R68-ad2-PROVISORIO.mp4` y NO tocar `FINAL CLAUDE/R68-ad2.mp4`; borrar el `.json` y el PROVISORIO.
3. `python -m py_compile editar.py scripts/verificar/cierre_pieza.py`.
