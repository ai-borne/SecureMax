# Trainer checklist (assessors only; never share with trainees)

## Who may join which class (D50)
- Everyone starts at L1. Invite to L2 only after L1 is passed, and to L3 only after L2 is passed. No direct entry.
- A level is passed when the Core exam and all six stage exams are passed, plus CS-01 at L2 and one specialist case at L3.
- Never invite a trainee to two levels at once.

## A. Before the exam
1. Trainee is in the class and added as **responder** on the quiz (Forms > Share).
2. The lessons for that exam are posted and the trainee has had time to read them.
3. In Classroom, open the draft exam assignment, check date and points, press **Assign**.
4. In the quiz, open **Responses** and turn **Accepting responses** on. Check "Limit to 1 response" and Verified email are still on.

## B. After the trainee submits
5. Wait for "Mark as done" in Classroom or the response in the form.
6. Close the quiz (**Accepting responses** off).
7. Responses > Individual: check the email matches the trainee; note the score.
8. In Classroom, enter the same mark in the grade box and press **Return**. Marks go back within 3 working days.
9. Pass is 80% or more. Log the result.

## C. Resit (fail)
10. Use **Form B** of the same paper. Its Classroom assignment ("... Resit (Form B)") is already a draft in each class.
11. Add the trainee as responder on Form B (Share > Responder, tick off "Notify people" if you don't want an email). Form B has no responders until you do this.
12. Open the draft resit assignment > Edit assignment. Under "Assign to", untick All students and tick only the resitting trainee. Assign.
13. Open Form B, then close and mark as in A and B (the grade box is out of the form's number of questions).
14. Never reuse Form A. If Form B also fails, review with the trainee before anything else.

## D. Never
- Show trainees the master xlsx, question bank, answer keys or Assessor Packs (D29).
- Replace a trainee Google Doc (edit in place, or the Classroom attachment breaks).
- Open a quiz to anyone who is not a responder.
- Release case studies before legal review (D18).

## Order of exams (decided 6 Dec 2026)
Core exam first (L1: C-01 to C-07; L2/L3: all 11). Then Stage 1 to 6 in order, each after its lessons are posted. Form A first.

## E. Class settings (set 6 Dec 2026, check after any new class)
- Class code and invite link: **off** (trainees join only by your invitation).
- Stream: **only teachers can post or comment** (so nobody can post exam questions).
- Classwork on the stream: **Hide notifications** (all three classes, 14 Dec 2026), so trainees use Classwork only.
- Classwork titles carry a serial number, lessons first and the exam last in each topic (all three classes, 14 Dec 2026, `Renumber.gs`). Order is set by hand; a newly added or moved item lands at the top of its topic.
- Open a quiz only while a trainee sits it; close it straight after.
- If a quiz link opens as the wrong Google account (several accounts in one Chrome), add `?authuser=0` or use a private window. Real trainees with one account are not affected.

## F. Case studies (topic "07 Case studies", published 6 Dec 2026)
- L2 has CS-01. L3 has CS-02 to CS-05 (tell each L3 trainee which one to sit, by track).
- Each is a 100-mark assignment (pass mark 70). The Trainee Pack (a Google Doc) is attached; the trainee writes the answer in one Google Doc and presses Turn in. CS-01 is 4 hours, CS-02 to CS-05 are 5 hours, open book.
- Mark against the Assessor Pack (never attach or share it) and apply the cap on case-specific triggers. Enter the mark in the grade box and press Return.
- CS-05 is a live tabletop: the assessor releases each inject at its exam time, so sit it with an assessor present.
- The trainee catalogue (Google Sheet) is published in all three classes. It was last refreshed on 15 Dec 2026 (4,250 tasks). To refresh it again, use `sync_payload.py` and `SyncUpdate.gs`, which edit that same Sheet (never replace the file, or the Classroom link breaks).
