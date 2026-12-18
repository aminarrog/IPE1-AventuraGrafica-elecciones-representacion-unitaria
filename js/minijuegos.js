/* Minijuegos. Cada uno recibe (panel, escena) y devuelve una promesa que se resuelve al terminar. */
'use strict';
const MINI = {};
const esperarBoton = (cont, texto, id = 'b-seguir') => new Promise(res =>
  cont.append(el('div', { class: 'fila', style: 'justify-content:center' }, el('button', { id, class: 'activo', text: texto, onclick: res }))));
const cabecera = (esc, extra) => el('div', { class: 'tarjeta' }, [el('h2', { text: T('mini_' + esc.tipo + '_titulo') }), extra || null]);

/* Arrastrar con ratón o dedo; también vale tocar ficha y luego tocar destino */
function hacerArrastrable(ficha, sel) {
  ficha.addEventListener('pointerdown', ev => {
    if (ev.target.closest('button') || ficha.dataset.bloqueada) return;
    ev.stopPropagation();
    const x0 = ev.clientX, y0 = ev.clientY; let movido = false;
    ficha.setPointerCapture(ev.pointerId);
    const mover = e => { if (Math.hypot(e.clientX - x0, e.clientY - y0) > 8) { movido = true; ficha.classList.add('arrastra'); }
      const p = $('#panel'); if (movido) { if (e.clientY > innerHeight - 50) p.scrollTop += 12; if (e.clientY < 90) p.scrollTop -= 12; } };
    const soltar = e => {
      ficha.removeEventListener('pointermove', mover); ficha.removeEventListener('pointerup', soltar); ficha.removeEventListener('pointercancel', soltar);
      ficha.classList.remove('arrastra');
      if (e.type === 'pointercancel') return;
      if (movido) {
        const d = document.elementFromPoint(e.clientX, e.clientY)?.closest(sel.zona);
        if (d) sel.soltar(ficha, d);
      } else sel.tocar(ficha);
    };
    ficha.addEventListener('pointermove', mover); ficha.addEventListener('pointerup', soltar); ficha.addEventListener('pointercancel', soltar);
  });
}
function zonaArrastre(raiz, zonaSel) {
  let elegida = null;
  const poner = (f, z) => { (z.querySelector('.cartas') || z).append(f); f.classList.remove('sel', 'mal'); elegida = null; Audio_.fx('clic'); };
  raiz.addEventListener('click', ev => {
    const z = ev.target.closest(zonaSel);
    if (elegida && z && !ev.target.closest('.ficha')) poner(elegida, z);
  });
  return f => hacerArrastrable(f, { zona: zonaSel, soltar: poner, tocar: x => {
    if (elegida) elegida.classList.remove('sel');
    elegida = elegida === x ? null : x; if (elegida) x.classList.add('sel');
  } });
}

