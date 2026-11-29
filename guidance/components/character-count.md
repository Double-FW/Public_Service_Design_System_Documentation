# Character count

Document ID: `PSDS-DOC-0014`

Character count helps users know how much text they can enter when there is a limit on the number of characters.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form class="ds-form">
  <div class="ds-character-count">
    <div class="ds-form-group">
      <label class="ds-label" for="with-hint-input">Text input</label>
      <span id="with-hint-input-hint" class="ds-hint">This is an input with a character counter.</span>
      <input class="ds-input ds-character-count__field" id="with-hint-input" maxlength="25" name="with-hint-input" aria-describedby="with-hint-input-info with-hint-input-hint">
    </div>
    <span id="with-hint-input-info" class="ds-character-count__message">You can enter up to 25 characters</span>
  </div>
</form>
<form class="ds-form">
  <div class="ds-character-count">
    <div class="ds-form-group">
      <label class="ds-label" for="with-hint-textarea">Textarea</label>
      <span id="with-hint-textarea-hint" class="ds-hint">This is a textarea with a character counter.</span>
      <textarea class="ds-textarea ds-character-count__field" id="with-hint-textarea" maxlength="50" name="with-hint-textarea" rows="5" aria-describedby="with-hint-textarea-info with-hint-textarea-hint"></textarea>
    </div>
    <span id="with-hint-textarea-info" class="ds-character-count__message">You can enter up to 50 characters</span>
  </div>
</form>
```

### Code examples

``` html
<form class="ds-form">
  <div class="ds-character-count">
    <div class="ds-form-group">
      <label class="ds-label" for="with-hint-input">Text input</label>
      <span id="with-hint-input-hint" class="ds-hint"
        >This is an input with a character counter.</span
      >
      <input
        class="ds-input ds-character-count__field"
        id="with-hint-input"
        maxlength="25"
        name="with-hint-input"
        aria-describedby="with-hint-input-info with-hint-input-hint"
      />
    </div>
    <span id="with-hint-input-info" class="ds-character-count__message"
      >You can enter up to 25 characters</span
    >
  </div>
</form>
<form class="ds-form">
  <div class="ds-character-count">
    <div class="ds-form-group">
      <label class="ds-label" for="with-hint-textarea">Textarea</label>
      <span id="with-hint-textarea-hint" class="ds-hint"
        >This is a textarea with a character counter.</span
      >
      <textarea
        class="ds-textarea ds-character-count__field"
        id="with-hint-textarea"
        maxlength="50"
        name="with-hint-textarea"
        rows="5"
        aria-describedby="with-hint-textarea-info with-hint-textarea-hint"
      ></textarea>
    </div>
    <span id="with-hint-textarea-info" class="ds-character-count__message"
      >You can enter up to 50 characters</span
    >
  </div>
</form>
```

## Guidance

### When to use the character count component

- **Brevity is desired.** When users are likely to provide more detail than is needed, and you want to force them to use fewer words. Note: this will likely increase the amount of time it takes users to submit the form because editing requires thinking. In the words of Mark Twain, “I didn’t have time to write a short letter, so I wrote a long one instead.”
- **Legal requirement.** When there is a legal reason where an entry must be under a certain number of characters.

### When to consider something else

- **Backend limitations.** If your users keep hitting the character limit imposed by the backend of your service then try to increase the limit rather than use a character count.
- **Already implied.** If the character length is apparent or implied by the data type (i.e. phone number or zip code).
- **Exceeding the character limit is highly unlikely.** If the vast majority of users (well over 99%) are very unlikely to run afoul of backend validation, such as an address field that has a database field limit of 250 characters.

### Accessibility guidance

Test the character count component in your own project.

The design system tested the character count component for accessibility. You should test your implementation, too.

[Use character count accessibility tests](#accessibility-tests)

- **Associate the character count message to the input.** Use `aria-describedby` on the input to allow the message to be announced to those using screen readers.

### Using the character count component

- **Add component classes.** The structure should include a base element with the class `ds-character-count`. Inside of that base element there should be an input element (input or textarea) with the class `ds-character-count__field` and an message element (span or div) with the class `ds-character-count__message`.
- **Add a `maxlength` attribute to the input element.** This will be used as the limit referenced in the message and for validation.
- **Provide a backup message for environments without JavaScript.** In your markup, add a default message in the `ds-character-count__message` element that refers to the character limit. This will appear in instances when JavaScript does not load.

#### Character count settings

*This component has no settings.*

#### Character count variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-character-count";`
- **Dependencies:** `service-design-system-core`

