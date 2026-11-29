# Sign-in form

Document ID: `PSDS-DOC-0079`

Sign a user in to a website or application.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form method="post" class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Access your account</legend>
    <label class="ds-label" for="email">Email address</label>
    <input class="ds-input" id="email" name="email" type="email" autocapitalize="off" autocorrect="off" required>
    <label class="ds-label" for="password-sign-in">Password</label>
    <input class="ds-input" id="password-sign-in" name="password" type="password" required>
    <button title="" type="button" class="ds-show-password" aria-controls="" data-show-text="Show password" data-hide-text="Hide password">
      Show password
    </button>
    <input class="ds-button" type="submit" value="Sign in">
    <p>
      <a href="/example" title="Forgot password">Forgot password?</a>
    </p>
  </fieldset>
</form>
```

### Code examples

``` html
<form method="post" class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Access your account</legend>
    <label class="ds-label" for="email">Email address</label>
    <input
      class="ds-input"
      id="email"
      name="email"
      type="email"
      autocapitalize="off"
      autocorrect="off"
      required
    />
    <label class="ds-label" for="password-sign-in">Password</label>
    <input
      class="ds-input"
      id="password-sign-in"
      name="password"
      type="password"
      required
    />
    <button
      title=""
      type="button"
      class="ds-show-password"
      aria-controls=""
      data-show-text="Show password"
      data-hide-text="Hide password"
    >
      Show password
    </button>
    <input class="ds-button" type="submit" value="Sign in" />
    <p>
      <a href="/example" title="Forgot password">Forgot password?</a>
    </p>
  </fieldset>
</form>
```

## Guidance

### When to use the sign-in form template

- **Accessing customised or private content.** When users expect information to be customised or private, place it behind a sign-in form.

### When to consider something else

**Accessing public content.** Allow users to access as much as of your online services as possible without having to sign in. Sign-in forms are a barrier between users and the content they want.

### Usability guidance

- **Less is more.** Make your explanations concise. Users sign in faster when less text surrounds the form.
- **Allow email addresses to sign in.** People have an easier time remembering their email address than they do a unique username.
- **Consider keeping users signed in.** If you must include a sign-in form, consider allowing users to stay logged in (“Remember me”) on trusted computers so they can avoid this barrier in the future.
- **Make it easy to retrieve forgotten sign-in info.** Most authentication failures occur because a user has forgotten their username or password. This is especially common when a long time passes between visits, as is the case with most public service websites.
- **Toggle password masking.** Password masking (replacing what the user types with a generic symbol) makes it more likely that users will make mistakes when trying to sign in, and doesn’t offer much in the way of additional security. Allow users to unmask the password field so they can see what they type. This is especially useful on mobile devices, when users are more likely to mistype.

### Accessibility guidance

- As you customise this form template, make sure it continues to follow the [accessibility guidelines for form templates](../form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).
- **Give adequate advance notice before automatic sign-out.** Don’t automatically sign out a user without giving them 20 seconds’ advance notice to request more time. Users with disabilities sometimes require more time to respond to prompts.

## Package

- **Package usage:** `@forward "ds-form-templates";`

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0592"></a>`PSDS-TEST-0592` Complete sign-in using a password manager and keyboard alone. Username and password support autofill and paste.
2. <a id="psds-test-0593"></a>`PSDS-TEST-0593` If the password visibility control is present, activate it from the keyboard. Its accessible name or state updates and focus stays on the control.
3. <a id="psds-test-0594"></a>`PSDS-TEST-0594` Trigger a failed sign-in using a test account. The message is available to assistive technology and explains the recovery options.
