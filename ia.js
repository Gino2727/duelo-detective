// Conexión con Gemini. La clave vive solo en el navegador del jugador.
const IA = (() => {
  const BASE = 'https://generativelanguage.googleapis.com/v1beta/';
  // Primero los livianos: responden más rápido y suelen tener más cupo gratis.
  const PREFERIDOS = ['gemini-3.5-flash-lite', 'gemini-3.1-flash-lite', 'gemini-3.8-flash', 'gemini-4-hydrogen', 'gemini-3.6-flash'];
  const ESPERA = 20000;
  let candidatos = [], cola = Promise.resolve();

  async function pedir(ruta, clave, cuerpo) {
    const corte = new AbortController(), alarma = setTimeout(() => corte.abort(), ESPERA);
    try {
      const r = await fetch(BASE + ruta, {
        method: cuerpo ? 'POST' : 'GET',
        headers: { 'x-goog-api-key': clave, 'Content-Type': 'application/json' },
        body: cuerpo ? JSON.stringify(cuerpo) : undefined,
        signal: corte.signal
      });
      const d = await r.json().catch(() => ({}));
      if (!r.ok) { const e = new Error(d.error?.message || 'Error ' + r.status); e.status = r.status; e.detalle = JSON.stringify(d); throw e; }
      return d;
    } catch (e) {
      if (corte.signal.aborted) throw new Error(`sin respuesta en ${ESPERA / 1000} s`);
      throw e;
    } finally { clearTimeout(alarma); }
  }

  async function cargarModelos(clave) {
    const d = await pedir('models?pageSize=200', clave);
    const hay = (d.models || []).map(m => m.name.replace('models/', ''));
    candidatos = PREFERIDOS.filter(m => hay.includes(m));
    if (!candidatos.length) candidatos = hay.filter(n => /gemini.*flash/.test(n) && !/image|tts|live|audio|transcribe|preview/.test(n)).slice(0, 4);
    if (!candidatos.length) throw new Error('Tu clave no muestra ningún modelo disponible.');
    return candidatos;
  }

  // Gemini tiene dos puertas de entrada; si una falla se prueba la otra.
  async function clasica(clave, modelo, sistema, turnos) {
    const d = await pedir(`models/${modelo}:generateContent`, clave, {
      systemInstruction: { parts: [{ text: sistema }] },
      contents: turnos.map(t => ({ role: t.rol, parts: [{ text: t.texto }] })),
      generationConfig: { responseMimeType: 'application/json' }
    });
    return (d.candidates?.[0]?.content?.parts || []).filter(p => !p.thought).map(p => p.text || '').join('');
  }

  async function interacciones(clave, modelo, sistema, turnos) {
    const charla = turnos.map(t => (t.rol === 'user' ? 'DETECTIVE: ' : 'VOS: ') + t.texto).join('\n');
    const d = await pedir('interactions', clave, {
      model: modelo, system_instruction: sistema, store: false,
      input: 'Conversación hasta ahora:\n' + charla + '\nRespondé el último mensaje del detective con el JSON pedido.'
    });
    return (d.steps || []).filter(s => s.type === 'model_output').flatMap(s => s.content || []).map(c => c.text || '').join('');
  }

  function leerJSON(t) {
    try { return JSON.parse(t.slice(t.indexOf('{'), t.lastIndexOf('}') + 1)); }
    catch { throw new Error('contestó en un formato que no pude leer'); }
  }

  async function intentar(clave, sistema, turnos, aviso) {
    if (!candidatos.length) await cargarModelos(clave);
    const caminos = [
      ...candidatos.slice(0, 4).map(m => [m, clasica]),
      ...candidatos.slice(0, 2).map(m => [m, interacciones])
    ];
    const fallos = [];
    for (const [i, [modelo, via]] of caminos.entries()) {
      aviso(`Está pensando… (intento ${i + 1} de ${caminos.length}, ${modelo})`);
      try {
        const json = leerJSON(await via(clave, modelo, sistema, turnos));
        candidatos = [modelo, ...candidatos.filter(x => x !== modelo)]; // el que anduvo va primero
        return json;
      } catch (e) {
        if (/API key not valid|API_KEY_INVALID/i.test(e.detalle || '')) throw new Error('La clave no es válida. Cambiala desde el Expediente.');
        fallos.push(`• ${modelo}${via === interacciones ? ' (vía 2)' : ''}: ${e.status || ''} ${e.message.slice(0, 120)}`);
      }
    }
    throw new Error('Ningún modelo respondió. Mandá una captura de esto:\n' + fallos.join('\n'));
  }

  // Los pedidos salen de a uno para no chocar con el límite por minuto.
  function preguntar(clave, sistema, turnos, aviso) {
    const p = cola.then(() => intentar(clave, sistema, turnos, aviso));
    cola = p.catch(() => {});
    return p;
  }
  return { cargarModelos, preguntar };
})();
