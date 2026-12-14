/**
 * RAIVAN Classroom setup. Run buildClasses() with the "Google Classroom API" service added.
 * One class per level; module = topic; lesson = material; exam Form A = assignment.
 * EVERYTHING IS A DRAFT: nothing is posted to trainees and nobody is invited.
 * Case studies are left out until the legal review. Form B (resit) is not posted.
 * Safe to run again: anything with the same name or title is left as it is.
 */
const LEVELS = [
  { name: 'RAIVAN L1', coreUpTo: 7, exam: 'L1' },
  { name: 'RAIVAN L2', coreUpTo: 11, exam: 'L2 and L3' },
  { name: 'RAIVAN L3', coreUpTo: 11, exam: 'L2 and L3' },
];
const MODULES = ['00 Core Module', '01 Stage 1 Assess', '02 Stage 2 Anticipate', '03 Stage 3 Plan',
  '04 Stage 4 Prepare', '05 Stage 5 Train', '06 Stage 6 Assure'];
const CATALOGUE = 'RAIVAN_Audit_Task_Catalogue_Trainee';

function buildClasses() {
  const source = readDrive_();                       // check every file exists before creating anything
  LEVELS.forEach(function (level) { buildClass_(level, source); });
}

function readDrive_() {
  const root = only_(DriveApp.getFoldersByName('RAIVAN Training (private)'), 'training folder');
  const lessons = {};
  MODULES.forEach(function (name) {
    lessons[name] = files_(only_(root.getFoldersByName(name), name));
  });
  const total = MODULES.reduce(function (n, m) { return n + lessons[m].length; }, 0);
  if (total !== 27) throw new Error('Expected 27 lessons, found ' + total);
  const catalogue = files_(root).filter(function (f) { return f.getName().indexOf(CATALOGUE) === 0; });
  if (catalogue.length !== 1) throw new Error('Expected one trainee catalogue, found ' + catalogue.length);
  const forms = {};
  files_(only_(DriveApp.getFoldersByName('RAIVAN Exams (assessors only)'), 'exam folder'))
    .forEach(function (f) { forms[f.getName()] = f.getId(); });
  return { lessons: lessons, catalogue: catalogue[0], forms: forms };
}

function buildClass_(level, source) {
  const found = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
    .filter(function (c) { return c.name === level.name; });
  const course = found[0] || Classroom.Courses.create({ name: level.name, ownerId: 'me', courseState: 'ACTIVE' });
  const topics = {};
  (Classroom.Courses.Topics.list(course.id).topic || []).forEach(function (t) { topics[t.name] = t.topicId; });
  const materials = titles_(Classroom.Courses.CourseWorkMaterials.list(course.id,
    { courseWorkMaterialStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 }).courseWorkMaterial);
  const work = titles_(Classroom.Courses.CourseWork.list(course.id,
    { courseWorkStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 }).courseWork);
  let added = 0;

  // Classroom shows the newest first, so everything is created in reverse order.
  MODULES.map(function (m, i) { return i; }).reverse().forEach(function (i) {
    const module = MODULES[i];
    const topicId = topics[module] || Classroom.Courses.Topics.create({ name: module }, course.id).topicId;

    const examTitle = 'RAIVAN · ' + (i === 0 ? 'Core exam' : 'Stage ' + i + ' exam') + ' (' + level.exam + ') · Form A';
    if (!source.forms[examTitle]) throw new Error('Missing quiz: ' + examTitle);
    const title = examTitle.replace(' · Form A', '');
    if (!work[title]) {
      const form = FormApp.openById(source.forms[examTitle]);
      Classroom.Courses.CourseWork.create({
        title: title, topicId: topicId, state: 'DRAFT', workType: 'ASSIGNMENT',
        maxPoints: form.getItems().length,
        // No link attachment: Classroom titles it "Google Forms: Sign-in" for restricted forms.
        description: form.getDescription() + '\n\nOpen the exam: ' + form.getPublishedUrl(),
      }, course.id);
      added++;
    }

    const files = source.lessons[module].filter(function (f) {
      const core = f.getName().match(/^C-(\d+)/);
      return !core || Number(core[1]) <= level.coreUpTo;
    });
    const posts = files.map(function (f) { return { title: f.getName(), file: f }; });
    if (i === 0) posts.push({ title: 'Audit Task Catalogue (trainee copy)', file: source.catalogue });
    posts.reverse().forEach(function (p) {
      if (materials[p.title]) return;
      Classroom.Courses.CourseWorkMaterials.create({
        title: p.title, topicId: topicId, state: 'DRAFT',
        materials: [{ driveFile: { driveFile: { id: p.file.getId() }, shareMode: 'VIEW' } }],
      }, course.id);
      added++;
    });
  });
  Logger.log('%s: %s drafts added (course %s)', level.name, added, course.id);
}

function titles_(list) {
  const seen = {};
  // Classwork titles carry a serial number ("1.2 ", see Renumber.gs); match without it.
  (list || []).forEach(function (x) { seen[x.title.replace(/^\d+(\.\d+)? /, '')] = true; });
  return seen;
}

function files_(folder) {
  const out = [];
  const it = folder.getFiles();
  while (it.hasNext()) {
    const f = it.next();
    if (!f.isTrashed()) out.push(f);
  }
  return out.sort(function (a, b) { return a.getName() < b.getName() ? -1 : 1; });
}

function only_(it, what) {
  const found = [];
  while (it.hasNext()) {
    const x = it.next();
    if (!x.isTrashed()) found.push(x);
  }
  if (found.length !== 1) throw new Error('Expected one ' + what + ', found ' + found.length);
  return found[0];
}
