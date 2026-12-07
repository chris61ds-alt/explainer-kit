/**
 * NOT JUST YOU – Bild-Generator über die Gemini API (Imagen 4) (Google Apps Script, gleiches Projekt wie Code.gs)
 *
 * Warum so: Claudes Arbeitsumgebung darf die Gemini API nicht direkt erreichen, und dein API-Key soll nie im Chat landen.
 * Deshalb legt Claude einen Bild-Auftrag (JSON) ins Media-Repo, dieses Skript erzeugt die Bilder mit DEINEM Key
 * und legt sie in deinen Drive-Ordner "NJY_IMG/<job>/". Claude holt sie dort über den Google-Drive-Connector ab.
 *
 * Einrichtung (einmalig):
 *   Projekteinstellungen → Script-Eigenschaften → GEMINI_KEY = dein Gemini-API-Key (aus Google AI Studio)
 *   optional: IMAGEN_MODEL = imagen-4.0-generate-001 (Standard) oder z. B. imagen-4.0-fast-generate-001
 *   (MEDIA_BASE ist schon gesetzt, siehe Code.gs)
 *
 * Ausführen:
 *   imagenNext   → nimmt den Auftrag aus MEDIA_BASE + 'img/next.txt' (Claude trägt dort den Job-Namen ein) und rendert ihn.
 *   Läuft ein Auftrag länger als ~5 Minuten, einfach nochmal ausführen: fertige Bilder werden übersprungen.
 *   Optional: Trigger "zeitgesteuert, alle 10 Minuten" auf imagenNext – dann läuft alles von selbst.
 *
 * Auftrag (img/<job>.json):
 *   { "job": "ep195", "aspectRatio": "9:16", "style": "…Stil-Zusatz für alle Bilder…",
 *     "images": [ { "id": "s01", "prompt": "…" }, … ] }
 *
 * Datenschutz: Der Key bleibt in den Script-Eigenschaften. An Google gesendet werden nur die Bild-Prompts.
 * Alle Bilder enthalten Googles SynthID-Wasserzeichen und werden im Video als "AI-generated" gekennzeichnet.
 */

const IMG_FOLDER = 'NJY_IMG';
const IMG_TIME_BUDGET_MS = 5 * 60 * 1000;   // Apps Script bricht nach 6 Minuten ab

