# Utilities

[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.

## Guide directory

- [Border](#psds-doc-0081)
- [Clearfix](#psds-doc-0082)
- [Display](#psds-doc-0083)
- [Colour](#psds-doc-0084)
- [Flex](#psds-doc-0085)
- [Float](#psds-doc-0086)
- [Font size and family](#psds-doc-0087)
- [Height and width](#psds-doc-0088)
- [Layout grid](#psds-doc-0089)
- [List reset](#psds-doc-0090)
- [Margin and padding](#psds-doc-0091)
- [Outline](#psds-doc-0092)
- [Paragraph styles](#psds-doc-0093)
- [Shadow](#psds-doc-0094)
- [Text styles](#psds-doc-0095)
- [Utilities](#psds-doc-0096)

<a id="psds-doc-0081"></a>
## Border

Document ID: [PSDS-DOC-0081](../../guidance/utilities/border.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0597](../../guidance/utilities/border.md#psds-test-0597) | At default, hover, focus and error states, verify border styling preserves a clear control boundary and exposes state without relying on colour alone. | No explicit requirement mapping |
| [PSDS-TEST-0598](../../guidance/utilities/border.md#psds-test-0598) | Repeat the check after combining this utility with the host’s component styles and responsive rules. Record the viewport or user setting and observed result. | No explicit requirement mapping |

<a id="psds-doc-0082"></a>
## Clearfix

Document ID: [PSDS-DOC-0082](../../guidance/utilities/clearfix.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0599](../../guidance/utilities/clearfix.md#psds-test-0599) | Inspect the example with and without the clearfix class. With the class applied, the parent border encloses the floated label and the following paragraph starts below it. | No explicit requirement mapping |
| [PSDS-TEST-0600](../../guidance/utilities/clearfix.md#psds-test-0600) | At a narrow width and with enlarged text, check that the label remains visible and the following paragraph is readable. | No explicit requirement mapping |
| [PSDS-TEST-0601](../../guidance/utilities/clearfix.md#psds-test-0601) | Read the example with a screen reader. The status precedes the instruction and the clearing box contributes no content. | No explicit requirement mapping |

<a id="psds-doc-0083"></a>
## Display

Document ID: [PSDS-DOC-0083](../../guidance/utilities/display.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0547](../../guidance/utilities/display.md#psds-req-0547) | Unavailable controls are absent from tab and reading order. If a focused control is hidden, focus moves to a meaningful visible location. | Expected outcome for this check | [PSDS-TEST-0602](../../guidance/utilities/display.md#psds-test-0602) |
| [PSDS-REQ-0548](../../guidance/utilities/display.md#psds-req-0548) | All three paragraphs can be read. The focus indicator is visible and the next Tab reaches the link after the region. | Expected outcome for this check | [PSDS-TEST-0603](../../guidance/utilities/display.md#psds-test-0603) |
| [PSDS-REQ-0549](../../guidance/utilities/display.md#psds-req-0549) | The heading sticks only when there is space for it. The focused control and its indicator remain visible. | Expected outcome for this check | [PSDS-TEST-0604](../../guidance/utilities/display.md#psds-test-0604) |
| [PSDS-REQ-0550](../../guidance/utilities/display.md#psds-req-0550) | All controls remain reachable and visible, including when a fixed element and a sticky element overlap the same area. | Expected outcome for this check | [PSDS-TEST-0605](../../guidance/utilities/display.md#psds-test-0605) |
| [PSDS-REQ-0551](../../guidance/utilities/display.md#psds-req-0551) | An invisible control never receives focus or pointer input when unavailable. Text and controls stay readable without critical content or focus indicators being clipped. | Expected outcome for this check | [PSDS-TEST-0606](../../guidance/utilities/display.md#psds-test-0606) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0602](../../guidance/utilities/display.md#psds-test-0602) | Visibility and focus | [PSDS-REQ-0547](../../guidance/utilities/display.md#psds-req-0547) |
| [PSDS-TEST-0603](../../guidance/utilities/display.md#psds-test-0603) | Keyboard scrolling | [PSDS-REQ-0548](../../guidance/utilities/display.md#psds-req-0548) |
| [PSDS-TEST-0604](../../guidance/utilities/display.md#psds-test-0604) | Sticky behaviour | [PSDS-REQ-0549](../../guidance/utilities/display.md#psds-req-0549) |
| [PSDS-TEST-0605](../../guidance/utilities/display.md#psds-test-0605) | Fixed elements and overlap | [PSDS-REQ-0550](../../guidance/utilities/display.md#psds-req-0550) |
| [PSDS-TEST-0606](../../guidance/utilities/display.md#psds-test-0606) | Transparency and clipping | [PSDS-REQ-0551](../../guidance/utilities/display.md#psds-req-0551) |

<a id="psds-doc-0084"></a>
## Colour

Document ID: [PSDS-DOC-0084](../../guidance/utilities/example_colours.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0607](../../guidance/utilities/example_colours.md#psds-test-0607) | Check computed foreground and background pairs in each state against the applicable contrast requirement. Verify state remains intelligible without colour. | No explicit requirement mapping |
| [PSDS-TEST-0608](../../guidance/utilities/example_colours.md#psds-test-0608) | Repeat the check after combining this utility with the host’s component styles and responsive rules. Record the viewport or user setting and observed result. | No explicit requirement mapping |

<a id="psds-doc-0085"></a>
## Flex

Document ID: [PSDS-DOC-0085](../../guidance/utilities/flex.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0552](../../guidance/utilities/flex.md#psds-req-0552) | Actions wrap without overlapping or disappearing. Tab reaches Continue before Get help, and both focus indicators remain visible. | Expected outcome for this check | [PSDS-TEST-0609](../../guidance/utilities/flex.md#psds-test-0609) |
| [PSDS-REQ-0553](../../guidance/utilities/flex.md#psds-req-0553) | Panels sit side by side when wide and stack when narrow. The reference wraps without clipping or forcing horizontal page scroll. | Expected outcome for this check | [PSDS-TEST-0610](../../guidance/utilities/flex.md#psds-test-0610) |
| [PSDS-REQ-0554](../../guidance/utilities/flex.md#psds-req-0554) | The content remains meaningful. Instructions precede the controls they describe, and actions that depend on each other remain in a usable order. | Expected outcome for this check | [PSDS-TEST-0611](../../guidance/utilities/flex.md#psds-test-0611) |
| [PSDS-REQ-0555](../../guidance/utilities/flex.md#psds-req-0555) | Labels remain readable, inline start follows the writing direction, and alignment preserves the intended content relationships. | Expected outcome for this check | [PSDS-TEST-0612](../../guidance/utilities/flex.md#psds-test-0612) |
| [PSDS-REQ-0556](../../guidance/utilities/flex.md#psds-req-0556) | Targets remain distinct, labels are readable and no focus indicator is clipped. | Expected outcome for this check | [PSDS-TEST-0613](../../guidance/utilities/flex.md#psds-test-0613) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0609](../../guidance/utilities/flex.md#psds-test-0609) | Wrapping actions | [PSDS-REQ-0552](../../guidance/utilities/flex.md#psds-req-0552) |
| [PSDS-TEST-0610](../../guidance/utilities/flex.md#psds-test-0610) | Flexible panel sizes | [PSDS-REQ-0553](../../guidance/utilities/flex.md#psds-req-0553) |
| [PSDS-TEST-0611](../../guidance/utilities/flex.md#psds-test-0611) | Reading order | [PSDS-REQ-0554](../../guidance/utilities/flex.md#psds-req-0554) |
| [PSDS-TEST-0612](../../guidance/utilities/flex.md#psds-test-0612) | Localisation and direction | [PSDS-REQ-0555](../../guidance/utilities/flex.md#psds-req-0555) |
| [PSDS-TEST-0613](../../guidance/utilities/flex.md#psds-test-0613) | Alignment and focus | [PSDS-REQ-0556](../../guidance/utilities/flex.md#psds-req-0556) |

<a id="psds-doc-0086"></a>
## Float

Document ID: [PSDS-DOC-0086](../../guidance/utilities/float.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0614](../../guidance/utilities/float.md#psds-test-0614) | Render the example at a container width above and below 32 rem. The estimate sits beside the paragraph at the wider width and above it at the narrower width. | No explicit requirement mapping |
| [PSDS-TEST-0615](../../guidance/utilities/float.md#psds-test-0615) | Switch the writing direction to right-to-left and enlarge text. The estimate moves to the inline start edge at the wider width, and the text remains readable without clipping. | No explicit requirement mapping |
| [PSDS-TEST-0616](../../guidance/utilities/float.md#psds-test-0616) | Read the example using a screen reader. The heading, estimate and paragraph follow the same order as the markup. | No explicit requirement mapping |

<a id="psds-doc-0087"></a>
## Font size and family

Document ID: [PSDS-DOC-0087](../../guidance/utilities/font-size-and-family.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0557](../../guidance/utilities/font-size-and-family.md#psds-req-0557) | Heading levels reflect the content hierarchy. The label and hint are associated with their field and remain visually distinguishable. | Expected outcome for this check | [PSDS-TEST-0617](../../guidance/utilities/font-size-and-family.md#psds-test-0617) |
| [PSDS-REQ-0558](../../guidance/utilities/font-size-and-family.md#psds-req-0558) | Text remains readable. Required characters render, joining and direction work, and labels and controls still fit. | Expected outcome for this check | [PSDS-TEST-0618](../../guidance/utilities/font-size-and-family.md#psds-test-0618) |
| [PSDS-REQ-0559](../../guidance/utilities/font-size-and-family.md#psds-req-0559) | Record systematic misread characters and where users hesitate. Review the family, size or reference format if confusion affects the task. | Expected outcome for this check | [PSDS-TEST-0619](../../guidance/utilities/font-size-and-family.md#psds-test-0619) |
| [PSDS-REQ-0560](../../guidance/utilities/font-size-and-family.md#psds-req-0560) | Text remains readable and functionality is available without clipping or overlap. | Expected outcome for this check | [PSDS-TEST-0620](../../guidance/utilities/font-size-and-family.md#psds-test-0620) |
| [PSDS-REQ-0561](../../guidance/utilities/font-size-and-family.md#psds-req-0561) | The service content reflows without requiring horizontal page scrolling for ordinary text and controls. | Expected outcome for this check | [PSDS-TEST-0621](../../guidance/utilities/font-size-and-family.md#psds-test-0621) |
| [PSDS-REQ-0562](../../guidance/utilities/font-size-and-family.md#psds-req-0562) | Content and functionality remain available with the overrides applied. The service can retain its own default spacing. | Expected outcome for this check | [PSDS-TEST-0622](../../guidance/utilities/font-size-and-family.md#psds-test-0622) |
| [PSDS-REQ-0563](../../guidance/utilities/font-size-and-family.md#psds-req-0563) | The text meets the applicable contrast threshold at the actual rendered size and weight. | Expected outcome for this check | [PSDS-TEST-0623](../../guidance/utilities/font-size-and-family.md#psds-test-0623) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0617](../../guidance/utilities/font-size-and-family.md#psds-test-0617) | Hierarchy and labels | [PSDS-REQ-0557](../../guidance/utilities/font-size-and-family.md#psds-req-0557) |
| [PSDS-TEST-0618](../../guidance/utilities/font-size-and-family.md#psds-test-0618) | Fallback and script coverage | [PSDS-REQ-0558](../../guidance/utilities/font-size-and-family.md#psds-req-0558) |
| [PSDS-TEST-0619](../../guidance/utilities/font-size-and-family.md#psds-test-0619) | Character distinction | [PSDS-REQ-0559](../../guidance/utilities/font-size-and-family.md#psds-req-0559) |
| [PSDS-TEST-0620](../../guidance/utilities/font-size-and-family.md#psds-test-0620) | Resize text | [PSDS-REQ-0560](../../guidance/utilities/font-size-and-family.md#psds-req-0560) |
| [PSDS-TEST-0621](../../guidance/utilities/font-size-and-family.md#psds-test-0621) | Reflow | [PSDS-REQ-0561](../../guidance/utilities/font-size-and-family.md#psds-req-0561) |
| [PSDS-TEST-0622](../../guidance/utilities/font-size-and-family.md#psds-test-0622) | Text spacing | [PSDS-REQ-0562](../../guidance/utilities/font-size-and-family.md#psds-req-0562) |
| [PSDS-TEST-0623](../../guidance/utilities/font-size-and-family.md#psds-test-0623) | Contrast | [PSDS-REQ-0563](../../guidance/utilities/font-size-and-family.md#psds-req-0563) |

<a id="psds-doc-0088"></a>
## Height and width

Document ID: [PSDS-DOC-0088](../../guidance/utilities/height-and-width.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0564](../../guidance/utilities/height-and-width.md#psds-req-0564) | Ordinary text and controls wrap without loss or horizontal page scrolling. | Expected outcome for this check | [PSDS-TEST-0624](../../guidance/utilities/height-and-width.md#psds-test-0624) |
| [PSDS-REQ-0565](../../guidance/utilities/height-and-width.md#psds-req-0565) | The notice and link grow as needed. Text and focus indicators stay visible, and the link still works. | Expected outcome for this check | [PSDS-TEST-0625](../../guidance/utilities/height-and-width.md#psds-test-0625) |
| [PSDS-REQ-0566](../../guidance/utilities/height-and-width.md#psds-req-0566) | Users can reach, read and operate all content, including the last control. Keyboard focus does not get clipped. | Expected outcome for this check | [PSDS-TEST-0626](../../guidance/utilities/height-and-width.md#psds-test-0626) |
| [PSDS-REQ-0567](../../guidance/utilities/height-and-width.md#psds-req-0567) | The decorative frame preserves its intended proportions. Cropping meaningful media does not remove information users need. | Expected outcome for this check | [PSDS-TEST-0627](../../guidance/utilities/height-and-width.md#psds-test-0627) |
| [PSDS-REQ-0568](../../guidance/utilities/height-and-width.md#psds-req-0568) | The appointment status is still available as text. The decorations add no spoken content. | Expected outcome for this check | [PSDS-TEST-0628](../../guidance/utilities/height-and-width.md#psds-test-0628) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0624](../../guidance/utilities/height-and-width.md#psds-test-0624) | Reflow | [PSDS-REQ-0564](../../guidance/utilities/height-and-width.md#psds-req-0564) |
| [PSDS-TEST-0625](../../guidance/utilities/height-and-width.md#psds-test-0625) | Enlarged text | [PSDS-REQ-0565](../../guidance/utilities/height-and-width.md#psds-req-0565) |
| [PSDS-TEST-0626](../../guidance/utilities/height-and-width.md#psds-test-0626) | Overflow and viewport sizing | [PSDS-REQ-0566](../../guidance/utilities/height-and-width.md#psds-req-0566) |
| [PSDS-TEST-0627](../../guidance/utilities/height-and-width.md#psds-test-0627) | Ratio and cropping | [PSDS-REQ-0567](../../guidance/utilities/height-and-width.md#psds-req-0567) |
| [PSDS-TEST-0628](../../guidance/utilities/height-and-width.md#psds-test-0628) | Status without decoration | [PSDS-REQ-0568](../../guidance/utilities/height-and-width.md#psds-req-0568) |

<a id="psds-doc-0089"></a>
## Layout grid

Document ID: [PSDS-DOC-0089](../../guidance/utilities/layout-grid.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0569](../../guidance/utilities/layout-grid.md#psds-req-0569) | The sections stack below the breakpoint and appear side by side from it upwards. Text and controls remain available without horizontal page scrolling. | Expected outcome for this check | [PSDS-TEST-0629](../../guidance/utilities/layout-grid.md#psds-test-0629) |
| [PSDS-REQ-0570](../../guidance/utilities/layout-grid.md#psds-req-0570) | Application details and their link precede application help and its link. Each link reaches its heading and focus stays visible. | Expected outcome for this check | [PSDS-TEST-0630](../../guidance/utilities/layout-grid.md#psds-test-0630) |
| [PSDS-REQ-0571](../../guidance/utilities/layout-grid.md#psds-req-0571) | The explanation takes the remaining space where it fits and wraps below the label when needed. Text stays readable. | Expected outcome for this check | [PSDS-TEST-0631](../../guidance/utilities/layout-grid.md#psds-test-0631) |
| [PSDS-REQ-0572](../../guidance/utilities/layout-grid.md#psds-req-0572) | Columns remain within the page. Gutters preserve separation and focus visibility, and offsets leave space at the intended edge. | Expected outcome for this check | [PSDS-TEST-0632](../../guidance/utilities/layout-grid.md#psds-test-0632) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0629](../../guidance/utilities/layout-grid.md#psds-test-0629) | Breakpoints and reflow | [PSDS-REQ-0569](../../guidance/utilities/layout-grid.md#psds-req-0569) |
| [PSDS-TEST-0630](../../guidance/utilities/layout-grid.md#psds-test-0630) | Reading and focus order | [PSDS-REQ-0570](../../guidance/utilities/layout-grid.md#psds-req-0570) |
| [PSDS-TEST-0631](../../guidance/utilities/layout-grid.md#psds-test-0631) | Sizing to content | [PSDS-REQ-0571](../../guidance/utilities/layout-grid.md#psds-req-0571) |
| [PSDS-TEST-0632](../../guidance/utilities/layout-grid.md#psds-test-0632) | Gutters and offsets | [PSDS-REQ-0572](../../guidance/utilities/layout-grid.md#psds-req-0572) |

<a id="psds-doc-0090"></a>
## List reset

Document ID: [PSDS-DOC-0090](../../guidance/utilities/list-reset.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0633](../../guidance/utilities/list-reset.md#psds-test-0633) | With CSS enabled, verify that the markers and indentation are removed and that the links still look like a group. | No explicit requirement mapping |
| [PSDS-TEST-0634](../../guidance/utilities/list-reset.md#psds-test-0634) | With a screen reader, verify that the list and both items are available, including in Safari with VoiceOver if that pairing is supported. | No explicit requirement mapping |
| [PSDS-TEST-0635](../../guidance/utilities/list-reset.md#psds-test-0635) | Tab through both links and activate them. Each link reaches its matching heading and keyboard focus remains visible. | No explicit requirement mapping |

<a id="psds-doc-0091"></a>
## Margin and padding

Document ID: [PSDS-DOC-0091](../../guidance/utilities/margin-and-padding.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0573](../../guidance/utilities/margin-and-padding.md#psds-req-0573) | The visible spacing keeps each hint with its label and input. The label and hint are programmatically associated with the intended field. | Expected outcome for this check | [PSDS-TEST-0636](../../guidance/utilities/margin-and-padding.md#psds-test-0636) |
| [PSDS-REQ-0574](../../guidance/utilities/margin-and-padding.md#psds-req-0574) | Text and controls fit without overlap or lost functionality, and ordinary content needs no horizontal page scroll. | Expected outcome for this check | [PSDS-TEST-0637](../../guidance/utilities/margin-and-padding.md#psds-test-0637) |
| [PSDS-REQ-0575](../../guidance/utilities/margin-and-padding.md#psds-req-0575) | Text and controls can grow. All content and functions remain available. | Expected outcome for this check | [PSDS-TEST-0638](../../guidance/utilities/margin-and-padding.md#psds-test-0638) |
| [PSDS-REQ-0576](../../guidance/utilities/margin-and-padding.md#psds-req-0576) | Focus is visible and unclipped. The links remain independently operable and each reaches the intended heading. | Expected outcome for this check | [PSDS-TEST-0639](../../guidance/utilities/margin-and-padding.md#psds-test-0639) |
| [PSDS-REQ-0577](../../guidance/utilities/margin-and-padding.md#psds-req-0577) | Space follows the intended edge. Content, focus indicators and adjacent controls remain visible and usable. | Expected outcome for this check | [PSDS-TEST-0640](../../guidance/utilities/margin-and-padding.md#psds-test-0640) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0636](../../guidance/utilities/margin-and-padding.md#psds-test-0636) | Grouping and relationships | [PSDS-REQ-0573](../../guidance/utilities/margin-and-padding.md#psds-req-0573) |
| [PSDS-TEST-0637](../../guidance/utilities/margin-and-padding.md#psds-test-0637) | Reflow and enlargement | [PSDS-REQ-0574](../../guidance/utilities/margin-and-padding.md#psds-req-0574) |
| [PSDS-TEST-0638](../../guidance/utilities/margin-and-padding.md#psds-test-0638) | Text-spacing overrides | [PSDS-REQ-0575](../../guidance/utilities/margin-and-padding.md#psds-req-0575) |
| [PSDS-TEST-0639](../../guidance/utilities/margin-and-padding.md#psds-test-0639) | Focus and touch targets | [PSDS-REQ-0576](../../guidance/utilities/margin-and-padding.md#psds-req-0576) |
| [PSDS-TEST-0640](../../guidance/utilities/margin-and-padding.md#psds-test-0640) | Direction and overlap | [PSDS-REQ-0577](../../guidance/utilities/margin-and-padding.md#psds-req-0577) |

<a id="psds-doc-0092"></a>
## Outline

Document ID: [PSDS-DOC-0092](../../guidance/utilities/outline.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0578](../../guidance/utilities/outline.md#psds-req-0578) | The focused control has a clear indicator for as long as it holds keyboard focus. Status and selection cues remain distinguishable. | Expected outcome for this check | [PSDS-TEST-0641](../../guidance/utilities/outline.md#psds-test-0641) |
| [PSDS-REQ-0579](../../guidance/utilities/outline.md#psds-req-0579) | The focus indicator is discernible and meets the applicable 3:1 non-text contrast requirement. | Expected outcome for this check | [PSDS-TEST-0642](../../guidance/utilities/outline.md#psds-test-0642) |
| [PSDS-REQ-0580](../../guidance/utilities/outline.md#psds-req-0580) | The control with keyboard focus can still be identified through its outline or another visible treatment. | Expected outcome for this check | [PSDS-TEST-0643](../../guidance/utilities/outline.md#psds-test-0643) |
| [PSDS-REQ-0581](../../guidance/utilities/outline.md#psds-req-0581) | The focused component stays reachable and is not completely hidden by author-created content. Its focus indicator remains visible. | Expected outcome for this check | [PSDS-TEST-0644](../../guidance/utilities/outline.md#psds-test-0644) |
| [PSDS-REQ-0582](../../guidance/utilities/outline.md#psds-req-0582) | The heading communicates the status. The notice adds no tab stop and the next action keeps a visible focus indicator. | Expected outcome for this check | [PSDS-TEST-0645](../../guidance/utilities/outline.md#psds-test-0645) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0641](../../guidance/utilities/outline.md#psds-test-0641) | Visible keyboard focus | [PSDS-REQ-0578](../../guidance/utilities/outline.md#psds-req-0578) |
| [PSDS-TEST-0642](../../guidance/utilities/outline.md#psds-test-0642) | Contrast | [PSDS-REQ-0579](../../guidance/utilities/outline.md#psds-req-0579) |
| [PSDS-TEST-0643](../../guidance/utilities/outline.md#psds-test-0643) | Forced colours | [PSDS-REQ-0580](../../guidance/utilities/outline.md#psds-req-0580) |
| [PSDS-TEST-0644](../../guidance/utilities/outline.md#psds-test-0644) | Clipping and overlap | [PSDS-REQ-0581](../../guidance/utilities/outline.md#psds-req-0581) |
| [PSDS-TEST-0645](../../guidance/utilities/outline.md#psds-test-0645) | Persistent emphasis | [PSDS-REQ-0582](../../guidance/utilities/outline.md#psds-req-0582) |

<a id="psds-doc-0093"></a>
## Paragraph styles

Document ID: [PSDS-DOC-0093](../../guidance/utilities/paragraph-styles.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0646](../../guidance/utilities/paragraph-styles.md#psds-test-0646) | Apply custom text spacing and enlarge text. Paragraph alignment, spacing and line length remain readable with no lost content. | No explicit requirement mapping |
| [PSDS-TEST-0647](../../guidance/utilities/paragraph-styles.md#psds-test-0647) | Repeat the check after combining this utility with the host’s component styles and responsive rules. Record the viewport or user setting and observed result. | No explicit requirement mapping |

<a id="psds-doc-0094"></a>
## Shadow

Document ID: [PSDS-DOC-0094](../../guidance/utilities/shadow.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0648](../../guidance/utilities/shadow.md#psds-test-0648) | Use forced colours and turn off shadows. Interactive boundaries and focus remain identifiable through other visual cues. | No explicit requirement mapping |
| [PSDS-TEST-0649](../../guidance/utilities/shadow.md#psds-test-0649) | Repeat the check after combining this utility with the host’s component styles and responsive rules. Record the viewport or user setting and observed result. | No explicit requirement mapping |

<a id="psds-doc-0095"></a>
## Text styles

Document ID: [PSDS-DOC-0095](../../guidance/utilities/text-styles.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0031](../../guidance/utilities/text-styles.md#psds-req-0031) | Use tabular numerals where lining up digits helps people compare values in a column. The font must support the feature or already provide suitable numeral widths. Align comparable values … (excerpt; read source) | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0583](../../guidance/utilities/text-styles.md#psds-req-0583) | The words and HTML preserve the intended meaning. Important states and changes are understandable without a decoration or colour difference. | Expected outcome for this check | [PSDS-TEST-0650](../../guidance/utilities/text-styles.md#psds-test-0650) |
| [PSDS-REQ-0584](../../guidance/utilities/text-styles.md#psds-req-0584) | The link is visibly identifiable in running text, its text remains readable, and keyboard focus is clear. | Expected outcome for this check | [PSDS-TEST-0651](../../guidance/utilities/text-styles.md#psds-test-0651) |
| [PSDS-REQ-0585](../../guidance/utilities/text-styles.md#psds-req-0585) | Amounts are readable and comparable. Their meaning remains clear from the text and headers if the digits do not have equal widths. | Expected outcome for this check | [PSDS-TEST-0652](../../guidance/utilities/text-styles.md#psds-test-0652) |
| [PSDS-REQ-0586](../../guidance/utilities/text-styles.md#psds-req-0586) | Wrapping preserves content and operation. Required text is not cut off by whitespace rules. | Expected outcome for this check | [PSDS-TEST-0653](../../guidance/utilities/text-styles.md#psds-test-0653) |
| [PSDS-REQ-0587](../../guidance/utilities/text-styles.md#psds-req-0587) | Text and controls remain readable and usable. Spacing changes do not hide text or targets. | Expected outcome for this check | [PSDS-TEST-0654](../../guidance/utilities/text-styles.md#psds-test-0654) |
| [PSDS-REQ-0588](../../guidance/utilities/text-styles.md#psds-req-0588) | Necessary distinctions, labels and digits stay readable. Any deliberate case transformation follows the intended language. | Expected outcome for this check | [PSDS-TEST-0655](../../guidance/utilities/text-styles.md#psds-test-0655) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0650](../../guidance/utilities/text-styles.md#psds-test-0650) | Meaning and hierarchy | [PSDS-REQ-0583](../../guidance/utilities/text-styles.md#psds-req-0583) |
| [PSDS-TEST-0651](../../guidance/utilities/text-styles.md#psds-test-0651) | Link and focus states | [PSDS-REQ-0584](../../guidance/utilities/text-styles.md#psds-req-0584) |
| [PSDS-TEST-0652](../../guidance/utilities/text-styles.md#psds-test-0652) | Numerals and table headers | [PSDS-REQ-0585](../../guidance/utilities/text-styles.md#psds-req-0585) |
| [PSDS-TEST-0653](../../guidance/utilities/text-styles.md#psds-test-0653) | Reflow and whitespace | [PSDS-REQ-0586](../../guidance/utilities/text-styles.md#psds-req-0586) |
| [PSDS-TEST-0654](../../guidance/utilities/text-styles.md#psds-test-0654) | Text-spacing overrides | [PSDS-REQ-0587](../../guidance/utilities/text-styles.md#psds-req-0587) |
| [PSDS-TEST-0655](../../guidance/utilities/text-styles.md#psds-test-0655) | Localised case and glyphs | [PSDS-REQ-0588](../../guidance/utilities/text-styles.md#psds-req-0588) |

<a id="psds-doc-0096"></a>
## Utilities

Document ID: [PSDS-DOC-0096](../../guidance/utilities.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0032](../../guidance/utilities.md#psds-req-0032) | Custom breakpoints | Requirement entry; no separate status recorded | No mapping recorded |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0656](../../guidance/utilities.md#psds-test-0656) | Use one utility in each intended display state and breakpoint. The computed styling is scoped as intended and reading order and keyboard access remain intact. | No explicit requirement mapping |
| [PSDS-TEST-0657](../../guidance/utilities.md#psds-test-0657) | Combine the utilities with component styles and verify custom text spacing, zoom and forced colours at the page level. | No explicit requirement mapping |
