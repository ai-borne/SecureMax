/**
 * Case-study assignments (run from the "RAIVAN classroom builder" project, after Setup.gs; it reuses LEVELS and titles_).
 * addCaseStudies(): L2 gets the core case CS-01; L3 gets the four specialist cases CS-02 to CS-05 (D50)
 * (the trainer tells each L3 trainee which one to sit). Each is a PUBLISHED assignment under topic
 * "07 Case studies", 100 points, with the Trainee Pack (a Google Doc in the training folder) attached view-only.
 * Assessor Packs are never attached. Safe to run again: a title that already exists is skipped.
 */
const CASE_TOPIC = '07 Case studies';
const CASES_BY_LEVEL = { 'RAIVAN L2': ['CS-01'], 'RAIVAN L3': ['CS-02', 'CS-03', 'CS-04', 'CS-05'] };
const CASE_INFO = {
  'CS-01': { title: 'RAIVAN · Core case study (CS-01 Sagar Kinara)', hours: 4, own: '' },
  'CS-02': { title: 'RAIVAN · L3 case study CS-02 (Red team)', hours: 5, own: 'Sit only the case your trainer names for your track. ' },
  'CS-03': { title: 'RAIVAN · L3 case study CS-03 (Investigations)', hours: 5, own: 'Sit only the case your trainer names for your track. ' },
  'CS-04': { title: 'RAIVAN · L3 case study CS-04 (Close protection)', hours: 5, own: 'Sit only the case your trainer names for your track. ' },
  'CS-05': { title: 'RAIVAN · L3 case study CS-05 (Crisis)', hours: 5, own: 'Sit only the case your trainer names for your track. ' },
};

function addCaseStudies() {
  const root = only_(DriveApp.getFoldersByName('RAIVAN Training (private)'), 'training folder');
  const caseFolder = (function () {
    const it = root.getFolders();
    while (it.hasNext()) { const f = it.next(); if (f.getName().indexOf('Case studies') === 0) return f; }
    throw new Error('Case studies folder not found');
  })();
  const packs = {};
  const fi = caseFolder.getFiles();
  while (fi.hasNext()) { const f = fi.next(); packs[f.getName().substring(0, 5)] = f; }
  Object.keys(CASE_INFO).forEach(function (k) { if (!packs[k]) throw new Error('Missing Trainee Pack for ' + k); });

  Object.keys(CASES_BY_LEVEL).forEach(function (levelName) {
    const course = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
      .filter(function (c) { return c.name === levelName; })[0];
    if (!course) throw new Error('Class not found: ' + levelName);
    const topics = {};
    (Classroom.Courses.Topics.list(course.id).topic || []).forEach(function (t) { topics[t.name] = t.topicId; });
    const topicId = topics[CASE_TOPIC] || Classroom.Courses.Topics.create({ name: CASE_TOPIC }, course.id).topicId;
    const work = titles_(Classroom.Courses.CourseWork.list(course.id,
      { courseWorkStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 }).courseWork);
    let added = 0;
    CASES_BY_LEVEL[levelName].slice().reverse().forEach(function (k) {
      const info = CASE_INFO[k];
      if (work[info.title]) return;
      Classroom.Courses.CourseWork.create({
        title: info.title, topicId: topicId, state: 'PUBLISHED', workType: 'ASSIGNMENT', maxPoints: 100,
        description: info.own + 'Open book (the lessons and the trainee catalogue). ' + info.hours + ' hours. 100 marks, pass mark 70. ' +
          'A cap on your mark applies in some situations; the Trainee Pack says so but not what triggers it. ' +
          'Read the attached Trainee Pack, write your answer in one Google Doc (use Create here), then press Turn in. ' +
          'Start only when your trainer tells you to. Marks are returned within 3 working days.',
        materials: [{ driveFile: { driveFile: { id: packs[k].getId() }, shareMode: 'VIEW' } }],
      }, course.id);
      added++;
    });
    Logger.log('%s: %s case-study assignments added', levelName, added);
  });
}

// One-off (15 Dec 2026, D50): CS-01 is L2 only. Deletes the L3 assignment; stops if any work was handed in or started.
function removeCs01FromL3() {
  const course = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
    .filter(function (c) { return c.name === 'RAIVAN L3'; })[0];
  const hits = (Classroom.Courses.CourseWork.list(course.id, { courseWorkStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 })
    .courseWork || []).filter(function (x) { return x.title.indexOf(CASE_INFO['CS-01'].title) >= 0; });
  if (hits.length !== 1) throw new Error('Expected one CS-01 in L3, found ' + hits.length);
  const subs = Classroom.Courses.CourseWork.StudentSubmissions.list(course.id, hits[0].id).studentSubmissions || [];
  if (subs.some(function (s) {
    return s.state === 'TURNED_IN' || s.state === 'RETURNED' || s.state === 'RECLAIMED_BY_STUDENT' ||
      ((s.assignmentSubmission || {}).attachments || []).length;
  })) throw new Error('CS-01 in L3 has trainee work; not removing it');
  Classroom.Courses.CourseWork.remove(course.id, hits[0].id);
  Logger.log('%s: removed "%s" (%s empty submissions)', course.name, hits[0].title, subs.length);
}
