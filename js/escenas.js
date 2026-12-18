/* Controlador de escenas y aventura point & click con movimiento libre */
'use strict';
const VERBOS = ['mirar', 'hablar', 'coger', 'usar', 'dar'];
let actores = {}, posiciones = {}, ocupado = false, caminando = false, marcha = 0, posF = { x: 160, y: 150 }, mira = 1;
const teclas = new Set();

function cumple(cond) {
  return String(cond ?? '').split('&').map(c => c.trim()).filter(Boolean)
    .every(c => c.startsWith('!') ? !E.flags.has(c.slice(1)) : E.flags.has(c));
}
function aplicar(efecto) {
  for (const f of partir(efecto).filter(Boolean)) {
    if (f.startsWith('+item:')) { const i = f.slice(6); if (!E.inv.includes(i)) E.inv.push(i); Audio_.fx('coger'); }
    else if (f.startsWith('-item:')) E.inv = E.inv.filter(x => x !== f.slice(6));
    else if (f === 'manual') abrirManual(true);
    else if (f.startsWith('+')) E.flags.add(f.slice(1));
  }
}

async function irA(id) {
  const esc = D.escenas.find(e => e.id === id);
  const cap = esc ? Number(esc['capítulo']) : null;
  if (E.cap && (!esc || cap !== E.cap)) { marcha++; caminando = false; mostrarInforme(esc ? id : null); E.cap = 0; return; }
  if (!esc) { creditos(); return; }
  if (cap !== E.cap) empezarCapitulo(cap);
  marcha++; caminando = false; ocupado = false;
  E.escena = esc; E.t0escena = performance.now(); E.jugando = true; E.verbo = 'mirar'; E.item = null;
  Audio_.pista(esc.musica || 'c' + cap);
  $('#hud').hidden = false;
  const o = $('#objetivo'); o.hidden = !esc.objetivo; o.textContent = esc.objetivo;
  pintarHud();
  if (esc.tipo === 'aventura') {
    modo('aventura'); montarAventura(esc);
    if (esc.intro && !E.flags.has('intro:' + id)) { E.flags.add('intro:' + id); await dialogo(esc.intro); comprobarMeta(); }
  } else {
    const p = modo('panel', esc.fondo);
    if (esc.intro && !E.flags.has('intro:' + id)) { E.flags.add('intro:' + id); dialogo(esc.intro); }
    await MINI[esc.tipo](p, esc);
    if (E.escena === esc) irA(esc.siguiente);
  }
}

/* ---------- geometría del suelo ---------- */
function limites() {
  const s = String(E.escena.suelo || '').split(',').map(Number);
  return { x0: N('suelo_x_min'), x1: N('suelo_x_max'), y0: s[0] || N('suelo_y_min'), y1: s[1] || N('suelo_y_max') };
}
const escala = y => { const l = limites(); return .8 + .2 * Math.max(0, Math.min(1, (y - l.y0) / ((l.y1 - l.y0) || 1))); };
function situar(b, p) {
  b.style.left = p.x / 3.2 + '%'; b.style.top = p.y / 1.8 + '%';
  b.style.width = p.w * (p.esP ? escala(p.y) : 1) / 3.2 + '%'; b.style.zIndex = Math.round(p.y);
}

function colocados(s) {
  return partir(s).filter(Boolean).map(t => {
    const [izq, cond] = t.split('?'), [id, pos] = izq.split('@'), [x, y, w] = pos.split(',').map(Number);
    return { id, x, y, w, cond };
  });
}
function montarAventura(esc) {
  $('#fondo').src = rutaFondo(esc.fondo);
  const f = colocados(esc['personajes en pantalla']).find(a => a.id === 'folipe');
  if (f) posF = { x: f.x, y: f.y };
  mira = 1; $('#ayuda').textContent = T('ayuda_movimiento');
  pintarActores(); pintarBarra();
}
function pintarActores() {
  const esc = E.escena, c = $('#actores'); c.textContent = ''; actores = {}; posiciones = {};
  const poner = (a, hoja, ancho) => {
    if (a.cond && !cumple(a.cond)) return;
    const d = D[hoja].find(r => r.id === a.id), esP = hoja === 'personajes';
    const p = { x: a.x, y: a.y, w: a.w || ancho, esP };
    if (a.id === 'folipe') { p.x = posF.x; p.y = posF.y; }
    const b = el('button', { class: 'actor', 'data-id': a.id, 'aria-label': d.nombre }, el('img', { src: d.archivo_imagen, alt: '' }));
    situar(b, p); if (a.id === 'folipe') b.style.setProperty('--s', mira);
    b.onclick = ev => { ev.stopPropagation(); if (a.id !== 'folipe') actuar(a.id, d.nombre); else frase(d.nombre); };
    b.onpointerenter = () => frase(d.nombre);
    b.onpointerleave = () => frase();
    c.append(b); actores[a.id] = b; posiciones[a.id] = p;
  };
  colocados(esc.objetos).forEach(a => poner(a, 'objetos', 26));
  colocados(esc['personajes en pantalla']).forEach(a => poner(a, 'personajes', 34));
}
function frase(nombre) {
  let s = T('verbo_' + E.verbo);
  if (E.item) s = T('frase_con_objeto', { verbo: s, objeto: D.objetos.find(o => o.id === E.item).nombre });
  $('#frase').textContent = nombre ? s + ' ' + nombre : s;
}
function pintarBarra() {
  const v = $('#verbos'); v.textContent = '';
  for (const k of VERBOS) v.append(el('button', { 'data-verbo': k, text: T('verbo_' + k), class: k === E.verbo ? 'activo' : '', onclick: () => { E.verbo = k; E.item = null; pintarBarra(); } }));
  const i = $('#inventario'); i.textContent = '';
  for (const id of E.inv) {
    const o = D.objetos.find(x => x.id === id);
    i.append(el('button', { 'data-item': id, class: E.item === id ? 'activo' : '', onclick: () => {
      if (E.verbo === 'usar' || E.verbo === 'dar') { E.item = id; pintarBarra(); }
      else actuar(id, o.nombre);
    } }, [el('img', { src: o.archivo_imagen, alt: '' }), o.nombre]));
  }
  frase();
}

