# Trauma-informed and cognitive design

Document ID: `PSDS-DOC-0003`

Someone looking for housing, arranging care or telling an organisation about a death may have little time, privacy or energy. Make it easy to find the right information, decide what to share and understand what happens next. Offer this support to everyone. People should be able to use it without explaining their circumstances or disclosing a diagnosis.

## Help people find the right route

Start with the words people use for their situation. Someone searching for “help paying for a funeral” may have no way of knowing which department runs the scheme. Give them enough information to decide whether the service can help before asking them to create an account. Explain eligibility, deadlines, evidence they will need and what they can do if a document is missing. If another organisation handles the request, name it, explain what it can do and give a direct route to it.

## Give people control over difficult steps

Before a sensitive question, explain what you need to know, why it matters and who will see the answer. Mark optional questions clearly. Where a detail is essential, explain what the person can do if they cannot give it now. Ask for a personal account only when the decision genuinely depends on it. Agree with frontline staff how a person can switch channels and what information can safely follow them.

Use short sections with descriptive headings. Keep instructions beside the question and leave them available while the person answers. Preserve completed answers when someone corrects an error. Before submission, let them review and change what they have said. After submission, confirm what arrived, who will act, when to expect a response and how to follow up.

## Make pausing safe

Tell people whether work is saved, where they can return and when a draft expires. On return, show what is complete and the next action. On a shared device, saving a sensitive draft or sending a reminder can expose someone's circumstances. Explain the choices before saving or sending, including what appears in the message. Offer a way to continue without a reminder. [Progress easily](../patterns/complete-a-complex-form/progress-easily.md)

For services adopting the optional reminder decision (`psds-optional-draft-reminder`), both requirements apply.

#### PSDS-REQ-0001 Honour the reminder choice

When someone declines an optional draft reminder, the service must suppress delivery.

#### PSDS-REQ-0002 Preserve draft recovery

After declining, the person must still be able to return to their saved answers, recognise the draft as unsubmitted and identify the next step.

Use the person’s choice about reminders to plan a test of both the return journey and the delivery system. [Plan a shared-device reminder test](strategies-in-accessibility-testing.md#plan-a-shared-device-reminder-test)

## Explain how information will be handled

For each sensitive field, agree its purpose, who needs access, who receives it and how long it is kept. Remove fields the team cannot justify. Give a short explanation where people make the decision and a route to fuller information. Check what the service actually stores and shares before promising confidentiality. Keep personal accounts out of analytics, session recordings and test fixtures. Ask what support would help and give people control over optional sharing with another organisation.

## Worked example — requesting help after a bereavement

A council page explains funeral support, the application deadline and how to speak to an adviser. A person can read these details before giving their name. At the evidence step, explain which document the council needs and what to do if it has yet to arrive. If the person pauses, distinguish “Your draft is saved” from “Your application has been sent”. Give the date by which they must return and check whether a reminder is safe. When they return, show the outstanding document and let them carry on from that step.

## Check the journey with people who use it

Invite people with relevant lived experience to shape the language, choices and handoffs. Offer a fictional scenario, accessible participation options and the freedom to pause, skip questions or stop. People can evaluate the service without recounting a traumatic event.

- <a id="psds-test-0577"></a>`PSDS-TEST-0577` Start from a search result. Can the person find the right service and explain their next step before disclosing personal details?
- <a id="psds-test-0578"></a>`PSDS-TEST-0578` Pause at a sensitive question. Can they tell why it is asked, who will see the answer and what happens if they leave it blank?
- <a id="psds-test-0579"></a>`PSDS-TEST-0579` Interrupt a draft and return later. Can they recognise what was saved, what was submitted and what remains to do?
- <a id="psds-test-0580"></a>`PSDS-TEST-0580` Walk through a handoff with frontline staff using fictional details. Does the receiving team get only the information described to the person? Can the person get help without repeating an account already available to that team?
- <a id="psds-test-0581"></a>`PSDS-TEST-0581` Ask where the person felt uncertain, rushed or exposed. Record the barrier, the change and the result of retesting. Completion alone tells the team little about how the process felt.

## Further guidance

- [Double FW — Interruption recovery and task continuity](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Interruption_Recovery_and_Task_Continuity.md)
- [Double FW — Ethical and inclusive use of data relating to disabled people](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md)
