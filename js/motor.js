/* Motor: carga del Excel, estado, puntuación, contador, manual, informes, audio. Sin textos: todo sale de contenidos.xlsx */
'use strict';
const $ = s => document.querySelector(s);
const el = (tag, props = {}, hijos = []) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') e.className = v; else if (k === 'text') e.textContent = v;
    else if (k.startsWith('on')) e[k] = v; else e.setAttribute(k, v);
  }
  for (const h of [].concat(hijos)) if (h != null && h !== false) e.append(h);
  return e;
};
const D = {};                 // hojas del Excel
const TXT = {};               // hoja interfaz
const CFG = {};               // hoja config
const T = (id, vars = {}) => (TXT[id] ?? id).replace(/\{(\w+)\}/g, (m, k) => vars[k] ?? m);
const N = k => Number(CFG[k]);
const partir = s => String(s ?? '').split('|').map(x => x.trim());
const barajar = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const si = v => ['si', 'sí', 'x', '1', 'true'].includes(String(v ?? '').trim().toLowerCase());

const E = {   // estado de la partida
  puntos: 0, combo: 0, flags: new Set(), inv: [], eventos: [], informes: [], cap: 0, escena: null,
  resto: 0, segCap: 0, segTotal: 0, pausas: new Set(), jugando: false, pistas: 0, riesgo: 0,
  snap: null, t0escena: 0, verbo: null, item: null, sinTiempo: false, datos: {}
};

/* ---------- carga ---------- */
function leerLibro(buf) {
  const wb = XLSX.read(buf, { type: 'array' });
  for (const n of wb.SheetNames) D[n] = XLSX.utils.sheet_to_json(wb.Sheets[n], { defval: '' });
  for (const r of D.interfaz) TXT[r.id] = String(r.texto);
  for (const r of D.config) CFG[r.clave] = r.valor;
}
async function arrancar() {
  const a = $('#arranque'), p = a.querySelector('p'), lab = a.querySelector('label');
  p.textContent = ARRANQUE.cargando;
  lab.querySelector('span').textContent = ARRANQUE.boton;
  lab.querySelector('input').onchange = async ev => {
    try { leerLibro(await ev.target.files[0].arrayBuffer()); listo(); }
    catch (e) { p.textContent = ARRANQUE.error + e.message; }
  };
  try {
    const r = await fetch('datos/contenidos.xlsx', { cache: 'no-store' });
    if (!r.ok) throw new Error(r.status);
    leerLibro(await r.arrayBuffer()); listo();
  } catch (e) { p.textContent = ARRANQUE.ayuda; lab.hidden = false; }
}
function listo() {
  $('#arranque').hidden = true;
  document.title = CFG.titulo;
  document.querySelectorAll('[data-t]').forEach(e => e.textContent = T(e.dataset.t));
  document.querySelectorAll('[data-ph]').forEach(e => e.placeholder = T(e.dataset.ph));
  pintarSonido(); montarManual(); pantallaInicio();
}

