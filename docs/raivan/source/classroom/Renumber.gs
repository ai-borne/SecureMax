/**
 * Serial numbers for Classwork (14 Dec 2026). Run from the "RAIVAN classroom builder" project.
 * renumberL1(), renumberL2(), renumberL3(): prefix the titles below. Safe to run again.
 * L2 and L3 also move the catalogue into 00 Core Module (done by hand in L1).
 * redraftStage1ResitL1(): removes the posted Stage 1 resit and recreates it as a draft (needs Release.gs).
 * The order inside each topic is set by hand in Classwork: the API cannot order items.
 */
const SERIALS_L1 = {
  'RAIVAN · Start here (read first)': '00',
  'RAIVAN · Core exam (L1)': '0.8',
  'GOV Engagement Legal and Compliance': '1.1',
  'RISK Threat and Risk Assessment': '1.2',
  'RAIVAN · Stage 1 exam (L1)': '1.3',
  'PERS Personnel Security and Insider Threat': '2.1',
  'INFO Information Protection and OPSEC': '2.2',
  'EXEC Executive and Principal Protection': '2.3',
  'RAIVAN · Stage 2 exam (L1)': '2.4',
  'SITE Site Perimeter and Environmental Design': '3.1',
  'BLDG Building and Structural Hardening': '3.2',
  'ACC Access Visitor Key and Material Control': '3.3',
  'TECH Electronic Security Systems': '3.4',
  'RAIVAN · Stage 3 exam (L1)': '3.5',
  'CRIS Emergency Crisis and Continuity': '4.1',
  'RAIVAN · Stage 4 exam (L1)': '4.2',
  'GRD Guard Force': '5.1',
  'TRN Awareness and Training': '5.2',
  'RAIVAN · Stage 5 exam (L1)': '5.3',
  'TEST Testing and Verification': '6.1',
  'INV Investigations and Due Diligence': '6.2',
  'METR Metrics Reporting and Corrective Action': '6.3',
  'MGMT Security Programme Management': '6.4',
  'RAIVAN · Stage 6 exam (L1)': '6.5',
};

function l1_() {
  return (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
    .filter(function (c) { return c.name === 'RAIVAN L1'; })[0];
}

function renumberL1() {
  const id = l1_().id;
  let done = 0;
  const rename = function (api, x) {
    if (!SERIALS_L1[x.title]) return;
    api.patch({ title: SERIALS_L1[x.title] + ' ' + x.title }, id, x.id, { updateMask: 'title' });
    done++;
  };
  (Classroom.Courses.CourseWorkMaterials.list(id, { courseWorkMaterialStates: ['PUBLISHED'], pageSize: 100 })
    .courseWorkMaterial || []).forEach(function (x) { rename(Classroom.Courses.CourseWorkMaterials, x); });
  (Classroom.Courses.CourseWork.list(id, { courseWorkStates: ['PUBLISHED'], pageSize: 100 })
    .courseWork || []).forEach(function (x) { rename(Classroom.Courses.CourseWork, x); });
  Logger.log('%s of %s renamed', done, Object.keys(SERIALS_L1).length);
}

function redraftStage1ResitL1() {
  const id = l1_().id;
  const title = 'RAIVAN · Stage 1 exam (L1) · Resit (Form B)';
  const posted = (Classroom.Courses.CourseWork.list(id, { courseWorkStates: ['PUBLISHED'], pageSize: 100 })
    .courseWork || []).filter(function (x) { return x.title === title; });
  if (posted.length !== 1) throw new Error('Expected one posted resit, found ' + posted.length);
  const subs = Classroom.Courses.CourseWork.StudentSubmissions.list(id, posted[0].id).studentSubmissions || [];
  if (subs.some(function (s) { return s.state === 'TURNED_IN' || s.state === 'RETURNED'; })) {
    throw new Error('The resit has submitted work; not removing it');
  }
  Classroom.Courses.CourseWork.remove(id, posted[0].id);
  addResitDrafts();
}

// Lesson numbers are the same as L1; the L1 exam titles simply do not exist in L2 and L3.
const SERIALS_L2L3 = Object.assign({}, SERIALS_L1, {
  'RAIVAN · Core exam (L2 and L3)': '0.12',
  'RAIVAN · Stage 1 exam (L2 and L3)': '1.3',
  'RAIVAN · Stage 2 exam (L2 and L3)': '2.4',
  'RAIVAN · Stage 3 exam (L2 and L3)': '3.5',
  'RAIVAN · Stage 4 exam (L2 and L3)': '4.2',
  'RAIVAN · Stage 5 exam (L2 and L3)': '5.3',
  'RAIVAN · Stage 6 exam (L2 and L3)': '6.5',
  'RAIVAN · Core case study (CS-01 Sagar Kinara)': '7.1',
  'RAIVAN · L3 case study CS-02 (Red team)': '7.2',
  'RAIVAN · L3 case study CS-03 (Investigations)': '7.3',
  'RAIVAN · L3 case study CS-04 (Close protection)': '7.4',
  'RAIVAN · L3 case study CS-05 (Crisis)': '7.5',
});

function renumberL2() { renumberClass_('RAIVAN L2'); }
function renumberL3() { renumberClass_('RAIVAN L3'); }

function renumberClass_(name) {
  const id = (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || [])
    .filter(function (c) { return c.name === name; })[0].id;
  const core = (Classroom.Courses.Topics.list(id).topic || [])
    .filter(function (t) { return t.name === '00 Core Module'; })[0].topicId;
  let done = 0;
  const rename = function (api, x) {
    if (!SERIALS_L2L3[x.title]) return;
    api.patch({ title: SERIALS_L2L3[x.title] + ' ' + x.title }, id, x.id, { updateMask: 'title' });
    done++;
  };
  (Classroom.Courses.CourseWorkMaterials.list(id, { courseWorkMaterialStates: ['PUBLISHED'], pageSize: 100 })
    .courseWorkMaterial || []).forEach(function (x) {
    rename(Classroom.Courses.CourseWorkMaterials, x);
    if (x.title.indexOf('Audit Task Catalogue') === 0 && x.topicId !== core) {
      Classroom.Courses.CourseWorkMaterials.patch({ topicId: core }, id, x.id, { updateMask: 'topicId' });
    }
  });
  (Classroom.Courses.CourseWork.list(id, { courseWorkStates: ['PUBLISHED'], pageSize: 100 })
    .courseWork || []).forEach(function (x) { rename(Classroom.Courses.CourseWork, x); });
  Logger.log('%s: %s renamed', name, done);
}