/* --- censo: clasificar 12 fichas en 3 cubos --- */
MINI.clasificar = async (p, esc) => {
  const cubos = ['ambos', 'vota', 'ninguno'];
  const raiz = el('div', { class: 'tarjeta' });
  const mazo = el('div', { class: 'cubo' }, [el('h4', { text: T('censo_mazo') }), el('div', { class: 'cartas' })]);
  mazo.dataset.cubo = '';
  raiz.append(mazo, el('div', { class: 'cubos' }, cubos.map(c => el('div', { class: 'cubo', 'data-cubo': c }, [el('h4', { text: T('censo_' + c) }), el('div', { class: 'cartas' })]))));
  p.append(cabecera(esc, el('p', { text: T('censo_instrucciones') })), raiz);
  const activar = zonaArrastre(raiz, '.cubo');
  barajar(D.censo).forEach(t => {
    const f = el('div', { class: 'ficha', 'data-nombre': t.nombre }, [el('b', { text: t.nombre }),
      el('span', { text: T('censo_ficha', { edad: t.edad, meses: t['antigüedad en meses'], colegio: t.colegio }) }), el('br'),
      el('button', { text: T('verbo_mirar'), onclick: async () => {
        const quitar = t['bigote_quitado'];
        const v = await modal(t.nombre, [t.detalle, t.interesado], quitar ? [{ t: T('btn_tirar_bigote'), v: 1 }, { t: T('btn_cerrar') }] : [{ t: T('btn_cerrar') }]);
        if (v && quitar) {
          Audio_.fx('descubre');
          await modal(T('censo_bigote_titulo'), [quitar]);
          if (t.revela) { E.flags.add('descubierto_cunado'); await decir('folipe', T('censo_ley_nietos')); }
        }
      } })]);
    activar(f); mazo.querySelector('.cartas').append(f);
  });
  for (;;) {
    await esperarBoton(raiz, T('btn_comprobar'), 'b-comprobar');
    raiz.lastElementChild.remove();
    if (mazo.querySelector('.ficha')) { await aviso(T('censo_faltan')); continue; }
    break;
  }
  const malas = [];
  for (const f of raiz.querySelectorAll('.ficha')) {
    const t = D.censo.find(x => x.nombre === f.dataset.nombre), puesto = f.closest('.cubo').dataset.cubo;
    const o = { ok: puesto === t.respuesta_correcta, pregunta: T('censo_pregunta', { nombre: t.nombre, edad: t.edad, meses: t['antigüedad en meses'] }),
      respuesta: T('censo_' + puesto), correcta: T('censo_' + t.respuesta_correcta), explicacion: t['explicación'], articulo: t['artículo'], pagina: t['página'] };
    registrar(o);
    if (!o.ok) malas.push(o);
    f.dataset.bloqueada = 1; f.classList.add(o.ok ? 'ok' : 'mal');
  }
  pausar('feedback', true);
  await modal(T(malas.length ? 'censo_con_fallos' : 'censo_perfecto', { n: malas.length }),
    malas.map(o => el('div', { class: 'fallo' }, [el('b', { text: o.pregunta }), el('p', { text: T('fb_correcta') + ' ' + o.correcta }), el('p', { text: o.explicacion }), el('p', { class: 'tenue', text: refLegal(o) })])));
  pausar('feedback', false);
};

/* --- retos: preguntas de opción o numéricas --- */
MINI.retos = async (p, esc) => {
  for (const id of partir(esc.datos)) {
    const r = D.retos.find(x => x.id === id);
    p.textContent = ''; p.scrollTop = 0;
    const per = D.personajes.find(x => x.id === r.personaje);
    const t = el('div', { class: 'tarjeta', 'data-reto': id }, [
      per ? el('div', { class: 'fila' }, [el('img', { src: per.archivo_imagen, alt: '', style: 'width:56px;image-rendering:pixelated' }), el('b', { text: per.nombre, style: 'color:' + per.color })]) : null,
      el('h3', { text: r.enunciado })]);
    p.append(t);
    const resp = await new Promise(res => {
      if (r.tipo === 'numero') {
        const i = el('input', { type: 'number', inputmode: 'numeric', min: '0' });
        const enviar = () => i.value !== '' && res(String(Number(i.value)));
        i.onkeydown = e => { if (e.key === 'Enter') enviar(); };
        t.append(el('div', { class: 'fila' }, [i, el('button', { class: 'activo', text: T('btn_responder'), onclick: enviar })]));
      } else t.append(el('div', { class: 'lista-btn' }, barajar(partir(r.opciones)).map(o => el('button', { text: o, onclick: () => res(o) }))));
    });
    const o = { ok: resp === String(r.correcta).trim(), pregunta: r.enunciado, respuesta: resp, correcta: String(r.correcta), explicacion: r['explicación'], articulo: r['artículo'], pagina: r['página'] };
    const pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
  }
};

