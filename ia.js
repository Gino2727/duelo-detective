// Conexión con Gemini. La clave vive solo en el navegador del jugador.
const IA = (() => {
  const BASE = 'https://generativelanguage.googleapis.com/v1beta/';
  let modelos = [], cola = Promise.resolve();

  async function pedir(ruta, clave, cuerpo) {
    // Sin tiempo límite, un modelo que no responde deja el chat trabado.
    const corte = new AbortController(), alarma = setTimeout(() => corte.abort(), 25000);
    let r, d;
    try {
      r = await fetch(BASE + ruta, {
        method: cuerpo ? 'POST' : 'GET',
        headers: { 'x-goog-api-key': clave, 'Content-Type': 'application/json' },
        body: cuerpo ? JSON.stringify(cuerpo) : undefined,
        signal: corte.signal
      });
      d = await r.json().catch(() => ({}));
    } catch (e) {
      throw new Error(corte.signal.aborted ? 'Gemini no respondió en 25 segundos.' : 'No pude conectar con Gemini: ' + e.message);
    } finally { clearTimeout(alarma); }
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
      .sort((a, b) => /preview|exp/.test(a) - /preview|exp/.test(b) || ver(b) - ver(a) || /lite/.test(a) - /lite/.test(b) || a.length - b.length);
    if (!modelos.length) throw new Error('Tu clave no muestra ningún modelo Flash disponible.');
    return modelos;
  }

  const espera = ms => new Promise(r => setTimeout(r, ms));

  async function intentar(clave, cuerpo, aviso) {
    if (!modelos.length) await cargarModelos(clave);
    for (let vuelta = 0; vuelta < 3; vuelta++) {
      let limite = 0, ultimo;
      for (const [i, m] of modelos.slice(0, 6).entries()) {
        aviso(i ? `No respondió, pruebo otro modelo (${i + 1})…` : 'Está pensando…');
        try {
          const d = await pedir(m + ':generateContent', clave, cuerpo);
          const t = (d.candidates?.[0]?.content?.parts || []).filter(p => !p.thought).map(p => p.text || '').join('');
          const json = JSON.parse(t.slice(t.indexOf('{'), t.lastIndexOf('}') + 1));
          modelos = [m, ...modelos.filter(x => x !== m)]; // el que anduvo va primero
          return json;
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
  // Prueba cada modelo con un pedido mínimo y cuenta qué pasó.
  async function diagnosticar(clave, informar) {
    const lista = await cargarModelos(clave);
    for (const m of lista.slice(0, 6)) {
      const inicio = Date.now(), nombre = m.replace('models/', '');
      try {
        await pedir(m + ':generateContent', clave, { contents: [{ role: 'user', parts: [{ text: 'Respondé: ok' }] }] });
        informar(`✅ ${nombre} (${Math.round((Date.now() - inicio) / 1000)} s)`);
      } catch (e) { informar(`❌ ${nombre}: ${e.status || ''} ${e.message.slice(0, 140)}`); }
    }
    informar('Listo.');
  }
  return { cargarModelos, preguntar, diagnosticar };
})();
