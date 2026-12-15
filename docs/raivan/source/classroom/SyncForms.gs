/**
 * Checks the live exam Forms against Data.gs (run from the "RAIVAN exam builder" project, next to Code.gs). ASSESSORS ONLY.
 * checkForms(): read-only. Logs each form as "match" or "DIFFERENT" (what differs, never the questions or answers).
 * adoptMatching(): as checkForms(), and records the matching forms as up to date, so buildExams() rebuilds only the rest.
 *   Needed because the 5 Dec 2026 intro and verified-email changes were made on the Forms directly.
 */
function checkForms() { compareForms_(false); }
function adoptMatching() { compareForms_(true); }

function compareForms_(adopt) {
  const props = PropertiesService.getScriptProperties();
  let match = 0, different = 0;
  FORMS.forEach(function (spec) {
    const saved = JSON.parse(props.getProperty(spec.title) || 'null');
    if (!saved) { Logger.log('MISSING: %s', spec.title); different++; return; }
    const form = FormApp.openById(saved.id);
    const notes = formDifferences_(form, spec);
    if (notes.length === 0) {
      match++;
      if (adopt) props.setProperty(spec.title, JSON.stringify({ id: saved.id, hash: hash_(JSON.stringify(spec)) }));
      return;
    }
    different++;
    Logger.log('DIFFERENT: %s: %s; responses %s', spec.title, notes.join(', '), form.getResponses().length);
  });
  Logger.log('%s match%s, %s different.', match, adopt ? ' (recorded as up to date)' : '', different);
}

function formDifferences_(form, spec) {
  const notes = [];
  if (form.getDescription() !== spec.intro) notes.push('intro');
  if (form.getEmailCollectionType() !== FormApp.EmailCollectionType.VERIFIED) notes.push('email setting');
  if (!form.isQuiz()) notes.push('not a quiz');
  if (!form.hasLimitOneResponsePerUser()) notes.push('response limit');
  if (form.isAcceptingResponses()) notes.push('OPEN');
  const items = form.getItems();
  if (items.length !== spec.items.length) return notes.concat('question count ' + items.length);
  let changed = 0;
  items.forEach(function (item, n) {
    const want = spec.items[n];
    const live = item.getType() === FormApp.ItemType.MULTIPLE_CHOICE && item.asMultipleChoiceItem();
    const same = live && live.getTitle() === want.q && live.getPoints() === 1 && JSON.stringify(live.getChoices().map(function (c) {
      return [c.getValue(), c.isCorrectAnswer()];
    })) === JSON.stringify(want.options.map(function (o, i) { return [o, i === want.answer]; }));
    if (!same) changed++;
  });
  if (changed) notes.push(changed + ' question(s)');
  return notes;
}
