# Input mask

Document ID: `PSDS-DOC-0029`

An input mask is a string expression that constrains input to support valid input values.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Social Security Number Input Mask</h3>
<form class="ds-form">
  <label class="ds-label" for="ssn">Social Security Number</label>
  <div class="ds-hint" id="ssnHint">For example, 123 45 6789</div>
  <input id="ssn" inputmode="numeric" name="ssn" placeholder="___ __ ____" pattern="^(?!(000|666|9))\d{3} (?!00)\d{2} (?!0000)\d{4}$" class="ds-input ds-masked" aria-describedby="ssnHint">
</form>
<h3 class="site-preview-heading">US Telephone Number Input Mask</h3>
<form class="ds-form">
  <label class="ds-label" for="tel">US Telephone Number</label>
  <div class="ds-hint" id="telHint">For example, 123-456-7890</div>
  <input id="tel" type="tel" inputmode="numeric" name="tel" placeholder="___-___-____" pattern="\d{3}-\d{3}-\d{4}" class="ds-input ds-masked" aria-describedby="telHint">
</form>
<h3 class="site-preview-heading">9 Digit US ZIP Code Input Mask</h3>
<form class="ds-form">
  <label class="ds-label" for="zip">ZIP Code</label>
  <div class="ds-hint" id="zipHint">For example, 12345-6789</div>
  <input id="zip" inputmode="numeric" name="zip" placeholder="_____-____" pattern="^[0-9]{5}(?:-[0-9]{4})?$" class="ds-input ds-masked" aria-describedby="zipHint">
</form>
<h3 class="site-preview-heading">Alphanumeric Input Mask</h3>
<form class="ds-form">
  <label class="ds-label" for="alphanumeric">Alphanumeric</label>
  <div class="ds-hint" id="alphanumericHint">For example, A1B 2C3</div>
  <input id="alphanumeric" inputmode="text" name="alphanumeric" placeholder="___ ___" pattern="\w\d\w \d\w\d" class="ds-input ds-masked" aria-describedby="alphanumericHint" data-charset="A#A #A#">
</form>
```

### Code examples

``` html
<h3 class="site-preview-heading">Social Security Number Input Mask</h3>

<form class="ds-form">
  <label class="ds-label" for="ssn">Social Security Number</label>
  <div class="ds-hint" id="ssnHint">For example, 123 45 6789</div>
  <input
    id="ssn"
    inputmode="numeric"
    name="ssn"
    placeholder="___ __ ____"
    pattern="^(?!(000|666|9))\d{3} (?!00)\d{2} (?!0000)\d{4}$"
    class="ds-input ds-masked"
    aria-describedby="ssnHint"
  />
</form>

<h3 class="site-preview-heading">US Telephone Number Input Mask</h3>

<form class="ds-form">
  <label class="ds-label" for="tel">US Telephone Number</label>
  <div class="ds-hint" id="telHint">For example, 123-456-7890</div>
  <input
    id="tel"
    type="tel"
    inputmode="numeric"
    name="tel"
    placeholder="___-___-____"
    pattern="\d{3}-\d{3}-\d{4}"
    class="ds-input ds-masked"
    aria-describedby="telHint"
  />
</form>

<h3 class="site-preview-heading">9 Digit US ZIP Code Input Mask</h3>

<form class="ds-form">
  <label class="ds-label" for="zip">ZIP Code</label>
  <div class="ds-hint" id="zipHint">For example, 12345-6789</div>
  <input
    id="zip"
    inputmode="numeric"
    name="zip"
    placeholder="_____-____"
    pattern="^[0-9]{5}(?:-[0-9]{4})?$"
    class="ds-input ds-masked"
    aria-describedby="zipHint"
  />
</form>

<h3 class="site-preview-heading">Alphanumeric Input Mask</h3>

<form class="ds-form">
  <label class="ds-label" for="alphanumeric">Alphanumeric</label>
  <div class="ds-hint" id="alphanumericHint">For example, A1B 2C3</div>
  <input
    id="alphanumeric"
    inputmode="text"
    name="alphanumeric"
    placeholder="___ ___"
    pattern="\w\d\w \d\w\d"
    class="ds-input ds-masked"
    aria-describedby="alphanumericHint"
    data-charset="A#A #A#"
  />