/* ---------- andar ---------- */
function mover(b, dx, dy) { // aplica un desplazamiento a Folipe respetando el suelo
  const l = limites();
  if (Math.abs(dx) > .01) mira = dx > 0 ? 1 : -1;
  posF.x = Math.max(l.x0, Math.min(l.x1, posF.x + dx)); posF.y = Math.max(l.y0, Math.min(l.y1, posF.y + dy));
  const p = posiciones.folipe; p.x = posF.x; p.y = posF.y; situar(b, p); b.style.setProperty('--s', mira);
}
function caminar(x, y) {
  const f = actores.folipe; if (!f) return Promise.resolve(true);
  const l = limites(); x = Math.max(l.x0, Math.min(l.x1, x)); y = Math.max(l.y0, Math.min(l.y1, y));
  const t = ++marcha; caminando = true;
  return new Promise(res => {
    let ult = performance.now(), recorrido = 0;
    const tick = ahora => {
      if (t !== marcha) { f.classList.remove('anda'); return res(false); }
      const dt = Math.max(0, Math.min(.05, (ahora - ult) / 1000)); ult = ahora;
      const v = N('velocidad_andar') * (window.__turbo ? 60 : 1);
      const dx = x - posF.x, dy = (y - posF.y) * 1.7, d = Math.hypot(dx, dy), paso = v * dt;
      f.classList.add('anda');
      if (d <= paso) { mover(f, dx, y - posF.y); caminando = false; f.classList.remove('anda'); return res(true); }
      mover(f, dx / d * paso, dy / d * paso / 1.7);
      recorrido += paso; if (recorrido > 13) { recorrido = 0; Audio_.paso(); }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
}
function bucleTeclas(ahora) {
  const f = actores.folipe;
  if (f && E.escena && E.escena.tipo === 'aventura' && teclas.size && !ocupado && $('#capa').hidden && $('#manual').hidden) {
    const dx = (teclas.has('der') ? 1 : 0) - (teclas.has('izq') ? 1 : 0), dy = (teclas.has('abj') ? 1 : 0) - (teclas.has('arr') ? 1 : 0);
    if (dx || dy) {
      marcha++; caminando = false;
      const dt = Math.max(0, Math.min(.05, (ahora - (bucleTeclas.u || ahora)) / 1000)), v = N('velocidad_andar') * dt;
      mover(f, dx * v, dy * v * .6); f.classList.add('anda');
      bucleTeclas.pasos = (bucleTeclas.pasos || 0) + v; if (bucleTeclas.pasos > 13) { bucleTeclas.pasos = 0; Audio_.paso(); }
    }
  } else if (f && !caminando) f.classList.remove('anda');
  bucleTeclas.u = ahora; requestAnimationFrame(bucleTeclas);
}
requestAnimationFrame(bucleTeclas);
const MAPA = { ArrowLeft: 'izq', a: 'izq', ArrowRight: 'der', d: 'der', ArrowUp: 'arr', w: 'arr', ArrowDown: 'abj', s: 'abj' };
document.addEventListener('keydown', e => { if (e.target.closest('input')) return; const k = MAPA[e.key]; if (k) { teclas.add(k); e.preventDefault(); } });
document.addEventListener('keyup', e => { const k = MAPA[e.key]; if (k) teclas.delete(k); });
$('#escenario').addEventListener('click', ev => {   // clic en el suelo = andar hasta allí
  if (ocupado || !E.escena || E.escena.tipo !== 'aventura' || !actores.folipe) return;
  const r = $('#escenario').getBoundingClientRect();
  caminar((ev.clientX - r.left) / r.width * 320, (ev.clientY - r.top) / r.height * 180);
});

/* ---------- acciones ---------- */
function buscarInteraccion(objetivo, verbo) {
  return D.interacciones.find(r => r.escena === E.escena.id && r.objetivo === objetivo && r.verbo === verbo && cumple(r['condición']));
}
async function actuar(id) {
  if (ocupado) return;
  const verbo = E.verbo, item = E.item, clave = item ? verbo + ':' + item : verbo;
  E.item = null; pintarBarra();
  const a = posiciones[id], f = actores.folipe;
  if (f && a) {
    const lado = posF.x < a.x ? -1 : 1;
    const ok = await caminar(a.x + lado * (a.esP ? 26 : 14), a.esP ? a.y : a.y + 8);
    if (!ok) return;
    mira = -lado; f.style.setProperty('--s', mira);
  }
  Audio_.fx('clic');
  const r = buscarInteraccion(id, clave);
  if (r) await dialogo(r.dialogo);
  else {
    const bromas = partir(T('defecto_' + verbo));
    await decir('folipe', bromas[Math.random() * bromas.length | 0]);
  }
  comprobarMeta();
}
async function comprobarMeta() {
  const esc = E.escena;
  if (!esc || esc.tipo !== 'aventura') return;
  pintarActores(); pintarBarra();
  if (esc.meta && cumple(esc.meta) && !E.flags.has('meta:' + esc.id)) {
    E.flags.add('meta:' + esc.id);
    if (esc.al_terminar) await dialogo(esc.al_terminar);
    irA(esc.siguiente);
  }
}

/* ---------- diálogos: se cierran solos; un clic acelera ---------- */
function decir(quien, texto) {
  return new Promise(res => {
    texto = String(texto ?? ''); if (!texto) return res();
    const p = D.personajes.find(x => x.id === quien) || {}, enEscena = !$('#escenario').hidden;
    const f = enEscena ? $('#flotante') : $('#voz'); (enEscena ? $('#voz') : $('#flotante')).hidden = true;
    const pos = enEscena ? posiciones[quien] : null;
    f.textContent = ''; f.className = p.estilo || ''; f.style.color = p.color || '#fff';
    f.style.left = '50%'; f.style.top = '4%'; f.style.bottom = 'auto';
    if (pos) {
      const cabeza = pos.y - pos.w * escala(pos.y) * 108 / 64;
      f.style.left = Math.max(32, Math.min(68, pos.x / 3.2)) + '%';
      if (cabeza > 60) { f.style.top = 'auto'; f.style.bottom = (180 - cabeza + 3) / 1.8 + '%'; }
    }
    const cuerpo = el('span');
    if (!pos && p.nombre) f.append(el('small', { text: p.nombre }));
    f.append(cuerpo); f.hidden = false; ocupado = true; pausar('dialogo', true);
    let i = 0, fin = false, cerrado = false, timer = null, tic = null;
    const cerrar = () => { if (cerrado) return; cerrado = true; clearTimeout(timer); clearInterval(tic); f.hidden = true; f.onclick = null; ocupado = false; pausar('dialogo', false); res(); };
    const terminar = (extra) => { fin = true; clearInterval(tic); cuerpo.textContent = texto; timer = setTimeout(cerrar, extra); };
    if (window.__turbo) { terminar(20); return; }
    const voz = Number(p.voz) || 200;
    tic = setInterval(() => {
      i++; cuerpo.textContent = texto.slice(0, i);
      if (i % 2 === 0 && texto[i - 1] !== ' ') Audio_.blip(voz);
      if (i >= texto.length) terminar(N('ms_lectura_base') + texto.length * N('ms_lectura_letra'));
    }, N('ms_por_letra'));
    f.onclick = () => { if (!fin) { terminar(500); } else cerrar(); };
  });
}
function elegir(opciones) {
  return new Promise(res => {
    const o = $('#opciones'); o.textContent = ''; o.hidden = false; ocupado = true;
    barajar(opciones.map((t, i) => [t, i])).forEach(([t, i]) =>
      o.append(el('button', { text: t, 'data-i': i, onclick: () => { o.hidden = true; ocupado = false; res(i); } })));
  });
}
async function dialogo(id) {
  while (id) {
    const n = D.dialogos.find(r => r.id === id && cumple(r['condición']));
    if (!n) return;
    if (n.texto) await decir(n.personaje, n.texto);
    aplicar(n.efecto);
    if (!n.opciones) { id = n.destino; continue; }
    const ops = partir(n.opciones), dest = partir(n.destino), pts = partir(n.puntos).map(Number);
    const i = await elegir(ops);
    if (pts[i]) {
      const ok = pts[i] > 0, buena = pts.findIndex(x => x > 0);
      const o = { ok, pregunta: n.texto, respuesta: ops[i], correcta: ops[buena], explicacion: n['explicación'], articulo: n['artículo'], pagina: n['página'], puntos: pts[i] };
      const p = registrar(o);
      ocupado = true; pausar('feedback', !ok);
      await feedback(ok ? o : { ...o, correcta: '' }, p);
      pausar('feedback', false); ocupado = false;
    }
    id = dest[i];
  }
}
