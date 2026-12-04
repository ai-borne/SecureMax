/**
 * RAIVAN exam forms. Paste Code.gs and Data.gs into one Apps Script project and run buildExams().
 * Creates one Google Forms quiz per paper and form, in a Drive folder named FOLDER.
 * Safe to run again: unchanged forms are skipped; changed forms are rebuilt in place (same link),
 * except forms that already have responses. If it stops near the time limit, run it again.
 * Forms are created closed (not accepting responses). ASSESSORS ONLY.
 */
const FOLDER = 'RAIVAN Exams (assessors only)';
const MAX_MS = 5 * 60 * 1000;

function buildExams() {
  const started = Date.now();
  const props = PropertiesService.getScriptProperties();
  const folder = getFolder_(FOLDER);
  let built = 0, skipped = 0;
  for (const spec of FORMS) {
    const saved = JSON.parse(props.getProperty(spec.title) || 'null');
    const hash = hash_(JSON.stringify(spec));
    if (saved && saved.hash === hash) { skipped++; continue; }
    if (Date.now() - started > MAX_MS) {
      Logger.log('Time limit near. Built %s. Run buildExams() again to finish.', built);
      return;
    }
    let form;
    if (saved) {
      form = FormApp.openById(saved.id);
      if (form.getResponses().length > 0) {
        Logger.log('NOT rebuilt (has responses): %s', spec.title);
        continue;
      }
      form.getItems().forEach(function () { form.deleteItem(0); });
    } else {
      form = FormApp.create(spec.title);
      DriveApp.getFileById(form.getId()).moveTo(folder);
      // Record the id first so a half-built form is rebuilt, not duplicated.
      props.setProperty(spec.title, JSON.stringify({ id: form.getId(), hash: '' }));
    }
    fillForm_(form, spec);
    props.setProperty(spec.title, JSON.stringify({ id: form.getId(), hash: hash }));
    built++;
    Logger.log('%s -> %s', spec.title, form.getEditUrl());
  }
  Logger.log('Done. Built %s, unchanged %s.', built, skipped);
}

function fillForm_(form, spec) {
  form.setIsQuiz(true)
    .setDescription('Time allowed: ' + spec.minutes + ' minutes. Pass mark: ' + spec.passMark + '%. ' +
      'One answer per question. Do not share these questions.')
    .setShuffleQuestions(true)
    .setCollectEmail(true)
    .setLimitOneResponsePerUser(true)
    .setPublishingSummary(false)
    .setShowLinkToRespondAgain(false);
  spec.items.forEach(function (it) {
    const item = form.addMultipleChoiceItem();
    item.setTitle(it.q).setPoints(1).setRequired(true);
    item.setChoices(it.options.map(function (o, i) { return item.createChoice(o, i === it.answer); }));
  });
  try { form.setAcceptingResponses(false); } catch (e) { Logger.log('Close manually: %s (%s)', spec.title, e); }
}

function getFolder_(name) {
  const found = DriveApp.getFoldersByName(name);
  return found.hasNext() ? found.next() : DriveApp.createFolder(name);
}

function hash_(text) {
  return Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, text, Utilities.Charset.UTF_8));
}
