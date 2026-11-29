# Form

Document ID: `PSDS-DOC-0023`

A form allows users to enter information into a page.

**Note:** If you are a building a form with multiple controls, also consider the accessibility guidelines on the “Form Templates” page.

## Accessibility guidance

- **Don’t control element order with CSS.** Display form controls in the same order in the HTML as they appear on screen. Don’t use CSS to rearrange the form controls. Screen readers narrate form elements in the order they appear in the HTML.
- **Align validation with inputs.** Visually align validation messages with the input fields so people using screen magnifiers can read them quickly.
- **Use proper markup.** Group each set of thematically related controls in a fieldset element. Use the legend element to offer a label within each one. The fieldset and legend elements make it easier for those who use screen readers to navigate the form.
- **Use legends.** Use a single legend for fieldset (this is required). One common use of the fieldset and legend elements is a question with radio-button options for answers. The question text and radio buttons are wrapped in a fieldset, with the question itself being inside the legend tag.
- **Embed multiple fieldsets and legends for more complex forms.**
- **Use simple vertical layouts.** Keep your form blocks in a vertical pattern. This approach is ideal, from an accessibility standpoint, because of limited vision that makes it hard to scan from right to left.

## Disabled states for components in forms

- **Avoid disabled states, especially for text inputs.** Disabled states have low colour contrast, do not offer meaningful feedback to screen reader users, and keyboard navigators can’t focus on them. These states can also be generally confusing to users. Instead, keep form elements enabled. Offer contextual helper text, tooltips, [helpful error messages](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html) and inline validation to help people correct mistakes and move through the form.

- **If you *must* use disabled states, follow best practices.** Some disabled states can prevent errors by telling users that a system is loading or processing (for example, to prevent multiple form submissions). In specific cases, such as an unavailable date in appointment scheduling, a disabled state may be helpful to show users that an option exists but is currently unavailable.

  When using disabled states, be very clear:

  - Explain why an element is disabled, using helper text or tooltips
  - Use inline validation to minimise errors in real time
  - Support screen reader users and keyboard navigators by using aria-disabled=true instead of the disabled attribute to indicate the presence of a disabled element
  - Use JavaScript to programmatically disable the element to prevent clicks

  For more detail, you can read the design system’s 2023 literature review on disabled states.

## Identifying required fields

- **Show whether a field is required or optional.** Mark required fields as required by using a red asterisk (\*).
- **Use text descriptions.** Combine red asterisks (\*) with a text description at the top of the form instructing the user of its meaning.
  *Example:* “A red asterisk (\*) indicates a required field.”
- <a id="psds-req-0008"></a>`PSDS-REQ-0008` **Use the `required` attribute.** Add the `required` attribute to your form elements to indicate that a field must be filled out before submitting the form.
- **Mark optional fields as "optional."** Label optional fields with the word “optional” placed in parentheses.
  *Example:* (optional)
- **Let users know if there is an error.** Use a message or [alert](alert.md) to notify the user if a field that is required was not completed, and indicate which field was not completed. Additionally, include an error notification in the page title (`title` element) for screen readers.
- ***Note:** One-field forms are the exception and do not need to be marked with a required label or symbol.*

### Form settings

| Variable                    | Description              |
|-----------------------------|--------------------------|
| ` $theme-form-font-family ` | Font family of the form. |

## Design and governance extensions

- Reduce recall demands with plain instructions, visible progress, review and recoverable state. Evaluate whether returning users can resume confidently. [Cognitive UX design](https://github.com/Double-FW/Cognitive-UX-Design)

## Component semantics contract

Version 1.0 for web services. **Task:** Submit a service application. Source: PSDS-DOC-0023 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use labelled fields, legends for related questions and a named submit action. Associate help and errors with the relevant fields.

| Trigger | Expected experience | Verification |
|---|---|---|
| Submit incomplete answers | Retain valid input and lead the person to an error summary or affected field. | Exercise this scenario in the host service and compare the observed result. |
| Correct and resubmit | Clear resolved errors and present confirmation when submission succeeds. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0212](#psds-test-0212) — Complete the form using only a keyboard and restore it after a validation error. Logical focus order and previously entered valid values remain available.
- [PSDS-TEST-0213](#psds-test-0213) — Verify labels, hint text and required states with a screen reader, including any control groups.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0211"></a>`PSDS-TEST-0211` Submit the form empty and with two invalid fields. A visible summary links to each field and the individual messages are associated with the inputs.
2. <a id="psds-test-0212"></a>`PSDS-TEST-0212` Complete the form using only a keyboard and restore it after a validation error. Logical focus order and previously entered valid values remain available.
3. <a id="psds-test-0213"></a>`PSDS-TEST-0213` Verify labels, hint text and required states with a screen reader, including any control groups.