/* --- listas cerradas por colegio (con retos previos) --- */
MINI.lista = async (p, esc) => {
  await MINI.retos(p, esc);
  for (const col of D.colegios) {
    p.textContent = ''; p.scrollTop = 0;
    const puestos = Number(col.puestos), elegidos = new Set();
    const cont = el('b'), grid = el('div', { class: 'cartas' });
    const pinta = () => cont.textContent = T('lista_contador', { n: elegidos.size });
    const bolsa = D.candidatos.filter(c => c.colegio === col.colegio);
    barajar(bolsa).forEach(c => {
      const f = el('button', { class: 'ficha', 'data-nombre': c.nombre }, [el('b', { text: c.nombre }), c.detalle]);
      f.onclick = () => { elegidos.has(c) ? elegidos.delete(c) : elegidos.add(c); f.classList.toggle('sel', elegidos.has(c)); Audio_.fx('clic'); pinta(); };
      grid.append(f);
    });
    const t = el('div', { class: 'tarjeta', 'data-lista': col.colegio }, [el('h3', { text: T('lista_instrucciones', { colegio: col.colegio, puestos }) }), grid, el('p', {}, cont)]);
    p.append(cabecera(esc), t); pinta();
    let primera = true;
    for (;;) {
      await esperarBoton(t, T('btn_comprobar'), 'b-comprobar');
      t.lastElementChild.remove();
      const malos = [...elegidos].filter(c => !si(c.incluible)), corta = elegidos.size < puestos;
      const ok = !malos.length && !corta, m = malos[0];
      const o = { ok, pregunta: T('lista_pregunta', { colegio: col.colegio, puestos }),
        respuesta: ok ? T('lista_ok', { n: elegidos.size }) : m ? malos.map(c => c.nombre + ' (' + c.detalle + ')').join('; ') : T('lista_cortos', { n: elegidos.size, puestos }),
        correcta: T('lista_correcta', { puestos }),
        explicacion: m ? malos.map(c => c.nombre + ': ' + c['explicación']).join(' ') : T('lista_exp_cortos'),
        articulo: m ? m['artículo'] : col['artículo'], pagina: m ? m['página'] : col['página'] };
      const pts = primera ? registrar(o) : 0;
      primera = false;
      pausar('feedback', true);
      if (ok) { if (pts) await feedback(o, pts); }
      else await modal(T('lista_reintentar'), [o.explicacion, el('p', { class: 'tenue', text: refLegal(o) })]);
      pausar('feedback', false);
      if (ok) break;
    }
  }
};

