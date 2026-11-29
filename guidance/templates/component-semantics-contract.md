# Component semantics contract

Document ID: `PSDS-DOC-0099`

Template version 1.0. Complete one contract for each component variant whose behaviour differs. The designer and implementer agree the expected experience before building. QA uses those expectations to select tests and record results against the build. The worked examples below describe proposed behaviour for a web service.

## Copy into the service specification

| Field | What to record |
|---|---|
| Task and scope | User goal, component and variant, host platform and design system, relevant input and output methods. |
| Sources and decisions | Document IDs and Git commit, local decision and owner, applicable requirements and test IDs. |
| Meaning | Native element or host equivalent, role, visible label, source of accessible name, description and relationships. |
| State transitions | For each starting state, give the trigger, next state, action and observable feedback. Include unavailable, success and failure states where relevant. |
| Focus and recovery | Initial focus, navigation order, dismissal or retry, and destination when the original control disappears. |
| Verification and gaps | Pair each scenario with an expected observation and applicable test IDs. Identify local checks, unresolved decisions and owner. Record execution separately with build and environment. |

## Button pilot — save a draft

A person completing a council application wants to pause and return. Use a native button with the visible and accessible name “Save draft”. The service owner decides when saving is available. This example assumes a recoverable draft and an asynchronous save. Its source is Button (PSDS-DOC-0012) at revision `7e1abca50de475a1a41846d516c10531617decbb`.

| Trigger | Expected experience | Verification |
|---|---|---|
| Find and activate Save draft | Its name describes the action and its role is button. Enter, Space, pointer, touch and activation by spoken label start one save. | PSDS-TEST-0076 and PSDS-TEST-0084 cover meaning and role. Exercise activation locally. |
| Activate again while saving | Keep focus on the button, expose its temporary unavailability and suppress repeat submission. Show “Saving…” and expose status to assistive technology. | Local check: delay the response and activate twice. Inspect the request count and focus. |
| Save succeeds or fails | On confirmed success, report “Draft saved” and explain how to return. On failure, retain answers, explain that saving failed and enable retry. Make both messages available visually and to screen-reader speech or Braille. | Local check: simulate both responses, find the feedback again and retry after failure. |

The host team confirms the storage and return arrangements before promising recovery. If the service also offers an optional reminder, apply decision `psds-optional-draft-reminder`.

## Modal pilot — discard changes

A person editing an application can abandon their unsaved edits. Use a modal dialog named by its visible “Discard changes?” heading. Explain which edits will be lost. Use labelled buttons “Keep editing” and “Discard changes”. The service owner confirms that the previously saved draft remains available. Its source is Modal (PSDS-DOC-0035) at revision `7e1abca50de475a1a41846d516c10531617decbb`.

| Trigger | Expected experience | Verification |
|---|---|---|
| Open the dialog | Move focus to Keep editing. Expose the dialog name, role and consequence. Keep background controls unavailable while open. | PSDS-TEST-0348 checks the heading. Check the role, initial focus and background locally. |
| Navigate or cancel | Tab and Shift+Tab stay within the dialog. Escape or Keep editing closes it, preserves the edits and restores focus to the invoking control. Touch and speech users can activate Keep editing by its label. | PSDS-TEST-0341, PSDS-TEST-0343 and PSDS-TEST-0344. Verify preserved edits locally. |
| Confirm discard | Close the dialog and discard only the unsaved edits. If the invoking control has gone, move focus to the saved application heading. Communicate the outcome visually and through assistive technology. | PSDS-TEST-0344 covers return focus. Check the saved values and feedback locally. |

These pilots supply expected behaviour. The adopting service records the build, platform, supported assistive technology and observed results when it runs them.
