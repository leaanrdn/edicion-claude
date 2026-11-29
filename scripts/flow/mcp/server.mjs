// Servidor MCP «cola-flow» (Leandro 15-11: «quiero que tengas acceso completo a cola flow, like mcp»).
// Envuelve la CLI del puente (`python -P puente_flow.py …`) TAL CUAL: misma lógica, mismas trabas, misma salida (✓ / ✗).
// No habla con la extensión ni con Flow: sólo con la CLI, que habla con el puente (127.0.0.1:8790).
// Molde (ALINEAR): Documents/Generadores-UGC/mcp/server.mjs — JSON-RPC 2.0 por stdio, sin SDK.
// Registro: claude mcp add --scope user cola-flow -- node "C:/Users/user/Downloads/EdicionClaude/scripts/flow/mcp/server.mjs"
// Lo que sólo Leandro puede levantar (FRENO DE CUENTA: desafío de Google / captcha / costo) lo sigue negando el puente.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import readline from "node:readline";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const FLOW = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");   // scripts/flow
const PUENTE = path.join(FLOW, "puente_flow.py");
const CAPTURAS = path.join(os.homedir(), "Downloads", "COLA-FLOW", "_capturas");
const log = (...a) => console.error("[cola-flow]", ...a);   // stdout es sólo para JSON-RPC

// ---------- la CLI ----------
function cli(args, { input = null, esperar = 30 } = {}) {
  const tope = Math.min(Math.max(Number(esperar) || 30, 5) + 60, 900) * 1000;
  return new Promise((res) => {
    const p = spawn("python", ["-P", PUENTE, ...args], {
      cwd: FLOW, windowsHide: true,
      env: { ...process.env, PYTHONUTF8: "1", PYTHONIOENCODING: "utf-8" },
    });
    let out = "", err = "", vencido = false;
    const t = setTimeout(() => { vencido = true; p.kill(); }, tope);
    p.stdout.on("data", (b) => { out += b; });
    p.stderr.on("data", (b) => { err += b; });
    p.on("error", (e) => { clearTimeout(t); res({ code: -1, texto: "No pude correr python: " + e.message }); });
    p.on("close", (code) => {
      clearTimeout(t);
      const texto = [out.trim(), err.trim()].filter(Boolean).join("\n")
        + (vencido ? `\n(la CLI no terminó en ${tope / 1000} s: la corté; mirá «estado»)` : "");
      res({ code: vencido ? -1 : code, texto: texto || "(sin salida)" });
    });
    if (input != null) p.stdin.end(input, "utf8"); else p.stdin.end();
  });
}

// argumentos: [nombre, flag, tipo]  (tipo: "b" = bandera si true · "v" = valor · "p" = posicional)
function armar(sub, a, specs) {
  const r = [sub];
  for (const [k, flag, tipo] of specs) {
    const v = a[k];
    if (v === undefined || v === null || v === "" || v === false) continue;
    if (tipo === "b") r.push(flag);
    else if (tipo === "p") (Array.isArray(v) ? v : [v]).forEach((x) => r.push(String(x)));
    else r.push(flag, Array.isArray(v) ? v.join(",") : String(v));
  }
  return r;
}
const ESPERAR = { esperar: { type: "number", description: "segundos que espera el resultado (default de la CLI: 30; 0 = no espera)" } };
const conEspera = (a) => (a.esperar !== undefined ? ["--esperar", String(a.esperar)] : []);

function correr(sub, specs, extra = {}) {
  return async (a) => {
    const args = [...armar(sub, a, specs), ...(extra.sinEspera ? [] : conEspera(a))];
    // (17-11) extra.tope: el tope de la CLI cuando el subcomando espera MÁS que su --esperar (abrir: lanzar Brave + su conexión)
    const r = await cli(args, { esperar: extra.tope ? extra.tope(a) : a.esperar, input: extra.input ? extra.input(a) : null });
    return r;
  };
}

// ---------- herramientas ----------
const s = (description, extra = {}) => ({ type: "string", description, ...extra });
const b = (description) => ({ type: "boolean", description });
const n = (description) => ({ type: "number", description });