/* ---------- audio chiptune (WebAudio): música por pista, voces, pasos y ambiente ---------- */
const NOTAS = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
const hz = n => { const m = /^([A-G])([#b]?)(-?\d)$/.exec(n); if (!m) return 0; const s = NOTAS[m[1]] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0); return 440 * Math.pow(2, ((+m[3] + 1) * 12 + s - 69) / 12); };
const fichas = x => String(x ?? '').split(/[\s|]+/).filter(Boolean);
const Audio_ = {
  ctx: null, mudo: false, master: null, pend: null, cur: null, ruido: null,
  iniciar() {
    if (this.ctx) { this.ctx.resume(); return; }
    const C = window.AudioContext || window.webkitAudioContext; if (!C) return;
    this.ctx = new C(); this.master = this.ctx.createGain(); this.master.gain.value = this.mudo ? 0 : 1; this.master.connect(this.ctx.destination);
    const n = this.ctx.sampleRate * 2, b = this.ctx.createBuffer(1, n, this.ctx.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; this.ruido = b;
    const a = this.ctx.createBufferSource(); a.buffer = b; a.loop = true;
    const f = this.ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 240;
    const g = this.ctx.createGain(); g.gain.value = .022; a.connect(f).connect(g).connect(this.master); a.start();
    setInterval(() => this.planificar(), 40);
    if (this.pend) { const p = this.pend; this.pend = null; this.pista(p); }
  },
  silenciar(m) { this.mudo = m; if (this.master) this.master.gain.setTargetAtTime(m ? 0 : 1, this.ctx.currentTime, .02); },
  pista(id) {
    if (this.cur && this.cur.id === id) return;
    if (!this.ctx) { this.pend = id; return; }
    const r = (D.musica || []).find(x => x.id === id);
    this.cur = r ? { id, paso: 0, t: this.ctx.currentTime + .1, dur: 60 / Number(r.bpm) / 2, mel: fichas(r.melodia), bajo: fichas(r.bajo), perc: String(r.percusion || '').replace(/\s/g, '').split(''), onda: r.onda || 'square' } : null;
  },
  largo(a, i) { let k = 1; while (a[(i + k) % a.length] === '-' && k < a.length) k++; return k; },
  planificar() {
    const c = this.cur; if (!c || document.hidden) return;
    while (c.t < this.ctx.currentTime + .15) {
      const i = c.paso, m = c.mel[i % c.mel.length], b = c.bajo[i % c.bajo.length], p = c.perc[i % c.perc.length];
      if (m && m !== '.' && m !== '-') this.voz(hz(m), c.t, c.dur * this.largo(c.mel, i) * .95, c.onda, .05);
      if (b && b !== '.' && b !== '-') this.voz(hz(b), c.t, c.dur * this.largo(c.bajo, i) * .9, 'triangle', .11);
      if (p === 'k') this.bombo(c.t); else if (p === 's') this.ruidoT(c.t, .12, 1500, .09); else if (p === 'h') this.ruidoT(c.t, .035, 6500, .035);
      c.paso++; c.t += c.dur;
    }
  },
  voz(f, t, d, tipo, vol) {
    const o = this.ctx.createOscillator(), g = this.ctx.createGain(); o.type = tipo; o.frequency.value = f;
    g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(vol, t + .012); g.gain.exponentialRampToValueAtTime(vol * .45, t + d * .6); g.gain.exponentialRampToValueAtTime(.0001, t + d);
    o.connect(g).connect(this.master); o.start(t); o.stop(t + d + .02);
  },
  bombo(t) {
    const o = this.ctx.createOscillator(), g = this.ctx.createGain(); o.type = 'sine';
    o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(40, t + .12);
    g.gain.setValueAtTime(.22, t); g.gain.exponentialRampToValueAtTime(.001, t + .14); o.connect(g).connect(this.master); o.start(t); o.stop(t + .16);
  },
  ruidoT(t, d, hp, vol) {
    const s = this.ctx.createBufferSource(); s.buffer = this.ruido; const f = this.ctx.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = hp;
    const g = this.ctx.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0005, t + d); s.connect(f).connect(g).connect(this.master); s.start(t, Math.random()); s.stop(t + d + .02);
  },
  tono(f, d, tipo = 'square', vol = .06, cuando = 0) { if (this.ctx) this.voz(f, this.ctx.currentTime + cuando, d, tipo, vol); },
  blip(f) { if (this.ctx) this.voz(f * (.94 + Math.random() * .16), this.ctx.currentTime, .035, 'square', .035); },
  paso() { if (this.ctx) { const t = this.ctx.currentTime; this.ruidoT(t, .05, 500, .07); this.tono(110 + Math.random() * 20, .04, 'triangle', .05); } },
  fx(n) {
    const m = { bien: [523, 659, 784], mal: [220, 165], clic: [440], coger: [392, 587, 784], fin: [392, 523, 659, 784, 1046], descubre: [196, 185, 175, 262, 330, 392] }[n] || [440];
    m.forEach((f, i) => this.tono(f, .14, 'square', .06, i * .09));
  }
};
document.addEventListener('pointerdown', () => Audio_.iniciar(), { once: true });
document.addEventListener('keydown', () => Audio_.iniciar(), { once: true });
function pintarSonido() { $('#b-sonido').textContent = T(Audio_.mudo ? 'btn_sonido_off' : 'btn_sonido_on'); }

/* ---------- puntuación ---------- */
function registrar(o) {   // {ok, pregunta, respuesta, correcta, explicacion, articulo, pagina, puntos, grave}
  let p;
  if (o.ok) {
    E.combo++;
    p = (o.puntos || N('puntos_acierto')) + Math.min(E.combo - 1, N('combo_maximo')) * N('puntos_combo');
  } else {
    E.combo = 0; p = -(Math.abs(o.puntos || 0) || N('penalizacion_fallo'));
    if (o.grave) E.riesgo += N('riesgo_por_error');
  }
  E.puntos = Math.max(0, E.puntos + p);
  E.eventos.push({ ...o, cap: E.cap });
  Audio_.fx(o.ok ? 'bien' : 'mal'); pintarHud();
  return p;
}
function refLegal(o) {
  const partes = [];
  if (o.articulo) partes.push(T('ref_articulo', { a: o.articulo }));
  if (o.pagina !== '' && o.pagina != null) partes.push(T('ref_pagina', { p: o.pagina }));
  return partes.join(' · ');
}

/* ---------- HUD y contador ---------- */
const reloj = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
function pintarHud() {
  $('#hud-cap').textContent = T('hud_capitulo', { n: E.cap });
  const t = $('#hud-tiempo'); t.textContent = reloj(Math.ceil(E.resto)); t.classList.toggle('poco', E.resto < 20);
  $('#hud-puntos').textContent = T('hud_puntos', { n: E.puntos });
  $('#hud-combo').textContent = E.combo > 1 ? T('hud_combo', { n: E.combo }) : '';
  const r = $('#hud-riesgo'); r.hidden = E.cap !== N('capitulo_riesgo');
  r.querySelector('b').textContent = T('hud_riesgo');
  r.querySelector('u').style.width = Math.min(100, E.riesgo) + '%';
}
function pausar(motivo, on) { on ? E.pausas.add(motivo) : E.pausas.delete(motivo); }
let ultimo = performance.now();
setInterval(() => {
  const ahora = performance.now(), dt = Math.min(1, (ahora - ultimo) / 1000); ultimo = ahora;
  if (!E.jugando || E.pausas.size || document.hidden) return;
  E.resto = Math.max(0, E.resto - dt); E.segCap += dt; E.segTotal += dt;
  if (E.resto <= 0 && !E.sinTiempo) { E.sinTiempo = true; aviso(T('tiempo_agotado')); }
  $('#b-pista').classList.toggle('parpadea', (ahora - E.t0escena) / 1000 > N('segundos_parpadeo_pista'));
  pintarHud();
}, 200);

/* ---------- ventanas ---------- */
function modal(titulo, cuerpo, botones) {
  return new Promise(res => {
    const c = $('#caja'); c.textContent = '';
    c.append(el('h3', { text: titulo }));
    for (const x of [].concat(cuerpo)) c.append(typeof x === 'string' ? el('p', { text: x }) : x);
    c.append(el('div', { class: 'fila' }, (botones || [{ t: T('btn_continuar') }]).map(b =>
      el('button', { text: b.t, onclick: () => { $('#capa').hidden = true; res(b.v); } }))));
    $('#capa').hidden = false;
  });
}
const aviso = txt => modal(T('aviso_titulo'), txt);
function feedback(o, pts) {
  return modal(T(o.ok ? 'fb_bien' : 'fb_mal', { p: Math.abs(pts) }), [
    !o.ok && o.correcta ? el('p', {}, [el('b', { text: T('fb_correcta') + ' ' }), o.correcta]) : null,
    o.explicacion ? el('p', { text: o.explicacion }) : null,
    refLegal(o) ? el('p', { class: 'tenue', text: refLegal(o) }) : null].filter(Boolean));
}

/* ---------- manual ---------- */
function montarManual() {
  const nav = $('#pestanas'), art = $('#paginas'), bus = $('#buscador');
  const secciones = [...new Set(D.manual.map(r => r['sección']))];
  let actual = secciones[0];
  const norm = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const pintar = () => {
    art.textContent = ''; nav.textContent = '';
    const q = norm(bus.value.trim());
    for (const s of secciones) nav.append(el('button', { text: s, class: !q && s === actual ? 'activo' : '', onclick: () => { actual = s; bus.value = ''; pintar(); } }));
    const filas = D.manual.filter(r => q ? norm(r['título'] + ' ' + r.contenido + ' ' + r['sección']).includes(q) : r['sección'] === actual);
    if (!filas.length) art.append(el('p', { text: T('manual_sin_resultados') }));
    for (const r of filas) {
      art.append(el('h3', { text: T('manual_pagina', { p: r['página'] }) + ' ' + r['título'] }));
      let tabla = null;
      for (const l of String(r.contenido).split(/\r?\n/)) {
        if (l.includes('|')) {
          if (!tabla) { tabla = el('table'); art.append(tabla); }
          tabla.append(el('tr', {}, partir(l).map(c => el(tabla.children.length ? 'td' : 'th', { text: c }))));
        } else { tabla = null; art.append(el('p', { text: l })); }
      }
    }
  };
  bus.oninput = pintar; pintar();
}
function abrirManual(on) { $('#manual').hidden = !on; pausar('manual', on); }
$('#b-manual').onclick = () => abrirManual(true);
$('#m-cerrar').onclick = () => abrirManual(false);
$('#b-sonido').onclick = () => { Audio_.silenciar(!Audio_.mudo); pintarSonido(); };
$('#b-pausa').onclick = async () => {
  if (!$('#capa').hidden) return;
  pausar('pausa', true);
  const v = await modal(T('pausa_titulo'), T('pausa_texto'), [{ t: T('btn_seguir') }, { t: T('btn_salir'), v: 1 }]);
  pausar('pausa', false);
  if (v) location.reload();
};
$('#b-pista').onclick = async () => {
  if (!E.escena || !$('#capa').hidden) return;
  E.pistas++; E.puntos = Math.max(0, E.puntos - N('penalizacion_pista')); E.t0escena = performance.now();
  pintarHud();
  pausar('pista', true);
  await modal(T('pista_titulo', { p: N('penalizacion_pista') }), E.escena.pista);
  pausar('pista', false);
};

/* ---------- pantallas ---------- */
function modo(m, fondo) {
  $('#app').classList.toggle('aventura', m === 'aventura');
  $('#escenario').hidden = m !== 'aventura'; $('#barra').hidden = m !== 'aventura';
  $('#panel').hidden = m === 'aventura'; $('#opciones').hidden = true; $('#flotante').hidden = true; $('#voz').hidden = true;
  $('#panel').textContent = ''; $('#panel').scrollTop = 0;
  $('#panel').style.backgroundImage = fondo ? `linear-gradient(#0b0714b0,#0b0714b0),url("${rutaFondo(fondo)}")` : '';
  if (m === 'aventura') ajustarEscenario();
  return $('#panel');
}
function rutaFondo(id) { return (D.fondos.find(f => f.id === id) || {}).archivo_imagen || id; }
function ajustarEscenario() {
  const c = $('#centro'), e = $('#escenario');
  const k = Math.min(c.clientWidth / 320, c.clientHeight / 180);
  e.style.width = 320 * k + 'px'; e.style.height = 180 * k + 'px';
}
new ResizeObserver(ajustarEscenario).observe($('#centro'));

async function pantallaInicio() {
  E.jugando = false; $('#hud').hidden = true; $('#objetivo').hidden = true; Audio_.pista('menu');
  const p = modo('panel', 'inicio');
  const rank = el('div', { class: 'tarjeta' });
  p.append(el('div', { class: 'inicio' }, [
    el('div', { class: 'tarjeta titulo-juego' }, [
      el('img', { class: 'ilustracion', src: rutaFondo('inicio'), alt: '' }),
      el('h1', { text: CFG.titulo }), el('p', { text: T('inicio_subtitulo') }),
      el('div', { class: 'fila', style: 'justify-content:center' }, [
        el('button', { id: 'b-jugar', class: 'activo', text: T('btn_jugar'), onclick: nuevaPartida }),
        el('button', { text: T('btn_manual'), onclick: () => abrirManual(true) }),
        el('button', { text: T('btn_ajustes'), onclick: ajustes })])]),
    rank]));
  Ranking.pintar(rank);
}
async function ajustes() {
  const campo = el('input', { type: 'url', value: Ranking.guardada() });
  const v = await modal(T('ajustes_titulo'), [el('label', {}, [T('ajustes_enlace'), campo]), el('p', { class: 'tenue', text: T('ajustes_ayuda') })],
    [{ t: T('btn_guardar'), v: 1 }, { t: T('btn_cancelar') }]);
  if (v) { Ranking.guardar(campo.value.trim()); pantallaInicio(); }
}
function nuevaPartida() {
  Audio_.iniciar();
  Object.assign(E, { puntos: 0, combo: 0, flags: new Set(), inv: [], eventos: [], informes: [], cap: 0, segTotal: 0, pistas: 0, riesgo: 0, datos: {}, enviado: false });
  $('#hud').hidden = false;
  irA(CFG.escena_inicial);
}
function empezarCapitulo(n) {
  E.cap = n; E.resto = E.segCap = 0; E.combo = 0; E.sinTiempo = false;
  E.resto = N('segundos_capitulo_' + n);
  if (n === N('capitulo_riesgo')) E.riesgo = 0;
  E.snap = { puntos: E.puntos, flags: [...E.flags], inv: [...E.inv], eventos: E.eventos.length, pistas: E.pistas, datos: JSON.stringify(E.datos) };
}
function repetirCapitulo() {
  const s = E.snap, n = E.cap;
  Object.assign(E, { puntos: s.puntos, flags: new Set(s.flags), inv: [...s.inv], pistas: s.pistas, datos: JSON.parse(s.datos) });
  E.eventos.length = s.eventos;
  E.cap = 0;
  irA(D.escenas.find(e => Number(e['capítulo']) === n).id);
}

/* ---------- informes ---------- */
function cerrarCapitulo() {
  E.jugando = false;
  const ev = E.eventos.filter(e => e.cap === E.cap), ok = ev.filter(e => e.ok).length;
  const bonus = Math.round(E.resto * N('puntos_por_segundo_sobrante'));
  E.puntos += bonus;
  const pct = ev.length ? 100 * ok / ev.length : 100;
  const inf = {
    cap: E.cap, titulo: T('capitulo_' + E.cap), tiempo: E.segCap, bonus,
    puntos: E.puntos - E.snap.puntos, pistas: E.pistas - E.snap.pistas, aciertos: ok,
    estrellas: pct >= N('porcentaje_3_estrellas') ? 3 : pct >= N('porcentaje_2_estrellas') ? 2 : 1,
    fallos: ev.filter(e => !e.ok)
  };
  Audio_.fx('fin');
  return inf;
}
function nodoInforme(inf) {
  return el('div', { class: 'tarjeta' }, [
    el('h2', { text: T('informe_titulo', { n: inf.cap }) + ' ' + inf.titulo }),
    el('div', { class: 'estrellas', text: T('estrella_llena').repeat(inf.estrellas) + T('estrella_vacia').repeat(3 - inf.estrellas) }),
    el('table', {}, [
      [T('informe_tiempo'), reloj(inf.tiempo)], [T('informe_puntos'), inf.puntos], [T('informe_bonus'), inf.bonus],
      [T('informe_aciertos'), inf.aciertos], [T('informe_fallos'), inf.fallos.length], [T('informe_pistas'), inf.pistas]
    ].map(f => el('tr', {}, [el('th', { text: f[0] }), el('td', { text: f[1] })]))),
    el('h3', { text: T(inf.fallos.length ? 'informe_lista_fallos' : 'informe_sin_fallos') }),
    ...inf.fallos.map(f => el('div', { class: 'fallo' }, [
      el('b', { text: f.pregunta }),
      el('p', { class: 'rojo', text: T('informe_respondiste') + ' ' + f.respuesta }),
      el('p', { class: 'verde', text: T('informe_era') + ' ' + f.correcta }),
      el('p', { text: T('informe_porque') + ' ' + f.explicacion }),
      el('p', { class: 'tenue', text: refLegal(f) })]))]);
}
function descargar(infs) {
  const cont = el('div', {}, infs.map(nodoInforme));
  const css = 'body{font-family:sans-serif;max-width:800px;margin:20px auto;color:#111}table{border-collapse:collapse}th,td{border:1px solid #999;padding:4px 8px;text-align:left}.fallo{border-left:4px solid #c00;padding:2px 10px;margin:12px 0;break-inside:avoid}.estrellas{font-size:28px}';
  const html = '<!DOCTYPE html><meta charset="utf-8"><title>' + T('informe_archivo') + '</title><style>' + css + '</style>' + cont.innerHTML;
  const a = el('a', { href: URL.createObjectURL(new Blob([html], { type: 'text/html' })), download: T('informe_archivo') + '.html' });
  a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
function imprimir(infs) {
  const f = el('iframe', { style: 'position:fixed;width:0;height:0;border:0' });
  const cont = el('div', {}, infs.map(nodoInforme));
  f.srcdoc = '<!DOCTYPE html><meta charset="utf-8"><style>body{font-family:sans-serif;color:#111}table{border-collapse:collapse}th,td{border:1px solid #999;padding:4px 8px;text-align:left}.fallo{border-left:4px solid #c00;padding:2px 10px;margin:12px 0;break-inside:avoid}</style>' + cont.innerHTML;
  f.onload = () => { f.contentWindow.focus(); f.contentWindow.print(); setTimeout(() => f.remove(), 60000); };
  document.body.append(f);
}
function mostrarInforme(siguiente) {
  const inf = cerrarCapitulo();
  E.informes = E.informes.filter(i => i.cap !== inf.cap).concat(inf);
  E.escena = null; $('#objetivo').hidden = true;
  const p = modo('panel'); pintarHud();
  p.append(nodoInforme(inf), el('div', { class: 'tarjeta fila' }, [
    el('button', { text: T('btn_descargar'), onclick: () => descargar([inf]) }),
    el('button', { text: T('btn_imprimir'), onclick: () => imprimir([inf]) }),
    el('button', { id: 'b-sig-cap', class: 'activo', text: T(siguiente ? 'btn_siguiente_capitulo' : 'btn_ver_creditos'), onclick: () => siguiente ? irA(siguiente) : creditos() })]));
}
function finalGanado() {
  return D.finales.filter(f => f.puntos_minimos !== '').sort((a, b) => b.puntos_minimos - a.puntos_minimos).find(f => E.puntos >= f.puntos_minimos) || D.finales[D.finales.length - 1];
}
function creditos() {
  $('#hud').hidden = true; Audio_.pista('menu');
  const p = modo('panel');
  const ev = E.eventos, ok = ev.filter(e => e.ok).length, fallos = ev.length - ok;
  const alias = el('input', { type: 'text', maxlength: '20', id: 'alias' }), grupo = el('input', { type: 'text', maxlength: '20', id: 'grupo' });
  const estado = el('p', { id: 'estado-envio' });
  const enviar = el('button', { id: 'b-enviar', class: 'activo', text: T('btn_enviar_ranking'), onclick: async () => {
    if (!alias.value.trim()) { estado.textContent = T('ranking_falta_alias'); return; }
    enviar.disabled = true; estado.textContent = T('ranking_enviando');
    estado.textContent = T(await Ranking.enviar({ alias: alias.value.trim(), grupo: grupo.value.trim(), puntos: E.puntos, segundos: Math.round(E.segTotal), fallos }));
  } });
  const infs = E.informes.slice().sort((a, b) => a.cap - b.cap);
  const fin = finalGanado();
  p.append(el('div', { class: 'tarjeta', id: 'final', 'data-final': fin.id }, [el('img', { class: 'ilustracion', src: fin.archivo_imagen, alt: '' }), el('h2', { text: fin['título'] }), el('p', { text: fin.texto })]));
  p.append(
    el('div', { class: 'tarjeta' }, [el('h1', { text: T('creditos_titulo') }), el('p', { text: T('creditos_texto') }),
      el('table', {}, [[T('informe_puntos'), E.puntos], [T('informe_tiempo'), reloj(E.segTotal)], [T('informe_aciertos'), ok], [T('informe_fallos'), fallos], [T('informe_pistas'), E.pistas]]
        .map(f => el('tr', {}, [el('th', { text: f[0] }), el('td', { text: f[1] })])))]),
    el('div', { class: 'tarjeta' }, [el('h2', { text: T('ranking_envio_titulo') }), el('p', { class: 'tenue', text: T('ranking_privacidad') }),
      el('div', { class: 'fila' }, [el('label', {}, [T('ranking_alias') + ' ', alias]), el('label', {}, [T('ranking_grupo') + ' ', grupo]), enviar]), estado]),
    el('div', { class: 'tarjeta' }, [el('h2', { text: T('informe_global') }),
      el('table', {}, [el('tr', {}, ['informe_col_capitulo', 'informe_tiempo', 'informe_puntos', 'informe_col_estrellas', 'informe_fallos'].map(k => el('th', { text: T(k) }))),
        ...infs.map(i => el('tr', {}, [i.cap + '. ' + i.titulo, reloj(i.tiempo), i.puntos, T('estrella_llena').repeat(i.estrellas), i.fallos.length].map(v => el('td', { text: v }))))]),
      el('div', { class: 'fila', style: 'margin-top:10px' }, [
        el('button', { text: T('btn_descargar'), onclick: () => descargar(infs) }),
        el('button', { text: T('btn_imprimir'), onclick: () => imprimir(infs) }),
        el('button', { text: T('btn_inicio'), onclick: pantallaInicio })])]),
    ...infs.map(nodoInforme));
}
window.addEventListener('load', arrancar);
