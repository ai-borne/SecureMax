/**
 * Brings the live trainee catalogue Sheet and lesson Docs up to date in place, so every Classroom link keeps working.
 * Run from the "RAIVAN classroom builder" project with Payload.gs (from sync_payload.py).
 * 1. checkSync(): read-only. Says whether each Doc and tab is the old version, already new, or different from both.
 * 2. syncSheet(): updates the tabs that are the old version, then checks the result.
 * 3. syncDocs(): the same for the Docs. Run again if it stops near the time limit.
 * Anything that matches neither version is left alone and logged.
 */
const SYNC_SHEET_ID = '1TDc6qamZE_vtHPddRqJgSm0kpupHOaZjyroH7nNVGuk';

function checkSync() {
  const ss = SpreadsheetApp.openById(SYNC_SHEET_ID);
  Object.keys(SYNC_TABS).forEach(function (n) { Logger.log('%s: %s', n, tabState_(ss.getSheetByName(n), SYNC_TABS[n])); });
  SYNC_DOCS.forEach(function (d) {
    const now = docSig_(DocumentApp.openById(syncFile_(d).getId()).getBody());
    Logger.log('%s: %s', d.name, docState_(now, d));
  });
}

function syncSheet() {
  const ss = SpreadsheetApp.openById(SYNC_SHEET_ID);
  Object.keys(SYNC_TABS).forEach(function (n) {
    const spec = SYNC_TABS[n], sh = ss.getSheetByName(n), state = tabState_(sh, spec);
    if (state !== 'old') { Logger.log('%s: %s, left alone', n, state); return; }
    let rows = spec.rows;
    if (spec.order) {
      const by = {};
      tabValues_(sh, spec.cols).forEach(function (r) { by[r[0]] = r; });
      spec.rows.forEach(function (r) { by[r[0]] = r; });
      rows = [];
      spec.order.forEach(function (o) { for (let i = o[0]; i <= o[1]; i++) rows.push(by[String(i)]); });
    }
    // numbers stay numbers; everything else is kept as plain text
    const num = { 'Catalogue': [0], 'India changes': [0], 'Summary': [4] }[n] || [];
    rows = rows.map(function (r) { return r.map(function (c, k) { return num.indexOf(k) >= 0 ? Number(c) : c; }); });
    const last = sh.getLastRow(), want = rows.length + 1;
    const filter = sh.getFilter();
    if (filter) filter.remove();
    if (sh.getMaxRows() < want) sh.insertRowsAfter(sh.getMaxRows(), want - sh.getMaxRows());
    if (want > last) sh.getRange(2, 1, 1, spec.cols).copyTo(sh.getRange(last + 1, 1, want - last, spec.cols), SpreadsheetApp.CopyPasteType.PASTE_FORMAT, false);
    if (want < last) sh.getRange(want + 1, 1, last - want, spec.cols).clearContent();
    sh.getRange(2, 1, rows.length, spec.cols).setValues(rows);
    if (filter) sh.getRange(1, 1, want, spec.cols).createFilter();
    SpreadsheetApp.flush();
    Logger.log('%s: %s rows, now %s', n, rows.length, tabState_(sh, spec));
  });
}

function syncDocs() {
  const start = Date.now();
  for (const d of SYNC_DOCS) {
    if (Date.now() - start > 4.5 * 60 * 1000) { Logger.log('Time limit near: run syncDocs() again'); return; }
    const doc = DocumentApp.openById(syncFile_(d).getId()), body = doc.getBody();
    const state = docState_(docSig_(body), d);
    if (state !== 'old') { Logger.log('%s: %s, left alone', d.name, state); continue; }
    const at = docBlocks_(body).map(function (b) { return b.el; });
    d.ops.forEach(function (op) {
      if (op.t) return setTable_(at[op.at], op.t);
      let el = at[op.at];
      if (op.before !== undefined) {
        const ref = at[op.before], copy = ref.copy(), i = body.getChildIndex(ref);
        el = ref.getType() === DocumentApp.ElementType.LIST_ITEM ? body.insertListItem(i, copy) : body.insertParagraph(i, copy);
        if (copy.getType() === DocumentApp.ElementType.LIST_ITEM) el.setListId(ref);
      }
      setText_(el.editAsText(), op.p);
      if (!op.b) return;                                  // headings keep their style
      const t = el.editAsText();
      t.setBold(0, op.p.length - 1, false);
      op.b.forEach(function (r) { t.setBold(r[0], r[1], true); });
    });
    const after = docState_(docSig_(body), d);
    doc.saveAndClose();
    Logger.log('%s: %s edits, now %s', d.name, d.ops.length, after);
  }
  Logger.log('All Docs done');
}

