// gancho.js (13-11) — el ENGANCHE ponerPromptEnCaja de content.js es la parte de LEANDRO: acá no se lee ni se toca el archivo.
// Las pruebas pueden REEMPLAZARLO en la copia que evalúan (nunca en el disco):
//   · conGancho(src, cuerpo) → src con todo lo que hay entre «async function ponerPromptEnCaja(ed, texto) {» y el renglón de
//     «async function escribirPrompt(» cambiado por `cuerpo` (renglones), con la MISMA cantidad de renglones: los números de
//     renglón del resto de content.js no se corren (los errores de la maqueta siguen apuntando al renglón real). null = sin ENGANCHE
//   · GANCHOS.base = el de la 0.7.2.16 (selectAll + insertText del prompt entero) · GANCHOS.tira = tira un Error (maqueta_flow_v2
//     caja-error: el sistema pone el ítem en error y, al 2.º igual, PAUSA)
// Interruptor para trabajar en el SISTEMA mientras la parte de Leandro no anda en la maqueta: cargarlo con -r y elegir el gancho,
//   NODE_OPTIONS=--require=C:/Users/user/Downloads/EdicionClaude/scripts/flow/_pruebas/gancho.js COLA_FLOW_GANCHO=base
//   python -P scripts/flow/_pruebas/correr_suites.py …   (vale para todas las suites: node hereda NODE_OPTIONS)
// Sin COLA_FLOW_GANCHO no cambia nada: así corre PROBAR-COLA-FLOW.bat (prueba el content.js tal cual, con la parte de Leandro).
// Sólo cambia las lecturas de texto (utf8) de un …/extension-v2/content.js; las de Buffer (las huellas SHA-256) quedan como el disco.
'use strict';
const fs = require('fs');

const INI = 'async function ponerPromptEnCaja(ed, texto) {';
const FIN = 'async function escribirPrompt(';
const GANCHOS = {
  base: ["document.execCommand('selectAll', false, null);", "document.execCommand('insertText', false, texto);"],
  tira: ["throw new TypeError('gancho de prueba: falla adentro de ponerPromptEnCaja');"],
};

function conGancho(src, cuerpo) {
  const i = src.indexOf(INI);
  if (i < 0) return null;
  const j = src.indexOf(FIN, i);
  if (j < 0) throw new Error('gancho.js: content.js tiene «' + INI + '» pero no «' + FIN + '» después');
  const k = src.lastIndexOf('\n', j) + 1;   // desde el renglón de escribirPrompt (con su sangría) queda igual
  const n = (src.slice(i, k).match(/\n/g) || []).length;
  let lineas = [INI, ...cuerpo.map((l) => '    ' + l), '  }'];
  if (lineas.length > n) lineas = [INI + ' ' + cuerpo.join(' ') + ' }'];   // sin lugar: en un renglón (n ≥ 1 siempre)
  return src.slice(0, i) + lineas.join('\n') + '\n'.repeat(n - lineas.length + 1) + src.slice(k);
}

const ELEGIDO = process.env.COLA_FLOW_GANCHO;
if (ELEGIDO && !global.__colaFlowGancho) {
  const cuerpo = GANCHOS[ELEGIDO];
  if (!cuerpo) throw new Error('COLA_FLOW_GANCHO=' + ELEGIDO + ' no existe (hay: ' + Object.keys(GANCHOS).join(' · ') + ')');
  global.__colaFlowGancho = ELEGIDO;
  const leer = fs.readFileSync;
  fs.readFileSync = function (p) {
    const out = leer.apply(this, arguments);
    if (typeof out !== 'string' || !/[\\/]extension-v2[\\/]content\.js$/.test(String(p))) return out;
    return conGancho(out, cuerpo) || out;
  };
}

module.exports = { conGancho, GANCHOS, INI, FIN };
