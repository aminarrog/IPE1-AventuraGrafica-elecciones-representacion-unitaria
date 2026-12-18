/* Ranking: Google Sheets vía Apps Script, con respaldo local */
'use strict';
const Ranking = {
  CLAVE_URL: 'folipe_ranking_url', CLAVE_LOCAL: 'folipe_ranking_local', memoria: [],
  leerLS(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
  ponerLS(k, v) { try { localStorage.setItem(k, v); } catch (e) {} },
  memUrl: null,
  guardada() { return this.memUrl ?? this.leerLS(this.CLAVE_URL) ?? ''; },
  guardar(u) { this.memUrl = u; this.ponerLS(this.CLAVE_URL, u); },
  url() { return new URLSearchParams(location.search).get('ranking') || this.guardada() || String(CFG.url_apps_script || '').trim(); },
  ordenar(l) { return l.sort((a, b) => b.puntos - a.puntos || a.segundos - b.segundos).slice(0, 10); },
  local() { try { return JSON.parse(this.leerLS(this.CLAVE_LOCAL)) || this.memoria; } catch (e) { return this.memoria; } },
  async leer() {
    const u = this.url();
    if (!u) return { top: this.local(), aviso: 'ranking_sin_enlace' };
    try {
      const r = await fetch(u, { signal: AbortSignal.timeout(8000) }), j = await r.json();
      if (!j.ok || !Array.isArray(j.top)) throw new Error();
      return { top: this.ordenar(j.top), aviso: 'ranking_online' };
    } catch (e) { return { top: this.local(), aviso: 'ranking_sin_conexion' }; }
  },
  async enviar(d) {
    this.memoria = this.ordenar(this.local().concat([d]));
    this.ponerLS(this.CLAVE_LOCAL, JSON.stringify(this.memoria));
    const u = this.url();
    if (!u) return 'ranking_guardado_local';
    try {
      const r = await fetch(u, { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify(d), signal: AbortSignal.timeout(10000) });
      const j = await r.json();
      if (!j.ok) throw new Error();
      return 'ranking_enviado';
    } catch (e) { return 'ranking_error_envio'; }
  },
  async pintar(cont) {
    cont.textContent = '';
    cont.append(el('h2', { text: T('ranking_titulo') }), el('p', { text: T('ranking_cargando') }));
    const { top, aviso } = await this.leer();
    cont.textContent = '';
    cont.append(el('h2', { text: T('ranking_titulo') }), el('p', { class: 'tenue', id: 'ranking-aviso', text: T(aviso) }));
    if (!top.length) { cont.append(el('p', { text: T('ranking_vacio') })); return; }
    cont.append(el('table', {}, [el('tr', {}, ['ranking_puesto', 'ranking_alias', 'ranking_grupo', 'informe_puntos', 'informe_tiempo'].map(k => el('th', { text: T(k) }))),
      ...top.map((f, i) => el('tr', {}, [i + 1, f.alias, f.grupo, f.puntos, reloj(Number(f.segundos) || 0)].map(v => el('td', { text: v }))))]));
  }
};