</form>
```

## Guidance

### When to use the input mask component

- **Common input patterns.** In fields with a specific expected format like Social Security Number or ZIP code, an input mask allows you to constrain and shape the information being entered into that format, without impairing the user’s ability to copy/paste or correct mistyping.

### When to consider something else

- **When the input requires a free-form field.** When there isn’t a common input pattern to use, input masking is not appropriate.
- **When the pattern is too complicated to allow for a valid input mask.** A pattern like email, with many possible scenarios for input, is not a good candidate for masking. Allow the user to enter their email address (or other complicated data) and have your validation library confirm before form submission.

### Usability guidance

- **Wait to validate.** Only show error validation messages or stylings after a user has interacted with a particular field.

### Accessibility guidance

Test the input mask component in your own project.

The design system tested the input mask component for accessibility. You should test your implementation, too.

[Use input mask accessibility tests](#accessibility-tests)

- **Include a label.** Make sure each form control includes a `label` with a `for` attribute related to the `id` of the `input` element it labels.
- **Use helpful hint text.** Make sure any hint text helps users understand what they need to input.
- **Customization.** As you customise, make sure you follow accessibility guidelines for form templates and the [accessibility guidelines for form controls](form.md).

### Using the input mask component

<a id="psds-req-0014"></a>`PSDS-REQ-0014` The examples in the Preview section, above, are common input masks, but you can adapt the code to meet the needs of your project. In order to extend the functionality of the input mask, you must include a `placeholder` attribute as the visible input mask, using the underscore `_` to represent a character the user should enter. You may use punctuation literals like `[space]`, `-`, `/`, or `(` to help format your mask, but these literals will not be included in the final submitted value. You also need a related `pattern` attribute on the `input` element, its value expressed as a regular expression that describes the intended format of the input data. Additionally, if the expected input is numeric, make sure to add the `inputmode="numeric"` attribute and setting so the numeric keypad is displayed. For example, an `input` with an input mask of three groups of three numerals, separated with spaces might have the following properties:

    placeholder="___ ___ ___"
    pattern="\d\d\d \d\d\d \d\d\d"
    inputmode="numeric"

### The input mask and alphanumeric characters

Input mask examples include an alphanumeric version which can be customised to meet your needs. To implement an alphanumeric input mask, you will need to add the attribute `data-charset` to the input tag. Similar to the `pattern` attribute, include a number sign `#` for each number and an `A` for each required letter. We recommend changing inputmode to `text` so the full keyboard is available to your user.

If your input mask calls for a pattern such as *1A2 B3C*, you would implement that by adding the following attributes and character formatting to your input element:

    placeholder="___ ___"
    pattern="\w\d\w \d\w\d"
    data-charset="A#A #A#"

#### Input mask settings

*This component has no settings.*

#### Input mask variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-input-mask";`

## Component semantics contract

Version 1.0 for web services. **Task:** Enter a formatted reference number. Source: PSDS-DOC-0029 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled text input with a persistent format example. Keep its accessible value consistent with the displayed entry.

| Trigger | Expected experience | Verification |
|---|---|---|
| Type, paste or edit in the middle | The mask accepts supported formats and permits correction without trapping or unexpectedly moving the caret. | Exercise this scenario in the host service and compare the observed result. |
| Submit an incomplete value | Preserve the entry and explain the missing or invalid part in text. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0289](#psds-test-0289) — Screen readers announce the field’s purpose.
- [PSDS-TEST-0290](#psds-test-0290) — Instructions and hint text are read by a screen reader.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0282"></a>`PSDS-TEST-0282` <a id="psds-req-0305"></a>`PSDS-REQ-0305` **Input mask heading is clear and descriptive.** When you view the input mask, the headings and hint text are clear and concise.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the input mask component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0283"></a>`PSDS-TEST-0283` <a id="psds-req-0306"></a>`PSDS-REQ-0306` **Input mask remains visible and functional when screen is magnified.** When you zoom in to 200%, the input mask is still readable, legible, usable and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the input mask component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the input mask.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0284"></a>`PSDS-TEST-0284` <a id="psds-req-0307"></a>`PSDS-REQ-0307` **The input mask is operable using only a keyboard.** Using only a keyboard, you can navigate to the input mask, type in it, and navigate away from it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0285"></a>`PSDS-TEST-0285` <a id="psds-req-0308"></a>`PSDS-REQ-0308` **Input mask does not trap focus.** When you navigate with a keyboard, you can easily move into and out of the input mask.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0286"></a>`PSDS-TEST-0286` <a id="psds-req-0309"></a>`PSDS-REQ-0309` **Tabbing into the input mask doesn’t trigger a change of context.** When using a keyboard to access the input mask, there is no change until you activate it with the enter key or spacebar. For example, entering text doesn’t cause the focus to jump to the next field.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the input mask component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0287"></a>`PSDS-TEST-0287` <a id="psds-req-0310"></a>`PSDS-REQ-0310` **Screen reader announces field purpose.** When using a screen reader to access the input mask field, you hear the field label, text related to the field, and whether or not the field is required.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0288"></a>`PSDS-TEST-0288` <a id="psds-req-0311"></a>`PSDS-REQ-0311` **Clear feedback is provided.** When you type into the input mask and make a mistake, you receive clear instructions about how to fix your mistake. This feedback should be shown on the page and announced through screen readers.

  WCAG [3.3.3 Error suggestion](https://www.w3.org/TR/WCAG21/#error-suggestion)

- <a id="psds-test-0289"></a>`PSDS-TEST-0289` <a id="psds-req-0312"></a>`PSDS-REQ-0312` **Screen readers announce the field’s purpose.** When using a screen reader, you hear the purpose of the input mask field. For example, you hear “Enter your this country telephone number.”

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0290"></a>`PSDS-TEST-0290` <a id="psds-req-0313"></a>`PSDS-REQ-0313` **Instructions and hint text are read by a screen reader.** When you access an input mask with a screen reader, the instructions, example, and hint text are announced. You can also hear if the field is required.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)
