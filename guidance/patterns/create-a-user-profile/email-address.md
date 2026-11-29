# Email address

Document ID: `PSDS-DOC-0062`

The email address pattern allows users to confidently and accurately enter their email address and ensures that it is properly formatted.

## About this pattern

### What problem does this solve?

Email addresses can be confusing to enter and users often make mistakes. Some users find it very frustrating to try to identify problems in email formatting.

### When to use this pattern

Use this pattern whenever you are collecting email addresses.

### What’s the solution?

A text input field with validation and robust error messaging to guide users in providing the correct information.

## Guidance

### What to do

- Tell users why you need their email address, why you might contact them, and when.
- Do validate formatting by checking for an at symbol (@) that is preceded and followed by one or more characters (not spaces).
- Do use both client-side and server-side validation to support properly formatted email addresses if possible.
- Do consider checking for common misspellings of popular email providers. Warn users if you detect a likely misspelling, but allow them to continue since it might be a genuine email address.
- Do accommodate up to 256 characters. Email addresses cannot be longer than 256 characters.
- Do allow users to paste their email address.
- Do consider enabling autocomplete to allow autofill to enter the email address if they’ve entered it previously.
- Do use fieldset and legend to group related fields together, and clear labels and attributes on these form elements.
- Do provide meaningful error messages that suggest the correct format for an email address.
- Do consider the safety implications of users who share email addresses with others. Consider asking for permission to leave potentially sensitive messages.

### What not to do

- Do not require users to re-enter their email address, unless you have a good reason for doing so.
- Do not set arbitrary minimum lengths for the local portion of the email address (occurring before the @ symbol) or domain (after the @ symbol) parts.
- Do not invalidate characters frequently seen in email addresses including hyphens (-), underscores (\_), plus signs (+), or periods (.) in the local portion of an email address. See RFC 822 for the exhaustive list of permitted characters in the local portion of an email address.
- Accept valid email addresses from any domain unless the service has a defined need to restrict them. If restrictions apply, explain them before entry.
- Do not assume that email messages are private unless explicitly stated through permission-based settings.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<label class="ds-label" for="email">Email address</label>
<input class="ds-input margin-bottom-1" id="email" name="email" type="email" autocapitalize="off" autocorrect="off" required="">
<div class="ds-radio">
  <input class="ds-radio__input" id="yes-info" type="radio" name="sensitive-info" value="yes-info">
  <label class="ds-radio__label" for="yes-info">Yes, you may send sensitive information via email</label>
</div>
<div class="ds-radio">
  <input class="ds-radio__input" id="no-info" type="radio" name="sensitive-info" value="no-info">
  <label class="ds-radio__label" for="no-info">No, please do not send sensitive information via email</label>
</div>
```

### Code examples

``` html
<label class="ds-label" for="email">Email address</label>
<input class="ds-input margin-bottom-1" id="email" name="email" type="email" autocapitalize="off" autocorrect="off" required />
<div class="ds-radio">
  <input class="ds-radio__input" id="yes-info" type="radio" name="sensitive-info"
    value="yes-info" />
  <label class="ds-radio__label" for="yes-info">Yes, you may send sensitive information via email</label>
</div>
<div class="ds-radio">
  <input class="ds-radio__input" id="no-info" type="radio" name="sensitive-info"
    value="no-info" />
  <label class="ds-radio__label" for="no-info">No, please do not send sensitive information via email</label>
</div>
```

### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **Sensitive information.** If you plan on using the email address to follow up with the user, consider whether you need to ask the user whether potentially sensitive information can be included in the message. Some users may not want sensitive information left in email messages for privacy or safety reasons.

### Usability guidance

- **Do not require users to re-enter their email address, unless you have a good reason for doing so.** If you’re collecting email addresses for the purpose of communicating with the user, verifying that a user’s email address is correctly spelled reduces the risk of sending sensitive information to the wrong individual.
- **Consider validating a user’s email address by requiring them to click an emailed verification link.** When creating an account based on an email address, requiring users to click an emailed verification link and successfully authenticate ensures information will be shared with the correct individual.
- This pattern uses radio buttons. See [usability guidance for radio buttons](../../components/radio-buttons.md#usability-guidance).

### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../components/text-input.md).
- **Use fieldset and legend.** Group related radio buttons together with `<fieldset>` and describe the group with `<legend>`.
- **Use proper labels and attributes.** Each radio button should have a `<label>`. Associate the two by matching the label’s `for` attribute to the input’s `id` attribute.
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../../templates/form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

## Related components, patterns, and templates

- [Radio buttons](../../components/radio-buttons.md) component
- [Text input](../../components/text-input.md) component
- [Phone number](phone-number.md) pattern
- [National Insurance number](national-insurance-number.md) pattern

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0532"></a>`PSDS-TEST-0532` Paste a valid test address that includes plus addressing and a subdomain. A valid address can be saved without unnecessary format restrictions.
2. <a id="psds-test-0533"></a>`PSDS-TEST-0533` Enter a malformed address. A visible message describes the expected format and is available from the field to screen reader users.