/* --- montaje de mesas electorales --- */
MINI.mesa = async (p, esc) => {
  const raiz = el('div', { class: 'tarjeta' });
  const banco = el('div', { class: 'cubo zona-mesa', 'data-hueco': '' }, [el('h4', { text: T('mesa_banquillo') }), el('div', { class: 'cartas' })]);
  raiz.append(banco, el('div', { class: 'huecos', style: 'margin-top:8px' }, D.huecos.map(h =>
    el('div', { class: 'hueco-mesa zona-mesa', 'data-hueco': h.id }, [el('small', { text: h.nombre }), el('div', { class: 'cartas' })]))));
  p.append(cabecera(esc, el('p', { text: T('mesa_instrucciones') })), raiz);
  const activar = zonaArrastre(raiz, '.zona-mesa');
  barajar(D.mesa).forEach(x => {
    const f = el('div', { class: 'ficha', 'data-id': x.id }, [el('b', { text: x.nombre }), x.detalle]);
    activar(f); banco.querySelector('.cartas').append(f);
  });
  await esperarBoton(raiz, T('btn_comprobar'), 'b-comprobar');
  const donde = {}; raiz.querySelectorAll('.ficha').forEach(f => donde[f.dataset.id] = f.closest('.zona-mesa').dataset.hueco);
  const malas = [];
  for (const h of D.huecos.filter(h => h.id !== 'material')) {
    const bien = D.mesa.find(x => x.hueco === h.id), puestos = D.mesa.filter(x => donde[x.id] === h.id);
    const ok = puestos.length === 1 && puestos[0].id === bien.id;
    const culpable = puestos.find(x => x.id !== bien.id);
    const o = { ok, grave: !ok, pregunta: T('mesa_pregunta', { puesto: h.nombre }), respuesta: puestos.length ? puestos.map(x => x.nombre).join(', ') : T('mesa_vacio'), correcta: bien.nombre,
      explicacion: bien['explicación'] + (culpable ? ' ' + culpable['explicación'] : ''), articulo: bien['artículo'], pagina: bien['página'] };
    registrar(o); if (!ok) malas.push(o);
  }
  for (const x of D.mesa.filter(x => x.tipo === 'objeto')) {
    const debe = x.hueco === 'material', esta = donde[x.id] === 'material';
    if (debe === esta && !debe) continue;
    const o = { ok: debe === esta, grave: !debe && esta, pregunta: T('mesa_pregunta_objeto', { objeto: x.nombre }), respuesta: T(esta ? 'mesa_incluir' : 'mesa_excluir'), correcta: T(debe ? 'mesa_incluir' : 'mesa_excluir'),
      explicacion: x['explicación'], articulo: x['artículo'], pagina: x['página'] };
    registrar(o); if (!o.ok) malas.push(o);
  }
  pintarHud();
  pausar('feedback', true);
  await modal(malas.length ? T('mesa_con_fallos', { n: malas.length }) : T('mesa_perfecta'),
    malas.map(o => el('div', { class: 'fallo' }, [el('b', { text: o.pregunta }), el('p', { text: T('fb_correcta') + ' ' + o.correcta }), el('p', { text: o.explicacion }), el('p', { class: 'tenue', text: refLegal(o) })])));
  pausar('feedback', false);
};

/* --- ventanilla estilo Papers, Please: votantes y papeletas --- */
MINI.cola = async (p, esc) => {
  const lista = D.votaciones.filter(v => v.grupo === esc.datos);
  for (const [i, v] of lista.entries()) {
    p.textContent = ''; p.scrollTop = 0;
    const per = D.personajes.find(x => x.id === v.personaje);
    const t = el('div', { class: 'tarjeta', 'data-voto': v.id }, [
      el('p', { class: 'tenue', text: T('cola_progreso', { i: i + 1, n: lista.length }) }),
      el('div', { class: 'fila', style: 'flex-wrap:nowrap;align-items:flex-start' }, [
        el('img', { src: per.archivo_imagen, alt: '', style: 'width:clamp(56px,14vw,110px);image-rendering:pixelated' }),
        el('div', {}, [el('b', { text: per.nombre, style: 'color:' + per.color }), el('h3', { text: v['situación'] })])])]);
    p.append(cabecera(esc), t);
    const resp = await new Promise(res => t.append(el('div', { class: 'fila', style: 'justify-content:center;margin-top:8px' }, partir(v.opciones).map(o => el('button', { text: o, onclick: () => res(o) })))));
    const o = { ok: resp === v.correcta, grave: si(v.grave), pregunta: v['situación'], respuesta: resp, correcta: v.correcta, explicacion: v['explicación'], articulo: v['artículo'], pagina: v['página'] };
    const pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
  }
};