const HERRAMIENTAS = [
  {
    name: "estado",
    description: "Estado de Cola Flow: frenos, pausas, la mano pedida, dudosos, rechazados, quién espera elección, la cola y el puente. Mirarlo ANTES y DESPUÉS de cada orden.",
    inputSchema: { type: "object", properties: { json: b("la foto completa en JSON (largo)") } },
    run: correr("estado", [["json", "--json", "b"]], { sinEspera: true }),
  },
  {
    name: "mirar",
    description: "La pestaña de Flow en TEXTO (≤ 60 renglones): tarjetas, avisos, modelo, costo, desafío. No hace clics.",
    inputSchema: { type: "object", properties: { pestana: n("id de pestaña (de «pestanas»); default: la de la corrida / la única / la activa"), ...ESPERAR } },
    run: correr("mirar", [["pestana", "--pestana", "v"]]),
  },
  {
    name: "captura",
    description: "Captura JPEG de la pestaña de Flow (la devuelve como imagen y la deja en Downloads/COLA-FLOW/_capturas/). No hace clics.",
    inputSchema: { type: "object", properties: { pestana: n("id de pestaña"), ...ESPERAR } },
    async run(a) {
      const r = await correr("captura", [["pestana", "--pestana", "v"]])(a);
      if (r.code !== 0) return r;
      let ruta = (/([A-Za-z]:[\\/][^()\n]+?\.jpe?g)/i.exec(r.texto) || [])[1];
      if (!ruta || !fs.existsSync(ruta)) {   // respaldo: la flow-*.jpg más nueva (< 2 min)
        try {
          const fs_ = fs.readdirSync(CAPTURAS).filter((f) => /^flow-.*\.jpe?g$/i.test(f))
            .map((f) => path.join(CAPTURAS, f)).filter((f) => Date.now() - fs.statSync(f).mtimeMs < 120e3)
            .sort((x, y) => fs.statSync(y).mtimeMs - fs.statSync(x).mtimeMs);
          ruta = fs_[0];
        } catch {}
      }
      if (!ruta) return r;
      return { ...r, imagen: { data: fs.readFileSync(ruta).toString("base64"), mimeType: "image/jpeg" } };
    },
  },
  {
    name: "mando",
    description: "Los 4 botones: empezar · pausa · seguir · frenar (el «Seguir» del cartel de la mano es este mismo seguir). "
      + "avisado=true SÓLO tras avisarle a Leandro en el chat (un freno de actividad inusual que no sea de UNA tarjeta / cambio de cuenta). "
      + "Con FRENO DE CUENTA (desafío de Google, costo) el puente lo niega: eso lo sigue Leandro desde el panel.",
    inputSchema: {
      type: "object", required: ["accion"],
      properties: {
        accion: s("qué botón", { enum: ["empezar", "pausa", "seguir", "frenar"] }),
        avisado: b("empezar/seguir: ya le avisaste a Leandro en el chat del inusual"),
        lo_pidio_leandro: b("(0.7.2.20) empezar/seguir sobre una PAUSA SÓLO PANEL: sólo si Leandro lo pidió en el chat"),
        ...ESPERAR,
      },
    },
    run: (a) => correr(a.accion, [["avisado", "--avisado", "b"], ["lo_pidio_leandro", "--lo-pidio-leandro", "b"]])(a),
  },
  {
    name: "cola",
    description: "Carga la cola de una tanda: Downloads/<tanda>/_flow/cola.json.",
    inputSchema: {
      type: "object", required: ["tanda"],
      properties: {
        tanda: s("p. ej. H76 o ESPACIOS-C"), pieza: s("sólo esa pieza (p. ej. ad2)"),
        estado: b("también <tanda>/_flow/estado.json (lo ya bajado no se regenera)"),
        reemplazar: b("reemplaza la cola cargada"), ...ESPERAR,
      },
    },
    run: correr("cola", [["tanda", "", "p"], ["pieza", "--pieza", "v"], ["estado", "--estado", "b"], ["reemplazar", "--reemplazar", "b"]]),
  },
  {
    name: "pegar",
    description: "Carga bloques pegados (lo que en el panel es la caja de texto): tipo «broll» o «ugc».",
    inputSchema: {
      type: "object", required: ["tipo", "texto"],
      properties: {
        tipo: s("pestaña del panel", { enum: ["broll", "ugc"] }),
        texto: s("los bloques, como se pegan en el panel"),
        carpeta: s("p. ej. H29/ad2 (si no: COLA-FLOW/<fecha_hora>)"),
        producto: s("adjuntar el producto", { enum: ["auto", "siempre", "nunca"] }),
        reemplazar: b("si hay una cola de tanda cargada"),
        modelo_imagen: s("broll: modelo de imagen"),
        imagen: s("ugc: nombre de la imagen del sujeto ya en Flow"),
        subir: s("ugc: ruta de la foto del sujeto (la sube la extensión)"),
        modo: s("ugc", { enum: ["Ingredientes", "Fotogramas"] }),
        ...ESPERAR,
      },
    },
    run(a) {   // la CLI toma '-' como archivo: los bloques van por la entrada estándar
      const specs = [["carpeta", "--carpeta", "v"], ["producto", "--producto", "v"], ["reemplazar", "--reemplazar", "b"],
        ...(a.tipo === "broll" ? [["modelo_imagen", "--modelo-imagen", "v"]] : [["imagen", "--imagen", "v"], ["subir", "--subir", "v"], ["modo", "--modo", "v"]])];
      return cli([a.tipo, "-", ...armar("", a, specs).slice(1), ...conEspera(a)], { input: a.texto, esperar: a.esperar });
    },
  },
  {
    name: "elegir",
    description: "Elige la candidata n (1-based) de un ítem que espera elección. Necesita «Claude elige» prendido (ver claude_elige), salvo de_leandro.",
    inputSchema: {
      type: "object", required: ["item", "n"],
      properties: { item: s("id del ítem (p. ej. esp08-CASA, P01-IMG)"), n: n("número de candidata"),
        de_leandro: b("la eligió LEANDRO en el chat"), ...ESPERAR },
    },
    run: correr("elegir", [["item", "", "p"], ["n", "", "p"], ["de_leandro", "--de-leandro", "b"]]),
  },
  {   // (0.7.2.36) copia de «elegir»
    name: "reelegir",
    description: "Cambia la elección YA HECHA de una imagen a la candidata n de ese envío (Leandro la cambió en el chat: de_leandro obligatorio). Sus dependientes vuelven a pendiente y lo viejo va a _old/.",
    inputSchema: {
      type: "object", required: ["item", "n", "de_leandro"],
      properties: { item: s("id de la imagen (p. ej. p13-img-monje)"), n: n("número de candidata de ese envío"),
        de_leandro: b("obligatorio: Leandro la cambió en el chat"), tanda: s("carpeta de la tanda (default: la cola cargada)"), ...ESPERAR },
    },
    run: correr("reelegir", [["item", "", "p"], ["n", "", "p"], ["de_leandro", "--de-leandro", "b"], ["tanda", "--tanda", "v"]],
      { tope: (a) => (a.esperar !== undefined ? a.esperar : 240) }),   // la CLI espera 240 s por defecto (no los 30 de las demás)
  },
  {
    name: "ver",
    description: "Centra en Flow las candidatas de un ítem (sin clic). Después: captura.",
    inputSchema: { type: "object", required: ["item"], properties: { item: s("id del ítem"), n: n("la candidata N (default: la del medio)"), ...ESPERAR } },
    run: correr("ver", [["item", "", "p"], ["n", "", "p"]]),
  },
  {
    name: "alternar",
    description: "Como el clic en la fila del panel: pendiente ↔ saltear, o volver a pendiente; un DUDOSO = saltear.",
    inputSchema: { type: "object", required: ["item"], properties: { item: s("id del ítem"),
      lo_pidio_leandro: b("(0.7.2.20) un RECHAZADO por Flow: sólo si Leandro lo pidió en el chat"), ...ESPERAR } },
    run: correr("alternar", [["item", "", "p"], ["lo_pidio_leandro", "--lo-pidio-leandro", "b"]]),
  },
  {
    name: "claude_elige",
    description: "Prende o apaga «Claude elige» (queda en el registro).",
    inputSchema: { type: "object", required: ["si"], properties: { si: b("true = prendido"), ...ESPERAR } },
    run: (a) => cli(["claude-elige", a.si ? "si" : "no", ...conEspera(a)], { esperar: a.esperar }),
  },
  {
    name: "reintentar",
    description: "Reintenta ítems (un DUDOSO: la extensión mira Flow y lo reenvía SÓLO si no salió nada) o todos los fallados.",
    inputSchema: {
      type: "object",
      properties: {
        items: { type: "array", items: { type: "string" }, description: "ids" },
        fallados: b("todos los con error / parados / inválidos (los RECHAZADOS por Flow no)"),
        todo: b("b-roll: también la imagen"), de_nuevo: b("con todo: un «listo en Flow» se genera DE NUEVO (sólo si Leandro lo pide)"),
        lo_pidio_leandro: b("un RECHAZADO por Flow: sólo si Leandro lo pidió en el chat"), ...ESPERAR,
      },
    },
    run: correr("reintentar", [["items", "", "p"], ["fallados", "--fallados", "b"], ["todo", "--todo", "b"],
      ["de_nuevo", "--de-nuevo", "b"], ["lo_pidio_leandro", "--lo-pidio-leandro", "b"]]),
  },
  {
    name: "ajustes",
    description: "Los ajustes del panel (a la vez, ritmo, modelos, producto, pieza, avisos, bajar videos, cuentas, resolución mínima, ventana fija).",
    inputSchema: {
      type: "object",
      properties: {
        a_la_vez: n("1, 2, 3 o 4"), pausa_envio: s("desde-hasta en s, p. ej. 6-19"), pausa_accion: s("desde-hasta en s, p. ej. 0.9-2.7"),
        modelo_imagen: s("modelo de imagen"), modelo_video: s("modelo de video"),
        producto: s("", { enum: ["auto", "siempre", "nunca"] }), pieza: s("filtro de pieza"),
        avisos: s("", { enum: ["si", "no"] }), bajar_videos: s("", { enum: ["si", "no"] }),
        cuentas: s("cuentas de Google del perfil, EN ORDEN, separadas por coma"),
        resolucion_minima: s("", { enum: ["360p", "720p"] }), olvidar_proyecto: s("EMAIL: borra el proyecto anotado de esa cuenta"),
        ventana_fija: s("(0.7.2.23/24) la ventana PROPIA de Flow SIEMPRE arriba, a la derecha 1/3 + 100 px (si, por defecto) o suelta (no)", { enum: ["si", "no"] }),
        lo_pidio_leandro: b("(0.7.2.20) bajar_videos con la corrida viva: sólo si Leandro lo pidió en el chat"),
        ...ESPERAR,
      },
    },
    run: correr("ajustes", [["a_la_vez", "--a-la-vez", "v"], ["pausa_envio", "--pausa-envio", "v"], ["pausa_accion", "--pausa-accion", "v"],
      ["modelo_imagen", "--modelo-imagen", "v"], ["modelo_video", "--modelo-video", "v"], ["producto", "--producto", "v"],
      ["pieza", "--pieza", "v"], ["avisos", "--avisos", "v"], ["bajar_videos", "--bajar-videos", "v"], ["cuentas", "--cuentas", "v"],
      ["resolucion_minima", "--resolucion-minima", "v"], ["olvidar_proyecto", "--olvidar-proyecto", "v"],
      ["ventana_fija", "--ventana-fija", "v"], ["lo_pidio_leandro", "--lo-pidio-leandro", "b"]]),
  },
  {
    name: "tiempos",
    description: "Minutos por ítem y por clip (manifiestos o el estado en vivo).",
    inputSchema: { type: "object", properties: { que: s("tanda (H29), carpeta de la lista pegada o un manifiesto .json"), pieza: s("pieza"), raiz: s("carpeta base (default: Downloads)") } },
    run: correr("tiempos", [["que", "", "p"], ["pieza", "--pieza", "v"], ["raiz", "--raiz", "v"]], { sinEspera: true }),
  },
  {
    name: "tarea",
    description: "Cómo terminó una tarea del puente (por task_id).",
    inputSchema: { type: "object", required: ["task_id"], properties: { task_id: s("id de la tarea") } },
    run: correr("tarea", [["task_id", "", "p"]], { sinEspera: true }),
  },
  {
    name: "recargar",
    description: "La extensión relee sus archivos del disco + F5 de Flow (sólo sin nada en vuelo). Si cambió puente_flow.py: puente apagar + prender antes.",
    inputSchema: { type: "object", properties: { esperar: n("segundos que espera a que vuelva (default 60)"), sin_chequeo: b("no correr JSON + node --check antes") } },
    run: correr("recargar", [["esperar", "--esperar", "v"], ["sin_chequeo", "--sin-chequeo", "b"]], { sinEspera: true }),
  },
  {
    name: "subir",
    description: "Sube una imagen (Downloads/AVATARS/, COLA-FLOW/_entre-cuentas/ o la carpeta de la tanda cargada) al proyecto de Flow abierto.",
    inputSchema: { type: "object", required: ["archivo"], properties: { archivo: s("ruta de la imagen"), nombre: s("nombre con el que se sube"), esperar: n("segundos (default 120)") } },
    run: correr("subir", [["archivo", "", "p"], ["nombre", "--nombre", "v"], ["esperar", "--esperar", "v"]], { sinEspera: true }),
  },
  {
    name: "pestanas",
    description: "Las pestañas de Flow: listar · f5 (con algo en vuelo sólo con forzar; con freno o desafío, nunca) · enfocar · "
      + "abrir: SIN url abre el proyecto «Mentra Labs» (con url, sólo https://flow.google.com/…), SIEMPRE en una ventana PROPIA "
      + "nueva, sin foco (0.7.2.24, Leandro 20-11: nunca en una ventana ya abierta; forzar = con foco); cerrar_huerfanas = después cierra las pestañas de Flow que no contestan, SÓLO con "
      + "nada en vuelo y la nueva contestando; con el puente apagado lo prende (espera ≤ 35 s la 1.ª consulta). Si la extensión NO "
      + "contesta (Brave cerrado), lanza el navegador FIJADO A MANO en navegador_flow.json (hoy Brave «Google Chrome Lea», "
      + "Leandro 17-11; nadie lee ni lista perfiles) y espera que se conecte (tope 90 s). Con FRENO DE CUENTA, «actividad "
      + "inusual», desafío o captcha no abre ni lanza nada. seco = dice qué haría sin hacerlo.",
    inputSchema: {
      type: "object", required: ["accion"],
      properties: {
        accion: s("qué hacer", { enum: ["listar", "f5", "enfocar", "abrir"] }),
        pestana: n("id (de listar)"), todas: b("f5: todas"), url: s("abrir: https://flow.google.com/… (sin url: «Mentra Labs»)"),
        ventana: b("abrir: (compatibilidad; desde 0.7.2.24 siempre es una ventana propia nueva)"), cerrar_huerfanas: b("abrir: después cierra las huérfanas (sólo con nada en vuelo)"),
        seco: b("abrir: dice qué haría (prender el puente / lanzar el navegador) sin hacerlo"),
        forzar: b("f5 con algo en vuelo / enfocar dejando atrás la de la corrida / abrir al frente"), ...ESPERAR,
      },
    },
    run(a) {
      if (a.accion === "listar") return correr("pestanas", [])(a);
      if (a.accion === "f5") return correr("f5", [["pestana", "--pestana", "v"], ["todas", "--todas", "b"], ["forzar", "--forzar", "b"]])(a);
      if (a.accion === "enfocar") return correr("enfocar", [["pestana", "", "p"], ["forzar", "--forzar", "b"]])(a);
      return correr("abrir", [["url", "", "p"], ["ventana", "--ventana", "b"], ["cerrar_huerfanas", "--cerrar-huerfanas", "b"],
        ["seco", "--seco", "b"], ["forzar", "--forzar", "b"]], { tope: (x) => (x.esperar ?? 60) + 140 })(a);
    },
  },
  {
    name: "puente",
    description: "Prende o apaga el puente (127.0.0.1:8790). Apagar + prender cuando cambió puente_flow.py.",
    inputSchema: { type: "object", required: ["accion"], properties: { accion: s("", { enum: ["prender", "apagar"] }) } },
    run: (a) => cli([a.accion]),
  },
  {
    name: "cli",
    description: "Cualquier otro comando de la CLI del puente, tal cual (para flags nuevos que todavía no tienen herramienta). Ej.: [\"vaciar\"]. No se permite «servidor».",
    inputSchema: { type: "object", required: ["args"], properties: { args: { type: "array", items: { type: "string" }, description: "argumentos después de puente_flow.py" }, esperar: n("segundos de tope extra para la CLI") } },
    run(a) {
      const args = (a.args || []).map(String);
      if (!args.length) throw new Error("args vacío");
      if (args[0] === "servidor") throw new Error("«servidor» no: bloquea. Usá la herramienta puente (prender)");
      return cli(args, { esperar: a.esperar || 120 });
    },
  },
];

