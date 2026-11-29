# National Insurance number

Document ID: `PSDS-DOC-0065`

Ask for a UK National Insurance number only when a service needs it to complete a defined task. Tell users where to find it, why you need it and how to continue if they do not know it. Use a single text input. Keep the label and example visible after typing. Preserve the number through recoverable errors within the authorised session.

The format is two letters, six digits and a final letter. An example for explanation is QQ 12 34 56 A. Use synthetic fixtures in testing. Accept lowercase and uppercase letters and common separators in input, then normalise on the server according to the service rules. Check the resulting structure and return a specific correction when it fails. Format alone cannot establish that a number was issued or belongs to the user. Keep live values out of URLs, analytics, session recordings, diagnostic logs and training data.

## Reference implementation

Embed the input in a form submitted over HTTPS using POST. The example assumes the identifier is required. If a service can accept a missing value, offer that route and remove the required constraint.

~~~html
<label for="national-insurance-number">National Insurance number</label>
<p id="national-insurance-hint">
  For example, QQ 12 34 56 A. Look for it on a payslip or a letter about your National Insurance.
</p>
<input type="text" id="national-insurance-number" name="national-insurance-number"
       aria-describedby="national-insurance-hint" autocapitalize="characters"
       autocomplete="off" spellcheck="false" required>
~~~

On a validation error, provide a visible error message. Add its ID to the field’s description, set aria-invalid="true" and link to the field from the error summary. Offer an alternative route when users cannot supply the number.

## Design and governance extensions

- Record purpose, minimisation, access and retention. Use synthetic data for fixtures and keep disclosures, raw identifiers and live user records out of training. [Data ethics and disability](https://github.com/Double-FW/Data_Ethics_and_Disability)

## Accessibility tests

1. <a id="psds-test-0541"></a>`PSDS-TEST-0541` Tab to the field with a screen reader running. Verify the label, required state and example are announced together in a meaningful order.
2. <a id="psds-test-0542"></a>`PSDS-TEST-0542` Type and paste synthetic numbers in mixed case, with spaces and without spaces. A permitted entry normalises to the same value each time.
3. <a id="psds-test-0543"></a>`PSDS-TEST-0543` Submit an empty or malformed value. Verify the clear message, error summary link, visible focus and recovery without re-entering other valid fields.
4. <a id="psds-test-0544"></a>`PSDS-TEST-0544` Follow the route for someone who cannot supply the number and verify it leads to support or the permitted alternative.
5. <a id="psds-test-0545"></a>`PSDS-TEST-0545` Use a synthetic value to verify request URLs, analytics and logs contain no raw identifier.
