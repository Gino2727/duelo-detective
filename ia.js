// Conexión con Gemini. La clave vive solo en el navegador del jugador.
const IA = (() => {
  const BASE = 'https://generativelanguage.googleapis.com/v1beta/';
  let modelos = [], cola = Promise.resolve();

  async function pedir(ruta, clave, cuerpo) {
    const r = await fetch(BASE + ruta, {
      method: cuerpo ? 'POST' : 'GET',
      headers: { 'x-goog-api-key': clave, 'Content-Type': 'application/json' },
      body: cuerpo ? JSON.stringify(cuerpo) : undefined
    });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) { const e = new Error(d.error?.message || 'Error ' + r.status); e.status = r.status; e.detalle = JSON.stringify(d); throw e; }
    return d;
  }

  async function cargarModelos(clave) {
    const d = await pedir('models?pageSize=200', clave);
    const ver = n => parseFloat((n.match(/gemini-(\d+(\.\d+)?)/) || [0, 0])[1]);
    modelos = (d.models || [])
      .filter(m => (m.supportedGenerationMethods || []).includes('generateContent'))
      .map(m => m.name)
      .filter(n => /gemini.*flash/.test(n) && !/image|tts|live|audio|embed|transcribe|robotics/.test(n))
      .sort((a, b) => ver(b) - ver(a) || /lite/.test(a) - /lite/.test(b) || a.length - b.length);
    if (!modelos.length) throw new Error('Tu clave no muestra ningún modelo Flash disponible.');
    return modelos;
  }

  const espera = ms => new Promise(r => setTimeout(r, ms));

  async function intentar(clave, cuerpo, aviso) {
    if (!modelos.length) await cargarModelos(clave);
    for (let vuelta = 0; vuelta < 3; vuelta++) {
      let limite = 0, ultimo;
      for (const m of modelos.slice(0, 5)) {
        try {
          const d = await pedir(m + ':generateContent', clave, cuerpo);
          const t = (d.candidates?.[0]?.content?.parts || []).filter(p => !p.thought).map(p => p.text || '').join('');
          return JSON.parse(t.slice(t.indexOf('{'), t.lastIndexOf('}') + 1));
        } catch (e) {
          ultimo = e;
          if (/API key|API_KEY/i.test(e.detalle || '') || e.status === 401) throw e;
          if (e.status === 429) limite = Math.max(limite, +((e.detalle || '').match(/"retryDelay":\s*"(\d+)/) || [0, 30])[1]);
        }
      }
      if (!limite) throw ultimo;
      if (limite > 90 || vuelta === 2) throw new Error('Llegaste al límite gratuito. Probá más tarde; tu avance queda guardado.');
      for (let s = limite + 1; s > 0; s--) { aviso(`Límite gratuito: espero ${s} s…`); await espera(1000); }
      aviso('…');
    }
  }

  // Los pedidos salen de a uno para no chocar con el límite por minuto.
  function preguntar(clave, cuerpo, aviso) {
    const p = cola.then(() => intentar(clave, cuerpo, aviso));
    cola = p.catch(() => {});
    return p;
  }
  return { cargarModelos, preguntar };
})();
