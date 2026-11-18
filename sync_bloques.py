# -*- coding: utf-8 -*-
"""Sincroniza el .md de BLOQUES DE PROMPTEO con el .md de GUIONES de la misma tanda.

El problema que resuelve: son dos documentos con el mismo texto y se editan por separado. Cada
corrección de guión hay que copiarla a mano al `Audioline:` correspondiente, y lo que se olvida
llega al motor: se generan clips con el texto viejo. Es el drift de [[guion-bloques-drift]].

    python sync_bloques.py guiones/R33-DOMINGO/mentra-r33-domingo-10.md            # informa las diferencias
    python sync_bloques.py guiones/R33-DOMINGO/mentra-r33-domingo-10.md --aplicar  # las corrige en el de bloques

El de GUIONES manda: es donde corre `qa_tanda.py`.
Empareja por (creativo, etiqueta), así que un bloque renombrado se reporta como huérfano en vez
de pisar otro por posición.
"""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^\w ]", " ", s)).strip()


def habla(s):
    """Solo las palabras DICHAS: saca etiquetas de rol, acotaciones entre paréntesis y comillas.

    Los dos docs marcan quién habla de forma distinta — el guión con `VO:` / `A:` / `R:` y el de
    bloques con `Mujer(perfect lipsync):` / `Voz en off hombre argentino(no-lipsync):`. Comparar sin
    limpiarlas daba 12 falsos positivos sobre 28 en R33."""
    s = re.sub(r"\([^)]*\)", " ", s)                                  # acotaciones
    # la etiqueta de rol lleva dígitos ("Voz en off mujer argentina de 50 años:") — sin 0-9 en la
    # clase no matcheaba y el nombre del rol se colaba en la comparación como si fuera habla.
    # ...y coma: "Voz del gotero, mujer argentina de 49 años:" es una sola etiqueta.
    # ...y la etiqueta SIEMPRE abre comillas. Sin ese lookahead, en un bloque de dos voces la clase
    # entraba después de la comilla de la 2ª voz y corría hasta el PRIMER dos-puntos de la frase:
    # `Mujer: "Porque mide si el sonido entra bien:` se comía «Porque mide si el sonido entra bien».
    # Falso positivo silencioso en R32-c5.
    s = re.sub(r"(?:^|[\"/])\s*[A-Za-zÁÉÍÓÚÑáéíóúñ0-9, \-]{1,50}\s*:(?=\s*\")", " ", s)
    # etiqueta de rol del GUIÓN: `VO:` o una sola mayúscula, al principio o después de `/`.
    # Estaba con la lista fija `VO|A|B|C|R` y el c9 de R33 estrenó `E:`/`S:` — tres falsos positivos.
    s = re.sub(r"(?:^|/|\")\s*(?:VO|[A-ZÁÉÍÓÚÑ])\s*:", " ", s)   # 06-11 H70: el bloque abre `Audioline: \"VO: …`
    # el ancla `Corte.` es del motor, no del guión. En un bloque de un solo clip queda fuera de la
    # captura, pero en uno de VARIOS clips los `Corte.` intermedios caen adentro y ensucian la
    # comparación.
    s = re.sub(r"\bCorte\.", " ", s)
    return norm(s)


def voces(s):
    """cuántas voces habla el bloque (una etiqueta de lipsync por voz)."""
    return len(re.findall(r"\((?:no-|perfect )?lipsync\)", s)) or 1


def bloques_guion(p):
    """{(n, etiqueta): texto} de la PARTE 1 del .md de guiones."""
    md = Path(p).read_text(encoding="utf-8")
    ini = md.index("# PARTE 1")
    # mismo corte que fonemas.bloques_md (2026-08-17): el PRIMER título de nivel 1 posterior, no
    # sólo «# PARTE 2» — una sección intermedia (`# ESTADO DE EDICIÓN`) metía sus notas adentro
    # del rango y una línea de prosa que abría con `[ETIQUETA]` se leía como bloque.
    m_fin = re.search(r"^#\s+\S", md[ini + 10:], re.M)
    fin = ini + 10 + m_fin.start() if m_fin else len(md)
    out, n = {}, None
    for ln in md[ini:fin].splitlines():
        m = re.match(r"^## (\d+) · ", ln)
        if m:
            n = int(m.group(1))
        m = re.match(r"^`\[([^\]]+)\]`\s*(.+)$", ln)
        if m and n:
            out[(n, m.group(1))] = m.group(2).strip()
    return out


