# Templates

[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.

## Guide directory

- [404 page](#psds-doc-0075)
- [Address form](#psds-doc-0076)
- [Name form](#psds-doc-0077)
- [Password reset form](#psds-doc-0078)
- [Sign-in form](#psds-doc-0079)
- [Form templates](#psds-doc-0080)
- [Component semantics contract](#psds-doc-0099)

<a id="psds-doc-0075"></a>
## 404 page

Document ID: [PSDS-DOC-0075](../../guidance/templates/404-page.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0584](../../guidance/templates/404-page.md#psds-test-0584) | Request an unavailable page. The server returns 404 and the visible page title, heading and main message identify the problem. | No explicit requirement mapping |
| [PSDS-TEST-0585](../../guidance/templates/404-page.md#psds-test-0585) | Reach the recovery links with keyboard and screen reader. Confirm search, home or support can continue the task and focus remains visible. | No explicit requirement mapping |

<a id="psds-doc-0076"></a>
## Address form

Document ID: [PSDS-DOC-0076](../../guidance/templates/form-templates/address-form.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0586](../../guidance/templates/form-templates/address-form.md#psds-test-0586) | Fill the address form with browser autofill and keyboard alone. Match each control to a visible label and appropriate autocomplete purpose. | No explicit requirement mapping |
| [PSDS-TEST-0587](../../guidance/templates/form-templates/address-form.md#psds-test-0587) | Try a supported address with optional parts omitted, non-ASCII characters and long text. The form saves it and displays field-specific errors for invalid inputs. | No explicit requirement mapping |

<a id="psds-doc-0077"></a>
## Name form

Document ID: [PSDS-DOC-0077](../../guidance/templates/form-templates/name-form.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0588](../../guidance/templates/form-templates/name-form.md#psds-test-0588) | Test single names, long names and names with apostrophes, hyphens and Unicode. Meaningful stored values survive submission and redisplay. | No explicit requirement mapping |
| [PSDS-TEST-0589](../../guidance/templates/form-templates/name-form.md#psds-test-0589) | With a screen reader, verify that field labels and any group legend identify the requested parts of the name. | No explicit requirement mapping |

<a id="psds-doc-0078"></a>
## Password reset form

Document ID: [PSDS-DOC-0078](../../guidance/templates/form-templates/password-reset-form.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0590](../../guidance/templates/form-templates/password-reset-form.md#psds-test-0590) | Request a reset using synthetic known and unknown accounts. The page provides the same public confirmation and a clear route back to sign-in. | No explicit requirement mapping |
| [PSDS-TEST-0591](../../guidance/templates/form-templates/password-reset-form.md#psds-test-0591) | Use a keyboard and screen reader to check the input, error handling, confirmation and pass-through into the reset flow. | No explicit requirement mapping |

<a id="psds-doc-0079"></a>
## Sign-in form

Document ID: [PSDS-DOC-0079](../../guidance/templates/form-templates/sign-in-form.md).

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0592](../../guidance/templates/form-templates/sign-in-form.md#psds-test-0592) | Complete sign-in using a password manager and keyboard alone. Username and password support autofill and paste. | No explicit requirement mapping |
| [PSDS-TEST-0593](../../guidance/templates/form-templates/sign-in-form.md#psds-test-0593) | If the password visibility control is present, activate it from the keyboard. Its accessible name or state updates and focus stays on the control. | No explicit requirement mapping |
| [PSDS-TEST-0594](../../guidance/templates/form-templates/sign-in-form.md#psds-test-0594) | Trigger a failed sign-in using a test account. The message is available to assistive technology and explains the recovery options. | No explicit requirement mapping |

<a id="psds-doc-0080"></a>
## Form templates

Document ID: [PSDS-DOC-0080](../../guidance/templates/form-templates.md).

### Requirements and expected outcomes

| Source ID | Registered description | Classification in register | Explicitly linked test IDs |
| --- | --- | --- | --- |
| [PSDS-REQ-0030](../../guidance/templates/form-templates.md#psds-req-0030) | Use the &#96;required&#96; attribute. | Requirement entry; no separate status recorded | No mapping recorded |

### Tests and checks

| Source ID | Registered check or expected result | Verifies |
| --- | --- | --- |
| [PSDS-TEST-0595](../../guidance/templates/form-templates.md#psds-test-0595) | Complete representative forms with keyboard and a screen reader. Instructions, labels, groups, errors and required states remain clear. | No explicit requirement mapping |
| [PSDS-TEST-0596](../../guidance/templates/form-templates.md#psds-test-0596) | Submit invalid fields and return to the page. Verify visible correction instructions and preservation of valid input. | No explicit requirement mapping |

<a id="psds-doc-0099"></a>
## Component semantics contract

Document ID: [PSDS-DOC-0099](../../guidance/templates/component-semantics-contract.md).

No requirement or test IDs are registered against this guide. Read the source for its scope.