## Component semantics contract

Version 1.0 for web services. **Task:** Write a supporting statement within a limit. Source: PSDS-DOC-0014 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Label the text area and associate the limit and error with it. Make the remaining allowance available in text.

| Trigger | Expected experience | Verification |
|---|---|---|
| Type or paste beyond the limit | Preserve the statement. Report how much needs removing without interrupting every keystroke. | Exercise this scenario in the host service and compare the observed result. |
| Shorten the answer | Update the count and clear the obsolete error while keeping focus in the field. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0106](#psds-test-0106) — Screen reader announces violations of character limit.
- [PSDS-TEST-0107](#psds-test-0107) — Users receive feedback about character count errors.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0099"></a>`PSDS-TEST-0099` <a id="psds-req-0129"></a>`PSDS-REQ-0129` **Visible instructions explain the field’s input requirements.** The text field has a visible label above it to indicate its purpose. For example, “Enter your full name.”

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0100"></a>`PSDS-TEST-0100` <a id="psds-req-0130"></a>`PSDS-REQ-0130` **Users can see information about the number of characters remaining.** Clear, readable information about character count appears below the text field.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the character count component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0101"></a>`PSDS-TEST-0101` <a id="psds-req-0131"></a>`PSDS-REQ-0131` **Content remains visible and functional when screen is magnified.** When you zoom in to 200%, text stays in position inside the text field, and the character count keeps its position below the text field.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0102"></a>`PSDS-TEST-0102` <a id="psds-req-0132"></a>`PSDS-REQ-0132` **Formatting remains when screen is magnified.** When you zoom in to 200%, the character count keeps its formatting, and sufficient space remains between the character count and the text field above it.

  WCAG [1.4.12 Text spacing](https://www.w3.org/TR/WCAG21/#text-spacing)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the character count component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the character count.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0103"></a>`PSDS-TEST-0103` <a id="psds-req-0133"></a>`PSDS-REQ-0133` **Field can be accessed with keyboard navigation.** Using only a keyboard, you are able to tab into and out of the test input field associated with the character count.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the character count component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0104"></a>`PSDS-TEST-0104` <a id="psds-req-0134"></a>`PSDS-REQ-0134` **Screen reader announces remaining character count.** When you use a screen reader and tab to the text field, you hear accurate information about how many characters remain for the user to enter.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0105"></a>`PSDS-TEST-0105` <a id="psds-req-0135"></a>`PSDS-REQ-0135` **Screen reader announces field label and character count.** When you tab into the text field with a screen reader, it announces the purpose of the field and the presence of a character count. For example, “This is a text input with a character count.”

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0106"></a>`PSDS-TEST-0106` <a id="psds-req-0136"></a>`PSDS-REQ-0136` **Screen reader announces violations of character limit.** After you enter one too many characters, the screen reader announces that you have exceeded the character limit.

  WCAG [3.3.1 Error identification](https://www.w3.org/TR/WCAG21/#error-identification)

- <a id="psds-test-0107"></a>`PSDS-TEST-0107` <a id="psds-req-0137"></a>`PSDS-REQ-0137` **Users receive feedback about character count errors.** After you enter too many characters, the screen reader states how many characters over the limit you’ve gone. Red letters under the text field also show the how many characters over the limit you have entered. Feedback about how many characters need to be removed can be heard and seen.

  WCAG [3.3.3 Error suggestion](https://www.w3.org/TR/WCAG21/#error-suggestion)
