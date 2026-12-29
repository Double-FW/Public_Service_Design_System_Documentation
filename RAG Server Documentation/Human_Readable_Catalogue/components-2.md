# Components: Data visualisations to Input mask

[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.

## Guide directory

- [Data visualisations](#psds-doc-0018)
- [Date picker](#psds-doc-0019)
- [Date range picker](#psds-doc-0020)
- [File input](#psds-doc-0021)
- [Footer](#psds-doc-0022)
- [Form](#psds-doc-0023)
- [Header](#psds-doc-0024)
- [Icon](#psds-doc-0026)
- [Icon list](#psds-doc-0025)
- [Identifier](#psds-doc-0027)
- [In-page navigation](#psds-doc-0028)
- [Input mask](#psds-doc-0029)

<a id="psds-doc-0018"></a>
## Data visualisations

Document ID: [PSDS-DOC-0018](../../guidance/components/data-visualisations.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0145](../../guidance/components/data-visualisations.md#psds-test-0145) | Use keyboard and touch alone to find the same values, trends and filters as a mouse user. No essential value requires hover. | No explicit requirement mapping |
| [PSDS-TEST-0146](../../guidance/components/data-visualisations.md#psds-test-0146) | With a screen reader, find the chart title, summary, series, units and data table. Header associations and reading order make the figures interpretable. | No explicit requirement mapping |
| [PSDS-TEST-0147](../../guidance/components/data-visualisations.md#psds-test-0147) | Use greyscale and forced colours. Lines or groups remain distinguishable by labels, shape, pattern or line style. | No explicit requirement mapping |
| [PSDS-TEST-0148](../../guidance/components/data-visualisations.md#psds-test-0148) | Change a filter and compare chart, summary and table. All representations show the same selection and values. | No explicit requirement mapping |

<a id="psds-doc-0019"></a>
## Date picker

Document ID: [PSDS-DOC-0019](../../guidance/components/date-picker.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0006](../../guidance/components/date-picker.md#psds-req-0006) | Initialisation properties. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0175](../../guidance/components/date-picker.md#psds-req-0175) | Touch target size for all clickable elements meets height and width requirements. | Expected outcome for this check | [PSDS-TEST-0149](../../guidance/components/date-picker.md#psds-test-0149) |
| [PSDS-REQ-0176](../../guidance/components/date-picker.md#psds-req-0176) | Content doesn’t change before submission. | Expected outcome for this check | [PSDS-TEST-0150](../../guidance/components/date-picker.md#psds-test-0150) |
| [PSDS-REQ-0177](../../guidance/components/date-picker.md#psds-req-0177) | Errors are clearly identified. | Expected outcome for this check | [PSDS-TEST-0151](../../guidance/components/date-picker.md#psds-test-0151) |
| [PSDS-REQ-0178](../../guidance/components/date-picker.md#psds-req-0178) | Text instructions for the date picker are clear. | Expected outcome for this check | [PSDS-TEST-0152](../../guidance/components/date-picker.md#psds-test-0152) |
| [PSDS-REQ-0179](../../guidance/components/date-picker.md#psds-req-0179) | Date picker elements are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0153](../../guidance/components/date-picker.md#psds-test-0153) |
| [PSDS-REQ-0180](../../guidance/components/date-picker.md#psds-req-0180) | Using zoom does not obstruct the date picker. | Expected outcome for this check | [PSDS-TEST-0154](../../guidance/components/date-picker.md#psds-test-0154) |
| [PSDS-REQ-0181](../../guidance/components/date-picker.md#psds-req-0181) | Date picker elements are accessible using only keyboard. | Expected outcome for this check | [PSDS-TEST-0155](../../guidance/components/date-picker.md#psds-test-0155) |
| [PSDS-REQ-0182](../../guidance/components/date-picker.md#psds-req-0182) | Date picker does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0156](../../guidance/components/date-picker.md#psds-test-0156) |
| [PSDS-REQ-0183](../../guidance/components/date-picker.md#psds-req-0183) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0157](../../guidance/components/date-picker.md#psds-test-0157) |
| [PSDS-REQ-0184](../../guidance/components/date-picker.md#psds-req-0184) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0158](../../guidance/components/date-picker.md#psds-test-0158) |
| [PSDS-REQ-0185](../../guidance/components/date-picker.md#psds-req-0185) | Focus indicators have proper size, perimeter, and contrast. | Expected outcome for this check | [PSDS-TEST-0159](../../guidance/components/date-picker.md#psds-test-0159) |
| [PSDS-REQ-0186](../../guidance/components/date-picker.md#psds-req-0186) | Tabbing into the date picker doesn’t trigger a change of context. | Expected outcome for this check | [PSDS-TEST-0160](../../guidance/components/date-picker.md#psds-test-0160) |
| [PSDS-REQ-0187](../../guidance/components/date-picker.md#psds-req-0187) | Screen reader announces date picker elements. | Expected outcome for this check | [PSDS-TEST-0161](../../guidance/components/date-picker.md#psds-test-0161) |
| [PSDS-REQ-0188](../../guidance/components/date-picker.md#psds-req-0188) | Screen reader announces elements to match visual order on screen. | Expected outcome for this check | [PSDS-TEST-0162](../../guidance/components/date-picker.md#psds-test-0162) |
| [PSDS-REQ-0189](../../guidance/components/date-picker.md#psds-req-0189) | Screen reader announces date picker fields and their purpose. | Expected outcome for this check | [PSDS-TEST-0163](../../guidance/components/date-picker.md#psds-test-0163) |
| [PSDS-REQ-0190](../../guidance/components/date-picker.md#psds-req-0190) | Screen reader announces date picker component and date selection status. | Expected outcome for this check | [PSDS-TEST-0164](../../guidance/components/date-picker.md#psds-test-0164) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0149](../../guidance/components/date-picker.md#psds-test-0149) | Touch target size for all clickable elements meets height and width requirements. | [PSDS-REQ-0175](../../guidance/components/date-picker.md#psds-req-0175) |
| [PSDS-TEST-0150](../../guidance/components/date-picker.md#psds-test-0150) | Content doesn’t change before submission. | [PSDS-REQ-0176](../../guidance/components/date-picker.md#psds-req-0176) |
| [PSDS-TEST-0151](../../guidance/components/date-picker.md#psds-test-0151) | Errors are clearly identified. | [PSDS-REQ-0177](../../guidance/components/date-picker.md#psds-req-0177) |
| [PSDS-TEST-0152](../../guidance/components/date-picker.md#psds-test-0152) | Text instructions for the date picker are clear. | [PSDS-REQ-0178](../../guidance/components/date-picker.md#psds-req-0178) |
| [PSDS-TEST-0153](../../guidance/components/date-picker.md#psds-test-0153) | Date picker elements are visible and functional when screen is magnified. | [PSDS-REQ-0179](../../guidance/components/date-picker.md#psds-req-0179) |
| [PSDS-TEST-0154](../../guidance/components/date-picker.md#psds-test-0154) | Using zoom does not obstruct the date picker. | [PSDS-REQ-0180](../../guidance/components/date-picker.md#psds-req-0180) |
| [PSDS-TEST-0155](../../guidance/components/date-picker.md#psds-test-0155) | Date picker elements are accessible using only keyboard. | [PSDS-REQ-0181](../../guidance/components/date-picker.md#psds-req-0181) |
| [PSDS-TEST-0156](../../guidance/components/date-picker.md#psds-test-0156) | Date picker does not trap keyboard focus. | [PSDS-REQ-0182](../../guidance/components/date-picker.md#psds-req-0182) |
| [PSDS-TEST-0157](../../guidance/components/date-picker.md#psds-test-0157) | Focus follows logical content order. | [PSDS-REQ-0183](../../guidance/components/date-picker.md#psds-req-0183) |
| [PSDS-TEST-0158](../../guidance/components/date-picker.md#psds-test-0158) | Focus indicator is clearly visible. | [PSDS-REQ-0184](../../guidance/components/date-picker.md#psds-req-0184) |
| [PSDS-TEST-0159](../../guidance/components/date-picker.md#psds-test-0159) | Focus indicators have proper size, perimeter, and contrast. | [PSDS-REQ-0185](../../guidance/components/date-picker.md#psds-req-0185) |
| [PSDS-TEST-0160](../../guidance/components/date-picker.md#psds-test-0160) | Tabbing into the date picker doesn’t trigger a change of context. | [PSDS-REQ-0186](../../guidance/components/date-picker.md#psds-req-0186) |
| [PSDS-TEST-0161](../../guidance/components/date-picker.md#psds-test-0161) | Screen reader announces date picker elements. | [PSDS-REQ-0187](../../guidance/components/date-picker.md#psds-req-0187) |
| [PSDS-TEST-0162](../../guidance/components/date-picker.md#psds-test-0162) | Screen reader announces elements to match visual order on screen. | [PSDS-REQ-0188](../../guidance/components/date-picker.md#psds-req-0188) |
| [PSDS-TEST-0163](../../guidance/components/date-picker.md#psds-test-0163) | Screen reader announces date picker fields and their purpose. | [PSDS-REQ-0189](../../guidance/components/date-picker.md#psds-req-0189) |
| [PSDS-TEST-0164](../../guidance/components/date-picker.md#psds-test-0164) | Screen reader announces date picker component and date selection status. | [PSDS-REQ-0190](../../guidance/components/date-picker.md#psds-req-0190) |

<a id="psds-doc-0020"></a>
## Date range picker

Document ID: [PSDS-DOC-0020](../../guidance/components/date-range-picker.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0007](../../guidance/components/date-range-picker.md#psds-req-0007) | Initialisation properties. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0191](../../guidance/components/date-range-picker.md#psds-req-0191) | Touch target size for all clickable elements meets height and width requirements. | Expected outcome for this check | [PSDS-TEST-0165](../../guidance/components/date-range-picker.md#psds-test-0165) |
| [PSDS-REQ-0192](../../guidance/components/date-range-picker.md#psds-req-0192) | Content doesn’t change before submission. | Expected outcome for this check | [PSDS-TEST-0166](../../guidance/components/date-range-picker.md#psds-test-0166) |
| [PSDS-REQ-0193](../../guidance/components/date-range-picker.md#psds-req-0193) | Errors are clearly identified. | Expected outcome for this check | [PSDS-TEST-0167](../../guidance/components/date-range-picker.md#psds-test-0167) |
| [PSDS-REQ-0194](../../guidance/components/date-range-picker.md#psds-req-0194) | Text instructions for the date range picker are clear. | Expected outcome for this check | [PSDS-TEST-0168](../../guidance/components/date-range-picker.md#psds-test-0168) |
| [PSDS-REQ-0195](../../guidance/components/date-range-picker.md#psds-req-0195) | Date range picker elements are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0169](../../guidance/components/date-range-picker.md#psds-test-0169) |
| [PSDS-REQ-0196](../../guidance/components/date-range-picker.md#psds-req-0196) | Using zoom does not obstruct the date range picker. | Expected outcome for this check | [PSDS-TEST-0170](../../guidance/components/date-range-picker.md#psds-test-0170) |
| [PSDS-REQ-0197](../../guidance/components/date-range-picker.md#psds-req-0197) | Date range picker elements are accessible using only keyboard. | Expected outcome for this check | [PSDS-TEST-0171](../../guidance/components/date-range-picker.md#psds-test-0171) |
| [PSDS-REQ-0198](../../guidance/components/date-range-picker.md#psds-req-0198) | Date range picker does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0172](../../guidance/components/date-range-picker.md#psds-test-0172) |
| [PSDS-REQ-0199](../../guidance/components/date-range-picker.md#psds-req-0199) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0173](../../guidance/components/date-range-picker.md#psds-test-0173) |
| [PSDS-REQ-0200](../../guidance/components/date-range-picker.md#psds-req-0200) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0174](../../guidance/components/date-range-picker.md#psds-test-0174) |
| [PSDS-REQ-0201](../../guidance/components/date-range-picker.md#psds-req-0201) | Focus indicators have proper size, perimeter, and contrast. | Expected outcome for this check | [PSDS-TEST-0175](../../guidance/components/date-range-picker.md#psds-test-0175) |
| [PSDS-REQ-0202](../../guidance/components/date-range-picker.md#psds-req-0202) | Tabbing into the date range picker doesn’t trigger a change of context. | Expected outcome for this check | [PSDS-TEST-0176](../../guidance/components/date-range-picker.md#psds-test-0176) |
| [PSDS-REQ-0203](../../guidance/components/date-range-picker.md#psds-req-0203) | Screen reader announces date range picker elements. | Expected outcome for this check | [PSDS-TEST-0177](../../guidance/components/date-range-picker.md#psds-test-0177) |
| [PSDS-REQ-0204](../../guidance/components/date-range-picker.md#psds-req-0204) | Screen reader announces elements to match visual order on screen. | Expected outcome for this check | [PSDS-TEST-0178](../../guidance/components/date-range-picker.md#psds-test-0178) |
| [PSDS-REQ-0205](../../guidance/components/date-range-picker.md#psds-req-0205) | Screen reader announces date range picker fields and their purpose. | Expected outcome for this check | [PSDS-TEST-0179](../../guidance/components/date-range-picker.md#psds-test-0179) |
| [PSDS-REQ-0206](../../guidance/components/date-range-picker.md#psds-req-0206) | Screen reader announces date range picker component and date selection status. | Expected outcome for this check | [PSDS-TEST-0180](../../guidance/components/date-range-picker.md#psds-test-0180) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0165](../../guidance/components/date-range-picker.md#psds-test-0165) | Touch target size for all clickable elements meets height and width requirements. | [PSDS-REQ-0191](../../guidance/components/date-range-picker.md#psds-req-0191) |
| [PSDS-TEST-0166](../../guidance/components/date-range-picker.md#psds-test-0166) | Content doesn’t change before submission. | [PSDS-REQ-0192](../../guidance/components/date-range-picker.md#psds-req-0192) |
| [PSDS-TEST-0167](../../guidance/components/date-range-picker.md#psds-test-0167) | Errors are clearly identified. | [PSDS-REQ-0193](../../guidance/components/date-range-picker.md#psds-req-0193) |
| [PSDS-TEST-0168](../../guidance/components/date-range-picker.md#psds-test-0168) | Text instructions for the date range picker are clear. | [PSDS-REQ-0194](../../guidance/components/date-range-picker.md#psds-req-0194) |
| [PSDS-TEST-0169](../../guidance/components/date-range-picker.md#psds-test-0169) | Date range picker elements are visible and functional when screen is magnified. | [PSDS-REQ-0195](../../guidance/components/date-range-picker.md#psds-req-0195) |
| [PSDS-TEST-0170](../../guidance/components/date-range-picker.md#psds-test-0170) | Using zoom does not obstruct the date range picker. | [PSDS-REQ-0196](../../guidance/components/date-range-picker.md#psds-req-0196) |
| [PSDS-TEST-0171](../../guidance/components/date-range-picker.md#psds-test-0171) | Date range picker elements are accessible using only keyboard. | [PSDS-REQ-0197](../../guidance/components/date-range-picker.md#psds-req-0197) |
| [PSDS-TEST-0172](../../guidance/components/date-range-picker.md#psds-test-0172) | Date range picker does not trap keyboard focus. | [PSDS-REQ-0198](../../guidance/components/date-range-picker.md#psds-req-0198) |
| [PSDS-TEST-0173](../../guidance/components/date-range-picker.md#psds-test-0173) | Focus follows logical content order. | [PSDS-REQ-0199](../../guidance/components/date-range-picker.md#psds-req-0199) |
| [PSDS-TEST-0174](../../guidance/components/date-range-picker.md#psds-test-0174) | Focus indicator is clearly visible. | [PSDS-REQ-0200](../../guidance/components/date-range-picker.md#psds-req-0200) |
| [PSDS-TEST-0175](../../guidance/components/date-range-picker.md#psds-test-0175) | Focus indicators have proper size, perimeter, and contrast. | [PSDS-REQ-0201](../../guidance/components/date-range-picker.md#psds-req-0201) |
| [PSDS-TEST-0176](../../guidance/components/date-range-picker.md#psds-test-0176) | Tabbing into the date range picker doesn’t trigger a change of context. | [PSDS-REQ-0202](../../guidance/components/date-range-picker.md#psds-req-0202) |
| [PSDS-TEST-0177](../../guidance/components/date-range-picker.md#psds-test-0177) | Screen reader announces date range picker elements. | [PSDS-REQ-0203](../../guidance/components/date-range-picker.md#psds-req-0203) |
| [PSDS-TEST-0178](../../guidance/components/date-range-picker.md#psds-test-0178) | Screen reader announces elements to match visual order on screen. | [PSDS-REQ-0204](../../guidance/components/date-range-picker.md#psds-req-0204) |
| [PSDS-TEST-0179](../../guidance/components/date-range-picker.md#psds-test-0179) | Screen reader announces date range picker fields and their purpose. | [PSDS-REQ-0205](../../guidance/components/date-range-picker.md#psds-req-0205) |
| [PSDS-TEST-0180](../../guidance/components/date-range-picker.md#psds-test-0180) | Screen reader announces date range picker component and date selection status. | [PSDS-REQ-0206](../../guidance/components/date-range-picker.md#psds-req-0206) |

<a id="psds-doc-0021"></a>
## File input

Document ID: [PSDS-DOC-0021](../../guidance/components/file-input.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0207](../../guidance/components/file-input.md#psds-req-0207) | File input works on mobile devices. | Expected outcome for this check | [PSDS-TEST-0181](../../guidance/components/file-input.md#psds-test-0181) |
| [PSDS-REQ-0208](../../guidance/components/file-input.md#psds-req-0208) | Colour is not the only method used to convey meaning. | Expected outcome for this check | [PSDS-TEST-0182](../../guidance/components/file-input.md#psds-test-0182) |
| [PSDS-REQ-0209](../../guidance/components/file-input.md#psds-req-0209) | File input text meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0183](../../guidance/components/file-input.md#psds-test-0183) |
| [PSDS-REQ-0210](../../guidance/components/file-input.md#psds-req-0210) | File input elements have proper contrast. | Expected outcome for this check | [PSDS-TEST-0184](../../guidance/components/file-input.md#psds-test-0184) |
| [PSDS-REQ-0211](../../guidance/components/file-input.md#psds-req-0211) | Error text indicates an incorrect file type. | Expected outcome for this check | [PSDS-TEST-0185](../../guidance/components/file-input.md#psds-test-0185) |
| [PSDS-REQ-0212](../../guidance/components/file-input.md#psds-req-0212) | Instructions for file type and use are present. | Expected outcome for this check | [PSDS-TEST-0186](../../guidance/components/file-input.md#psds-test-0186) |
| [PSDS-REQ-0213](../../guidance/components/file-input.md#psds-req-0213) | File input box is visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0187](../../guidance/components/file-input.md#psds-test-0187) |
| [PSDS-REQ-0214](../../guidance/components/file-input.md#psds-req-0214) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0188](../../guidance/components/file-input.md#psds-test-0188) |
| [PSDS-REQ-0215](../../guidance/components/file-input.md#psds-req-0215) | File can be input with only a keyboard. | Expected outcome for this check | [PSDS-TEST-0189](../../guidance/components/file-input.md#psds-test-0189) |
| [PSDS-REQ-0216](../../guidance/components/file-input.md#psds-req-0216) | Content doesn’t change until the user takes an action to change it. | Expected outcome for this check | [PSDS-TEST-0190](../../guidance/components/file-input.md#psds-test-0190) |
| [PSDS-REQ-0217](../../guidance/components/file-input.md#psds-req-0217) | Screen reader announces file input. | Expected outcome for this check | [PSDS-TEST-0191](../../guidance/components/file-input.md#psds-test-0191) |
| [PSDS-REQ-0218](../../guidance/components/file-input.md#psds-req-0218) | Fields and labels are read in the same order that they appear on the page. | Expected outcome for this check | [PSDS-TEST-0192](../../guidance/components/file-input.md#psds-test-0192) |
| [PSDS-REQ-0219](../../guidance/components/file-input.md#psds-req-0219) | File input field announces purpose. | Expected outcome for this check | [PSDS-TEST-0193](../../guidance/components/file-input.md#psds-test-0193) |
| [PSDS-REQ-0220](../../guidance/components/file-input.md#psds-req-0220) | Screen reader announces all labels. | Expected outcome for this check | [PSDS-TEST-0194](../../guidance/components/file-input.md#psds-test-0194) |
| [PSDS-REQ-0221](../../guidance/components/file-input.md#psds-req-0221) | Screen readers identify file input boxes the same way when more than one is on a page. | Expected outcome for this check | [PSDS-TEST-0195](../../guidance/components/file-input.md#psds-test-0195) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0181](../../guidance/components/file-input.md#psds-test-0181) | File input works on mobile devices. | [PSDS-REQ-0207](../../guidance/components/file-input.md#psds-req-0207) |
| [PSDS-TEST-0182](../../guidance/components/file-input.md#psds-test-0182) | Colour is not the only method used to convey meaning. | [PSDS-REQ-0208](../../guidance/components/file-input.md#psds-req-0208) |
| [PSDS-TEST-0183](../../guidance/components/file-input.md#psds-test-0183) | File input text meets colour contrast requirements. | [PSDS-REQ-0209](../../guidance/components/file-input.md#psds-req-0209) |
| [PSDS-TEST-0184](../../guidance/components/file-input.md#psds-test-0184) | File input elements have proper contrast. | [PSDS-REQ-0210](../../guidance/components/file-input.md#psds-req-0210) |
| [PSDS-TEST-0185](../../guidance/components/file-input.md#psds-test-0185) | Error text indicates an incorrect file type. | [PSDS-REQ-0211](../../guidance/components/file-input.md#psds-req-0211) |
| [PSDS-TEST-0186](../../guidance/components/file-input.md#psds-test-0186) | Instructions for file type and use are present. | [PSDS-REQ-0212](../../guidance/components/file-input.md#psds-req-0212) |
| [PSDS-TEST-0187](../../guidance/components/file-input.md#psds-test-0187) | File input box is visible and functional when screen is magnified. | [PSDS-REQ-0213](../../guidance/components/file-input.md#psds-req-0213) |
| [PSDS-TEST-0188](../../guidance/components/file-input.md#psds-test-0188) | Focus indicator is clearly visible. | [PSDS-REQ-0214](../../guidance/components/file-input.md#psds-req-0214) |
| [PSDS-TEST-0189](../../guidance/components/file-input.md#psds-test-0189) | File can be input with only a keyboard. | [PSDS-REQ-0215](../../guidance/components/file-input.md#psds-req-0215) |
| [PSDS-TEST-0190](../../guidance/components/file-input.md#psds-test-0190) | Content doesn’t change until the user takes an action to change it. | [PSDS-REQ-0216](../../guidance/components/file-input.md#psds-req-0216) |
| [PSDS-TEST-0191](../../guidance/components/file-input.md#psds-test-0191) | Screen reader announces file input. | [PSDS-REQ-0217](../../guidance/components/file-input.md#psds-req-0217) |
| [PSDS-TEST-0192](../../guidance/components/file-input.md#psds-test-0192) | Fields and labels are read in the same order that they appear on the page. | [PSDS-REQ-0218](../../guidance/components/file-input.md#psds-req-0218) |
| [PSDS-TEST-0193](../../guidance/components/file-input.md#psds-test-0193) | File input field announces purpose. | [PSDS-REQ-0219](../../guidance/components/file-input.md#psds-req-0219) |
| [PSDS-TEST-0194](../../guidance/components/file-input.md#psds-test-0194) | Screen reader announces all labels. | [PSDS-REQ-0220](../../guidance/components/file-input.md#psds-req-0220) |
| [PSDS-TEST-0195](../../guidance/components/file-input.md#psds-test-0195) | Screen readers identify file input boxes the same way when more than one is on a page. | [PSDS-REQ-0221](../../guidance/components/file-input.md#psds-req-0221) |

<a id="psds-doc-0022"></a>
## Footer

Document ID: [PSDS-DOC-0022](../../guidance/components/footer.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0222](../../guidance/components/footer.md#psds-req-0222) | In the big footer variant, the email input field announces its purpose. | Expected outcome for this check | [PSDS-TEST-0196](../../guidance/components/footer.md#psds-test-0196) |
| [PSDS-REQ-0223](../../guidance/components/footer.md#psds-req-0223) | Footer font meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0197](../../guidance/components/footer.md#psds-test-0197) |
| [PSDS-REQ-0224](../../guidance/components/footer.md#psds-req-0224) | Footer icons meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0198](../../guidance/components/footer.md#psds-test-0198) |
| [PSDS-REQ-0225](../../guidance/components/footer.md#psds-req-0225) | Links provide direct location description. | Expected outcome for this check | [PSDS-TEST-0199](../../guidance/components/footer.md#psds-test-0199) |
| [PSDS-REQ-0226](../../guidance/components/footer.md#psds-req-0226) | Form field instructions are visible in the big footer variant. | Expected outcome for this check | [PSDS-TEST-0200](../../guidance/components/footer.md#psds-test-0200) |
| [PSDS-REQ-0227](../../guidance/components/footer.md#psds-req-0227) | Footer remains visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0201](../../guidance/components/footer.md#psds-test-0201) |
| [PSDS-REQ-0228](../../guidance/components/footer.md#psds-req-0228) | Footer elements are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0202](../../guidance/components/footer.md#psds-test-0202) |
| [PSDS-REQ-0229](../../guidance/components/footer.md#psds-req-0229) | Keyboard navigates through all elements in the footer. | Expected outcome for this check | [PSDS-TEST-0203](../../guidance/components/footer.md#psds-test-0203) |
| [PSDS-REQ-0230](../../guidance/components/footer.md#psds-req-0230) | Footer does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0204](../../guidance/components/footer.md#psds-test-0204) |
| [PSDS-REQ-0231](../../guidance/components/footer.md#psds-req-0231) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0205](../../guidance/components/footer.md#psds-test-0205) |
| [PSDS-REQ-0232](../../guidance/components/footer.md#psds-req-0232) | Screen reader announces image alt text. | Expected outcome for this check | [PSDS-TEST-0206](../../guidance/components/footer.md#psds-test-0206) |
| [PSDS-REQ-0233](../../guidance/components/footer.md#psds-req-0233) | Screen reader announces footer navigation and region. | Expected outcome for this check | [PSDS-TEST-0207](../../guidance/components/footer.md#psds-test-0207) |
| [PSDS-REQ-0234](../../guidance/components/footer.md#psds-req-0234) | In the big footer variant, screen reader announces cue to enter email. | Expected outcome for this check | [PSDS-TEST-0208](../../guidance/components/footer.md#psds-test-0208) |
| [PSDS-REQ-0235](../../guidance/components/footer.md#psds-req-0235) | Screen reader focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0209](../../guidance/components/footer.md#psds-test-0209) |
| [PSDS-REQ-0236](../../guidance/components/footer.md#psds-req-0236) | In the big footer variant, the screen reader announces the button role. | Expected outcome for this check | [PSDS-TEST-0210](../../guidance/components/footer.md#psds-test-0210) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0196](../../guidance/components/footer.md#psds-test-0196) | In the big footer variant, the email input field announces its purpose. | [PSDS-REQ-0222](../../guidance/components/footer.md#psds-req-0222) |
| [PSDS-TEST-0197](../../guidance/components/footer.md#psds-test-0197) | Footer font meets colour contrast requirements. | [PSDS-REQ-0223](../../guidance/components/footer.md#psds-req-0223) |
| [PSDS-TEST-0198](../../guidance/components/footer.md#psds-test-0198) | Footer icons meet colour contrast requirements. | [PSDS-REQ-0224](../../guidance/components/footer.md#psds-req-0224) |
| [PSDS-TEST-0199](../../guidance/components/footer.md#psds-test-0199) | Links provide direct location description. | [PSDS-REQ-0225](../../guidance/components/footer.md#psds-req-0225) |
| [PSDS-TEST-0200](../../guidance/components/footer.md#psds-test-0200) | Form field instructions are visible in the big footer variant. | [PSDS-REQ-0226](../../guidance/components/footer.md#psds-req-0226) |
| [PSDS-TEST-0201](../../guidance/components/footer.md#psds-test-0201) | Footer remains visible and functional when screen is magnified. | [PSDS-REQ-0227](../../guidance/components/footer.md#psds-req-0227) |
| [PSDS-TEST-0202](../../guidance/components/footer.md#psds-test-0202) | Footer elements are visible and functional when screen is magnified. | [PSDS-REQ-0228](../../guidance/components/footer.md#psds-req-0228) |
| [PSDS-TEST-0203](../../guidance/components/footer.md#psds-test-0203) | Keyboard navigates through all elements in the footer. | [PSDS-REQ-0229](../../guidance/components/footer.md#psds-req-0229) |
| [PSDS-TEST-0204](../../guidance/components/footer.md#psds-test-0204) | Footer does not trap keyboard focus. | [PSDS-REQ-0230](../../guidance/components/footer.md#psds-req-0230) |
| [PSDS-TEST-0205](../../guidance/components/footer.md#psds-test-0205) | Focus indicator is clearly visible. | [PSDS-REQ-0231](../../guidance/components/footer.md#psds-req-0231) |
| [PSDS-TEST-0206](../../guidance/components/footer.md#psds-test-0206) | Screen reader announces image alt text. | [PSDS-REQ-0232](../../guidance/components/footer.md#psds-req-0232) |
| [PSDS-TEST-0207](../../guidance/components/footer.md#psds-test-0207) | Screen reader announces footer navigation and region. | [PSDS-REQ-0233](../../guidance/components/footer.md#psds-req-0233) |
| [PSDS-TEST-0208](../../guidance/components/footer.md#psds-test-0208) | In the big footer variant, screen reader announces cue to enter email. | [PSDS-REQ-0234](../../guidance/components/footer.md#psds-req-0234) |
| [PSDS-TEST-0209](../../guidance/components/footer.md#psds-test-0209) | Screen reader focus follows logical content order. | [PSDS-REQ-0235](../../guidance/components/footer.md#psds-req-0235) |
| [PSDS-TEST-0210](../../guidance/components/footer.md#psds-test-0210) | In the big footer variant, the screen reader announces the button role. | [PSDS-REQ-0236](../../guidance/components/footer.md#psds-req-0236) |

<a id="psds-doc-0023"></a>
## Form

Document ID: [PSDS-DOC-0023](../../guidance/components/form.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0008](../../guidance/components/form.md#psds-req-0008) | Use the &#96;required&#96; attribute. | Requirement entry; no separate status recorded | No mapping recorded |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0211](../../guidance/components/form.md#psds-test-0211) | Submit the form empty and with two invalid fields. A visible summary links to each field and the individual messages are associated with the inputs. | No explicit requirement mapping |
| [PSDS-TEST-0212](../../guidance/components/form.md#psds-test-0212) | Complete the form using only a keyboard and restore it after a validation error. Logical focus order and previously entered valid values remain available. | No explicit requirement mapping |
| [PSDS-TEST-0213](../../guidance/components/form.md#psds-test-0213) | Verify labels, hint text and required states with a screen reader, including any control groups. | No explicit requirement mapping |

<a id="psds-doc-0024"></a>
## Header

Document ID: [PSDS-DOC-0024](../../guidance/components/header.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0237](../../guidance/components/header.md#psds-req-0237) | Header content is consistent in mobile views. | Expected outcome for this check | [PSDS-TEST-0214](../../guidance/components/header.md#psds-test-0214) |
| [PSDS-REQ-0238](../../guidance/components/header.md#psds-req-0238) | Text in header meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0215](../../guidance/components/header.md#psds-test-0215) |
| [PSDS-REQ-0239](../../guidance/components/header.md#psds-req-0239) | Search icon in header meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0216](../../guidance/components/header.md#psds-test-0216) |
| [PSDS-REQ-0240](../../guidance/components/header.md#psds-req-0240) | Current page link has a distinct style. | Expected outcome for this check | [PSDS-TEST-0217](../../guidance/components/header.md#psds-test-0217) |
| [PSDS-REQ-0241](../../guidance/components/header.md#psds-req-0241) | Header appears consistently. | Expected outcome for this check | [PSDS-TEST-0218](../../guidance/components/header.md#psds-test-0218) |
| [PSDS-REQ-0242](../../guidance/components/header.md#psds-req-0242) | The touch target on all interactive elements meets height and width requirements. | Expected outcome for this check | [PSDS-TEST-0219](../../guidance/components/header.md#psds-test-0219) |
| [PSDS-REQ-0243](../../guidance/components/header.md#psds-req-0243) | Header is not the only way to navigate the site. | Expected outcome for this check | [PSDS-TEST-0220](../../guidance/components/header.md#psds-test-0220) |
| [PSDS-REQ-0244](../../guidance/components/header.md#psds-req-0244) | You can hover over header content. | Expected outcome for this check | [PSDS-TEST-0221](../../guidance/components/header.md#psds-test-0221) |
| [PSDS-REQ-0245](../../guidance/components/header.md#psds-req-0245) | Header menu can be dismissed without moving the mouse or keyboard focus away. | Expected outcome for this check | [PSDS-TEST-0222](../../guidance/components/header.md#psds-test-0222) |
| [PSDS-REQ-0246](../../guidance/components/header.md#psds-req-0246) | Header menus stay open until they are dismissed. | Expected outcome for this check | [PSDS-TEST-0223](../../guidance/components/header.md#psds-test-0223) |
| [PSDS-REQ-0247](../../guidance/components/header.md#psds-req-0247) | Header links are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0224](../../guidance/components/header.md#psds-test-0224) |
| [PSDS-REQ-0248](../../guidance/components/header.md#psds-req-0248) | Header remains visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0225](../../guidance/components/header.md#psds-test-0225) |
| [PSDS-REQ-0249](../../guidance/components/header.md#psds-req-0249) | Keyboard can access all elements in the header. | Expected outcome for this check | [PSDS-TEST-0226](../../guidance/components/header.md#psds-test-0226) |
| [PSDS-REQ-0250](../../guidance/components/header.md#psds-req-0250) | Header elements do not trap keyboard focus on desktop. | Expected outcome for this check | [PSDS-TEST-0227](../../guidance/components/header.md#psds-test-0227) |
| [PSDS-REQ-0251](../../guidance/components/header.md#psds-req-0251) | Mobile menu navigation traps header focus. | Expected outcome for this check | [PSDS-TEST-0228](../../guidance/components/header.md#psds-test-0228) |
| [PSDS-REQ-0252](../../guidance/components/header.md#psds-req-0252) | Keyboard can bypass header and navigation. | Expected outcome for this check | [PSDS-TEST-0229](../../guidance/components/header.md#psds-test-0229) |
| [PSDS-REQ-0253](../../guidance/components/header.md#psds-req-0253) | Focus follows logical content order on desktop. | Expected outcome for this check | [PSDS-TEST-0230](../../guidance/components/header.md#psds-test-0230) |
| [PSDS-REQ-0254](../../guidance/components/header.md#psds-req-0254) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0231](../../guidance/components/header.md#psds-test-0231) |
| [PSDS-REQ-0255](../../guidance/components/header.md#psds-req-0255) | Header is at least partially visible when focus moves across other interactive elements. | Expected outcome for this check | [PSDS-TEST-0232](../../guidance/components/header.md#psds-test-0232) |
| [PSDS-REQ-0256](../../guidance/components/header.md#psds-req-0256) | Focus indicator is clearly visible and consistent. | Expected outcome for this check | [PSDS-TEST-0233](../../guidance/components/header.md#psds-test-0233) |
| [PSDS-REQ-0257](../../guidance/components/header.md#psds-req-0257) | Screen reader announces header as a navigation landmark. | Expected outcome for this check | [PSDS-TEST-0234](../../guidance/components/header.md#psds-test-0234) |
| [PSDS-REQ-0258](../../guidance/components/header.md#psds-req-0258) | Screen reader announces header elements in logical order. | Expected outcome for this check | [PSDS-TEST-0235](../../guidance/components/header.md#psds-test-0235) |
| [PSDS-REQ-0259](../../guidance/components/header.md#psds-req-0259) | Magnifying glass icon in the header is only used to indicate “search” in every instance on the site. | Expected outcome for this check | [PSDS-TEST-0236](../../guidance/components/header.md#psds-test-0236) |
| [PSDS-REQ-0260](../../guidance/components/header.md#psds-req-0260) | Screen reader announces role values. | Expected outcome for this check | [PSDS-TEST-0237](../../guidance/components/header.md#psds-test-0237) |
| [PSDS-REQ-0261](../../guidance/components/header.md#psds-req-0261) | Screen reader announces current page. | Expected outcome for this check | [PSDS-TEST-0238](../../guidance/components/header.md#psds-test-0238) |
| [PSDS-REQ-0262](../../guidance/components/header.md#psds-req-0262) | Screen reader announces search field purpose. | Expected outcome for this check | [PSDS-TEST-0239](../../guidance/components/header.md#psds-test-0239) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0214](../../guidance/components/header.md#psds-test-0214) | Header content is consistent in mobile views. | [PSDS-REQ-0237](../../guidance/components/header.md#psds-req-0237) |
| [PSDS-TEST-0215](../../guidance/components/header.md#psds-test-0215) | Text in header meets colour contrast requirements. | [PSDS-REQ-0238](../../guidance/components/header.md#psds-req-0238) |
| [PSDS-TEST-0216](../../guidance/components/header.md#psds-test-0216) | Search icon in header meets colour contrast requirements. | [PSDS-REQ-0239](../../guidance/components/header.md#psds-req-0239) |
| [PSDS-TEST-0217](../../guidance/components/header.md#psds-test-0217) | Current page link has a distinct style. | [PSDS-REQ-0240](../../guidance/components/header.md#psds-req-0240) |
| [PSDS-TEST-0218](../../guidance/components/header.md#psds-test-0218) | Header appears consistently. | [PSDS-REQ-0241](../../guidance/components/header.md#psds-req-0241) |
| [PSDS-TEST-0219](../../guidance/components/header.md#psds-test-0219) | The touch target on all interactive elements meets height and width requirements. | [PSDS-REQ-0242](../../guidance/components/header.md#psds-req-0242) |
| [PSDS-TEST-0220](../../guidance/components/header.md#psds-test-0220) | Header is not the only way to navigate the site. | [PSDS-REQ-0243](../../guidance/components/header.md#psds-req-0243) |
| [PSDS-TEST-0221](../../guidance/components/header.md#psds-test-0221) | You can hover over header content. | [PSDS-REQ-0244](../../guidance/components/header.md#psds-req-0244) |
| [PSDS-TEST-0222](../../guidance/components/header.md#psds-test-0222) | Header menu can be dismissed without moving the mouse or keyboard focus away. | [PSDS-REQ-0245](../../guidance/components/header.md#psds-req-0245) |
| [PSDS-TEST-0223](../../guidance/components/header.md#psds-test-0223) | Header menus stay open until they are dismissed. | [PSDS-REQ-0246](../../guidance/components/header.md#psds-req-0246) |
| [PSDS-TEST-0224](../../guidance/components/header.md#psds-test-0224) | Header links are visible and functional when screen is magnified. | [PSDS-REQ-0247](../../guidance/components/header.md#psds-req-0247) |
| [PSDS-TEST-0225](../../guidance/components/header.md#psds-test-0225) | Header remains visible and functional when screen is magnified. | [PSDS-REQ-0248](../../guidance/components/header.md#psds-req-0248) |
| [PSDS-TEST-0226](../../guidance/components/header.md#psds-test-0226) | Keyboard can access all elements in the header. | [PSDS-REQ-0249](../../guidance/components/header.md#psds-req-0249) |
| [PSDS-TEST-0227](../../guidance/components/header.md#psds-test-0227) | Header elements do not trap keyboard focus on desktop. | [PSDS-REQ-0250](../../guidance/components/header.md#psds-req-0250) |
| [PSDS-TEST-0228](../../guidance/components/header.md#psds-test-0228) | Mobile menu navigation traps header focus. | [PSDS-REQ-0251](../../guidance/components/header.md#psds-req-0251) |
| [PSDS-TEST-0229](../../guidance/components/header.md#psds-test-0229) | Keyboard can bypass header and navigation. | [PSDS-REQ-0252](../../guidance/components/header.md#psds-req-0252) |
| [PSDS-TEST-0230](../../guidance/components/header.md#psds-test-0230) | Focus follows logical content order on desktop. | [PSDS-REQ-0253](../../guidance/components/header.md#psds-req-0253) |
| [PSDS-TEST-0231](../../guidance/components/header.md#psds-test-0231) | Focus indicator is clearly visible. | [PSDS-REQ-0254](../../guidance/components/header.md#psds-req-0254) |
| [PSDS-TEST-0232](../../guidance/components/header.md#psds-test-0232) | Header is at least partially visible when focus moves across other interactive elements. | [PSDS-REQ-0255](../../guidance/components/header.md#psds-req-0255) |
| [PSDS-TEST-0233](../../guidance/components/header.md#psds-test-0233) | Focus indicator is clearly visible and consistent. | [PSDS-REQ-0256](../../guidance/components/header.md#psds-req-0256) |
| [PSDS-TEST-0234](../../guidance/components/header.md#psds-test-0234) | Screen reader announces header as a navigation landmark. | [PSDS-REQ-0257](../../guidance/components/header.md#psds-req-0257) |
| [PSDS-TEST-0235](../../guidance/components/header.md#psds-test-0235) | Screen reader announces header elements in logical order. | [PSDS-REQ-0258](../../guidance/components/header.md#psds-req-0258) |
| [PSDS-TEST-0236](../../guidance/components/header.md#psds-test-0236) | Magnifying glass icon in the header is only used to indicate “search” in every instance on the site. | [PSDS-REQ-0259](../../guidance/components/header.md#psds-req-0259) |
| [PSDS-TEST-0237](../../guidance/components/header.md#psds-test-0237) | Screen reader announces role values. | [PSDS-REQ-0260](../../guidance/components/header.md#psds-req-0260) |
| [PSDS-TEST-0238](../../guidance/components/header.md#psds-test-0238) | Screen reader announces current page. | [PSDS-REQ-0261](../../guidance/components/header.md#psds-req-0261) |
| [PSDS-TEST-0239](../../guidance/components/header.md#psds-test-0239) | Screen reader announces search field purpose. | [PSDS-REQ-0262](../../guidance/components/header.md#psds-req-0262) |

<a id="psds-doc-0026"></a>
## Icon

Document ID: [PSDS-DOC-0026](../../guidance/components/icon.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0009](../../guidance/components/icon.md#psds-req-0009) | Icons must be used consistently across a site or service in order to accomplish their purpose well. For example, using an envelope icon for both email and a mailing address would likely … (excerpt; read source) | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0010](../../guidance/components/icon.md#psds-req-0010) | Be consistent with icon meaning. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0270](../../guidance/components/icon.md#psds-req-0270) | Colour is not the only method used to convey icon information. | Expected outcome for this check | [PSDS-TEST-0247](../../guidance/components/icon.md#psds-test-0247) |
| [PSDS-REQ-0271](../../guidance/components/icon.md#psds-req-0271) | Icons meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0248](../../guidance/components/icon.md#psds-test-0248) |
| [PSDS-REQ-0272](../../guidance/components/icon.md#psds-req-0272) | Each icon has a consistent meaning across pages. | Expected outcome for this check | [PSDS-TEST-0249](../../guidance/components/icon.md#psds-test-0249) |
| [PSDS-REQ-0273](../../guidance/components/icon.md#psds-req-0273) | Focus indicators are clearly visible on interactive icons. | Expected outcome for this check | [PSDS-TEST-0250](../../guidance/components/icon.md#psds-test-0250) |
| [PSDS-REQ-0274](../../guidance/components/icon.md#psds-req-0274) | Icons provide a text alternative for screen readers when needed. | Expected outcome for this check | [PSDS-TEST-0251](../../guidance/components/icon.md#psds-test-0251) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0247](../../guidance/components/icon.md#psds-test-0247) | Colour is not the only method used to convey icon information. | [PSDS-REQ-0270](../../guidance/components/icon.md#psds-req-0270) |
| [PSDS-TEST-0248](../../guidance/components/icon.md#psds-test-0248) | Icons meet colour contrast requirements. | [PSDS-REQ-0271](../../guidance/components/icon.md#psds-req-0271) |
| [PSDS-TEST-0249](../../guidance/components/icon.md#psds-test-0249) | Each icon has a consistent meaning across pages. | [PSDS-REQ-0272](../../guidance/components/icon.md#psds-req-0272) |
| [PSDS-TEST-0250](../../guidance/components/icon.md#psds-test-0250) | Focus indicators are clearly visible on interactive icons. | [PSDS-REQ-0273](../../guidance/components/icon.md#psds-req-0273) |
| [PSDS-TEST-0251](../../guidance/components/icon.md#psds-test-0251) | Icons provide a text alternative for screen readers when needed. | [PSDS-REQ-0274](../../guidance/components/icon.md#psds-req-0274) |

<a id="psds-doc-0025"></a>
## Icon list

Document ID: [PSDS-DOC-0025](../../guidance/components/icon-list.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0263](../../guidance/components/icon-list.md#psds-req-0263) | Descriptive alt text identifies icon purpose. | Expected outcome for this check | [PSDS-TEST-0240](../../guidance/components/icon-list.md#psds-test-0240) |
| [PSDS-REQ-0264](../../guidance/components/icon-list.md#psds-req-0264) | Colour alone is not used to convey information. | Expected outcome for this check | [PSDS-TEST-0241](../../guidance/components/icon-list.md#psds-test-0241) |
| [PSDS-REQ-0265](../../guidance/components/icon-list.md#psds-req-0265) | Icons meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0242](../../guidance/components/icon-list.md#psds-test-0242) |
| [PSDS-REQ-0266](../../guidance/components/icon-list.md#psds-req-0266) | Icon list content is written in plain language. | Expected outcome for this check | [PSDS-TEST-0243](../../guidance/components/icon-list.md#psds-test-0243) |
| [PSDS-REQ-0267](../../guidance/components/icon-list.md#psds-req-0267) | Icons used in an icon list are used the same way across the site. | Expected outcome for this check | [PSDS-TEST-0244](../../guidance/components/icon-list.md#psds-test-0244) |
| [PSDS-REQ-0268](../../guidance/components/icon-list.md#psds-req-0268) | Text and icons retain functionality when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0245](../../guidance/components/icon-list.md#psds-test-0245) |
| [PSDS-REQ-0269](../../guidance/components/icon-list.md#psds-req-0269) | Screen reader announces icon meaning and purpose when needed. | Expected outcome for this check | [PSDS-TEST-0246](../../guidance/components/icon-list.md#psds-test-0246) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0240](../../guidance/components/icon-list.md#psds-test-0240) | Descriptive alt text identifies icon purpose. | [PSDS-REQ-0263](../../guidance/components/icon-list.md#psds-req-0263) |
| [PSDS-TEST-0241](../../guidance/components/icon-list.md#psds-test-0241) | Colour alone is not used to convey information. | [PSDS-REQ-0264](../../guidance/components/icon-list.md#psds-req-0264) |
| [PSDS-TEST-0242](../../guidance/components/icon-list.md#psds-test-0242) | Icons meet colour contrast requirements. | [PSDS-REQ-0265](../../guidance/components/icon-list.md#psds-req-0265) |
| [PSDS-TEST-0243](../../guidance/components/icon-list.md#psds-test-0243) | Icon list content is written in plain language. | [PSDS-REQ-0266](../../guidance/components/icon-list.md#psds-req-0266) |
| [PSDS-TEST-0244](../../guidance/components/icon-list.md#psds-test-0244) | Icons used in an icon list are used the same way across the site. | [PSDS-REQ-0267](../../guidance/components/icon-list.md#psds-req-0267) |
| [PSDS-TEST-0245](../../guidance/components/icon-list.md#psds-test-0245) | Text and icons retain functionality when screen is magnified. | [PSDS-REQ-0268](../../guidance/components/icon-list.md#psds-req-0268) |
| [PSDS-TEST-0246](../../guidance/components/icon-list.md#psds-test-0246) | Screen reader announces icon meaning and purpose when needed. | [PSDS-REQ-0269](../../guidance/components/icon-list.md#psds-req-0269) |

<a id="psds-doc-0027"></a>
## Identifier

Document ID: [PSDS-DOC-0027](../../guidance/components/identifier.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0275](../../guidance/components/identifier.md#psds-req-0275) | Colour alone is not used to convey information. | Expected outcome for this check | [PSDS-TEST-0252](../../guidance/components/identifier.md#psds-test-0252) |
| [PSDS-REQ-0276](../../guidance/components/identifier.md#psds-req-0276) | Identifier text meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0253](../../guidance/components/identifier.md#psds-test-0253) |
| [PSDS-REQ-0277](../../guidance/components/identifier.md#psds-req-0277) | Identifier icons meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0254](../../guidance/components/identifier.md#psds-test-0254) |
| [PSDS-REQ-0278](../../guidance/components/identifier.md#psds-req-0278) | Links provide direct location description. | Expected outcome for this check | [PSDS-TEST-0255](../../guidance/components/identifier.md#psds-test-0255) |
| [PSDS-REQ-0279](../../guidance/components/identifier.md#psds-req-0279) | Identifier appears consistently. | Expected outcome for this check | [PSDS-TEST-0256](../../guidance/components/identifier.md#psds-test-0256) |
| [PSDS-REQ-0280](../../guidance/components/identifier.md#psds-req-0280) | Icon identifies external links. | Expected outcome for this check | [PSDS-TEST-0257](../../guidance/components/identifier.md#psds-test-0257) |
| [PSDS-REQ-0281](../../guidance/components/identifier.md#psds-req-0281) | Text can be resized without loss of information. | Expected outcome for this check | [PSDS-TEST-0258](../../guidance/components/identifier.md#psds-test-0258) |
| [PSDS-REQ-0282](../../guidance/components/identifier.md#psds-req-0282) | Identifier links are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0259](../../guidance/components/identifier.md#psds-test-0259) |
| [PSDS-REQ-0283](../../guidance/components/identifier.md#psds-req-0283) | Keyboard navigates through links in logical order. | Expected outcome for this check | [PSDS-TEST-0260](../../guidance/components/identifier.md#psds-test-0260) |
| [PSDS-REQ-0284](../../guidance/components/identifier.md#psds-req-0284) | Keyboard navigates through all elements in identifier. | Expected outcome for this check | [PSDS-TEST-0261](../../guidance/components/identifier.md#psds-test-0261) |
| [PSDS-REQ-0285](../../guidance/components/identifier.md#psds-req-0285) | Identifier does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0262](../../guidance/components/identifier.md#psds-test-0262) |
| [PSDS-REQ-0286](../../guidance/components/identifier.md#psds-req-0286) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0263](../../guidance/components/identifier.md#psds-test-0263) |
| [PSDS-REQ-0287](../../guidance/components/identifier.md#psds-req-0287) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0264](../../guidance/components/identifier.md#psds-test-0264) |
| [PSDS-REQ-0288](../../guidance/components/identifier.md#psds-req-0288) | Tabbing alone does not activate a link or other element. | Expected outcome for this check | [PSDS-TEST-0265](../../guidance/components/identifier.md#psds-test-0265) |
| [PSDS-REQ-0289](../../guidance/components/identifier.md#psds-req-0289) | Screen reader announces descriptive text for logos. | Expected outcome for this check | [PSDS-TEST-0266](../../guidance/components/identifier.md#psds-test-0266) |
| [PSDS-REQ-0290](../../guidance/components/identifier.md#psds-req-0290) | Screen reader announces identifier region. | Expected outcome for this check | [PSDS-TEST-0267](../../guidance/components/identifier.md#psds-test-0267) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0252](../../guidance/components/identifier.md#psds-test-0252) | Colour alone is not used to convey information. | [PSDS-REQ-0275](../../guidance/components/identifier.md#psds-req-0275) |
| [PSDS-TEST-0253](../../guidance/components/identifier.md#psds-test-0253) | Identifier text meets colour contrast requirements. | [PSDS-REQ-0276](../../guidance/components/identifier.md#psds-req-0276) |
| [PSDS-TEST-0254](../../guidance/components/identifier.md#psds-test-0254) | Identifier icons meets colour contrast requirements. | [PSDS-REQ-0277](../../guidance/components/identifier.md#psds-req-0277) |
| [PSDS-TEST-0255](../../guidance/components/identifier.md#psds-test-0255) | Links provide direct location description. | [PSDS-REQ-0278](../../guidance/components/identifier.md#psds-req-0278) |
| [PSDS-TEST-0256](../../guidance/components/identifier.md#psds-test-0256) | Identifier appears consistently. | [PSDS-REQ-0279](../../guidance/components/identifier.md#psds-req-0279) |
| [PSDS-TEST-0257](../../guidance/components/identifier.md#psds-test-0257) | Icon identifies external links. | [PSDS-REQ-0280](../../guidance/components/identifier.md#psds-req-0280) |
| [PSDS-TEST-0258](../../guidance/components/identifier.md#psds-test-0258) | Text can be resized without loss of information. | [PSDS-REQ-0281](../../guidance/components/identifier.md#psds-req-0281) |
| [PSDS-TEST-0259](../../guidance/components/identifier.md#psds-test-0259) | Identifier links are visible and functional when screen is magnified. | [PSDS-REQ-0282](../../guidance/components/identifier.md#psds-req-0282) |
| [PSDS-TEST-0260](../../guidance/components/identifier.md#psds-test-0260) | Keyboard navigates through links in logical order. | [PSDS-REQ-0283](../../guidance/components/identifier.md#psds-req-0283) |
| [PSDS-TEST-0261](../../guidance/components/identifier.md#psds-test-0261) | Keyboard navigates through all elements in identifier. | [PSDS-REQ-0284](../../guidance/components/identifier.md#psds-req-0284) |
| [PSDS-TEST-0262](../../guidance/components/identifier.md#psds-test-0262) | Identifier does not trap keyboard focus. | [PSDS-REQ-0285](../../guidance/components/identifier.md#psds-req-0285) |
| [PSDS-TEST-0263](../../guidance/components/identifier.md#psds-test-0263) | Focus follows logical content order. | [PSDS-REQ-0286](../../guidance/components/identifier.md#psds-req-0286) |
| [PSDS-TEST-0264](../../guidance/components/identifier.md#psds-test-0264) | Focus indicator is clearly visible. | [PSDS-REQ-0287](../../guidance/components/identifier.md#psds-req-0287) |
| [PSDS-TEST-0265](../../guidance/components/identifier.md#psds-test-0265) | Tabbing alone does not activate a link or other element. | [PSDS-REQ-0288](../../guidance/components/identifier.md#psds-req-0288) |
| [PSDS-TEST-0266](../../guidance/components/identifier.md#psds-test-0266) | Screen reader announces descriptive text for logos. | [PSDS-REQ-0289](../../guidance/components/identifier.md#psds-req-0289) |
| [PSDS-TEST-0267](../../guidance/components/identifier.md#psds-test-0267) | Screen reader announces identifier region. | [PSDS-REQ-0290](../../guidance/components/identifier.md#psds-req-0290) |

<a id="psds-doc-0028"></a>
## In-page navigation

Document ID: [PSDS-DOC-0028](../../guidance/components/in-page-navigation.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0011](../../guidance/components/in-page-navigation.md#psds-req-0011) | A wrapper &#96;div&#96; with the class &#96;ds-in-page-nav-container&#96; must surround the &#96;main&#96; element of your page. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0012](../../guidance/components/in-page-navigation.md#psds-req-0012) | A new sibling &#96;aside&#96; with the class &#96;ds-in-page-nav&#96; must precede the &#96;main&#96; element. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0013](../../guidance/components/in-page-navigation.md#psds-req-0013) | Initialisation properties. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0291](../../guidance/components/in-page-navigation.md#psds-req-0291) | In-page navigation adjusts on mobile. | Expected outcome for this check | [PSDS-TEST-0268](../../guidance/components/in-page-navigation.md#psds-test-0268) |
| [PSDS-REQ-0292](../../guidance/components/in-page-navigation.md#psds-req-0292) | Colour is not the only method used to convey in-page navigation link states. | Expected outcome for this check | [PSDS-TEST-0269](../../guidance/components/in-page-navigation.md#psds-test-0269) |
| [PSDS-REQ-0293](../../guidance/components/in-page-navigation.md#psds-req-0293) | In-page navigation text and background meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0270](../../guidance/components/in-page-navigation.md#psds-test-0270) |
| [PSDS-REQ-0294](../../guidance/components/in-page-navigation.md#psds-req-0294) | Navigation links clearly indicate location on the website. | Expected outcome for this check | [PSDS-TEST-0271](../../guidance/components/in-page-navigation.md#psds-test-0271) |
| [PSDS-REQ-0295](../../guidance/components/in-page-navigation.md#psds-req-0295) | In-page navigation text and links are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0272](../../guidance/components/in-page-navigation.md#psds-test-0272) |
| [PSDS-REQ-0296](../../guidance/components/in-page-navigation.md#psds-req-0296) | Keyboard can access all in-page navigation links. | Expected outcome for this check | [PSDS-TEST-0273](../../guidance/components/in-page-navigation.md#psds-test-0273) |
| [PSDS-REQ-0297](../../guidance/components/in-page-navigation.md#psds-req-0297) | In-page navigation content does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0274](../../guidance/components/in-page-navigation.md#psds-test-0274) |
| [PSDS-REQ-0298](../../guidance/components/in-page-navigation.md#psds-req-0298) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0275](../../guidance/components/in-page-navigation.md#psds-test-0275) |
| [PSDS-REQ-0299](../../guidance/components/in-page-navigation.md#psds-req-0299) | Focus indicator is clearly visible for in-page navigation. | Expected outcome for this check | [PSDS-TEST-0276](../../guidance/components/in-page-navigation.md#psds-test-0276) |
| [PSDS-REQ-0300](../../guidance/components/in-page-navigation.md#psds-req-0300) | Heading order is the same as displayed on the page. | Expected outcome for this check | [PSDS-TEST-0277](../../guidance/components/in-page-navigation.md#psds-test-0277) |
| [PSDS-REQ-0301](../../guidance/components/in-page-navigation.md#psds-req-0301) | Screen reader announces in-page navigation region. | Expected outcome for this check | [PSDS-TEST-0278](../../guidance/components/in-page-navigation.md#psds-test-0278) |
| [PSDS-REQ-0302](../../guidance/components/in-page-navigation.md#psds-req-0302) | Screen reader announces links in logical order. | Expected outcome for this check | [PSDS-TEST-0279](../../guidance/components/in-page-navigation.md#psds-test-0279) |
| [PSDS-REQ-0303](../../guidance/components/in-page-navigation.md#psds-req-0303) | Screen reader provides clear description of links. | Expected outcome for this check | [PSDS-TEST-0280](../../guidance/components/in-page-navigation.md#psds-test-0280) |
| [PSDS-REQ-0304](../../guidance/components/in-page-navigation.md#psds-req-0304) | Link text provides direct location description. | Expected outcome for this check | [PSDS-TEST-0281](../../guidance/components/in-page-navigation.md#psds-test-0281) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0268](../../guidance/components/in-page-navigation.md#psds-test-0268) | In-page navigation adjusts on mobile. | [PSDS-REQ-0291](../../guidance/components/in-page-navigation.md#psds-req-0291) |
| [PSDS-TEST-0269](../../guidance/components/in-page-navigation.md#psds-test-0269) | Colour is not the only method used to convey in-page navigation link states. | [PSDS-REQ-0292](../../guidance/components/in-page-navigation.md#psds-req-0292) |
| [PSDS-TEST-0270](../../guidance/components/in-page-navigation.md#psds-test-0270) | In-page navigation text and background meet colour contrast requirements. | [PSDS-REQ-0293](../../guidance/components/in-page-navigation.md#psds-req-0293) |
| [PSDS-TEST-0271](../../guidance/components/in-page-navigation.md#psds-test-0271) | Navigation links clearly indicate location on the website. | [PSDS-REQ-0294](../../guidance/components/in-page-navigation.md#psds-req-0294) |
| [PSDS-TEST-0272](../../guidance/components/in-page-navigation.md#psds-test-0272) | In-page navigation text and links are visible and functional when screen is magnified. | [PSDS-REQ-0295](../../guidance/components/in-page-navigation.md#psds-req-0295) |
| [PSDS-TEST-0273](../../guidance/components/in-page-navigation.md#psds-test-0273) | Keyboard can access all in-page navigation links. | [PSDS-REQ-0296](../../guidance/components/in-page-navigation.md#psds-req-0296) |
| [PSDS-TEST-0274](../../guidance/components/in-page-navigation.md#psds-test-0274) | In-page navigation content does not trap keyboard focus. | [PSDS-REQ-0297](../../guidance/components/in-page-navigation.md#psds-req-0297) |
| [PSDS-TEST-0275](../../guidance/components/in-page-navigation.md#psds-test-0275) | Focus follows logical content order. | [PSDS-REQ-0298](../../guidance/components/in-page-navigation.md#psds-req-0298) |
| [PSDS-TEST-0276](../../guidance/components/in-page-navigation.md#psds-test-0276) | Focus indicator is clearly visible for in-page navigation. | [PSDS-REQ-0299](../../guidance/components/in-page-navigation.md#psds-req-0299) |
| [PSDS-TEST-0277](../../guidance/components/in-page-navigation.md#psds-test-0277) | Heading order is the same as displayed on the page. | [PSDS-REQ-0300](../../guidance/components/in-page-navigation.md#psds-req-0300) |
| [PSDS-TEST-0278](../../guidance/components/in-page-navigation.md#psds-test-0278) | Screen reader announces in-page navigation region. | [PSDS-REQ-0301](../../guidance/components/in-page-navigation.md#psds-req-0301) |
| [PSDS-TEST-0279](../../guidance/components/in-page-navigation.md#psds-test-0279) | Screen reader announces links in logical order. | [PSDS-REQ-0302](../../guidance/components/in-page-navigation.md#psds-req-0302) |
| [PSDS-TEST-0280](../../guidance/components/in-page-navigation.md#psds-test-0280) | Screen reader provides clear description of links. | [PSDS-REQ-0303](../../guidance/components/in-page-navigation.md#psds-req-0303) |
| [PSDS-TEST-0281](../../guidance/components/in-page-navigation.md#psds-test-0281) | Link text provides direct location description. | [PSDS-REQ-0304](../../guidance/components/in-page-navigation.md#psds-req-0304) |

<a id="psds-doc-0029"></a>
## Input mask

Document ID: [PSDS-DOC-0029](../../guidance/components/input-mask.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0014](../../guidance/components/input-mask.md#psds-req-0014) | The examples in the Preview section, above, are common input masks, but you can adapt the code to meet the needs of your project. In order to extend the functionality of the input mask, you … (excerpt; read source) | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0305](../../guidance/components/input-mask.md#psds-req-0305) | Input mask heading is clear and descriptive. | Expected outcome for this check | [PSDS-TEST-0282](../../guidance/components/input-mask.md#psds-test-0282) |
| [PSDS-REQ-0306](../../guidance/components/input-mask.md#psds-req-0306) | Input mask remains visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0283](../../guidance/components/input-mask.md#psds-test-0283) |
| [PSDS-REQ-0307](../../guidance/components/input-mask.md#psds-req-0307) | The input mask is operable using only a keyboard. | Expected outcome for this check | [PSDS-TEST-0284](../../guidance/components/input-mask.md#psds-test-0284) |
| [PSDS-REQ-0308](../../guidance/components/input-mask.md#psds-req-0308) | Input mask does not trap focus. | Expected outcome for this check | [PSDS-TEST-0285](../../guidance/components/input-mask.md#psds-test-0285) |
| [PSDS-REQ-0309](../../guidance/components/input-mask.md#psds-req-0309) | Tabbing into the input mask doesn’t trigger a change of context. | Expected outcome for this check | [PSDS-TEST-0286](../../guidance/components/input-mask.md#psds-test-0286) |
| [PSDS-REQ-0310](../../guidance/components/input-mask.md#psds-req-0310) | Screen reader announces field purpose. | Expected outcome for this check | [PSDS-TEST-0287](../../guidance/components/input-mask.md#psds-test-0287) |
| [PSDS-REQ-0311](../../guidance/components/input-mask.md#psds-req-0311) | Clear feedback is provided. | Expected outcome for this check | [PSDS-TEST-0288](../../guidance/components/input-mask.md#psds-test-0288) |
| [PSDS-REQ-0312](../../guidance/components/input-mask.md#psds-req-0312) | Screen readers announce the field’s purpose. | Expected outcome for this check | [PSDS-TEST-0289](../../guidance/components/input-mask.md#psds-test-0289) |
| [PSDS-REQ-0313](../../guidance/components/input-mask.md#psds-req-0313) | Instructions and hint text are read by a screen reader. | Expected outcome for this check | [PSDS-TEST-0290](../../guidance/components/input-mask.md#psds-test-0290) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0282](../../guidance/components/input-mask.md#psds-test-0282) | Input mask heading is clear and descriptive. | [PSDS-REQ-0305](../../guidance/components/input-mask.md#psds-req-0305) |
| [PSDS-TEST-0283](../../guidance/components/input-mask.md#psds-test-0283) | Input mask remains visible and functional when screen is magnified. | [PSDS-REQ-0306](../../guidance/components/input-mask.md#psds-req-0306) |
| [PSDS-TEST-0284](../../guidance/components/input-mask.md#psds-test-0284) | The input mask is operable using only a keyboard. | [PSDS-REQ-0307](../../guidance/components/input-mask.md#psds-req-0307) |
| [PSDS-TEST-0285](../../guidance/components/input-mask.md#psds-test-0285) | Input mask does not trap focus. | [PSDS-REQ-0308](../../guidance/components/input-mask.md#psds-req-0308) |
| [PSDS-TEST-0286](../../guidance/components/input-mask.md#psds-test-0286) | Tabbing into the input mask doesn’t trigger a change of context. | [PSDS-REQ-0309](../../guidance/components/input-mask.md#psds-req-0309) |
| [PSDS-TEST-0287](../../guidance/components/input-mask.md#psds-test-0287) | Screen reader announces field purpose. | [PSDS-REQ-0310](../../guidance/components/input-mask.md#psds-req-0310) |
| [PSDS-TEST-0288](../../guidance/components/input-mask.md#psds-test-0288) | Clear feedback is provided. | [PSDS-REQ-0311](../../guidance/components/input-mask.md#psds-req-0311) |
| [PSDS-TEST-0289](../../guidance/components/input-mask.md#psds-test-0289) | Screen readers announce the field’s purpose. | [PSDS-REQ-0312](../../guidance/components/input-mask.md#psds-req-0312) |
| [PSDS-TEST-0290](../../guidance/components/input-mask.md#psds-test-0290) | Instructions and hint text are read by a screen reader. | [PSDS-REQ-0313](../../guidance/components/input-mask.md#psds-req-0313) |
