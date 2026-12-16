# 06: notification templates

Fill the square brackets, have the lawyer read each before first use, and send from the company
mailbox. **Never put personal data of other people, secrets, or speculation in them.** If a fact
is not known, say "we are still establishing" and give the time of the next update. Times: write
both IST and UTC in the incident log, IST in messages to people.

## A. Affected person (DPDP Rule 7(1) content, plain words)

Send "without delay" by registered email or their user account. Rule 7(1) needs all five parts.

> **Subject:** Important: a security incident involving your information at Raivan Global
>
> Dear [name],
>
> We are writing to tell you about a security incident that affected some of the information you
> gave us.
>
> **What happened.** [One or two plain sentences: what, how far, and when it happened and when we found out.
> E.g. "On [date], an unauthorised person gained access to ..."]
>
> **What it means for you.** [Consequences likely to matter to them: which of their information
>
> > was involved (for example your audit answers or report) and what could follow from it. If the
> > data was encrypted and the key was not exposed, say that plainly. If unsure, say so.]
>
> **What we have done.** [Stopped the access, rotated keys, informed the authorities, etc. Only what is
>
> > done or under way.]
>
> **What you can do.** [Specific steps: change your Google or Microsoft account password, review
>
> > account sign-ins, be careful with unexpected messages about your audit, and anything specific
> > to what was exposed.]
>
> **Who to contact.** [Name and role of a person who can answer], at [business email and phone].
>
> We are sorry. We will write again by [date and time] with anything new.
>
> [Name, role], Raivan Global

## B. Data Protection Board

**First intimation (without delay)**, Rule 7(2)(a). Use the Board's prescribed channel, which has
to be checked when the Board is set up (it was not confirmed in sources read).

> Reference: [incident number]. Date and time we became aware: [IST]. Reporting entity: [legal name], Data Fiduciary.
> Description of the breach: nature [..], extent [number of people and data types, or "still being
>
> > established"], timing [..], location of occurrence [system or place], likely impact [..].
> > Contact: [name, role, email, phone]. A detailed report will follow within 72 hours.

**Detailed report (within 72 hours of becoming aware)**, Rule 7(2)(b). If you cannot finish in
time, send a **written request for a longer period before hour 72**; do not just miss it.

> Reference: [incident number]. Updated and detailed description: [..].
> Events, circumstances and reasons that led to the breach: [..].
> Measures implemented or proposed to reduce risk: [..].
> Findings about the person who caused it, if known: [..].
> Remedial measures to stop it happening again: [..].
> Report on notices given to affected people: [date and time sent, how many, by what channel, and
>
> > any person we could not reach and why].

## C. Enterprise client (under the contract)

> **Subject:** Security incident notice, [incident number]
>
> Dear [contact],
>
> Under [clause] of our agreement we are notifying you that on [date, IST] we identified a security
> incident that [may have affected / affected] information your organisation entrusted to us.
> What we know: [..]. What we do not yet know: [..]. What we have done: [..]. What we suggest you
> do: [..]. Our contact for this incident is [name, role, phone, email]. Next update: [date and time].
>
> [Name, role], Raivan Global

## D. CERT-In (first report within 6 hours)

Use CERT-In's reporting form or mailbox as found on `cert-in.org.in` (record it in the password
manager first, see `05-notification-duties.md`). Include what the form asks; at least:

> Entity: [legal name], contact [name, phone, email]. Time and date of incident (IST) and of
> detection: [..]. Type: [for example unauthorised access to a server, data breach]. Affected
> systems and their location: [VPS in India, web app, database]. Symptoms observed: [..].
> Actions taken so far: [..]. Next update by: [..].

## E. Short holding statement (use if someone asks before you are ready)

> We have identified a security incident and are investigating. We have taken steps to contain it.
> We will tell any affected people directly, and we will share more as soon as we have confirmed
> facts. Please contact [business contact] with questions.

## Rules for every message

- Same facts to everyone; no one learns a number from the press before they hear it from us.
- Do not guess the cause or blame a person or vendor in writing until the review is done.
- Do not delete or edit audit data to "tidy" the story (Rule 15).
- Keep a copy of every message sent in the incident log.
