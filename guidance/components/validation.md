# Validation

Document ID: `PSDS-DOC-0054`

Stating validation requirements up front, with live feedback, means users won’t be left guessing.

## About the validation component

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Enter a code</legend>
    <div class="ds-alert ds-alert--info ds-alert--validation">
      <div class="ds-alert__body">
        <h4 class="ds-alert__heading">Code requirements</h4>
        <ul class="ds-checklist" id="validate-code">
          <li class="ds-checklist__item" data-validator="uppercase">
            Use at least one uppercase character
          </li>
          <li class="ds-checklist__item" data-validator="numerical">
            Use at least one number
          </li>
        </ul>
      </div>
    </div>
    <label class="ds-label" for="code">Code</label>
    <input class="ds-input" id="code" name="code" data-validate-uppercase="[A-Z]" data-validate-numerical="\d" data-validation-element="validate-code">
    <input class="ds-button" type="submit" value="Submit code">
  </fieldset>
</form>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Enter a code</legend>
    <div class="ds-alert ds-alert--info ds-alert--validation">
      <div class="ds-alert__body">
        <h4 class="ds-alert__heading">Code requirements</h4>
        <ul class="ds-checklist" id="validate-code">
          <li class="ds-checklist__item" data-validator="uppercase">
            Use at least one uppercase character
          </li>
          <li class="ds-checklist__item" data-validator="numerical">
            Use at least one number
          </li>
        </ul>
      </div>
    </div>
    <label class="ds-label" for="code">Code</label>
    <input
      class="ds-input"
      id="code"
      name="code"
      data-validate-uppercase="[A-Z]"
      data-validate-numerical="\d"
      data-validation-element="validate-code"
    />
    <input class="ds-button" type="submit" value="Submit code" />
  </fieldset>
</form>
```

## Guidance

### When to use the validation component

**Provide helpful validation feedback.** Use the validation component to give immediate feedback on which validation requirements have been successfully met, and which are not completed yet.

### Using the validation component

- **Validate on the server side as well.** The validation component is intended primarily for usability, not as a robust security solution, since all the validation logic occurs on the client side. The validation should be “mirrored” on the server-side for security purposes.

- **Connect the input element to your validation checklist.** Set the value of your input’s `data-validation-element` to the `id` of its related `.ds-checklist`. For example, if the `.ds-checklist` element has an `id` of `validate-code`, use `data-validation-element="validate-code"`.

- **Customise the validation attributes.** For each type of validation you’d like to provide feedback on:

  1.  Come up with a custom name for your validator, e.g. `uppercase`. This name shouldn’t have any spaces in it.
  2.  On the appropriate list item in `.ds-checklist`, set the `data-validator` attribute to the name of your custom validator, e.g. `data-validator="uppercase"`. This is the list item that will appear “checked” when the validator’s condition is met.
  3.  On the input element, add an attribute called `data-validate-[validator name]`, where `[validator name]` is the custom name you created in step 1. Define this attribute with a regular expression (described on Regexone) that represents whether the validator’s condition is met. For example, if your custom validator is called `uppercase`, use `data-validate-uppercase="[A-Z]"`.

  For reference, you can find the complete implementation of this configuration in the “Component code” accordion panel at the top of this page.

#### Validation settings

*This component has no settings.*

#### Validation variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-validation";`
- **Dependencies:** `ds-form`, `ds-fieldset`, `ds-legend`, `ds-alert`, `ds-checklist`, `ds-label`, `ds-input`, `ds-button`

## Component semantics contract

Version 1.0 for web services. **Task:** Correct a field before submission. Source: PSDS-DOC-0054 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Associate the error with its field, expose invalid state and explain how to correct the value. Link any summary entry to the field.

| Trigger | Expected experience | Verification |
|---|---|---|
| Submit an invalid value | Retain the answer, identify the affected field and allow keyboard navigation to it. | Exercise this scenario in the host service and compare the observed result. |
| Correct the value | Remove stale error text and invalid state while preserving the corrected answer. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0516](#psds-test-0516) — Submit invalid content with a keyboard. Show an actionable message, retain input and support correction and resubmission.
- [PSDS-TEST-0517](#psds-test-0517) — Enter a valid value. The interface clears obsolete error messages and states.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0515"></a>`PSDS-TEST-0515` Enter a value that changes the requirement status. The change is available without relying on colour and the announcement does not repeat on every keystroke.
2. <a id="psds-test-0516"></a>`PSDS-TEST-0516` Submit invalid content with a keyboard. Show an actionable message, retain input and support correction and resubmission.
3. <a id="psds-test-0517"></a>`PSDS-TEST-0517` Enter a valid value. The interface clears obsolete error messages and states.