/* --- 5 % y restos mayores, paso a paso --- */
MINI.reparto = async (p, esc) => {
  const nombres = [...new Set(D.escrutinio.map(r => r.colegio))], resumen = [];
  const num = x => String(Math.round(x * 100) / 100).replace('.', ',');
  for (const colegio of nombres) {
    p.textContent = ''; p.scrollTop = 0;
    const filas = D.escrutinio.filter(r => r.colegio === colegio), puestos = Number(filas[0].puestos);
    const total = filas.reduce((a, r) => a + Number(r.votos), 0);
    const barras = el('div', { class: 'barras' }), marca = {};
    for (const r of filas) {
      marca[r.lista] = [el('span', { text: r.lista }), el('div', {}, el('u', { style: `width:${100 * r.votos / total}%` })), el('span', { text: r.votos + ' (' + num(100 * r.votos / total) + ' %)' })];
      barras.append(...marca[r.lista]);
    }
    const t = el('div', { class: 'tarjeta', 'data-reparto': colegio }, [el('h3', { text: T('reparto_colegio', { colegio, puestos, votos: total }) }), barras]);
    p.append(cabecera(esc), t);
    const fuera = filas.filter(r => 100 * r.votos / total < 5);
    const correcta = fuera.length ? fuera.map(r => r.lista).join(', ') : T('reparto_ninguna');
    t.append(el('p', {}, el('b', { text: T('reparto_p_fuera') })));
    const botones = el('div', { class: 'lista-btn', 'data-correcta': correcta });
    t.append(botones);
    const resp = await new Promise(res => [...filas.map(r => r.lista), T('reparto_ninguna')].forEach(x => botones.append(el('button', { text: x, onclick: () => res(x) }))));
    botones.remove();
    let o = { ok: resp === correcta, grave: true, pregunta: T('reparto_p_fuera') + ' (' + colegio + ')', respuesta: resp, correcta, explicacion: T('reparto_exp_fuera'), articulo: T('reparto_articulo'), pagina: T('reparto_pagina_5') };
    let pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
    fuera.forEach(r => marca[r.lista].forEach(e => e.classList.add('fuera')));
    const q = total / puestos, dentro = filas.filter(r => !fuera.includes(r));
    const calc = dentro.map(r => ({ lista: r.lista, v: Number(r.votos), e: Math.floor(r.votos / q + 1e-9) }));
    calc.forEach(c => { c.r = c.v - c.e * q; c.fin = c.e; });
    let dados = calc.reduce((a, c) => a + c.e, 0);
    const pasos = [T('reparto_cociente', { votos: total, puestos, q: num(q) }), ...calc.map(c => T('reparto_entera', { lista: c.lista, v: c.v, q: num(q), e: c.e, r: num(c.r) })), T('reparto_sobran', { a: dados, s: puestos - dados })];
    for (const s of pasos) { t.append(el('p', { text: s })); p.scrollTop = 1e6; await new Promise(r => setTimeout(r, 550)); }
    [...calc].sort((a, b) => b.r - a.r).slice(0, puestos - dados).forEach(c => c.fin++);
    t.append(el('p', {}, el('b', { text: T('reparto_p_puestos') })));
    const campos = calc.map(c => el('input', { type: 'number', min: '0', inputmode: 'numeric', 'data-correcta': c.fin, style: 'width:5em' }));
    const form = el('div', {}, calc.map((c, i) => el('p', {}, el('label', {}, [c.lista + ' ', campos[i]]))));
    t.append(form);
    await new Promise(res => form.append(el('button', { class: 'activo', id: 'b-puestos', text: T('btn_comprobar'), onclick: () => campos.every(x => x.value !== '') && res() })));
    const malos = calc.filter((c, i) => Number(campos[i].value) !== c.fin);
    const txt = calc.map(c => c.lista + ' ' + c.fin).join(' · ');
    o = { ok: !malos.length, grave: true, pregunta: T('reparto_pregunta', { colegio, lista: calc.map(c => c.lista).join(' / ') }), respuesta: calc.map((c, i) => c.lista + ' ' + campos[i].value).join(' · '), correcta: txt, explicacion: T('reparto_exp', { q: num(q) }), articulo: T('reparto_articulo'), pagina: T('reparto_pagina') };
    pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
    resumen.push(colegio + ': ' + txt);
    form.remove();
    t.append(el('p', { class: 'verde', text: T('reparto_final', { txt }) }));
    await esperarBoton(t, T('btn_continuar'), 'b-seguir');
  }
};

