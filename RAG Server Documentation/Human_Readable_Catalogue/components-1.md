# Components: Accordion to Components

[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.

## Guide directory

- [Accordion](#psds-doc-0007)
- [Alert](#psds-doc-0008)
- [Banner](#psds-doc-0009)
- [Breadcrumb](#psds-doc-0010)
- [Button](#psds-doc-0012)
- [Button group](#psds-doc-0011)
- [Card](#psds-doc-0013)
- [Character count](#psds-doc-0014)
- [Checkbox](#psds-doc-0015)
- [Collection](#psds-doc-0016)
- [Combo box](#psds-doc-0017)
- [Components](#psds-doc-0036)

<a id="psds-doc-0007"></a>
## Accordion

Document ID: [PSDS-DOC-0007](../../guidance/components/accordion.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0033](../../guidance/components/accordion.md#psds-req-0033) | No need to scroll horizontally when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0003](../../guidance/components/accordion.md#psds-test-0003) |
| [PSDS-REQ-0034](../../guidance/components/accordion.md#psds-req-0034) | Focus indicator is clear when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0004](../../guidance/components/accordion.md#psds-test-0004) |
| [PSDS-REQ-0035](../../guidance/components/accordion.md#psds-req-0035) | Content does not get cut off when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0005](../../guidance/components/accordion.md#psds-test-0005) |
| [PSDS-REQ-0036](../../guidance/components/accordion.md#psds-req-0036) | Content does not overlap when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0006](../../guidance/components/accordion.md#psds-test-0006) |
| [PSDS-REQ-0037](../../guidance/components/accordion.md#psds-req-0037) | Content is not obscured by page elements when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0007](../../guidance/components/accordion.md#psds-test-0007) |
| [PSDS-REQ-0038](../../guidance/components/accordion.md#psds-req-0038) | Interactive elements work after tabbing. | Expected outcome for this check | [PSDS-TEST-0008](../../guidance/components/accordion.md#psds-test-0008) |
| [PSDS-REQ-0039](../../guidance/components/accordion.md#psds-req-0039) | Accordion panel opens with keyboard interaction. | Expected outcome for this check | [PSDS-TEST-0009](../../guidance/components/accordion.md#psds-test-0009) |
| [PSDS-REQ-0040](../../guidance/components/accordion.md#psds-req-0040) | Accordion panel closes with keyboard interaction. | Expected outcome for this check | [PSDS-TEST-0010](../../guidance/components/accordion.md#psds-test-0010) |
| [PSDS-REQ-0041](../../guidance/components/accordion.md#psds-req-0041) | Accordion panel does not toggle on hover. | Expected outcome for this check | [PSDS-TEST-0011](../../guidance/components/accordion.md#psds-test-0011) |
| [PSDS-REQ-0042](../../guidance/components/accordion.md#psds-req-0042) | Focus moves out of the accordion without closing the panel. | Expected outcome for this check | [PSDS-TEST-0012](../../guidance/components/accordion.md#psds-test-0012) |
| [PSDS-REQ-0043](../../guidance/components/accordion.md#psds-req-0043) | Focus moves forward with keyboard interaction. | Expected outcome for this check | [PSDS-TEST-0013](../../guidance/components/accordion.md#psds-test-0013) |
| [PSDS-REQ-0044](../../guidance/components/accordion.md#psds-req-0044) | Focus moves backwards with keyboard interaction. | Expected outcome for this check | [PSDS-TEST-0014](../../guidance/components/accordion.md#psds-test-0014) |
| [PSDS-REQ-0045](../../guidance/components/accordion.md#psds-req-0045) | Focus stays on the panel header. | Expected outcome for this check | [PSDS-TEST-0015](../../guidance/components/accordion.md#psds-test-0015) |
| [PSDS-REQ-0046](../../guidance/components/accordion.md#psds-req-0046) | Focus indicator is clear on the accordion panel. | Expected outcome for this check | [PSDS-TEST-0016](../../guidance/components/accordion.md#psds-test-0016) |
| [PSDS-REQ-0047](../../guidance/components/accordion.md#psds-req-0047) | Focus indicator is clear on interactive items. | Expected outcome for this check | [PSDS-TEST-0017](../../guidance/components/accordion.md#psds-test-0017) |
| [PSDS-REQ-0048](../../guidance/components/accordion.md#psds-req-0048) | Focus moves in a logical order when using a screen reader. | Expected outcome for this check | [PSDS-TEST-0018](../../guidance/components/accordion.md#psds-test-0018) |
| [PSDS-REQ-0049](../../guidance/components/accordion.md#psds-req-0049) | Focus indicator is visible when using a screen reader. | Expected outcome for this check | [PSDS-TEST-0019](../../guidance/components/accordion.md#psds-test-0019) |
| [PSDS-REQ-0050](../../guidance/components/accordion.md#psds-req-0050) | Heading levels are logical. | Expected outcome for this check | [PSDS-TEST-0020](../../guidance/components/accordion.md#psds-test-0020) |
| [PSDS-REQ-0051](../../guidance/components/accordion.md#psds-req-0051) | Heading levels are consistent. | Expected outcome for this check | [PSDS-TEST-0021](../../guidance/components/accordion.md#psds-test-0021) |
| [PSDS-REQ-0052](../../guidance/components/accordion.md#psds-req-0052) | Screen reader announces “collapsed” state. | Expected outcome for this check | [PSDS-TEST-0022](../../guidance/components/accordion.md#psds-test-0022) |
| [PSDS-REQ-0053](../../guidance/components/accordion.md#psds-req-0053) | Screen reader announces “expanded” state. | Expected outcome for this check | [PSDS-TEST-0023](../../guidance/components/accordion.md#psds-test-0023) |
| [PSDS-REQ-0054](../../guidance/components/accordion.md#psds-req-0054) | Screen reader announces “expanded” state with expected keys. | Expected outcome for this check | [PSDS-TEST-0024](../../guidance/components/accordion.md#psds-test-0024) |
| [PSDS-REQ-0055](../../guidance/components/accordion.md#psds-req-0055) | Screen reader announces “collapsed” state with expected keys. | Expected outcome for this check | [PSDS-TEST-0025](../../guidance/components/accordion.md#psds-test-0025) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0003](../../guidance/components/accordion.md#psds-test-0003) | No need to scroll horizontally when screen is magnified. | [PSDS-REQ-0033](../../guidance/components/accordion.md#psds-req-0033) |
| [PSDS-TEST-0004](../../guidance/components/accordion.md#psds-test-0004) | Focus indicator is clear when screen is magnified. | [PSDS-REQ-0034](../../guidance/components/accordion.md#psds-req-0034) |
| [PSDS-TEST-0005](../../guidance/components/accordion.md#psds-test-0005) | Content does not get cut off when screen is magnified. | [PSDS-REQ-0035](../../guidance/components/accordion.md#psds-req-0035) |
| [PSDS-TEST-0006](../../guidance/components/accordion.md#psds-test-0006) | Content does not overlap when screen is magnified. | [PSDS-REQ-0036](../../guidance/components/accordion.md#psds-req-0036) |
| [PSDS-TEST-0007](../../guidance/components/accordion.md#psds-test-0007) | Content is not obscured by page elements when screen is magnified. | [PSDS-REQ-0037](../../guidance/components/accordion.md#psds-req-0037) |
| [PSDS-TEST-0008](../../guidance/components/accordion.md#psds-test-0008) | Interactive elements work after tabbing. | [PSDS-REQ-0038](../../guidance/components/accordion.md#psds-req-0038) |
| [PSDS-TEST-0009](../../guidance/components/accordion.md#psds-test-0009) | Accordion panel opens with keyboard interaction. | [PSDS-REQ-0039](../../guidance/components/accordion.md#psds-req-0039) |
| [PSDS-TEST-0010](../../guidance/components/accordion.md#psds-test-0010) | Accordion panel closes with keyboard interaction. | [PSDS-REQ-0040](../../guidance/components/accordion.md#psds-req-0040) |
| [PSDS-TEST-0011](../../guidance/components/accordion.md#psds-test-0011) | Accordion panel does not toggle on hover. | [PSDS-REQ-0041](../../guidance/components/accordion.md#psds-req-0041) |
| [PSDS-TEST-0012](../../guidance/components/accordion.md#psds-test-0012) | Focus moves out of the accordion without closing the panel. | [PSDS-REQ-0042](../../guidance/components/accordion.md#psds-req-0042) |
| [PSDS-TEST-0013](../../guidance/components/accordion.md#psds-test-0013) | Focus moves forward with keyboard interaction. | [PSDS-REQ-0043](../../guidance/components/accordion.md#psds-req-0043) |
| [PSDS-TEST-0014](../../guidance/components/accordion.md#psds-test-0014) | Focus moves backwards with keyboard interaction. | [PSDS-REQ-0044](../../guidance/components/accordion.md#psds-req-0044) |
| [PSDS-TEST-0015](../../guidance/components/accordion.md#psds-test-0015) | Focus stays on the panel header. | [PSDS-REQ-0045](../../guidance/components/accordion.md#psds-req-0045) |
| [PSDS-TEST-0016](../../guidance/components/accordion.md#psds-test-0016) | Focus indicator is clear on the accordion panel. | [PSDS-REQ-0046](../../guidance/components/accordion.md#psds-req-0046) |
| [PSDS-TEST-0017](../../guidance/components/accordion.md#psds-test-0017) | Focus indicator is clear on interactive items. | [PSDS-REQ-0047](../../guidance/components/accordion.md#psds-req-0047) |
| [PSDS-TEST-0018](../../guidance/components/accordion.md#psds-test-0018) | Focus moves in a logical order when using a screen reader. | [PSDS-REQ-0048](../../guidance/components/accordion.md#psds-req-0048) |
| [PSDS-TEST-0019](../../guidance/components/accordion.md#psds-test-0019) | Focus indicator is visible when using a screen reader. | [PSDS-REQ-0049](../../guidance/components/accordion.md#psds-req-0049) |
| [PSDS-TEST-0020](../../guidance/components/accordion.md#psds-test-0020) | Heading levels are logical. | [PSDS-REQ-0050](../../guidance/components/accordion.md#psds-req-0050) |
| [PSDS-TEST-0021](../../guidance/components/accordion.md#psds-test-0021) | Heading levels are consistent. | [PSDS-REQ-0051](../../guidance/components/accordion.md#psds-req-0051) |
| [PSDS-TEST-0022](../../guidance/components/accordion.md#psds-test-0022) | Screen reader announces “collapsed” state. | [PSDS-REQ-0052](../../guidance/components/accordion.md#psds-req-0052) |
| [PSDS-TEST-0023](../../guidance/components/accordion.md#psds-test-0023) | Screen reader announces “expanded” state. | [PSDS-REQ-0053](../../guidance/components/accordion.md#psds-req-0053) |
| [PSDS-TEST-0024](../../guidance/components/accordion.md#psds-test-0024) | Screen reader announces “expanded” state with expected keys. | [PSDS-REQ-0054](../../guidance/components/accordion.md#psds-req-0054) |
| [PSDS-TEST-0025](../../guidance/components/accordion.md#psds-test-0025) | Screen reader announces “collapsed” state with expected keys. | [PSDS-REQ-0055](../../guidance/components/accordion.md#psds-req-0055) |

<a id="psds-doc-0008"></a>
## Alert

Document ID: [PSDS-DOC-0008](../../guidance/components/alert.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0003](../../guidance/components/alert.md#psds-req-0003) | Note: you must add an appropriate &lt;code&gt;aria-label&lt;/code&gt; or &lt;code&gt;aria-labelledby&lt;/code&gt; attribute when using this role.&lt;/td&gt; | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0056](../../guidance/components/alert.md#psds-req-0056) | Colour alone is not used to convey meaning. | Expected outcome for this check | [PSDS-TEST-0026](../../guidance/components/alert.md#psds-test-0026) |
| [PSDS-REQ-0057](../../guidance/components/alert.md#psds-req-0057) | Alert content meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0027](../../guidance/components/alert.md#psds-test-0027) |
| [PSDS-REQ-0058](../../guidance/components/alert.md#psds-req-0058) | All headings are clear and descriptive. | Expected outcome for this check | [PSDS-TEST-0028](../../guidance/components/alert.md#psds-test-0028) |
| [PSDS-REQ-0059](../../guidance/components/alert.md#psds-req-0059) | Each alert and alert icon has a consistent meaning across pages. | Expected outcome for this check | [PSDS-TEST-0029](../../guidance/components/alert.md#psds-test-0029) |
| [PSDS-REQ-0060](../../guidance/components/alert.md#psds-req-0060) | Alert remains visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0030](../../guidance/components/alert.md#psds-test-0030) |
| [PSDS-REQ-0061](../../guidance/components/alert.md#psds-req-0061) | Screen reader announces the alert in logical order. | Expected outcome for this check | [PSDS-TEST-0031](../../guidance/components/alert.md#psds-test-0031) |
| [PSDS-REQ-0062](../../guidance/components/alert.md#psds-req-0062) | Screen reader announces alert region. | Expected outcome for this check | [PSDS-TEST-0032](../../guidance/components/alert.md#psds-test-0032) |
| [PSDS-REQ-0063](../../guidance/components/alert.md#psds-req-0063) | Screen reader announces role values. | Expected outcome for this check | [PSDS-TEST-0033](../../guidance/components/alert.md#psds-test-0033) |
| [PSDS-REQ-0064](../../guidance/components/alert.md#psds-req-0064) | Status alerts are announced by screen readers. | Expected outcome for this check | [PSDS-TEST-0034](../../guidance/components/alert.md#psds-test-0034) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0026](../../guidance/components/alert.md#psds-test-0026) | Colour alone is not used to convey meaning. | [PSDS-REQ-0056](../../guidance/components/alert.md#psds-req-0056) |
| [PSDS-TEST-0027](../../guidance/components/alert.md#psds-test-0027) | Alert content meets colour contrast requirements. | [PSDS-REQ-0057](../../guidance/components/alert.md#psds-req-0057) |
| [PSDS-TEST-0028](../../guidance/components/alert.md#psds-test-0028) | All headings are clear and descriptive. | [PSDS-REQ-0058](../../guidance/components/alert.md#psds-req-0058) |
| [PSDS-TEST-0029](../../guidance/components/alert.md#psds-test-0029) | Each alert and alert icon has a consistent meaning across pages. | [PSDS-REQ-0059](../../guidance/components/alert.md#psds-req-0059) |
| [PSDS-TEST-0030](../../guidance/components/alert.md#psds-test-0030) | Alert remains visible and functional when screen is magnified. | [PSDS-REQ-0060](../../guidance/components/alert.md#psds-req-0060) |
| [PSDS-TEST-0031](../../guidance/components/alert.md#psds-test-0031) | Screen reader announces the alert in logical order. | [PSDS-REQ-0061](../../guidance/components/alert.md#psds-req-0061) |
| [PSDS-TEST-0032](../../guidance/components/alert.md#psds-test-0032) | Screen reader announces alert region. | [PSDS-REQ-0062](../../guidance/components/alert.md#psds-req-0062) |
| [PSDS-TEST-0033](../../guidance/components/alert.md#psds-test-0033) | Screen reader announces role values. | [PSDS-REQ-0063](../../guidance/components/alert.md#psds-req-0063) |
| [PSDS-TEST-0034](../../guidance/components/alert.md#psds-test-0034) | Status alerts are announced by screen readers. | [PSDS-REQ-0064](../../guidance/components/alert.md#psds-req-0064) |

<a id="psds-doc-0009"></a>
## Banner

Document ID: [PSDS-DOC-0009](../../guidance/components/banner.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0065](../../guidance/components/banner.md#psds-req-0065) | Colour is not the only method used to convey meaning in the banner. | Expected outcome for this check | [PSDS-TEST-0035](../../guidance/components/banner.md#psds-test-0035) |
| [PSDS-REQ-0066](../../guidance/components/banner.md#psds-req-0066) | Text meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0036](../../guidance/components/banner.md#psds-test-0036) |
| [PSDS-REQ-0067](../../guidance/components/banner.md#psds-req-0067) | Icons meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0037](../../guidance/components/banner.md#psds-test-0037) |
| [PSDS-REQ-0068](../../guidance/components/banner.md#psds-req-0068) | Banner appears consistently. | Expected outcome for this check | [PSDS-TEST-0038](../../guidance/components/banner.md#psds-test-0038) |
| [PSDS-REQ-0069](../../guidance/components/banner.md#psds-req-0069) | Text remains visible when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0039](../../guidance/components/banner.md#psds-test-0039) |
| [PSDS-REQ-0070](../../guidance/components/banner.md#psds-req-0070) | Banner content is visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0040](../../guidance/components/banner.md#psds-test-0040) |
| [PSDS-REQ-0071](../../guidance/components/banner.md#psds-req-0071) | Banner can be accessed, opened, and closed with only a keyboard. | Expected outcome for this check | [PSDS-TEST-0041](../../guidance/components/banner.md#psds-test-0041) |
| [PSDS-REQ-0072](../../guidance/components/banner.md#psds-req-0072) | Banner does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0042](../../guidance/components/banner.md#psds-test-0042) |
| [PSDS-REQ-0073](../../guidance/components/banner.md#psds-req-0073) | The banner button is the first interactive object after the “skip navigation” link. | Expected outcome for this check | [PSDS-TEST-0043](../../guidance/components/banner.md#psds-test-0043) |
| [PSDS-REQ-0074](../../guidance/components/banner.md#psds-req-0074) | Focus indicator is clearly visible on banner. | Expected outcome for this check | [PSDS-TEST-0044](../../guidance/components/banner.md#psds-test-0044) |
| [PSDS-REQ-0075](../../guidance/components/banner.md#psds-req-0075) | Screen reader announces button. | Expected outcome for this check | [PSDS-TEST-0045](../../guidance/components/banner.md#psds-test-0045) |
| [PSDS-REQ-0076](../../guidance/components/banner.md#psds-req-0076) | Screen reader announces collapsed and expanded states. | Expected outcome for this check | [PSDS-TEST-0046](../../guidance/components/banner.md#psds-test-0046) |
| [PSDS-REQ-0077](../../guidance/components/banner.md#psds-req-0077) | Screen reader does not announce decorative icons. | Expected outcome for this check | [PSDS-TEST-0047](../../guidance/components/banner.md#psds-test-0047) |
| [PSDS-REQ-0078](../../guidance/components/banner.md#psds-req-0078) | Screen reader announces the lock icon inside the parentheses. | Expected outcome for this check | [PSDS-TEST-0048](../../guidance/components/banner.md#psds-test-0048) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0035](../../guidance/components/banner.md#psds-test-0035) | Colour is not the only method used to convey meaning in the banner. | [PSDS-REQ-0065](../../guidance/components/banner.md#psds-req-0065) |
| [PSDS-TEST-0036](../../guidance/components/banner.md#psds-test-0036) | Text meets colour contrast requirements. | [PSDS-REQ-0066](../../guidance/components/banner.md#psds-req-0066) |
| [PSDS-TEST-0037](../../guidance/components/banner.md#psds-test-0037) | Icons meet colour contrast requirements. | [PSDS-REQ-0067](../../guidance/components/banner.md#psds-req-0067) |
| [PSDS-TEST-0038](../../guidance/components/banner.md#psds-test-0038) | Banner appears consistently. | [PSDS-REQ-0068](../../guidance/components/banner.md#psds-req-0068) |
| [PSDS-TEST-0039](../../guidance/components/banner.md#psds-test-0039) | Text remains visible when screen is magnified. | [PSDS-REQ-0069](../../guidance/components/banner.md#psds-req-0069) |
| [PSDS-TEST-0040](../../guidance/components/banner.md#psds-test-0040) | Banner content is visible and functional when screen is magnified. | [PSDS-REQ-0070](../../guidance/components/banner.md#psds-req-0070) |
| [PSDS-TEST-0041](../../guidance/components/banner.md#psds-test-0041) | Banner can be accessed, opened, and closed with only a keyboard. | [PSDS-REQ-0071](../../guidance/components/banner.md#psds-req-0071) |
| [PSDS-TEST-0042](../../guidance/components/banner.md#psds-test-0042) | Banner does not trap keyboard focus. | [PSDS-REQ-0072](../../guidance/components/banner.md#psds-req-0072) |
| [PSDS-TEST-0043](../../guidance/components/banner.md#psds-test-0043) | The banner button is the first interactive object after the “skip navigation” link. | [PSDS-REQ-0073](../../guidance/components/banner.md#psds-req-0073) |
| [PSDS-TEST-0044](../../guidance/components/banner.md#psds-test-0044) | Focus indicator is clearly visible on banner. | [PSDS-REQ-0074](../../guidance/components/banner.md#psds-req-0074) |
| [PSDS-TEST-0045](../../guidance/components/banner.md#psds-test-0045) | Screen reader announces button. | [PSDS-REQ-0075](../../guidance/components/banner.md#psds-req-0075) |
| [PSDS-TEST-0046](../../guidance/components/banner.md#psds-test-0046) | Screen reader announces collapsed and expanded states. | [PSDS-REQ-0076](../../guidance/components/banner.md#psds-req-0076) |
| [PSDS-TEST-0047](../../guidance/components/banner.md#psds-test-0047) | Screen reader does not announce decorative icons. | [PSDS-REQ-0077](../../guidance/components/banner.md#psds-req-0077) |
| [PSDS-TEST-0048](../../guidance/components/banner.md#psds-test-0048) | Screen reader announces the lock icon inside the parentheses. | [PSDS-REQ-0078](../../guidance/components/banner.md#psds-req-0078) |

<a id="psds-doc-0010"></a>
## Breadcrumb

Document ID: [PSDS-DOC-0010](../../guidance/components/breadcrumb.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0079](../../guidance/components/breadcrumb.md#psds-req-0079) | Breadcrumb text and background meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0049](../../guidance/components/breadcrumb.md#psds-test-0049) |
| [PSDS-REQ-0080](../../guidance/components/breadcrumb.md#psds-req-0080) | Breadcrumb separators (arrows) meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0050](../../guidance/components/breadcrumb.md#psds-test-0050) |
| [PSDS-REQ-0081](../../guidance/components/breadcrumb.md#psds-req-0081) | Breadcrumb links appear in the same location and order on every page of the website. | Expected outcome for this check | [PSDS-TEST-0051](../../guidance/components/breadcrumb.md#psds-test-0051) |
| [PSDS-REQ-0082](../../guidance/components/breadcrumb.md#psds-req-0082) | Breadcrumb links provide location within a set of pages. | Expected outcome for this check | [PSDS-TEST-0052](../../guidance/components/breadcrumb.md#psds-test-0052) |
| [PSDS-REQ-0083](../../guidance/components/breadcrumb.md#psds-req-0083) | Colour is not the only method used to convey the breadcrumb link states. | Expected outcome for this check | [PSDS-TEST-0053](../../guidance/components/breadcrumb.md#psds-test-0053) |
| [PSDS-REQ-0084](../../guidance/components/breadcrumb.md#psds-req-0084) | Breadcrumb text and links are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0054](../../guidance/components/breadcrumb.md#psds-test-0054) |
| [PSDS-REQ-0085](../../guidance/components/breadcrumb.md#psds-req-0085) | Breadcrumb text and links can wrap when magnified more than 200%. | Expected outcome for this check | [PSDS-TEST-0055](../../guidance/components/breadcrumb.md#psds-test-0055) |
| [PSDS-REQ-0086](../../guidance/components/breadcrumb.md#psds-req-0086) | Keyboard can access all links in the breadcrumb. | Expected outcome for this check | [PSDS-TEST-0056](../../guidance/components/breadcrumb.md#psds-test-0056) |
| [PSDS-REQ-0087](../../guidance/components/breadcrumb.md#psds-req-0087) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0057](../../guidance/components/breadcrumb.md#psds-test-0057) |
| [PSDS-REQ-0088](../../guidance/components/breadcrumb.md#psds-req-0088) | Focus indicator is clearly visible in breadcrumb. | Expected outcome for this check | [PSDS-TEST-0058](../../guidance/components/breadcrumb.md#psds-test-0058) |
| [PSDS-REQ-0089](../../guidance/components/breadcrumb.md#psds-req-0089) | Screen reader announces breadcrumb navigation region and items. | Expected outcome for this check | [PSDS-TEST-0059](../../guidance/components/breadcrumb.md#psds-test-0059) |
| [PSDS-REQ-0090](../../guidance/components/breadcrumb.md#psds-req-0090) | Screen reader announces breadcrumb navigation in hierarchical order. | Expected outcome for this check | [PSDS-TEST-0060](../../guidance/components/breadcrumb.md#psds-test-0060) |
| [PSDS-REQ-0091](../../guidance/components/breadcrumb.md#psds-req-0091) | Screen reader announces breadcrumb link titles and state of each link. | Expected outcome for this check | [PSDS-TEST-0061](../../guidance/components/breadcrumb.md#psds-test-0061) |
| [PSDS-REQ-0092](../../guidance/components/breadcrumb.md#psds-req-0092) | Screen reader provides direct description of links. | Expected outcome for this check | [PSDS-TEST-0062](../../guidance/components/breadcrumb.md#psds-test-0062) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0049](../../guidance/components/breadcrumb.md#psds-test-0049) | Breadcrumb text and background meet colour contrast requirements. | [PSDS-REQ-0079](../../guidance/components/breadcrumb.md#psds-req-0079) |
| [PSDS-TEST-0050](../../guidance/components/breadcrumb.md#psds-test-0050) | Breadcrumb separators (arrows) meet colour contrast requirements. | [PSDS-REQ-0080](../../guidance/components/breadcrumb.md#psds-req-0080) |
| [PSDS-TEST-0051](../../guidance/components/breadcrumb.md#psds-test-0051) | Breadcrumb links appear in the same location and order on every page of the website. | [PSDS-REQ-0081](../../guidance/components/breadcrumb.md#psds-req-0081) |
| [PSDS-TEST-0052](../../guidance/components/breadcrumb.md#psds-test-0052) | Breadcrumb links provide location within a set of pages. | [PSDS-REQ-0082](../../guidance/components/breadcrumb.md#psds-req-0082) |
| [PSDS-TEST-0053](../../guidance/components/breadcrumb.md#psds-test-0053) | Colour is not the only method used to convey the breadcrumb link states. | [PSDS-REQ-0083](../../guidance/components/breadcrumb.md#psds-req-0083) |
| [PSDS-TEST-0054](../../guidance/components/breadcrumb.md#psds-test-0054) | Breadcrumb text and links are visible and functional when screen is magnified. | [PSDS-REQ-0084](../../guidance/components/breadcrumb.md#psds-req-0084) |
| [PSDS-TEST-0055](../../guidance/components/breadcrumb.md#psds-test-0055) | Breadcrumb text and links can wrap when magnified more than 200%. | [PSDS-REQ-0085](../../guidance/components/breadcrumb.md#psds-req-0085) |
| [PSDS-TEST-0056](../../guidance/components/breadcrumb.md#psds-test-0056) | Keyboard can access all links in the breadcrumb. | [PSDS-REQ-0086](../../guidance/components/breadcrumb.md#psds-req-0086) |
| [PSDS-TEST-0057](../../guidance/components/breadcrumb.md#psds-test-0057) | Focus follows logical content order. | [PSDS-REQ-0087](../../guidance/components/breadcrumb.md#psds-req-0087) |
| [PSDS-TEST-0058](../../guidance/components/breadcrumb.md#psds-test-0058) | Focus indicator is clearly visible in breadcrumb. | [PSDS-REQ-0088](../../guidance/components/breadcrumb.md#psds-req-0088) |
| [PSDS-TEST-0059](../../guidance/components/breadcrumb.md#psds-test-0059) | Screen reader announces breadcrumb navigation region and items. | [PSDS-REQ-0089](../../guidance/components/breadcrumb.md#psds-req-0089) |
| [PSDS-TEST-0060](../../guidance/components/breadcrumb.md#psds-test-0060) | Screen reader announces breadcrumb navigation in hierarchical order. | [PSDS-REQ-0090](../../guidance/components/breadcrumb.md#psds-req-0090) |
| [PSDS-TEST-0061](../../guidance/components/breadcrumb.md#psds-test-0061) | Screen reader announces breadcrumb link titles and state of each link. | [PSDS-REQ-0091](../../guidance/components/breadcrumb.md#psds-req-0091) |
| [PSDS-TEST-0062](../../guidance/components/breadcrumb.md#psds-test-0062) | Screen reader provides direct description of links. | [PSDS-REQ-0092](../../guidance/components/breadcrumb.md#psds-req-0092) |

<a id="psds-doc-0012"></a>
## Button

Document ID: [PSDS-DOC-0012](../../guidance/components/button.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0004](../../guidance/components/button.md#psds-req-0004) | Keep unavailable actions understandable. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0106](../../guidance/components/button.md#psds-req-0106) | Button text conveys its meaning. | Expected outcome for this check | [PSDS-TEST-0076](../../guidance/components/button.md#psds-test-0076) |
| [PSDS-REQ-0107](../../guidance/components/button.md#psds-req-0107) | Buttons meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0077](../../guidance/components/button.md#psds-test-0077) |
| [PSDS-REQ-0108](../../guidance/components/button.md#psds-req-0108) | Buttons are at least 44 pixels wide. | Expected outcome for this check | [PSDS-TEST-0078](../../guidance/components/button.md#psds-test-0078) |
| [PSDS-REQ-0109](../../guidance/components/button.md#psds-req-0109) | Buttons are visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0079](../../guidance/components/button.md#psds-test-0079) |
| [PSDS-REQ-0110](../../guidance/components/button.md#psds-req-0110) | Buttons do not trap focus. | Expected outcome for this check | [PSDS-TEST-0080](../../guidance/components/button.md#psds-test-0080) |
| [PSDS-REQ-0111](../../guidance/components/button.md#psds-req-0111) | Focus indicators are clearly visible. | Expected outcome for this check | [PSDS-TEST-0081](../../guidance/components/button.md#psds-test-0081) |
| [PSDS-REQ-0112](../../guidance/components/button.md#psds-req-0112) | Focus indicators have proper size, perimeter, and contrast. | Expected outcome for this check | [PSDS-TEST-0082](../../guidance/components/button.md#psds-test-0082) |
| [PSDS-REQ-0113](../../guidance/components/button.md#psds-req-0113) | Screen reader announces buttons in the same order that they appear on the page. | Expected outcome for this check | [PSDS-TEST-0083](../../guidance/components/button.md#psds-test-0083) |
| [PSDS-REQ-0114](../../guidance/components/button.md#psds-req-0114) | Screen reader announces the button role. | Expected outcome for this check | [PSDS-TEST-0084](../../guidance/components/button.md#psds-test-0084) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0076](../../guidance/components/button.md#psds-test-0076) | Button text conveys its meaning. | [PSDS-REQ-0106](../../guidance/components/button.md#psds-req-0106) |
| [PSDS-TEST-0077](../../guidance/components/button.md#psds-test-0077) | Buttons meet colour contrast requirements. | [PSDS-REQ-0107](../../guidance/components/button.md#psds-req-0107) |
| [PSDS-TEST-0078](../../guidance/components/button.md#psds-test-0078) | Buttons are at least 44 pixels wide. | [PSDS-REQ-0108](../../guidance/components/button.md#psds-req-0108) |
| [PSDS-TEST-0079](../../guidance/components/button.md#psds-test-0079) | Buttons are visible and functional when screen is magnified. | [PSDS-REQ-0109](../../guidance/components/button.md#psds-req-0109) |
| [PSDS-TEST-0080](../../guidance/components/button.md#psds-test-0080) | Buttons do not trap focus. | [PSDS-REQ-0110](../../guidance/components/button.md#psds-req-0110) |
| [PSDS-TEST-0081](../../guidance/components/button.md#psds-test-0081) | Focus indicators are clearly visible. | [PSDS-REQ-0111](../../guidance/components/button.md#psds-req-0111) |
| [PSDS-TEST-0082](../../guidance/components/button.md#psds-test-0082) | Focus indicators have proper size, perimeter, and contrast. | [PSDS-REQ-0112](../../guidance/components/button.md#psds-req-0112) |
| [PSDS-TEST-0083](../../guidance/components/button.md#psds-test-0083) | Screen reader announces buttons in the same order that they appear on the page. | [PSDS-REQ-0113](../../guidance/components/button.md#psds-req-0113) |
| [PSDS-TEST-0084](../../guidance/components/button.md#psds-test-0084) | Screen reader announces the button role. | [PSDS-REQ-0114](../../guidance/components/button.md#psds-req-0114) |

<a id="psds-doc-0011"></a>
## Button group

Document ID: [PSDS-DOC-0011](../../guidance/components/button-group.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0093](../../guidance/components/button-group.md#psds-req-0093) | Colour is not the only method used to convey button meaning. | Expected outcome for this check | [PSDS-TEST-0063](../../guidance/components/button-group.md#psds-test-0063) |
| [PSDS-REQ-0094](../../guidance/components/button-group.md#psds-req-0094) | Button group content meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0064](../../guidance/components/button-group.md#psds-test-0064) |
| [PSDS-REQ-0095](../../guidance/components/button-group.md#psds-req-0095) | The width of each button is at least 44 px. | Expected outcome for this check | [PSDS-TEST-0065](../../guidance/components/button-group.md#psds-test-0065) |
| [PSDS-REQ-0096](../../guidance/components/button-group.md#psds-req-0096) | Content and buttons don’t change until the user takes an action. | Expected outcome for this check | [PSDS-TEST-0066](../../guidance/components/button-group.md#psds-test-0066) |
| [PSDS-REQ-0097](../../guidance/components/button-group.md#psds-req-0097) | Using zoom does not obstruct the button group. | Expected outcome for this check | [PSDS-TEST-0067](../../guidance/components/button-group.md#psds-test-0067) |
| [PSDS-REQ-0098](../../guidance/components/button-group.md#psds-req-0098) | Keyboard actions can access all button group functionality. | Expected outcome for this check | [PSDS-TEST-0068](../../guidance/components/button-group.md#psds-test-0068) |
| [PSDS-REQ-0099](../../guidance/components/button-group.md#psds-req-0099) | Button group does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0069](../../guidance/components/button-group.md#psds-test-0069) |
| [PSDS-REQ-0100](../../guidance/components/button-group.md#psds-req-0100) | Button focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0070](../../guidance/components/button-group.md#psds-test-0070) |
| [PSDS-REQ-0101](../../guidance/components/button-group.md#psds-req-0101) | Focus indicator is clearly visible on button group. | Expected outcome for this check | [PSDS-TEST-0071](../../guidance/components/button-group.md#psds-test-0071) |
| [PSDS-REQ-0102](../../guidance/components/button-group.md#psds-req-0102) | Focus indicators have proper size, perimeter, and contrast. | Expected outcome for this check | [PSDS-TEST-0072](../../guidance/components/button-group.md#psds-test-0072) |
| [PSDS-REQ-0103](../../guidance/components/button-group.md#psds-req-0103) | Screen reader announces buttons in group. | Expected outcome for this check | [PSDS-TEST-0073](../../guidance/components/button-group.md#psds-test-0073) |
| [PSDS-REQ-0104](../../guidance/components/button-group.md#psds-req-0104) | Buttons are announced in the same order that they appear on the page. | Expected outcome for this check | [PSDS-TEST-0074](../../guidance/components/button-group.md#psds-test-0074) |
| [PSDS-REQ-0105](../../guidance/components/button-group.md#psds-req-0105) | Screen reader announces labels and state of each element. | Expected outcome for this check | [PSDS-TEST-0075](../../guidance/components/button-group.md#psds-test-0075) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0063](../../guidance/components/button-group.md#psds-test-0063) | Colour is not the only method used to convey button meaning. | [PSDS-REQ-0093](../../guidance/components/button-group.md#psds-req-0093) |
| [PSDS-TEST-0064](../../guidance/components/button-group.md#psds-test-0064) | Button group content meets colour contrast requirements. | [PSDS-REQ-0094](../../guidance/components/button-group.md#psds-req-0094) |
| [PSDS-TEST-0065](../../guidance/components/button-group.md#psds-test-0065) | The width of each button is at least 44 px. | [PSDS-REQ-0095](../../guidance/components/button-group.md#psds-req-0095) |
| [PSDS-TEST-0066](../../guidance/components/button-group.md#psds-test-0066) | Content and buttons don’t change until the user takes an action. | [PSDS-REQ-0096](../../guidance/components/button-group.md#psds-req-0096) |
| [PSDS-TEST-0067](../../guidance/components/button-group.md#psds-test-0067) | Using zoom does not obstruct the button group. | [PSDS-REQ-0097](../../guidance/components/button-group.md#psds-req-0097) |
| [PSDS-TEST-0068](../../guidance/components/button-group.md#psds-test-0068) | Keyboard actions can access all button group functionality. | [PSDS-REQ-0098](../../guidance/components/button-group.md#psds-req-0098) |
| [PSDS-TEST-0069](../../guidance/components/button-group.md#psds-test-0069) | Button group does not trap keyboard focus. | [PSDS-REQ-0099](../../guidance/components/button-group.md#psds-req-0099) |
| [PSDS-TEST-0070](../../guidance/components/button-group.md#psds-test-0070) | Button focus follows logical content order. | [PSDS-REQ-0100](../../guidance/components/button-group.md#psds-req-0100) |
| [PSDS-TEST-0071](../../guidance/components/button-group.md#psds-test-0071) | Focus indicator is clearly visible on button group. | [PSDS-REQ-0101](../../guidance/components/button-group.md#psds-req-0101) |
| [PSDS-TEST-0072](../../guidance/components/button-group.md#psds-test-0072) | Focus indicators have proper size, perimeter, and contrast. | [PSDS-REQ-0102](../../guidance/components/button-group.md#psds-req-0102) |
| [PSDS-TEST-0073](../../guidance/components/button-group.md#psds-test-0073) | Screen reader announces buttons in group. | [PSDS-REQ-0103](../../guidance/components/button-group.md#psds-req-0103) |
| [PSDS-TEST-0074](../../guidance/components/button-group.md#psds-test-0074) | Buttons are announced in the same order that they appear on the page. | [PSDS-REQ-0104](../../guidance/components/button-group.md#psds-req-0104) |
| [PSDS-TEST-0075](../../guidance/components/button-group.md#psds-test-0075) | Screen reader announces labels and state of each element. | [PSDS-REQ-0105](../../guidance/components/button-group.md#psds-req-0105) |

<a id="psds-doc-0013"></a>
## Card

Document ID: [PSDS-DOC-0013](../../guidance/components/card.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0115](../../guidance/components/card.md#psds-req-0115) | Colour is not the only method used to convey meaning. | Expected outcome for this check | [PSDS-TEST-0085](../../guidance/components/card.md#psds-test-0085) |
| [PSDS-REQ-0116](../../guidance/components/card.md#psds-req-0116) | Card content meets colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0086](../../guidance/components/card.md#psds-test-0086) |
| [PSDS-REQ-0117](../../guidance/components/card.md#psds-req-0117) | Links provide direct location description. | Expected outcome for this check | [PSDS-TEST-0087](../../guidance/components/card.md#psds-test-0087) |
| [PSDS-REQ-0118](../../guidance/components/card.md#psds-req-0118) | Headings are clear and descriptive. | Expected outcome for this check | [PSDS-TEST-0088](../../guidance/components/card.md#psds-test-0088) |
| [PSDS-REQ-0119](../../guidance/components/card.md#psds-req-0119) | Touch target size for all clickable elements meets height and width requirements. | Expected outcome for this check | [PSDS-TEST-0089](../../guidance/components/card.md#psds-test-0089) |
| [PSDS-REQ-0120](../../guidance/components/card.md#psds-req-0120) | Using zoom does not obstruct the card elements. | Expected outcome for this check | [PSDS-TEST-0090](../../guidance/components/card.md#psds-test-0090) |
| [PSDS-REQ-0121](../../guidance/components/card.md#psds-req-0121) | Content is accessible through keyboard alone. | Expected outcome for this check | [PSDS-TEST-0091](../../guidance/components/card.md#psds-test-0091) |
| [PSDS-REQ-0122](../../guidance/components/card.md#psds-req-0122) | Keyboard actions will not trap focus. | Expected outcome for this check | [PSDS-TEST-0092](../../guidance/components/card.md#psds-test-0092) |
| [PSDS-REQ-0123](../../guidance/components/card.md#psds-req-0123) | Focus follows a logical content order. | Expected outcome for this check | [PSDS-TEST-0093](../../guidance/components/card.md#psds-test-0093) |
| [PSDS-REQ-0124](../../guidance/components/card.md#psds-req-0124) | Focus indicator is clearly visible around card interactive elements. | Expected outcome for this check | [PSDS-TEST-0094](../../guidance/components/card.md#psds-test-0094) |
| [PSDS-REQ-0125](../../guidance/components/card.md#psds-req-0125) | Screen reader announces groups of cards as an unordered list. | Expected outcome for this check | [PSDS-TEST-0095](../../guidance/components/card.md#psds-test-0095) |
| [PSDS-REQ-0126](../../guidance/components/card.md#psds-req-0126) | Screen reader announces card content. | Expected outcome for this check | [PSDS-TEST-0096](../../guidance/components/card.md#psds-test-0096) |
| [PSDS-REQ-0127](../../guidance/components/card.md#psds-req-0127) | Card content is announced in the same order it appears on the page. | Expected outcome for this check | [PSDS-TEST-0097](../../guidance/components/card.md#psds-test-0097) |
| [PSDS-REQ-0128](../../guidance/components/card.md#psds-req-0128) | Screen reader announces roles and states of links. | Expected outcome for this check | [PSDS-TEST-0098](../../guidance/components/card.md#psds-test-0098) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0085](../../guidance/components/card.md#psds-test-0085) | Colour is not the only method used to convey meaning. | [PSDS-REQ-0115](../../guidance/components/card.md#psds-req-0115) |
| [PSDS-TEST-0086](../../guidance/components/card.md#psds-test-0086) | Card content meets colour contrast requirements. | [PSDS-REQ-0116](../../guidance/components/card.md#psds-req-0116) |
| [PSDS-TEST-0087](../../guidance/components/card.md#psds-test-0087) | Links provide direct location description. | [PSDS-REQ-0117](../../guidance/components/card.md#psds-req-0117) |
| [PSDS-TEST-0088](../../guidance/components/card.md#psds-test-0088) | Headings are clear and descriptive. | [PSDS-REQ-0118](../../guidance/components/card.md#psds-req-0118) |
| [PSDS-TEST-0089](../../guidance/components/card.md#psds-test-0089) | Touch target size for all clickable elements meets height and width requirements. | [PSDS-REQ-0119](../../guidance/components/card.md#psds-req-0119) |
| [PSDS-TEST-0090](../../guidance/components/card.md#psds-test-0090) | Using zoom does not obstruct the card elements. | [PSDS-REQ-0120](../../guidance/components/card.md#psds-req-0120) |
| [PSDS-TEST-0091](../../guidance/components/card.md#psds-test-0091) | Content is accessible through keyboard alone. | [PSDS-REQ-0121](../../guidance/components/card.md#psds-req-0121) |
| [PSDS-TEST-0092](../../guidance/components/card.md#psds-test-0092) | Keyboard actions will not trap focus. | [PSDS-REQ-0122](../../guidance/components/card.md#psds-req-0122) |
| [PSDS-TEST-0093](../../guidance/components/card.md#psds-test-0093) | Focus follows a logical content order. | [PSDS-REQ-0123](../../guidance/components/card.md#psds-req-0123) |
| [PSDS-TEST-0094](../../guidance/components/card.md#psds-test-0094) | Focus indicator is clearly visible around card interactive elements. | [PSDS-REQ-0124](../../guidance/components/card.md#psds-req-0124) |
| [PSDS-TEST-0095](../../guidance/components/card.md#psds-test-0095) | Screen reader announces groups of cards as an unordered list. | [PSDS-REQ-0125](../../guidance/components/card.md#psds-req-0125) |
| [PSDS-TEST-0096](../../guidance/components/card.md#psds-test-0096) | Screen reader announces card content. | [PSDS-REQ-0126](../../guidance/components/card.md#psds-req-0126) |
| [PSDS-TEST-0097](../../guidance/components/card.md#psds-test-0097) | Card content is announced in the same order it appears on the page. | [PSDS-REQ-0127](../../guidance/components/card.md#psds-req-0127) |
| [PSDS-TEST-0098](../../guidance/components/card.md#psds-test-0098) | Screen reader announces roles and states of links. | [PSDS-REQ-0128](../../guidance/components/card.md#psds-req-0128) |

<a id="psds-doc-0014"></a>
## Character count

Document ID: [PSDS-DOC-0014](../../guidance/components/character-count.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0129](../../guidance/components/character-count.md#psds-req-0129) | Visible instructions explain the field’s input requirements. | Expected outcome for this check | [PSDS-TEST-0099](../../guidance/components/character-count.md#psds-test-0099) |
| [PSDS-REQ-0130](../../guidance/components/character-count.md#psds-req-0130) | Users can see information about the number of characters remaining. | Expected outcome for this check | [PSDS-TEST-0100](../../guidance/components/character-count.md#psds-test-0100) |
| [PSDS-REQ-0131](../../guidance/components/character-count.md#psds-req-0131) | Content remains visible and functional when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0101](../../guidance/components/character-count.md#psds-test-0101) |
| [PSDS-REQ-0132](../../guidance/components/character-count.md#psds-req-0132) | Formatting remains when screen is magnified. | Expected outcome for this check | [PSDS-TEST-0102](../../guidance/components/character-count.md#psds-test-0102) |
| [PSDS-REQ-0133](../../guidance/components/character-count.md#psds-req-0133) | Field can be accessed with keyboard navigation. | Expected outcome for this check | [PSDS-TEST-0103](../../guidance/components/character-count.md#psds-test-0103) |
| [PSDS-REQ-0134](../../guidance/components/character-count.md#psds-req-0134) | Screen reader announces remaining character count. | Expected outcome for this check | [PSDS-TEST-0104](../../guidance/components/character-count.md#psds-test-0104) |
| [PSDS-REQ-0135](../../guidance/components/character-count.md#psds-req-0135) | Screen reader announces field label and character count. | Expected outcome for this check | [PSDS-TEST-0105](../../guidance/components/character-count.md#psds-test-0105) |
| [PSDS-REQ-0136](../../guidance/components/character-count.md#psds-req-0136) | Screen reader announces violations of character limit. | Expected outcome for this check | [PSDS-TEST-0106](../../guidance/components/character-count.md#psds-test-0106) |
| [PSDS-REQ-0137](../../guidance/components/character-count.md#psds-req-0137) | Users receive feedback about character count errors. | Expected outcome for this check | [PSDS-TEST-0107](../../guidance/components/character-count.md#psds-test-0107) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0099](../../guidance/components/character-count.md#psds-test-0099) | Visible instructions explain the field’s input requirements. | [PSDS-REQ-0129](../../guidance/components/character-count.md#psds-req-0129) |
| [PSDS-TEST-0100](../../guidance/components/character-count.md#psds-test-0100) | Users can see information about the number of characters remaining. | [PSDS-REQ-0130](../../guidance/components/character-count.md#psds-req-0130) |
| [PSDS-TEST-0101](../../guidance/components/character-count.md#psds-test-0101) | Content remains visible and functional when screen is magnified. | [PSDS-REQ-0131](../../guidance/components/character-count.md#psds-req-0131) |
| [PSDS-TEST-0102](../../guidance/components/character-count.md#psds-test-0102) | Formatting remains when screen is magnified. | [PSDS-REQ-0132](../../guidance/components/character-count.md#psds-req-0132) |
| [PSDS-TEST-0103](../../guidance/components/character-count.md#psds-test-0103) | Field can be accessed with keyboard navigation. | [PSDS-REQ-0133](../../guidance/components/character-count.md#psds-req-0133) |
| [PSDS-TEST-0104](../../guidance/components/character-count.md#psds-test-0104) | Screen reader announces remaining character count. | [PSDS-REQ-0134](../../guidance/components/character-count.md#psds-req-0134) |
| [PSDS-TEST-0105](../../guidance/components/character-count.md#psds-test-0105) | Screen reader announces field label and character count. | [PSDS-REQ-0135](../../guidance/components/character-count.md#psds-req-0135) |
| [PSDS-TEST-0106](../../guidance/components/character-count.md#psds-test-0106) | Screen reader announces violations of character limit. | [PSDS-REQ-0136](../../guidance/components/character-count.md#psds-req-0136) |
| [PSDS-TEST-0107](../../guidance/components/character-count.md#psds-test-0107) | Users receive feedback about character count errors. | [PSDS-REQ-0137](../../guidance/components/character-count.md#psds-req-0137) |

<a id="psds-doc-0015"></a>
## Checkbox

Document ID: [PSDS-DOC-0015](../../guidance/components/checkbox.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0138](../../guidance/components/checkbox.md#psds-req-0138) | Visible instructions explain checkbox requirements. | Expected outcome for this check | [PSDS-TEST-0108](../../guidance/components/checkbox.md#psds-test-0108) |
| [PSDS-REQ-0139](../../guidance/components/checkbox.md#psds-req-0139) | Checkbox labels are descriptive, brief and clear. | Expected outcome for this check | [PSDS-TEST-0109](../../guidance/components/checkbox.md#psds-test-0109) |
| [PSDS-REQ-0140](../../guidance/components/checkbox.md#psds-req-0140) | Focus indicator on checkbox is clearly visible. | Expected outcome for this check | [PSDS-TEST-0110](../../guidance/components/checkbox.md#psds-test-0110) |
| [PSDS-REQ-0141](../../guidance/components/checkbox.md#psds-req-0141) | Checkbox focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0111](../../guidance/components/checkbox.md#psds-test-0111) |
| [PSDS-REQ-0142](../../guidance/components/checkbox.md#psds-req-0142) | Users can access and select checkbox items using only a keyboard. | Expected outcome for this check | [PSDS-TEST-0112](../../guidance/components/checkbox.md#psds-test-0112) |
| [PSDS-REQ-0143](../../guidance/components/checkbox.md#psds-req-0143) | Screen reader announces the checkbox group label and then announces each checkbox. | Expected outcome for this check | [PSDS-TEST-0113](../../guidance/components/checkbox.md#psds-test-0113) |
| [PSDS-REQ-0144](../../guidance/components/checkbox.md#psds-req-0144) | Screen reader values for checkbox buttons match screen display. | Expected outcome for this check | [PSDS-TEST-0114](../../guidance/components/checkbox.md#psds-test-0114) |
| [PSDS-REQ-0145](../../guidance/components/checkbox.md#psds-req-0145) | Screen reader announces all labels. | Expected outcome for this check | [PSDS-TEST-0115](../../guidance/components/checkbox.md#psds-test-0115) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0108](../../guidance/components/checkbox.md#psds-test-0108) | Visible instructions explain checkbox requirements. | [PSDS-REQ-0138](../../guidance/components/checkbox.md#psds-req-0138) |
| [PSDS-TEST-0109](../../guidance/components/checkbox.md#psds-test-0109) | Checkbox labels are descriptive, brief and clear. | [PSDS-REQ-0139](../../guidance/components/checkbox.md#psds-req-0139) |
| [PSDS-TEST-0110](../../guidance/components/checkbox.md#psds-test-0110) | Focus indicator on checkbox is clearly visible. | [PSDS-REQ-0140](../../guidance/components/checkbox.md#psds-req-0140) |
| [PSDS-TEST-0111](../../guidance/components/checkbox.md#psds-test-0111) | Checkbox focus follows logical content order. | [PSDS-REQ-0141](../../guidance/components/checkbox.md#psds-req-0141) |
| [PSDS-TEST-0112](../../guidance/components/checkbox.md#psds-test-0112) | Users can access and select checkbox items using only a keyboard. | [PSDS-REQ-0142](../../guidance/components/checkbox.md#psds-req-0142) |
| [PSDS-TEST-0113](../../guidance/components/checkbox.md#psds-test-0113) | Screen reader announces the checkbox group label and then announces each checkbox. | [PSDS-REQ-0143](../../guidance/components/checkbox.md#psds-req-0143) |
| [PSDS-TEST-0114](../../guidance/components/checkbox.md#psds-test-0114) | Screen reader values for checkbox buttons match screen display. | [PSDS-REQ-0144](../../guidance/components/checkbox.md#psds-req-0144) |
| [PSDS-TEST-0115](../../guidance/components/checkbox.md#psds-test-0115) | Screen reader announces all labels. | [PSDS-REQ-0145](../../guidance/components/checkbox.md#psds-req-0145) |

<a id="psds-doc-0016"></a>
## Collection

Document ID: [PSDS-DOC-0016](../../guidance/components/collection.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0146](../../guidance/components/collection.md#psds-req-0146) | Headings are structured in a logical order. | Expected outcome for this check | [PSDS-TEST-0116](../../guidance/components/collection.md#psds-test-0116) |
| [PSDS-REQ-0147](../../guidance/components/collection.md#psds-req-0147) | Collection works on mobile devices. | Expected outcome for this check | [PSDS-TEST-0117](../../guidance/components/collection.md#psds-test-0117) |
| [PSDS-REQ-0148](../../guidance/components/collection.md#psds-req-0148) | Colour is not the only method used to convey meaning. | Expected outcome for this check | [PSDS-TEST-0118](../../guidance/components/collection.md#psds-test-0118) |
| [PSDS-REQ-0149](../../guidance/components/collection.md#psds-req-0149) | Links, text and tags in the collection meet colour contrast requirements. | Expected outcome for this check | [PSDS-TEST-0119](../../guidance/components/collection.md#psds-test-0119) |
| [PSDS-REQ-0150](../../guidance/components/collection.md#psds-req-0150) | All headings are clear and descriptive. | Expected outcome for this check | [PSDS-TEST-0120](../../guidance/components/collection.md#psds-test-0120) |
| [PSDS-REQ-0151](../../guidance/components/collection.md#psds-req-0151) | Collection content is accessible using only keyboard. | Expected outcome for this check | [PSDS-TEST-0121](../../guidance/components/collection.md#psds-test-0121) |
| [PSDS-REQ-0152](../../guidance/components/collection.md#psds-req-0152) | Collection content does not trap keyboard focus. | Expected outcome for this check | [PSDS-TEST-0122](../../guidance/components/collection.md#psds-test-0122) |
| [PSDS-REQ-0153](../../guidance/components/collection.md#psds-req-0153) | Focus follows logical content order. | Expected outcome for this check | [PSDS-TEST-0123](../../guidance/components/collection.md#psds-test-0123) |
| [PSDS-REQ-0154](../../guidance/components/collection.md#psds-req-0154) | Focus indicator is clearly visible. | Expected outcome for this check | [PSDS-TEST-0124](../../guidance/components/collection.md#psds-test-0124) |
| [PSDS-REQ-0155](../../guidance/components/collection.md#psds-req-0155) | Icons or graphics provide a text alternative for screen readers when needed. | Expected outcome for this check | [PSDS-TEST-0125](../../guidance/components/collection.md#psds-test-0125) |
| [PSDS-REQ-0156](../../guidance/components/collection.md#psds-req-0156) | Screen reader announces collection region. | Expected outcome for this check | [PSDS-TEST-0126](../../guidance/components/collection.md#psds-test-0126) |
| [PSDS-REQ-0157](../../guidance/components/collection.md#psds-req-0157) | Collection content is read in the same order that it appears on the page. | Expected outcome for this check | [PSDS-TEST-0127](../../guidance/components/collection.md#psds-test-0127) |
| [PSDS-REQ-0158](../../guidance/components/collection.md#psds-req-0158) | Screen reader provides direct description of links. | Expected outcome for this check | [PSDS-TEST-0128](../../guidance/components/collection.md#psds-test-0128) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0116](../../guidance/components/collection.md#psds-test-0116) | Headings are structured in a logical order. | [PSDS-REQ-0146](../../guidance/components/collection.md#psds-req-0146) |
| [PSDS-TEST-0117](../../guidance/components/collection.md#psds-test-0117) | Collection works on mobile devices. | [PSDS-REQ-0147](../../guidance/components/collection.md#psds-req-0147) |
| [PSDS-TEST-0118](../../guidance/components/collection.md#psds-test-0118) | Colour is not the only method used to convey meaning. | [PSDS-REQ-0148](../../guidance/components/collection.md#psds-req-0148) |
| [PSDS-TEST-0119](../../guidance/components/collection.md#psds-test-0119) | Links, text and tags in the collection meet colour contrast requirements. | [PSDS-REQ-0149](../../guidance/components/collection.md#psds-req-0149) |
| [PSDS-TEST-0120](../../guidance/components/collection.md#psds-test-0120) | All headings are clear and descriptive. | [PSDS-REQ-0150](../../guidance/components/collection.md#psds-req-0150) |
| [PSDS-TEST-0121](../../guidance/components/collection.md#psds-test-0121) | Collection content is accessible using only keyboard. | [PSDS-REQ-0151](../../guidance/components/collection.md#psds-req-0151) |
| [PSDS-TEST-0122](../../guidance/components/collection.md#psds-test-0122) | Collection content does not trap keyboard focus. | [PSDS-REQ-0152](../../guidance/components/collection.md#psds-req-0152) |
| [PSDS-TEST-0123](../../guidance/components/collection.md#psds-test-0123) | Focus follows logical content order. | [PSDS-REQ-0153](../../guidance/components/collection.md#psds-req-0153) |
| [PSDS-TEST-0124](../../guidance/components/collection.md#psds-test-0124) | Focus indicator is clearly visible. | [PSDS-REQ-0154](../../guidance/components/collection.md#psds-req-0154) |
| [PSDS-TEST-0125](../../guidance/components/collection.md#psds-test-0125) | Icons or graphics provide a text alternative for screen readers when needed. | [PSDS-REQ-0155](../../guidance/components/collection.md#psds-req-0155) |
| [PSDS-TEST-0126](../../guidance/components/collection.md#psds-test-0126) | Screen reader announces collection region. | [PSDS-REQ-0156](../../guidance/components/collection.md#psds-req-0156) |
| [PSDS-TEST-0127](../../guidance/components/collection.md#psds-test-0127) | Collection content is read in the same order that it appears on the page. | [PSDS-REQ-0157](../../guidance/components/collection.md#psds-req-0157) |
| [PSDS-TEST-0128](../../guidance/components/collection.md#psds-test-0128) | Screen reader provides direct description of links. | [PSDS-REQ-0158](../../guidance/components/collection.md#psds-req-0158) |

<a id="psds-doc-0017"></a>
## Combo box

Document ID: [PSDS-DOC-0017](../../guidance/components/combo-box.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0005](../../guidance/components/combo-box.md#psds-req-0005) | Initialisation properties. | Requirement entry; no separate status recorded | No mapping recorded |
| [PSDS-REQ-0159](../../guidance/components/combo-box.md#psds-req-0159) | Combo box works on mobile devices. | Expected outcome for this check | [PSDS-TEST-0129](../../guidance/components/combo-box.md#psds-test-0129) |
| [PSDS-REQ-0160](../../guidance/components/combo-box.md#psds-req-0160) | Colour is not the only method used to convey meaning. | Expected outcome for this check | [PSDS-TEST-0130](../../guidance/components/combo-box.md#psds-test-0130) |
| [PSDS-REQ-0161](../../guidance/components/combo-box.md#psds-req-0161) | Text content inside the combo box has proper contrast. | Expected outcome for this check | [PSDS-TEST-0131](../../guidance/components/combo-box.md#psds-test-0131) |
| [PSDS-REQ-0162](../../guidance/components/combo-box.md#psds-req-0162) | Combo box icon elements have proper contrast. | Expected outcome for this check | [PSDS-TEST-0132](../../guidance/components/combo-box.md#psds-test-0132) |
| [PSDS-REQ-0163](../../guidance/components/combo-box.md#psds-req-0163) | Combo box has appropriate labels and instructions. | Expected outcome for this check | [PSDS-TEST-0133](../../guidance/components/combo-box.md#psds-test-0133) |
| [PSDS-REQ-0164](../../guidance/components/combo-box.md#psds-req-0164) | Page context does not change before form submission. | Expected outcome for this check | [PSDS-TEST-0134](../../guidance/components/combo-box.md#psds-test-0134) |
| [PSDS-REQ-0165](../../guidance/components/combo-box.md#psds-req-0165) | Using zoom does not obstruct the combo box. | Expected outcome for this check | [PSDS-TEST-0135](../../guidance/components/combo-box.md#psds-test-0135) |
| [PSDS-REQ-0166](../../guidance/components/combo-box.md#psds-req-0166) | Focus indicator is clearly visible around combo box. | Expected outcome for this check | [PSDS-TEST-0136](../../guidance/components/combo-box.md#psds-test-0136) |
| [PSDS-REQ-0167](../../guidance/components/combo-box.md#psds-req-0167) | Tabbing into the combo box doesn’t trigger a change of context. | Expected outcome for this check | [PSDS-TEST-0137](../../guidance/components/combo-box.md#psds-test-0137) |
| [PSDS-REQ-0168](../../guidance/components/combo-box.md#psds-req-0168) | Keyboard actions can access all combo box functionality. | Expected outcome for this check | [PSDS-TEST-0138](../../guidance/components/combo-box.md#psds-test-0138) |
| [PSDS-REQ-0169](../../guidance/components/combo-box.md#psds-req-0169) | Screen reader announces type and number of options. | Expected outcome for this check | [PSDS-TEST-0139](../../guidance/components/combo-box.md#psds-test-0139) |
| [PSDS-REQ-0170](../../guidance/components/combo-box.md#psds-req-0170) | Screen reader announces “combo box” upon initial interaction. | Expected outcome for this check | [PSDS-TEST-0140](../../guidance/components/combo-box.md#psds-test-0140) |
| [PSDS-REQ-0171](../../guidance/components/combo-box.md#psds-req-0171) | Screen readers identify combo boxes the same way when more than one is on a page. | Expected outcome for this check | [PSDS-TEST-0141](../../guidance/components/combo-box.md#psds-test-0141) |
| [PSDS-REQ-0172](../../guidance/components/combo-box.md#psds-req-0172) | Combo box offers visual and auditory instructions. | Expected outcome for this check | [PSDS-TEST-0142](../../guidance/components/combo-box.md#psds-test-0142) |
| [PSDS-REQ-0173](../../guidance/components/combo-box.md#psds-req-0173) | Screen reader announces label, role, value, and state for combo box. | Expected outcome for this check | [PSDS-TEST-0143](../../guidance/components/combo-box.md#psds-test-0143) |
| [PSDS-REQ-0174](../../guidance/components/combo-box.md#psds-req-0174) | Screen reader announces a default selection without opening the list. | Expected outcome for this check | [PSDS-TEST-0144](../../guidance/components/combo-box.md#psds-test-0144) |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0129](../../guidance/components/combo-box.md#psds-test-0129) | Combo box works on mobile devices. | [PSDS-REQ-0159](../../guidance/components/combo-box.md#psds-req-0159) |
| [PSDS-TEST-0130](../../guidance/components/combo-box.md#psds-test-0130) | Colour is not the only method used to convey meaning. | [PSDS-REQ-0160](../../guidance/components/combo-box.md#psds-req-0160) |
| [PSDS-TEST-0131](../../guidance/components/combo-box.md#psds-test-0131) | Text content inside the combo box has proper contrast. | [PSDS-REQ-0161](../../guidance/components/combo-box.md#psds-req-0161) |
| [PSDS-TEST-0132](../../guidance/components/combo-box.md#psds-test-0132) | Combo box icon elements have proper contrast. | [PSDS-REQ-0162](../../guidance/components/combo-box.md#psds-req-0162) |
| [PSDS-TEST-0133](../../guidance/components/combo-box.md#psds-test-0133) | Combo box has appropriate labels and instructions. | [PSDS-REQ-0163](../../guidance/components/combo-box.md#psds-req-0163) |
| [PSDS-TEST-0134](../../guidance/components/combo-box.md#psds-test-0134) | Page context does not change before form submission. | [PSDS-REQ-0164](../../guidance/components/combo-box.md#psds-req-0164) |
| [PSDS-TEST-0135](../../guidance/components/combo-box.md#psds-test-0135) | Using zoom does not obstruct the combo box. | [PSDS-REQ-0165](../../guidance/components/combo-box.md#psds-req-0165) |
| [PSDS-TEST-0136](../../guidance/components/combo-box.md#psds-test-0136) | Focus indicator is clearly visible around combo box. | [PSDS-REQ-0166](../../guidance/components/combo-box.md#psds-req-0166) |
| [PSDS-TEST-0137](../../guidance/components/combo-box.md#psds-test-0137) | Tabbing into the combo box doesn’t trigger a change of context. | [PSDS-REQ-0167](../../guidance/components/combo-box.md#psds-req-0167) |
| [PSDS-TEST-0138](../../guidance/components/combo-box.md#psds-test-0138) | Keyboard actions can access all combo box functionality. | [PSDS-REQ-0168](../../guidance/components/combo-box.md#psds-req-0168) |
| [PSDS-TEST-0139](../../guidance/components/combo-box.md#psds-test-0139) | Screen reader announces type and number of options. | [PSDS-REQ-0169](../../guidance/components/combo-box.md#psds-req-0169) |
| [PSDS-TEST-0140](../../guidance/components/combo-box.md#psds-test-0140) | Screen reader announces “combo box” upon initial interaction. | [PSDS-REQ-0170](../../guidance/components/combo-box.md#psds-req-0170) |
| [PSDS-TEST-0141](../../guidance/components/combo-box.md#psds-test-0141) | Screen readers identify combo boxes the same way when more than one is on a page. | [PSDS-REQ-0171](../../guidance/components/combo-box.md#psds-req-0171) |
| [PSDS-TEST-0142](../../guidance/components/combo-box.md#psds-test-0142) | Combo box offers visual and auditory instructions. | [PSDS-REQ-0172](../../guidance/components/combo-box.md#psds-req-0172) |
| [PSDS-TEST-0143](../../guidance/components/combo-box.md#psds-test-0143) | Screen reader announces label, role, value, and state for combo box. | [PSDS-REQ-0173](../../guidance/components/combo-box.md#psds-req-0173) |
| [PSDS-TEST-0144](../../guidance/components/combo-box.md#psds-test-0144) | Screen reader announces a default selection without opening the list. | [PSDS-REQ-0174](../../guidance/components/combo-box.md#psds-req-0174) |

<a id="psds-doc-0036"></a>
## Components

Document ID: [PSDS-DOC-0036](../../guidance/components/overview.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0350](../../guidance/components/overview.md#psds-test-0350) | Follow each component link and confirm the title and expected component match. | No explicit requirement mapping |
| [PSDS-TEST-0351](../../guidance/components/overview.md#psds-test-0351) | Find an appropriate component for a task using headings and a screen reader links list. Navigation links identify their destination. | No explicit requirement mapping |
