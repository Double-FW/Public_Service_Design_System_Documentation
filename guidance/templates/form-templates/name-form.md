# Name form

Document ID: `PSDS-DOC-0077`

Collect a full name as separate elements of data.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form method="post" class="ds-form ds-form--large margin-bottom-3">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Name</legend>
    <label class="ds-label" for="given-name">First or given name</label>
    <div class="ds-hint" id="gnHint">For example, Jose, Darren, or Mai</div>
    <input class="ds-input ds-input--xl" id="given-name" name="first-name" aria-describedby="gnHint">
    <label class="ds-label" for="middle-name">Middle name</label>
    <input class="ds-input ds-input--xl" id="middle-name" name="middle-name">
    <label class="ds-label" for="family-name">Last or family name</label>
    <div class="ds-hint" id="lnHint">
      For example, a double surname or a single name
    </div>
    <input class="ds-input ds-input--xl" id="family-name" name="last-name" aria-describedby="lnHint">
  </fieldset>
</form>
<form method="post" class="ds-form ds-form--large margin-bottom-3">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Full Name</legend>
    <label class="ds-label" for="full-name">Full name</label>
    <div class="ds-hint" id="fnHint">
      For example, Prof. Madeline Martinez Hernandez
    </div>
    <input class="ds-input ds-input--xl" id="full-name" name="full-name" aria-describedby="fnHint">
  </fieldset>
</form>
<form method="post" class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Preferred name</legend>
    <label class="ds-label" for="preferred-name">I prefer to be addressed as</label>
    <div class="ds-hint" id="pnHint">
      For example, Dr. Gu, Mrs. Schmidt, Alix Martinez
    </div>
    <input class="ds-input ds-input--xl" id="preferred-name" name="preferred-name" aria-describedby="pnHint">
  </fieldset>
</form>
```

### Code examples

``` html
<form method="post" class="ds-form ds-form--large margin-bottom-3">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Name</legend>
    <label class="ds-label" for="given-name">First or given name</label>
    <div class="ds-hint" id="gnHint">For example, Jose, Darren, or Mai</div>
    <input
      class="ds-input ds-input--xl"
      id="given-name"
      name="first-name"
      aria-describedby="gnHint"
    />
    <label class="ds-label" for="middle-name">Middle name</label>
    <input
      class="ds-input ds-input--xl"
      id="middle-name"
      name="middle-name"
    />
    <label class="ds-label" for="family-name">Last or family name</label>
    <div class="ds-hint" id="lnHint">
      For example, a double surname or a single name
    </div>
    <input
      class="ds-input ds-input--xl"
      id="family-name"
      name="last-name"
      aria-describedby="lnHint"
    />
  </fieldset>
</form>
<form method="post" class="ds-form ds-form--large margin-bottom-3">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Full Name</legend>
    <label class="ds-label" for="full-name">Full name</label>
    <div class="ds-hint" id="fnHint">
      For example, Prof. Madeline Martinez Hernandez
    </div>
    <input
      class="ds-input ds-input--xl"
      id="full-name"
      name="full-name"
      aria-describedby="fnHint"
    />
  </fieldset>
</form>
<form method="post" class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Preferred name</legend>
    <label class="ds-label" for="preferred-name"
      >I prefer to be addressed as</label
    >
    <div class="ds-hint" id="pnHint">
      For example, Dr. Gu, Mrs. Schmidt, Alix Martinez
    </div>
    <input
      class="ds-input ds-input--xl"
      id="preferred-name"
      name="preferred-name"
      aria-describedby="pnHint"
    />
  </fieldset>
</form>
```

## Guidance

### When to use the name form template

- **You need separate data elements.** Follow this pattern when you need to ask for a user’s name as part of your service. Only ask for a name if you need it.

### When to consider something else

- **You don’t need separate data elements.** If you don’t need to parse out the separate pieces of a person’s name, consider letting them enter it into a single text field.

### Usability guidance

- **Label each field.** Be sure each field is properly labelled.
- **Avoid select elements.** Leave the title and suffix fields as text boxes instead of offering select menus. There are many possible titles and suffixes; text boxes accommodate them all.
- **Don’t restrict characters.** Do not restrict the types of characters users can enter in any of these fields. Names can include characters outside the standard Roman alphabet.

### Accessibility guidance

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../components/text-input.md).
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

### Related

- [Name](../../patterns/create-a-user-profile/name.md) pattern

## Package

- **Package usage:** `@forward "ds-form-templates";`

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0588"></a>`PSDS-TEST-0588` Test single names, long names and names with apostrophes, hyphens and Unicode. Meaningful stored values survive submission and redisplay.
2. <a id="psds-test-0589"></a>`PSDS-TEST-0589` With a screen reader, verify that field labels and any group legend identify the requested parts of the name.
