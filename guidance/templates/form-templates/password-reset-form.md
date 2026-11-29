# Password reset form

Document ID: `PSDS-DOC-0078`

Reset a password.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form method="post" class="ds-form">
  <legend class="ds-legend ds-legend--large">Reset password</legend>
  <fieldset class="ds-fieldset">
    <legend>Please enter your new password</legend>
    <div class="ds-alert ds-alert--info ds-alert--validation">
      <div class="ds-alert__body">
        <h3 class="ds-alert__heading">Password information</h3>
        <p class="ds-alert__text">
          Length requirements<br>Character constraints, if any
        </p>
      </div>
    </div>
    <label class="ds-label" for="password-reset">New password</label>
    <input class="ds-input" id="password-reset" name="password" type="password">
    <label class="ds-label" for="confirmPassword">Confirm password</label>
    <input class="ds-input" id="confirmPassword" name="confirmPassword" type="password">
    <button title="toggle password" type="button" class="ds-show-password" aria-controls="password-reset confirmPassword" data-show-text="Show my typing" data-hide-text="Hide my typing">
      Show my typing
    </button>
    <input class="ds-button" type="submit" value="Reset password">
  </fieldset>
</form>
```

### Code examples

``` html
<form method="post" class="ds-form">
  <legend class="ds-legend ds-legend--large">Reset password</legend>
  <fieldset class="ds-fieldset">
    <legend>Please enter your new password</legend>
    <div class="ds-alert ds-alert--info ds-alert--validation">
      <div class="ds-alert__body">
        <h3 class="ds-alert__heading">Password information</h3>
        <p class="ds-alert__text">
          Length requirements<br />Character constraints, if any
        </p>
      </div>
    </div>
    <label class="ds-label" for="password-reset">New password</label>
    <input
      class="ds-input"
      id="password-reset"
      name="password"
      type="password"
    />
    <label class="ds-label" for="confirmPassword">Confirm password</label>
    <input
      class="ds-input"
      id="confirmPassword"
      name="confirmPassword"
      type="password"
    />
    <button
      title="toggle password"
      type="button"
      class="ds-show-password"
      aria-controls="password-reset confirmPassword"
      data-show-text="Show my typing"
      data-hide-text="Hide my typing"
    >
      Show my typing
    </button>
    <input class="ds-button" type="submit" value="Reset password" />
  </fieldset>
</form>
```

## Guidance

### When to use the password reset form template

- **Any time your site requires passwords for sign-in.** To offer a way to easily reset a password any time users are able to sign in to your site.

### Usability guidance

- **Users forget passwords.** If users need a password to access your site, they will forget that password and need a way to reset it.
- **Be clear about password requirements.** State any password requirements (for example, “Must include one capital letter”) up front. Don’t leave users guessing about password requirements, only to hit them with an error message later.
- **More about passwords.** For more guidance on password requirements, see the service team’s Appendix A—Strength of Memorized Secrets.

### Accessibility guidance

- As you customise this form template, make sure it continues to follow the [accessibility guidelines for form templates](../form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

### Using the password reset form template

- For guidance on the technical details of validation, see the [validation component documentation](../../components/validation.md).

## Package

- **Package usage:** `@forward "ds-form-templates";`

## Design and governance extensions

- Specify meaningful subject, text and links, accessible reading order and equivalent instructions on the service. Test the handoff in supported email clients. [Accessible email design](https://github.com/Double-FW/Accessible-Email-Design)

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0590"></a>`PSDS-TEST-0590` Request a reset using synthetic known and unknown accounts. The page provides the same public confirmation and a clear route back to sign-in.
2. <a id="psds-test-0591"></a>`PSDS-TEST-0591` Use a keyboard and screen reader to check the input, error handling, confirmation and pass-through into the reset flow.