/* --- resultado del capítulo 3 según el riesgo de nulidad --- */
MINI.resultado = async (p, esc) => {
  E.jugando = false;
  const [bien, mal] = partir(esc.datos), fracaso = E.riesgo >= N('riesgo_limite');
  const f = D.finales.find(x => x.id === (fracaso ? mal : bien));
  const t = el('div', { class: 'tarjeta' }, [el('img', { class: 'ilustracion', src: f.archivo_imagen, alt: '' }), el('h2', { text: f['título'] }), el('p', { text: f.texto }),
    el('p', { class: fracaso ? 'rojo' : 'verde', text: T('resultado_riesgo', { r: Math.min(100, E.riesgo), l: N('riesgo_limite') }) })]);
  p.append(t);
  if (fracaso) {
    E.eventos.filter(e => e.cap === E.cap && !e.ok && e.grave).forEach(e => t.append(el('div', { class: 'fallo' }, [el('b', { text: e.pregunta }), el('p', { text: e.explicacion }), el('p', { class: 'tenue', text: refLegal(e) })])));
    const repetir = await new Promise(res => t.append(el('div', { class: 'fila' }, [
      el('button', { class: 'activo', id: 'b-repetir', text: T('btn_repetir_capitulo'), onclick: () => res(true) }),
      el('button', { id: 'b-seguir', text: T('btn_continuar_igual'), onclick: () => res(false) })])));
    if (repetir) { E.escena = null; repetirCapitulo(); return; }
  } else await esperarBoton(t, T('btn_continuar'));
  E.jugando = true;
};

/* --- recogida de pruebas --- */
MINI.pruebas = async (p, esc) => {
  const max = D.pruebas.filter(x => si(x['válida'])).length, carpeta = new Set();
  const mapa = el('div', { style: 'position:relative;max-width:680px;margin:auto;aspect-ratio:16/9' }, el('img', { src: rutaFondo(esc.fondo), alt: '', style: 'width:100%;height:100%;image-rendering:pixelated' }));
  const cont = el('b'), pinta = () => cont.textContent = T('pruebas_contador', { n: carpeta.size, max });
  for (const x of D.pruebas) {
    const b = el('button', { class: 'actor', 'data-id': x.id, 'aria-label': x.nombre, title: x.nombre, style: `left:${x.x / 3.2}%;top:${x.y / 1.8}%;width:11%` }, el('img', { src: x.archivo_imagen, alt: '' }));
    b.style.transform = 'translate(-50%,-50%)';
    b.onclick = async () => {
      const dentro = carpeta.has(x.id);
      const v = await modal(x.nombre, x['descripción'], [{ t: T(dentro ? 'btn_sacar' : 'btn_meter'), v: 1 }, { t: T('btn_dejar') }]);
      if (v) { dentro ? carpeta.delete(x.id) : carpeta.add(x.id); b.style.opacity = dentro ? 1 : .4; pinta(); }
    };
    mapa.append(b);
  }
  const t = el('div', { class: 'tarjeta' }, [el('p', { text: T('pruebas_instrucciones') }), mapa, el('p', {}, cont)]);
  p.append(t); pinta();
  for (;;) {
    await esperarBoton(t, T('btn_presentar'), 'b-presentar');
    t.lastElementChild.remove();
    if (carpeta.size === max) break;
    await aviso(T('pruebas_faltan', { max }));
  }
  let fallos = 0;
  for (const x of D.pruebas) {
    const debe = si(x['válida']), esta = carpeta.has(x.id);
    if (!debe && !esta) continue;
    if (!debe && esta) fallos++;
    registrar({ ok: debe === esta, pregunta: T('pruebas_pregunta', { nombre: x.nombre }), respuesta: T(esta ? 'pruebas_meter' : 'pruebas_no_meter'), correcta: T(debe ? 'pruebas_meter' : 'pruebas_no_meter'), explicacion: x['explicación'], articulo: x['artículo'], pagina: x['página'] });
  }
  pausar('feedback', true); await aviso(T(fallos ? 'pruebas_con_fallos' : 'pruebas_perfecto')); pausar('feedback', false);
};