// Replaces only the part that differs, so the formatting around it stays.
function setText_(t, want) {
  const now = t.getText();
  let a = 0, z = 0;
  while (a < now.length && a < want.length && now[a] === want[a]) a++;
  while (z < now.length - a && z < want.length - a && now[now.length - 1 - z] === want[want.length - 1 - z]) z++;
  if (a === 0 && z === 0) { t.setText(want); return; }
  const add = want.slice(a, want.length - z), cut = now.length - z - a;
  if (add) t.insertText(a, add);
  if (cut) t.deleteText(a + add.length, a + add.length + cut - 1);
}

function setTable_(table, rows) {
  while (table.getNumRows() < rows.length) table.appendTableRow(table.getRow(table.getNumRows() - 1).copy());
  while (table.getNumRows() > rows.length) table.removeRow(table.getNumRows() - 1);
  rows.forEach(function (r, i) {
    const row = table.getRow(i);
    r.forEach(function (c, k) { if (clean_(row.getCell(k).getText()) !== c) row.getCell(k).editAsText().setText(c); });
  });
}

function docBlocks_(body) {
  const out = [], T = DocumentApp.ElementType;
  for (let i = 0; i < body.getNumChildren(); i++) {
    const el = body.getChild(i), type = el.getType();
    if (type === T.TABLE) {
      const t = el.asTable(), rows = [];
      for (let r = 0; r < t.getNumRows(); r++) {
        const row = t.getRow(r), cells = [];
        for (let c = 0; c < row.getNumCells(); c++) cells.push(clean_(row.getCell(c).getText()));
        rows.push(cells);
      }
      out.push({ el: t, v: rows });
    } else if (type === T.PARAGRAPH || type === T.LIST_ITEM) {
      const p = type === T.PARAGRAPH ? el.asParagraph() : el.asListItem();
      if (clean_(p.getText())) out.push({ el: p, v: clean_(p.getText()) });
    }
  }
  return out;
}

function docSig_(body) { return docBlocks_(body).map(function (b) { return digest_(b.v).slice(0, 10); }); }

function docState_(now, d) {
  const same = function (x) { return x.join() === now.join(); };
  if (same(d.new)) return 'new';
  if (same(d.old)) return 'old';
  let i = 0;
  while (i < now.length && now[i] === d.old[i]) i++;
  return 'DIFFERENT (blocks ' + now.length + ', expected ' + d.old.length + '; first difference at ' + i + ')';
}

function tabValues_(sh, cols) {
  return sh.getRange(1, 1, sh.getLastRow(), cols).getValues().map(function (r) { return r.map(String); });
}

function tabState_(sh, spec) {
  const h = digest_(tabValues_(sh, spec.cols));
  return h === spec.new ? 'new' : h === spec.old ? 'old' : 'DIFFERENT (' + sh.getLastRow() + ' rows)';
}

function syncFile_(d) {
  const root = only_(DriveApp.getFoldersByName('RAIVAN Training (private)'), 'training folder');
  const hits = files_(only_(root.getFoldersByName(d.module), d.module)).filter(function (f) {
    return f.getMimeType() === MimeType.GOOGLE_DOCS && f.getName().replace(/\.docx$/, '') === d.name;
  });
  if (hits.length !== 1) throw new Error('Expected one Doc for ' + d.name + ', found ' + hits.length);
  return hits[0];
}

function clean_(s) { return s.replace(/ /g, ' ').trim(); }

function digest_(x) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, JSON.stringify(x), Utilities.Charset.UTF_8)
    .map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('');
}