function imagenNext() {
  const sp = PropertiesService.getScriptProperties();
  const base = sp.getProperty('MEDIA_BASE');
  const res = UrlFetchApp.fetch(base + 'img/next.txt?t=' + Date.now(), { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) { Logger.log('Kein Auftrag (img/next.txt fehlt).'); return; }
  const job = res.getContentText().trim();
  if (!job) { Logger.log('img/next.txt ist leer – nichts zu tun.'); return; }
  imagenJob_(job);
}

function imagenJob_(job) {
  const t0 = Date.now();
  const sp = PropertiesService.getScriptProperties();
  const key = sp.getProperty('GEMINI_KEY');
  if (!key) throw new Error('Script-Eigenschaft GEMINI_KEY fehlt.');
  const model = sp.getProperty('IMAGEN_MODEL') || 'imagen-4.0-generate-001';
  const base = sp.getProperty('MEDIA_BASE');
  const res = UrlFetchApp.fetch(base + 'img/' + job + '.json?t=' + Date.now(), { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error('Auftrag nicht gefunden: img/' + job + '.json (' + res.getResponseCode() + ')');
  const J = JSON.parse(res.getContentText());

  const folder = subFolder_(rootFolder_(), job);
  const have = {};
  const it = folder.getFiles();
  while (it.hasNext()) have[it.next().getName()] = true;

  let made = 0, skipped = 0, failed = [];
  for (let i = 0; i < J.images.length; i++) {
    const img = J.images[i], name = img.id + '.png';
    if (have[name]) { skipped++; continue; }
    if (Date.now() - t0 > IMG_TIME_BUDGET_MS) { Logger.log('Zeitbudget erreicht – bitte imagenNext nochmal ausführen.'); break; }
    const prompt = [img.prompt, J.style || ''].join(' ').trim();
    const body = { instances: [{ prompt: prompt }],
                   parameters: { sampleCount: 1, aspectRatio: img.aspectRatio || J.aspectRatio || '9:16', personGeneration: 'allow_adult' } };
    const r = UrlFetchApp.fetch('https://generativelanguage.googleapis.com/v1beta/models/' + model + ':predict', {
      method: 'post', contentType: 'application/json', muteHttpExceptions: true,
      headers: { 'x-goog-api-key': key }, payload: JSON.stringify(body) });
    const code = r.getResponseCode();
    if (code !== 200) { failed.push(img.id + ' (' + code + ': ' + r.getContentText().slice(0, 160) + ')'); continue; }
    const out = JSON.parse(r.getContentText());
    const p = out.predictions && out.predictions[0];
    if (!p || !p.bytesBase64Encoded) { failed.push(img.id + ' (kein Bild – evtl. vom Sicherheitsfilter blockiert)'); continue; }
    folder.createFile(Utilities.newBlob(Utilities.base64Decode(p.bytesBase64Encoded), 'image/png', name));
    made++;
    Utilities.sleep(800);   // freundlich zur Rate-Grenze
  }
  const total = J.images.length, done = skipped + made;
  const report = 'Job ' + job + ': ' + made + ' neu, ' + skipped + ' schon da, ' + done + '/' + total + ' fertig' +
                 (failed.length ? '\nFehlgeschlagen:\n' + failed.join('\n') : '');
  folder.createFile('report.txt', report, MimeType.PLAIN_TEXT);
  replaceReport_(folder, report);
  Logger.log(report);
}

function rootFolder_() {
  const it = DriveApp.getFoldersByName(IMG_FOLDER);
  return it.hasNext() ? it.next() : DriveApp.createFolder(IMG_FOLDER);
}
function subFolder_(parent, name) {
  const it = parent.getFoldersByName(name);
  return it.hasNext() ? it.next() : parent.createFolder(name);
}
function replaceReport_(folder, text) {        // genau eine report.txt behalten
  const files = folder.getFilesByName('report.txt'), all = [];
  while (files.hasNext()) all.push(files.next());
  all.sort(function (a, b) { return b.getDateCreated() - a.getDateCreated(); });
  for (let i = 1; i < all.length; i++) all[i].setTrashed(true);
}

/** Einmal ausführen, um Key und Modell zu testen (erzeugt NJY_IMG/_test/test.png). */
function imagenTest() {
  const sp = PropertiesService.getScriptProperties();
  const key = sp.getProperty('GEMINI_KEY');
  if (!key) throw new Error('Script-Eigenschaft GEMINI_KEY fehlt.');
  const model = sp.getProperty('IMAGEN_MODEL') || 'imagen-4.0-generate-001';
  const r = UrlFetchApp.fetch('https://generativelanguage.googleapis.com/v1beta/models/' + model + ':predict', {
    method: 'post', contentType: 'application/json', muteHttpExceptions: true, headers: { 'x-goog-api-key': key },
    payload: JSON.stringify({ instances: [{ prompt: 'A lone lighthouse on a cliff at night, cinematic, teal and amber light' }],
                              parameters: { sampleCount: 1, aspectRatio: '9:16' } }) });
  if (r.getResponseCode() !== 200) throw new Error(r.getResponseCode() + ': ' + r.getContentText().slice(0, 300));
  const p = JSON.parse(r.getContentText()).predictions[0];
  subFolder_(rootFolder_(), '_test').createFile(Utilities.newBlob(Utilities.base64Decode(p.bytesBase64Encoded), 'image/png', 'test.png'));
  Logger.log('OK – Testbild liegt in Drive: ' + IMG_FOLDER + '/_test/test.png');
}