/* --- juicio: prueba + alegación --- */
MINI.juicio = async (p, esc) => {
  let conv = N('conviccion_inicial');
  const validas = D.pruebas.filter(x => si(x['válida'])), abogado = D.personajes.find(x => x.id === 'abogado_empresa');
  for (const j of D.juicio) {
    p.textContent = ''; p.scrollTop = 0;
    const zona = el('div', { class: 'lista-btn' }), paso = el('b');
    const t = el('div', { class: 'tarjeta', 'data-juicio': j.id }, [
      el('span', { text: T('juicio_conviccion', { n: conv }) }), el('div', { class: 'barra-valor' }, el('u', { style: `width:${conv}%` })),
      el('div', { class: 'fila', style: 'flex-wrap:nowrap;align-items:flex-start' }, [el('img', { src: abogado.archivo_imagen, alt: '', style: 'width:clamp(50px,12vw,96px);image-rendering:pixelated' }),
        el('div', {}, [el('b', { text: abogado.nombre, style: 'color:' + abogado.color }), el('h3', { text: j['afirmación'] })])]), paso, zona]);
    p.append(t);
    const escoger = (titulo, ops) => new Promise(res => {
      paso.textContent = T(titulo); zona.textContent = '';
      barajar(ops).forEach(([valor, texto]) => zona.append(el('button', { text: texto, 'data-v': valor, onclick: () => res(valor) })));
    });
    const prueba = await escoger('juicio_paso_prueba', validas.map(x => [x.id, x.nombre]));
    const aleg = await escoger('juicio_paso_alegacion', partir(j.alegaciones).map(a => [a, a]));
    const nom = id => validas.find(x => x.id === id).nombre;
    const o = { ok: prueba === j.prueba_correcta && aleg === j['alegación_correcta'], pregunta: T('juicio_pregunta', { afirmacion: j['afirmación'] }),
      respuesta: T('juicio_respuesta', { prueba: nom(prueba), alegacion: aleg }), correcta: T('juicio_respuesta', { prueba: nom(j.prueba_correcta), alegacion: j['alegación_correcta'] }),
      explicacion: j['explicación'], articulo: j['artículo'], pagina: j['página'] };
    conv = Math.max(0, Math.min(100, conv + (o.ok ? N('conviccion_por_acierto') : -N('conviccion_por_fallo'))));
    const pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
  }
  p.textContent = '';
  const k = conv >= N('conviccion_nulidad') ? 'nulo' : 'improcedente', jz = D.personajes.find(x => x.id === 'jueza');
  const t = el('div', { class: 'tarjeta' }, [el('span', { text: T('juicio_conviccion', { n: conv }) }), el('div', { class: 'barra-valor' }, el('u', { style: `width:${conv}%` })),
    el('img', { src: jz.archivo_imagen, alt: '', style: 'width:90px;display:block;margin:auto;image-rendering:pixelated' }),
    el('h2', { text: T('juicio_' + k + '_titulo') }), el('p', { text: T('juicio_' + k) })]);
  p.append(t);
  await esperarBoton(t, T('btn_continuar'));
};

