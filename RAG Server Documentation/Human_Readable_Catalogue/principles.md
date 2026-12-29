# Principles and methods

[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.

## Guide directory

- [Design principles](#psds-doc-0001)
- [Using a design system](#psds-doc-0002)
- [Trauma-informed and cognitive design](#psds-doc-0003)
- [Integrated accessibility](#psds-doc-0004)
- [Strategies in accessibility testing](#psds-doc-0005)
- [Testing techniques](#psds-doc-0006)

<a id="psds-doc-0001"></a>
## Design principles

Document ID: [PSDS-DOC-0001](../../guidance/principles/design-principles.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0029](../../guidance/principles/design-principles.md#psds-req-0029) | Real user needs should inform product decisions. | Requirement entry; no separate status recorded | No mapping recorded |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0564](../../guidance/principles/design-principles.md#psds-test-0564) | Trace one design decision to a user need and show the user research or feedback used to verify it. | No explicit requirement mapping |
| [PSDS-TEST-0565](../../guidance/principles/design-principles.md#psds-test-0565) | Complete the same task with keyboard, touch and a screen reader where supported. Verify continuity between steps and a usable feedback route. | No explicit requirement mapping |

<a id="psds-doc-0002"></a>
## Using a design system

Document ID: [PSDS-DOC-0002](../../guidance/principles/using-a-design-system.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0582](../../guidance/principles/using-a-design-system.md#psds-test-0582) | Integrate one component using the host tokens and test its normal, focus and error states in a real service page. | No explicit requirement mapping |
| [PSDS-TEST-0583](../../guidance/principles/using-a-design-system.md#psds-test-0583) | Verify that the adopted component continues to work when combined with other patterns and that any host adjustments are documented. | No explicit requirement mapping |

<a id="psds-doc-0003"></a>
## Trauma-informed and cognitive design

Document ID: [PSDS-DOC-0003](../../guidance/principles/trauma-informed-and-cognitive-design.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0001](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-req-0001-honour-the-reminder-choice) | Honour the reminder choice | Requirement entry; no separate status recorded | [PSDS-TEST-0001](../../guidance/principles/testing-techniques.md#psds-test-0001-verify-reminder-delivery) |
| [PSDS-REQ-0002](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-req-0002-preserve-draft-recovery) | Preserve draft recovery | Requirement entry; no separate status recorded | [PSDS-TEST-0002](../../guidance/principles/testing-techniques.md#psds-test-0002-verify-draft-recovery) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0577](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-test-0577) | Start from a search result. Can the person find the right service and explain their next step before disclosing personal details? | No explicit requirement mapping |
| [PSDS-TEST-0578](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-test-0578) | Pause at a sensitive question. Can they tell why it is asked, who will see the answer and what happens if they leave it blank? | No explicit requirement mapping |
| [PSDS-TEST-0579](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-test-0579) | Interrupt a draft and return later. Can they recognise what was saved, what was submitted and what remains to do? | No explicit requirement mapping |
| [PSDS-TEST-0580](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-test-0580) | Walk through a handoff with frontline staff using fictional details. Does the receiving team get only the information described to the person? Can the person get help without repeating an … (excerpt; read source) | No explicit requirement mapping |
| [PSDS-TEST-0581](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-test-0581) | Ask where the person felt uncertain, rushed or exposed. Record the barrier, the change and the result of retesting. Completion alone tells the team little about how the process felt. | No explicit requirement mapping |

<a id="psds-doc-0004"></a>
## Integrated accessibility

Document ID: [PSDS-DOC-0004](../../guidance/principles/integrated-accessibility.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0536](../../guidance/principles/integrated-accessibility.md#psds-req-0536) | The link takes the user to the affected field. The error message is available from the field and the other answers remain in place. | Expected outcome for this check | [PSDS-TEST-0566](../../guidance/principles/integrated-accessibility.md#psds-test-0566) |
| [PSDS-REQ-0537](../../guidance/principles/integrated-accessibility.md#psds-req-0537) | The participant can find the relevant field, understand the error and continue. Record barriers and assistance observed. | Expected outcome for this check | [PSDS-TEST-0567](../../guidance/principles/integrated-accessibility.md#psds-test-0567) |
| [PSDS-REQ-0538](../../guidance/principles/integrated-accessibility.md#psds-req-0538) | The summary and error are easy to locate, the affected field is identifiable without colour alone and focus is visible. | Expected outcome for this check | [PSDS-TEST-0568](../../guidance/principles/integrated-accessibility.md#psds-test-0568) |
| [PSDS-REQ-0539](../../guidance/principles/integrated-accessibility.md#psds-req-0539) | Both messages identify the same problem and provide a specific correction in plain language. | Expected outcome for this check | [PSDS-TEST-0569](../../guidance/principles/integrated-accessibility.md#psds-test-0569) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0566](../../guidance/principles/integrated-accessibility.md#psds-test-0566) | Implementation | [PSDS-REQ-0536](../../guidance/principles/integrated-accessibility.md#psds-req-0536) |
| [PSDS-TEST-0567](../../guidance/principles/integrated-accessibility.md#psds-test-0567) | Usability | [PSDS-REQ-0537](../../guidance/principles/integrated-accessibility.md#psds-req-0537) |
| [PSDS-TEST-0568](../../guidance/principles/integrated-accessibility.md#psds-test-0568) | Interface | [PSDS-REQ-0538](../../guidance/principles/integrated-accessibility.md#psds-req-0538) |
| [PSDS-TEST-0569](../../guidance/principles/integrated-accessibility.md#psds-test-0569) | Content | [PSDS-REQ-0539](../../guidance/principles/integrated-accessibility.md#psds-req-0539) |

<a id="psds-doc-0005"></a>
## Strategies in accessibility testing

Document ID: [PSDS-DOC-0005](../../guidance/principles/strategies-in-accessibility-testing.md).

No requirement or test IDs are registered against this guide. Read the source for its scope.

<a id="psds-doc-0006"></a>
## Testing techniques

Document ID: [PSDS-DOC-0006](../../guidance/principles/testing-techniques.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0540](../../guidance/principles/testing-techniques.md#psds-req-0540) | Users can reach and operate every control needed for the task. Focus is visible, follows a meaningful order and has a predictable destination when the interface changes. Users can leave … (excerpt; read source) | Expected outcome for this check | [PSDS-TEST-0570](../../guidance/principles/testing-techniques.md#psds-test-0570) |
| [PSDS-REQ-0541](../../guidance/principles/testing-techniques.md#psds-req-0541) | Users can operate the necessary controls and complete the task using the available alternatives. Targets and any applicable spacing meet the agreed baseline. Pointer Gestures · Dragging Movements | Expected outcome for this check | [PSDS-TEST-0571](../../guidance/principles/testing-techniques.md#psds-test-0571) |
| [PSDS-REQ-0542](../../guidance/principles/testing-techniques.md#psds-req-0542) | Applicable contrast requirements are met. Users can identify controls, focus, errors and status without relying on colour alone. | Expected outcome for this check | [PSDS-TEST-0572](../../guidance/principles/testing-techniques.md#psds-test-0572) |
| [PSDS-REQ-0543](../../guidance/principles/testing-techniques.md#psds-req-0543) | Content and controls remain available. Ordinary text and controls reflow without horizontal page scrolling. Any content that needs a two-dimensional layout is checked within the applicable … (excerpt; read source) | Expected outcome for this check | [PSDS-TEST-0573](../../guidance/principles/testing-techniques.md#psds-test-0573) |
| [PSDS-REQ-0544](../../guidance/principles/testing-techniques.md#psds-req-0544) | The page and next action are identifiable. Labels and errors make sense, and image alternatives convey the relevant meaning or function. Decorative images can be skipped. W3C alt decision tree | Expected outcome for this check | [PSDS-TEST-0574](../../guidance/principles/testing-techniques.md#psds-test-0574) |
| [PSDS-REQ-0545](../../guidance/principles/testing-techniques.md#psds-req-0545) | Users can operate the player and obtain the relevant information through appropriate captions, transcripts or audio description. Planning accessible audio and video | Expected outcome for this check | [PSDS-TEST-0575](../../guidance/principles/testing-techniques.md#psds-test-0575) |
| [PSDS-REQ-0546](../../guidance/principles/testing-techniques.md#psds-req-0546) | Essential information and the agreed recovery or fallback route remain available where the service promises them. Record dependencies and failures that affect the task. | Expected outcome for this check | [PSDS-TEST-0576](../../guidance/principles/testing-techniques.md#psds-test-0576) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0001](../../guidance/principles/testing-techniques.md#psds-test-0001-verify-reminder-delivery) | Verify reminder delivery | [PSDS-REQ-0001](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-req-0001-honour-the-reminder-choice) |
| [PSDS-TEST-0002](../../guidance/principles/testing-techniques.md#psds-test-0002-verify-draft-recovery) | Verify draft recovery | [PSDS-REQ-0002](../../guidance/principles/trauma-informed-and-cognitive-design.md#psds-req-0002-preserve-draft-recovery) |
| [PSDS-TEST-0570](../../guidance/principles/testing-techniques.md#psds-test-0570) | Keyboard | [PSDS-REQ-0540](../../guidance/principles/testing-techniques.md#psds-req-0540) |
| [PSDS-TEST-0571](../../guidance/principles/testing-techniques.md#psds-test-0571) | Touch and pointer | [PSDS-REQ-0541](../../guidance/principles/testing-techniques.md#psds-req-0541) |
| [PSDS-TEST-0572](../../guidance/principles/testing-techniques.md#psds-test-0572) | Contrast and visual alternatives | [PSDS-REQ-0542](../../guidance/principles/testing-techniques.md#psds-req-0542) |
| [PSDS-TEST-0573](../../guidance/principles/testing-techniques.md#psds-test-0573) | Resize, reflow and text spacing | [PSDS-REQ-0543](../../guidance/principles/testing-techniques.md#psds-req-0543) |
| [PSDS-TEST-0574](../../guidance/principles/testing-techniques.md#psds-test-0574) | Structure and content | [PSDS-REQ-0544](../../guidance/principles/testing-techniques.md#psds-req-0544) |
| [PSDS-TEST-0575](../../guidance/principles/testing-techniques.md#psds-test-0575) | Media | [PSDS-REQ-0545](../../guidance/principles/testing-techniques.md#psds-req-0545) |
| [PSDS-TEST-0576](../../guidance/principles/testing-techniques.md#psds-test-0576) | Restricted conditions | [PSDS-REQ-0546](../../guidance/principles/testing-techniques.md#psds-req-0546) |
