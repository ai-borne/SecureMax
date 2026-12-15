
/**
 * One-off: creates the trainee "Start here" Google Doc in the training folder and a DRAFT material
 * for it in each RAIVAN class. Source text: curriculum/Trainee_Joining_Note.md. Safe to run again.
 */
const START_TITLE = 'RAIVAN · Start here (read first)';
const START_NOTE = `# Welcome to RAIVAN training

Your trainer: founder@ai-borne.in

## 1. Join your class
- Open the invitation email from Google Classroom (it goes to the Gmail address you gave us).
- Press **Join**. Use that same Gmail account for everything below.
- Everyone starts in RAIVAN L1. We invite you to L2 after you pass L1, and to L3 after you pass L2.

## 2. Read
- Open **Classwork**. Lessons appear as we release them. Start with C-01 and go in order.
- Read each lesson fully and do its practice quiz. The practice answers are printed in the lesson.
- The lessons are the only study material you need.

## 3. Sit the exam
- Each exam is a Classroom assignment. The exam link is in the assignment instructions.
- **Closed book.** No lessons, notes, catalogue, search or other people. This rests on your honour.
- The time allowed and the pass mark (80%) are in the instructions. One answer per question.
- Do not share the questions.
- The Core exam comes first. Stage exams follow, one after each stage module.

## 4. Submit properly (all four steps)
1. Open the exam link from the assignment instructions.
2. Tick the **Email** checkbox at the top. It records your Gmail address with your answers. Without it we cannot match the paper to you.
3. Answer every question, then press **Submit**.
4. Go back to the assignment in Classroom and press **Mark as done**.

## 5. Your result
- The form will not show a mark. We mark by hand and return it in Classroom, within 3 working days.
- If you do not pass, your trainer will tell you the resit date. The resit is a different paper.
- You get one attempt per paper. The form will not let you submit twice.

## Case studies (L2 and L3 only)
- A case study is a written audit task in Classroom, open book (the lessons and the catalogue). Your trainer tells you which one to sit and when.
- Write your answer in one Google Doc, then press **Turn in**. L2 and L3 trainees are marked by an assessor, within 3 working days.

## Problems?
Write to founder@ai-borne.in. Do not send exam answers by email.

*RAIVAN internal qualification.*
`;

function createStartHere() {
  const root = only_(DriveApp.getFoldersByName('RAIVAN Training (private)'), 'training folder');
  let file = files_(root).filter(function (f) { return f.getName() === START_TITLE; })[0];
  if (!file) {
    const doc = DocumentApp.create(START_TITLE);
    fillStart_(doc.getBody());
    doc.saveAndClose();
    file = DriveApp.getFileById(doc.getId());
    file.moveTo(root);
  }
  (Classroom.Courses.list({ teacherId: 'me', courseStates: ['ACTIVE'] }).courses || []).forEach(function (c) {
    if (LEVELS.every(function (l) { return l.name !== c.name; })) return;
    const have = titles_(Classroom.Courses.CourseWorkMaterials.list(c.id,
      { courseWorkMaterialStates: ['DRAFT', 'PUBLISHED'], pageSize: 100 }).courseWorkMaterial);
    if (have[START_TITLE]) { Logger.log('%s: already there', c.name); return; }
    Classroom.Courses.CourseWorkMaterials.create({
      title: START_TITLE, state: 'DRAFT',
      materials: [{ driveFile: { driveFile: { id: file.getId() }, shareMode: 'VIEW' } }],
    }, c.id);
    Logger.log('%s: draft added', c.name);
  });
  Logger.log('Doc: %s', file.getUrl());
}

// Rewrites the live Doc from START_NOTE in place, so the Classroom links keep working.
function updateStartHere() {
  const root = only_(DriveApp.getFoldersByName('RAIVAN Training (private)'), 'training folder');
  const found = files_(root).filter(function (f) { return f.getName() === START_TITLE; });
  if (found.length !== 1) throw new Error('Expected one Start here Doc, found ' + found.length);
  const doc = DocumentApp.openById(found[0].getId());
  fillStart_(doc.getBody());
  doc.saveAndClose();
  Logger.log('Updated: %s', found[0].getUrl());
}

function fillStart_(body) {
  body.clear();
  START_NOTE.split('\n').forEach(function (line) {
    if (!line.trim()) return;
    let p;
    if (line.indexOf('# ') === 0) p = body.appendParagraph(line.slice(2)).setHeading(DocumentApp.ParagraphHeading.HEADING1);
    else if (line.indexOf('## ') === 0) p = body.appendParagraph(line.slice(3)).setHeading(DocumentApp.ParagraphHeading.HEADING2);
    else if (line.indexOf('- ') === 0) p = body.appendListItem(line.slice(2)).setGlyphType(DocumentApp.GlyphType.BULLET);
    else if (/^\d+\. /.test(line)) p = body.appendListItem(line.replace(/^\d+\. /, '')).setGlyphType(DocumentApp.GlyphType.NUMBER);
    else p = body.appendParagraph(line).setHeading(DocumentApp.ParagraphHeading.NORMAL);
    bold_(p);
  });
  body.removeChild(body.getChild(0));              // the empty first paragraph
}

function bold_(p) {
  const text = p.editAsText();
  let s = text.getText(), m;
  while ((m = /\*\*(.+?)\*\*/.exec(s))) {
    text.deleteText(m.index + m[0].length - 2, m.index + m[0].length - 1);
    text.deleteText(m.index, m.index + 1);
    text.setBold(m.index, m.index + m[1].length - 1, true);
    s = text.getText();
  }
  if (/^\*[^*]+\*$/.test(s)) { text.deleteText(s.length - 1, s.length - 1); text.deleteText(0, 0); text.setItalic(true); }
}
