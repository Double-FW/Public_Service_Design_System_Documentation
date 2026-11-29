# Gender

Document ID: `PSDS-DOC-0063`

Ask how someone describes their gender when that information serves a defined user or service need. Explain why you ask, how the answer will be used and who can access it. Make the question optional unless a service owner has confirmed a specific need for a mandatory answer. Keep preferred name, pronouns and gender as separate questions. Gender is self-described. Review language and categories with people who will answer.

Use single selection only if the service needs one answer. Offer woman, man and non-binary, a way to self-describe, and a way to decline. If self-description is selected, let people enter their own words. Permit Unicode text, spaces and punctuation. Preserve answers after an error and across back and forward navigation. Avoid making demographic answers visible to other users by default.

## Reference implementation

<a id="psds-req-0026"></a>`PSDS-REQ-0026` This version keeps the optional self-description field visible and usable without JavaScript. Accept it only when the corresponding radio option is selected. The host must define what to store for an unanswered question, a declined answer and a self-described answer.

~~~html
<fieldset aria-describedby="gender-hint">
  <legend>How do you describe your gender? (optional)</legend>
  <p id="gender-hint">We use this answer to understand who our service reaches.</p>
  <div><input type="radio" id="gender-woman" name="gender" value="woman">
    <label for="gender-woman">Woman</label></div>
  <div><input type="radio" id="gender-man" name="gender" value="man">
    <label for="gender-man">Man</label></div>
  <div><input type="radio" id="gender-non-binary" name="gender" value="non-binary">
    <label for="gender-non-binary">Non-binary</label></div>
  <div><input type="radio" id="gender-self-described" name="gender" value="self-described">
    <label for="gender-self-described">I describe my gender another way</label></div>
  <div><label for="gender-description">Describe your gender (optional)</label>
    <input id="gender-description" name="gender-description" type="text"></div>
  <div><input type="radio" id="gender-decline" name="gender" value="prefer-not-to-say">
    <label for="gender-decline">Prefer not to say</label></div>
</fieldset>
~~~

## Design and governance extensions

- Record purpose, minimisation, access and retention. Use synthetic data for fixtures and keep disclosures, raw identifiers and live user records out of training. [Data ethics and disability](https://github.com/Double-FW/Data_Ethics_and_Disability)

## Accessibility tests

1. <a id="psds-test-0534"></a>`PSDS-TEST-0534` Tab into the radio group and move with the arrow keys. The question, option name and checked state are available with a screen reader.
2. <a id="psds-test-0535"></a>`PSDS-TEST-0535` Submit with no selection, with non-binary selected, and with the decline option selected. Each path can proceed and stores the intended distinct outcome.
3. <a id="psds-test-0536"></a>`PSDS-TEST-0536` Select self-description and enter words with accents, a space or a hyphen. After a separate validation error, the selection and text are restored.
4. <a id="psds-test-0537"></a>`PSDS-TEST-0537` Enter a self-description then select a different option. Verify that the answer payload omits the self-description.
5. <a id="psds-test-0538"></a>`PSDS-TEST-0538` Check narrow viewports and 200% text enlargement. Labels, help and controls are readable without clipping and can be activated by touch.