def main(guion, aplicar):
    gp = Path(guion)
    bp = gp.with_name(gp.name.replace(".md", "").rsplit("-", 1)[0] + "-avatar-bloques.md")
    if not bp.exists():
        # r33-domingo-10.md -> r33-domingo-avatar-bloques.md
        bp = gp.with_name(re.sub(r"-\d+\.md$", "-avatar-bloques.md", gp.name))
    if not bp.exists():
        print(f"no encuentro el .md de bloques para {gp.name}"); return 1

    G = bloques_guion(gp)
    texto = bp.read_text(encoding="utf-8")
    # El RELLENO DE ARRANQUE (`relleno_inicio` del spec, R65-c2 2026-09-25) lo dice la persona en
    # cuadro para que el motor no le haga lipsync con la voz de afuera; se corta en edición y NO es
    # parte del guión → se saca antes de comparar. Sin esto los 6 bloques daban «difieren».
    RELL, RELL_FIN = set(), set()
    for sp in gp.parent.glob("_bloques-*.json"):
        for c in (json.loads(sp.read_text(encoding="utf-8")).get("creativos") or {}).values():
            RELL |= {v for k, v in (c.get("relleno_inicio") or {}).items() if not k.startswith("_")}
            # clip de 8 s con cierre silencio (26-09): el `relleno` va PEGADO al texto, sin «Corte.»
            # que lo deje afuera de la captura → también se saca antes de comparar.
            if c.get("generacion") == "silencio":
                RELL_FIN |= {v for k, v in (c.get("relleno") or {}).items() if not k.startswith("_")}

    # recorrer el de bloques: cada "## N · ..." abre un creativo, cada "**[ETQ]**" un bloque
    lineas = texto.splitlines()
    n = None
    dif, huerf, ok = [], [], 0
    partes = {}                       # (creativo, etiqueta base) -> {nº de clip: (línea, prompt, total)}
    for i, ln in enumerate(lineas):
        m = re.match(r"^## (\d+) · ", ln)
        if m:
            n = int(m.group(1)); continue
        m = re.match(r"^\*\*\[([^\]]+)\]\*\*\s*`(.+)`\s*$", ln)
        if not (m and n):
            continue
        etq, prompt = m.group(1), m.group(2)
        # Un bloque puede generarse en VARIOS CLIPS (`[HOOK · 1/2]`, `[HOOK · 2/2]`): cada clip
        # arranca de su propia imagen, así que en el .md van separados. Para comparar contra el
        # guión se vuelven a unir por la etiqueta base.
        # Un bloque del .md puede declarar VARIOS tramos: `[A · 1/2 + B · 2/2 + C · 2/3]` es un
        # clip único que se corta en la edición y cada pedazo va a su bloque. Se genera así cuando
        # los tramos comparten opening frame y la suma entra en el rango de fonemas.
        trozos = [x.strip() for x in etq.split(" + ")]
        marcas = [re.match(r"^(.*?) · (\d+)/(\d+)$", x) for x in trozos]
        if all(marcas) and marcas:
            dichos = re.findall(r'"(.*?)\s*Corte\."', prompt, re.S)
            if len(marcas) > 1 and len(dichos) != len(marcas):
                huerf.append((n, etq + f" ({len(dichos)} tramos entrecomillados para "
                                        f"{len(marcas)} declarados)")); continue
            for j, mp in enumerate(marcas):
                base, k, tot = mp.group(1), int(mp.group(2)), int(mp.group(3))
                trozo = ('Audioline: "%s Corte."' % dichos[j]) if len(marcas) > 1 else prompt
                partes.setdefault((n, base), {})[k] = (i, trozo, tot)
            continue
        if (n, etq) not in G:
            huerf.append((n, etq)); continue
        quiero = G[(n, etq)]
        # el texto dicho es lo que va entre `Audioline:` y ` Corte."`  (puede haber varias comillas)
        # COMPARAR y REEMPLAZAR necesitan capturas distintas:
        #  · comparar → TODO el Audioline (en dualcast el guión trae las dos voces y hay que verlas)
        #  · reemplazar → solo el texto entrecomillado, para no borrar la etiqueta de voz
        #    (`Voz en off mujer argentina de 50 años(no-lipsync): "`). Mezclarlas dejó 14 bloques
        #    de R33 sin saber quién los dice y 6 comparados contra medio diálogo.
        # GREEDY a propósito: un bloque puede ser MÁS DE UN CLIP (`… Corte." // … Corte."`, la
        # persona real y el personaje animado del c9). Con `.*?` la captura moría en el primer
        # `Corte."` y se comparaba medio bloque contra el guión entero.
        # UN BLOQUE DE VOZ EN OFF NO LLEVA `Audioline:` NI ANCLA. En un faceless los clips son
        # mudos y la voz la lee ElevenLabs de corrido: meterle «Corte.» haría que la LEA en voz
        # alta. Se reconoce por el encabezado `▸ **VO sobre: …**` y se compara igual que
        # cualquier otro — su texto tiene que seguir al guión, que es justo el drift que este
        # gate existe para atrapar. Antes quedaban como texto plano y el gate ni los veía: 12 de
        # los 92 bloques de R41 no los verificaba nadie.
        if "Audioline:" not in prompt and any(
                l.startswith("▸ **VO sobre:") for l in lineas[max(0, i - 12):i]):
            completo = prompt.strip().strip("`")
        else:
            # ⚠ EL RELLENO VA DESPUÉS DEL ANCLA (2026-08-20). Desde
            # [[hook-y-cta-con-relleno-en-el-audioline]] el hook y el CTA se emiten como
            # `… Corte. <relleno>"`, así que `Corte\."` con la comilla pegada dejó de matchear y
            # los 20 bloques de hook/CTA de R46 salían como «sin Audioline» — huérfanos, o sea
            # SIN VERIFICAR. Se tolera lo que venga entre el ancla y la comilla; el `.*` sigue
            # greedy a propósito, para el bloque que son dos clips.
            ma = re.search(r'Audioline:\s*(.*)\s*Corte\.[^"]*"', prompt, re.S)
            # ⚠ GENERACIÓN «SILENCIO» (2026-09-23): el audioline es sólo el guión, sin ancla ni
            # relleno — cierra en la comilla antes de `Expresiones:`. Sin esto los 91 bloques de
            # R65 salían huérfanos (0 coinciden = verde ciego) y 38 de R64.
            if not ma:
                ma = re.search(r'Audioline:\s*(.*?)"\s*Expresiones:', prompt, re.S)
            if not ma:
                huerf.append((n, etq + " (sin Audioline)")); continue
            completo = ma.group(1)
        for r in RELL:
            completo = re.sub(r'[^"]*"' + re.escape(r) + r'"', " ", completo, count=1)
        # el relleno del final va DENTRO de las mismas comillas que el texto. Los más LARGOS primero:
        # uno de dos frases contiene a otro de una frase de otra pieza, y borrar el corto lo rompía.
        for r in sorted(RELL_FIN, key=len, reverse=True):
            completo = completo.replace(" " + r, "", 1)
        if habla(quiero) == habla(completo):
            ok += 1
            continue
        dif.append((n, etq, quiero, completo))
        # Solo se pisa automático el bloque de UNA sola voz. Si trae dos, el reemplazo tiene que
        # repartir el texto entre ellas — eso es criterio, no búsqueda y reemplazo: se marca [MANO].
        mt = (re.search(r'"(.*?)\s*Corte\."', prompt, re.S)
              or re.search(r'Audioline:\s*"(.*?)"\s*Expresiones:', prompt, re.S))
        dicho = mt.group(1) if mt else completo
        if aplicar and voces(completo) == 1:
            # `dicho` ya es solo el texto hablado, sin comillas ni etiqueta: el reemplazo es directo
            # y conserva intacto todo lo que lo envuelve.
            lineas[i] = f"**[{etq}]** `{prompt.replace(dicho, quiero)}`"

    # ── COHERENCIA a-roll / lipsync ──────────────────────────────────────────────────────
    # «Habla alguien en ese plano» = hay **lipsync / modulación** (Leandro, 2026-08-03). De ahí:
    #   · bloque con imagen de a-roll declarada  -> alguna voz tiene que ir en `perfect lipsync`
    #   · bloque 100 % `no-lipsync` (voz en off) -> NO lleva imagen de a-roll: es b-roll
    # En R33 los personajes animados de c8 y c9 estaban en `no-lipsync` Y con imagen de a-roll,
    # que es contradictorio: si nadie modula, el plano es b-roll.
    incoh = []
    img_de = None
    for ln in lineas:
        ma = re.match(r"^▸ \*\*a-roll: ([^*]+)\*\*", ln)
        if ma:
            img_de = ma.group(1).strip(); continue
        mb = re.match(r"^\*\*\[([^\]]+)\]\*\*\s*`(.+)`\s*$", ln)
        if not mb:
            continue
        etq, prompt = mb.group(1), mb.group(2)
        # el header `[UGC, FEMALE, 48, ARGENTINIAN.]` del avatar YA implica lipsync
        tiene_lip = "(perfect lipsync)" in prompt or prompt.lstrip().startswith("[UGC,")
        solo_vo = "(no-lipsync)" in prompt and not tiene_lip
        if img_de and solo_vo:
            incoh.append(f"[{etq}] declara a-roll «{img_de}» pero ninguna voz modula (todo no-lipsync)")
        elif img_de is None and tiene_lip:
            incoh.append(f"[{etq}] tiene `perfect lipsync` pero no declara imagen de a-roll")
        img_de = None

    # los bloques partidos en varios clips: se comparan unidos
    for (n_, base), cl in sorted(partes.items()):
        if (n_, base) not in G:
            huerf.append((n_, base + " (multiclip)")); continue
        faltan = [k for k in range(1, max(v[2] for v in cl.values()) + 1) if k not in cl]
        if faltan:
            huerf.append((n_, base + f" (faltan los clips {faltan})")); continue
        junto = []
        for k in sorted(cl):
            ma = re.search(r'Audioline:\s*(.*)\s*Corte\."', cl[k][1], re.S)
            junto.append(ma.group(1) if ma else cl[k][1])
        # se unen con comilla: la captura de cada clip corta ANTES del `Corte."`, así que sin ella
        # la etiqueta de voz del clip siguiente no queda precedida por `"` y `habla()` no la limpia.
        completo = '" '.join(junto)
        if habla(G[(n_, base)]) == habla(completo):
            ok += 1
        else:
            dif.append((n_, base + f" ({len(cl)} clips)", G[(n_, base)], completo))

    print(f"{gp.name}  vs  {bp.name}")
    print(f"  coinciden: {ok} · difieren: {len(dif)} · huérfanos: {len(huerf)}")
    for n_, e, q, d in dif:
        marca = "MANO" if voces(d) > 1 else "AUTO"
        print(f"\n  [{marca}] c{n_} [{e}]")
        print(f"     guión : {q[:100]}")
        print(f"     bloque: {d[:100]}")
    for n_, e in huerf:
        print(f"  huérfano en bloques: c{n_} [{e}]")
    if incoh:
        print(f"\n  a-roll vs lipsync: {len(incoh)} incoherencia(s)")
        for x in incoh:
            print("   !!", x)
    if aplicar and dif:
        bp.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        auto = sum(1 for _, _, _, d in dif if voces(d) == 1)
        print(f"\naplicados automáticamente: {auto} · a mano (tienen etiquetas de voz): {len(dif)-auto}")
    return 1 if dif or huerf or incoh else 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(main(args[0], "--aplicar" in sys.argv))
