# Text input

Document ID: `PSDS-DOC-0050`

A text input allows users to enter any combination of letters, numbers, or symbols. Text input boxes can span single or multiple lines.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<label class="ds-label" for="input-type-text">Text input label</label>
<input class="ds-input" id="input-type-text" name="input-type-text">
<label class="ds-label" for="input-type-textarea">Text area label</label>
<textarea class="ds-textarea" id="input-type-textarea" name="input-type-textarea"></textarea>
```

### Code examples

``` html
<label class="ds-label" for="input-type-text">Text input label</label>
<input class="ds-input" id="input-type-text" name="input-type-text" />
<label class="ds-label" for="input-type-textarea">Text area label</label>
<textarea
  class="ds-textarea"
  id="input-type-textarea"
  name="input-type-textarea"
></textarea>
```

## Guidance

### When to use the text input component

- **Unpredictable or freeform responses.** If you can’t reasonably predict a user’s answer to a prompt and there might be wide variability in users’ answers.
- **Input simplicity.** When using another type of input will make answering more difficult. For example, birthdays and other known dates are easier to type in than they are to select from a [date picker](date-picker.md).
- **Pasted content.** When users want to be able to paste in a response.

### When to consider something else

- **Predetermined input options.** When users are choosing from a specific set of options.

### Usability guidance

- **Use fields appropriate to the length of the input.** The length of the text input provides a hint to users as to how much text to write. Do not require users to write paragraphs of text into a single-line input box; use a text area instead.
- **Consider the mobile context.** Text inputs are among the easiest type of input for desktop users but are more difficult for mobile users.
- **Wait to validate.** Only show error validation messages or stylings after a user has interacted with a particular field.
- **Avoid placeholder text.** Avoid using placeholder text that appears within a text field before a user starts typing. If placeholder text is no longer visible after a user clicks into the field, users will no longer have that text available when they need to review their entries. (People who have cognitive or visual disabilities have additional problems with placeholder text.)

### Accessibility guidance

Test the text input component in your own project.

The design system tested the text input component for accessibility. You should test your implementation, too.

[Use text input accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Avoid placeholder text.** Most browsers’ default rendering of placeholder text does not provide a high enough contrast ratio.
- **Avoid splitting numbers.** Avoid breaking numbers with distinct sections (such as phone numbers, Social Security Numbers, or credit card numbers) into separate input fields. For example, use one input for phone number, not three (one for area code, one for local code, and one for number). Each field needs to be labelled for a screen reader and the labels for fields broken into segments are often not meaningful.
- **Choose disabled or read-only behaviour deliberately.** A native `disabled` input cannot be edited or reached with the Tab key, and its value is not submitted with the form. A `readonly` text input remains focusable and its value is submitted. Use read-only behaviour when users need to review or copy a value.
- <a id="psds-req-0024"></a>`PSDS-REQ-0024` **Do not rely on `aria-disabled` alone.** `aria-disabled="true"` communicates that a text input is unavailable and applies disabled styles. It does not prevent editing. Your application must enforce the intended behaviour and explain why the field is unavailable.

### Using the text input component

#### Text input settings

*This component has no settings.*

#### Text input variants

| Variant              | Description                                                                                                                                                          |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-input--error`   | The error state of the text input.                                                                                                                                   |
| `.ds-input--success` | The success state of the text input.                                                                                                                                 |
| `.ds-input--[width]` | Displays an input at a specific width. Accepts `2xs` (5ex), `xs` (9ex), `sm` or `small` (13ex), `md` or `medium` (20ex), `lg` (30ex), `xl` (40ex), and `2xl` (50ex). |

## Package

- **Package usage:** `@forward "ds-input";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Enter a service reference. Source: PSDS-DOC-0050 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a visible label associated with a native input or textarea, and connect any hint or error. Choose the appropriate single-line or multiline variant.

| Trigger | Expected experience | Verification |
|---|---|---|
| Type, paste or revise | The value remains editable and the label stays available after entry. | Exercise this scenario in the host service and compare the observed result. |
| Submit an invalid value | Retain it, identify the problem in text and allow the person to correct it. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0486](#psds-test-0486) — Screen reader announces field purpose.
- [PSDS-TEST-0487](#psds-test-0487) — Screen reader announces field labels and instructions.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0479"></a>`PSDS-TEST-0479` <a id="psds-req-0500"></a>`PSDS-REQ-0500` **Instructions that use visual cues also provide non-visual instruction.** If you use visual cues like shapes or locations to describe controls (e.g., “input below”), also provide extra instructions. This way, users who can’t see shapes or locations can still understand how to use the controls.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.3 Sensory characteristics](https://www.w3.org/TR/WCAG21/#sensory-characteristics)

- <a id="psds-test-0480"></a>`PSDS-TEST-0480` <a id="psds-req-0501"></a>`PSDS-REQ-0501` **Text inputs work on mobile devices.** On mobile devices and tablets, text inputs should work in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0481"></a>`PSDS-TEST-0481` <a id="psds-req-0502"></a>`PSDS-REQ-0502` **Colour is not the only method used to convey meaning.** When you use text input fields, you never have to rely only on colour to understand content.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the text input component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0482"></a>`PSDS-TEST-0482` <a id="psds-req-0503"></a>`PSDS-REQ-0503` **Text inputs remain functional when screen is magnified.** When you zoom to 200%, the text area remains visible and functional.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the text input component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the text input.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0483"></a>`PSDS-TEST-0483` <a id="psds-req-0504"></a>`PSDS-REQ-0504` **Text field is accesible via keyboard navigation.** Using only a keyboard, you can navigate to the text field, type in it, and navigate away from it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0484"></a>`PSDS-TEST-0484` <a id="psds-req-0505"></a>`PSDS-REQ-0505` **Focus indicators are clearly visible around text inputs.** When you use a keyboard to tab into a text input, you see an indicator around the input field.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the text input component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0485"></a>`PSDS-TEST-0485` <a id="psds-req-0506"></a>`PSDS-REQ-0506` **Fields and labels are read in the same order that they appear on the page.** When you use a screen reader and navigate through input fields, you hear each text field and label announced in the same order in which they appear on the page (e.g., left to right and top to bottom for English pages).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0486"></a>`PSDS-TEST-0486` <a id="psds-req-0507"></a>`PSDS-REQ-0507` **Screen reader announces field purpose.** When you use a screen reader and navigate to a text input, you hear that the purpose of the input is to type in text. For example, “Edit, blank. Type in text.”

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0487"></a>`PSDS-TEST-0487` <a id="psds-req-0508"></a>`PSDS-REQ-0508` **Screen reader announces field labels and instructions.** When you use a screen reader and navigate to a text input, you hear the label or instructions that appear above the text area. (For example, “Enter first name.”)

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)
