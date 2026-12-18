/** Ranking de FOLIPE en Google Sheets.
 *  1) Crea una hoja de cálculo. 2) Extensiones > Apps Script > pega este código.
 *  3) Implementar > Nueva implementación > Aplicación web: ejecutar como "Yo", acceso "Cualquier usuario".
 *  4) Copia la URL que acaba en /exec y pégala en Ajustes del juego, en config (url_apps_script) o en ?ranking=URL */
const HOJA = 'ranking';
function hoja_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let h = ss.getSheetByName(HOJA);
  if (!h) { h = ss.insertSheet(HOJA); h.appendRow(['fecha', 'alias', 'grupo', 'puntos', 'segundos', 'fallos']); }
  return h;
}
function doGet() {
  const filas = hoja_().getDataRange().getValues().slice(1).map(r => ({ alias: String(r[1]), grupo: String(r[2]), puntos: Number(r[3]), segundos: Number(r[4]), fallos: Number(r[5]) }));
  filas.sort((a, b) => b.puntos - a.puntos || a.segundos - b.segundos);
  return salida_({ ok: true, top: filas.slice(0, 10) });
}
function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    const alias = String(d.alias || '').trim().slice(0, 20);
    if (!alias) return salida_({ ok: false });
    hoja_().appendRow([new Date(), alias, String(d.grupo || '').slice(0, 20), Number(d.puntos) || 0, Number(d.segundos) || 0, Number(d.fallos) || 0]);
    return salida_({ ok: true });
  } catch (err) { return salida_({ ok: false }); }
}
function salida_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
