# Form templates

Document ID: `PSDS-DOC-0080`

Patterns for some of the most commonly used forms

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
- <a id="psds-req-0030"></a>`PSDS-REQ-0030` **Use the `required` attribute.** Add the `required` attribute to your form elements to indicate that a field must be filled out before submitting the form.
- **Mark optional fields as "optional."** Label optional fields with the word “optional” placed in parentheses.
  *Example:* (optional)
- **Let users know if there is an error.** Use a message or [alert](../components/alert.md) to notify the user if a field that is required was not completed, and indicate which field was not completed. Additionally, include an error notification in the page title (`title` element) for screen readers.
- ***Note:** One-field forms are the exception and do not need to be marked with a required label or symbol.*

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0595"></a>`PSDS-TEST-0595` Complete representative forms with keyboard and a screen reader. Instructions, labels, groups, errors and required states remain clear.
2. <a id="psds-test-0596"></a>`PSDS-TEST-0596` Submit invalid fields and return to the page. Verify visible correction instructions and preservation of valid input.