/* --- duelo de argumentos (fase A) --- */
MINI.duelo = async (p, esc) => {
  const filas = D.negociacion.filter(r => r.fase === esc.datos), rondas = [...new Set(filas.map(r => r.ronda))];
  let barra = N('negociacion_inicial');
  const jefe = D.personajes.find(x => x.id === 'don_evaristo');
  for (const [i, ronda] of rondas.entries()) {
    p.textContent = ''; p.scrollTop = 0;
    const cartas = filas.filter(r => r.ronda === ronda), buena = cartas.find(c => si(c.correcta));
    const zona = el('div', { class: 'lista-btn' });
    const t = el('div', { class: 'tarjeta', 'data-ronda': ronda }, [
      el('span', { text: T('duelo_ronda', { i: i + 1, n: rondas.length }) + ' · ' + T('duelo_barra', { n: barra }) }), el('div', { class: 'barra-valor' }, el('u', { style: `width:${barra}%` })),
      el('div', { class: 'fila', style: 'flex-wrap:nowrap;align-items:flex-start' }, [el('img', { src: jefe.archivo_imagen, alt: '', style: 'width:clamp(50px,12vw,100px);image-rendering:pixelated' }),
        el('div', {}, [el('b', { text: jefe.nombre, style: 'color:' + jefe.color }), el('h3', { text: cartas[0].argumento_jefe })])]), zona]);
    p.append(t);
    const c = await new Promise(res => barajar(cartas).forEach(x => zona.append(el('button', { text: x.carta, 'data-ok': si(x.correcta) ? 1 : 0, onclick: () => res(x) }))));
    barra = Math.max(0, Math.min(100, barra + Number(c.efecto)));
    const o = { ok: si(c.correcta), pregunta: c.argumento_jefe, respuesta: c.carta, correcta: buena.carta, explicacion: c['explicación'], articulo: c['artículo'], pagina: c['página'] };
    const pts = registrar(o);
    pausar('feedback', true); await feedback(o, pts); pausar('feedback', false);
  }
  E.datos.barra = barra;
};

/* --- propuestas de mejora (fase B) --- */
MINI.propuestas = async (p, esc) => {
  const cartas = D.negociacion.filter(r => r.fase === esc.datos), max = cartas.filter(c => si(c.correcta)).length;
  const sel = new Set(), cont = el('b'), zona = el('div', { class: 'lista-btn' });
  const pinta = () => cont.textContent = T('propuestas_contador', { n: sel.size, max });
  barajar(cartas).forEach(c => {
    const b = el('button', { text: c.carta, 'data-ok': si(c.correcta) ? 1 : 0 });
    b.onclick = () => { sel.has(c) ? sel.delete(c) : sel.add(c); b.classList.toggle('activo', sel.has(c)); pinta(); };
    zona.append(b);
  });
  const t = el('div', { class: 'tarjeta' }, [el('p', { text: T('propuestas_instrucciones', { max }) }), zona, el('p', {}, cont)]);
  p.append(cabecera(esc), t); pinta();
  for (;;) {
    await esperarBoton(t, T('btn_comprobar'), 'b-comprobar');
    t.lastElementChild.remove();
    if (sel.size === max) break;
    await aviso(T('propuestas_faltan', { max }));
  }
  const malas = [];
  let barra = E.datos.barra ?? N('negociacion_inicial');
  for (const c of cartas) {
    const debe = si(c.correcta), esta = sel.has(c);
    if (!debe && !esta) continue;
    if (esta) barra += Number(c.efecto);
    const o = { ok: debe === esta, pregunta: T('propuestas_pregunta', { carta: c.carta }), respuesta: T(esta ? 'propuestas_si' : 'propuestas_no'), correcta: T(debe ? 'propuestas_si' : 'propuestas_no'), explicacion: c['explicación'], articulo: c['artículo'], pagina: c['página'] };
    registrar(o); if (!o.ok) malas.push(o);
  }
  barra = Math.max(0, Math.min(100, barra));
  pausar('feedback', true);
  await modal(T(malas.length ? 'propuestas_con_fallos' : 'propuestas_perfecto'), [el('p', { text: T('duelo_barra', { n: barra }) }), el('div', { class: 'barra-valor' }, el('u', { style: `width:${barra}%` })),
    ...malas.map(o => el('div', { class: 'fallo' }, [el('b', { text: o.pregunta }), el('p', { text: T('fb_correcta') + ' ' + o.correcta }), el('p', { text: o.explicacion }), el('p', { class: 'tenue', text: refLegal(o) })]))]);
  pausar('feedback', false);
};