// ---------- JSON-RPC por stdio ----------
const VERSIONES = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const enviar = (m) => process.stdout.write(JSON.stringify(m) + "\n");

async function atender({ id, method, params }) {
  if (id === undefined) return;   // notificación (notifications/initialized, etc.)
  try {
    let result;
    if (method === "initialize") {
      result = {
        protocolVersion: VERSIONES.includes(params?.protocolVersion) ? params.protocolVersion : VERSIONES[1],
        capabilities: { tools: {} },
        serverInfo: { name: "cola-flow", version: "1.0.0" },
        instructions: "Maneja Cola Flow (la extensión que genera en Google Flow, proyecto «Mentra Labs») por su puente local. "
          + "Mirá «estado» antes y después de cada orden. Reglas que no cambian: «actividad inusual» en UNA tarjeta = la extensión "
          + "reintenta ese ítem y sigue (regla 28-11, no frena); si igual queda un FRENO de inusual, primero le escribís "
          + "a Leandro qué tiene que hacer y después suena `python -P C:/Users/user/.claude/sonidos/sonar.py`; `avisado` sólo tras avisarle. "
          + "El FRENO DE CUENTA (desafío de Google, captcha, costo ≠ 0) lo levanta sólo Leandro: nunca se resuelve ni se esquiva un desafío. "
          + "Los flags `lo_pidio_leandro` sólo si Leandro lo pidió en el chat. Nunca «Mover a la papelera» en Flow.",
      };
    } else if (method === "ping") {
      result = {};
    } else if (method === "tools/list") {
      result = { tools: HERRAMIENTAS.map(({ run, ...t }) => t) };
    } else if (method === "tools/call") {
      const t = HERRAMIENTAS.find((x) => x.name === params?.name);
      if (!t) throw new Error(`Herramienta desconocida: ${params?.name}`);
      try {
        const r = await t.run(params.arguments || {});
        const content = [{ type: "text", text: r.texto }];
        if (r.imagen) content.push({ type: "image", data: r.imagen.data, mimeType: r.imagen.mimeType });
        result = { content, ...(r.code !== 0 ? { isError: true } : {}) };
      } catch (e) {
        log(e.stack);
        result = { content: [{ type: "text", text: "Error: " + e.message }], isError: true };
      }
    } else {
      return enviar({ jsonrpc: "2.0", id, error: { code: -32601, message: `Método desconocido: ${method}` } });
    }
    enviar({ jsonrpc: "2.0", id, result });
  } catch (e) {
    enviar({ jsonrpc: "2.0", id, error: { code: -32603, message: e.message } });
  }
}

// Pedidos en paralelo: cada uno es su propia CLI (el puente ordena; una «pausa» no espera detrás de un «recargar»).
const vivos = new Set();
const rl = readline.createInterface({ input: process.stdin });
rl.on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try { msg = JSON.parse(line); } catch { return enviar({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "JSON inválido" } }); }
  const p = atender(msg).catch((e) => log(e));
  vivos.add(p); p.finally(() => vivos.delete(p));
});
rl.on("close", async () => {
  await Promise.allSettled([...vivos]);
  process.exit(0);
});
