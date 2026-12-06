/**
 * Release helpers (run from the "RAIVAN classroom builder" project, after Setup.gs).
 * addResitDrafts(): one DRAFT resit assignment (Form B) per exam per class. Safe to run again.
 *   A resit is assigned by hand to ONE trainee: in Classroom open the draft, set "Assign to" to that trainee only.
 * publishAll(): publishes every draft material and exam assignment EXCEPT the catalogue and resits.
 */
function addResitDrafts() {
  const source = readDrive_();
  LEVELS.forEach(function (level) {
    const course = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
      .filter(function (c) { return c.name === level.name; })[0];
    const topics = {};
    (Classroom.Courses.Topics.list(course.id).topic || []).forEach(function (t) { topics[t.name] = t.topicId; });
    const work = titles_(Classroom.Courses.CourseWork.list(course.id,
      { courseWorkStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 }).courseWork);
    let added = 0;
    MODULES.map(function (m, i) { return i; }).reverse().forEach(function (i) {
      const base = 'RAIVAN · ' + (i === 0 ? 'Core exam' : 'Stage ' + i + ' exam') + ' (' + level.exam + ')';
      const title = base + ' · Resit (Form B)';
      if (work[title]) return;
      if (!source.forms[base + ' · Form B']) throw new Error('Missing quiz: ' + base + ' · Form B');
      const form = FormApp.openById(source.forms[base + ' · Form B']);
      Classroom.Courses.CourseWork.create({
        title: title, topicId: topics[MODULES[i]], state: 'DRAFT', workType: 'ASSIGNMENT',
        maxPoints: form.getItems().length,
        description: form.getDescription() + '\n\nOpen the exam: ' + form.getPublishedUrl(),
      }, course.id);
      added++;
    });
    Logger.log('%s: %s resit drafts added', level.name, added);
  });
}

function publishAll() {
  LEVELS.forEach(function (level) {
    const course = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
      .filter(function (c) { return c.name === level.name; })[0];
    const keep = function (t) { return t.indexOf('Audit Task Catalogue') !== 0 && t.indexOf('Resit (Form B)') < 0; };
    let n = 0;
    // oldest first, so the newest-first stream keeps the order the drafts were built in
    (Classroom.Courses.CourseWorkMaterials.list(course.id, { courseWorkMaterialStates: ['DRAFT'], pageSize: 100 })
      .courseWorkMaterial || []).filter(function (x) { return keep(x.title); }).reverse().forEach(function (x) {
      Classroom.Courses.CourseWorkMaterials.patch({ state: 'PUBLISHED' }, course.id, x.id, { updateMask: 'state' }); n++;
    });
    (Classroom.Courses.CourseWork.list(course.id, { courseWorkStates: ['DRAFT'], pageSize: 100 })
      .courseWork || []).filter(function (x) { return keep(x.title); }).reverse().forEach(function (x) {
      Classroom.Courses.CourseWork.patch({ state: 'PUBLISHED' }, course.id, x.id, { updateMask: 'state' }); n++;
    });
    Logger.log('%s: %s published', level.name, n);
  });
}

/** One-off (6 Dec 2026): records the test responses on Core exam (L1) Form A in an assessor-only Doc, emails masked. */
function exportTestResponses() {
  const form = FormApp.openById('163Ghurp3qtrmTVoEbgXc7eHjJJOzXRJxSWY48gnBsrs');
  const rows = [['Submitted (IST)', 'Respondent (masked)', 'Score']];
  form.getResponses().forEach(function (r) {
    const mail = r.getRespondentEmail() || '(none)';
    const score = r.getGradableItemResponses().reduce(function (n, g) { return n + (g.getScore() || 0); }, 0);
    rows.push([Utilities.formatDate(r.getTimestamp(), 'Asia/Kolkata', 'd MMM yyyy HH:mm'),
      mail.replace(/^(.{2})[^@]*(@.*)$/, '$1***$2'), score + ' / ' + form.getItems().length]);
  });
  const doc = DocumentApp.create('Test responses removed before pilot - Core exam (L1) Form A');
  doc.getBody().appendTable(rows);
  doc.saveAndClose();
  DriveApp.getFileById(doc.getId()).moveTo(only_(DriveApp.getFoldersByName('RAIVAN Exams (assessors only)'), 'exam folder'));
}

/** One-off (6 Dec 2026): clears test responses (Core L1 Form A, Stage 1 L1 Forms A and B). Export first. */
function clearTestResponses() {
  ['163Ghurp3qtrmTVoEbgXc7eHjJJOzXRJxSWY48gnBsrs', '1wPfPfy9NO_5ryC62iPl8n5otQJivmtR1MuXC0sGWTFY',
   '1P-KlYcgBlxoLJDxhX82RIYVt0I8p7TYI7S0C8EVsxLU'].forEach(function (id) {
    const f = FormApp.openById(id);
    Logger.log('%s: %s responses cleared', f.getTitle(), f.getResponses().length);
    f.deleteAllResponses();
  });
}

/** publishCatalogue(): publishes the draft trainee catalogue in every class (after the D41 India pass, 6 Dec 2026). */
function publishCatalogue() {
  LEVELS.forEach(function (level) {
    const course = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
      .filter(function (c) { return c.name === level.name; })[0];
    let n = 0;
    (Classroom.Courses.CourseWorkMaterials.list(course.id, { courseWorkMaterialStates: ['DRAFT'], pageSize: 100 })
      .courseWorkMaterial || []).filter(function (x) { return x.title.indexOf('Audit Task Catalogue') === 0; })
      .forEach(function (x) {
        Classroom.Courses.CourseWorkMaterials.patch({ state: 'PUBLISHED' }, course.id, x.id, { updateMask: 'state' });
        n++;
      });
    Logger.log('%s: %s catalogue published', level.name, n);
  });
}
