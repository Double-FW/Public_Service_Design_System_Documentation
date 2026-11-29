# Checkbox

Document ID: `PSDS-DOC-0015`

Checkboxes allow users to select one or more options from a list.

## About the checkbox component

Checkboxes are an easily understandable way to indicate that users can select one or more answers to a question or items from a list. They’re always followed by a label or instructions that clearly indicate what checking the box represents.

Each checkbox has two different states: selected or unselected, which are similar to an on and off switch. If a checkbox label says “Yes, send me an email,” it’s clear what checking that box (or not checking it) will accomplish.

Checkboxes also visibly show users what’s been selected and makes it easy for them to “uncheck” an option, which can be difficult with other selection methods on a form (such as radio buttons or select menus). It’s common to include “check all that apply” instructions with checkboxes to let users know it’s okay to select more than one option at a time.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Choose any contact methods</legend>
  <div class="ds-checkbox">
    <input class="ds-checkbox__input" id="check-contact-email" type="checkbox" name="contact-methods" value="email" checked>
    <label class="ds-checkbox__label" for="check-contact-email">Email</label>
  </div>
  <div class="ds-checkbox">
    <input class="ds-checkbox__input" id="check-contact-post" type="checkbox" name="contact-methods" value="post">
    <label class="ds-checkbox__label" for="check-contact-post">Post</label>
  </div>
  <div class="ds-checkbox">
    <input class="ds-checkbox__input" id="check-contact-phone" type="checkbox" name="contact-methods" value="telephone">
    <label class="ds-checkbox__label" for="check-contact-phone">Telephone</label>
  </div>
  <div class="ds-checkbox">
    <input class="ds-checkbox__input" id="check-contact-text" type="checkbox" name="contact-methods" value="text-message" disabled>
    <label class="ds-checkbox__label" for="check-contact-text">Text message</label>
  </div>
</fieldset>
<h3 class="site-preview-heading">Tile</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Choose any contact methods</legend>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input ds-checkbox__input--tile" id="check-contact-email-2" type="checkbox" name="contact-methods-2" value="email" checked>
      <label class="ds-checkbox__label" for="check-contact-email-2">Email
        <span class="ds-checkbox__label-description">This is optional text that can be used to describe the label in more
          detail.</span></label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input ds-checkbox__input--tile" id="check-contact-post-2" type="checkbox" name="contact-methods-2" value="post">
      <label class="ds-checkbox__label" for="check-contact-post-2">Post</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input ds-checkbox__input--tile" id="check-contact-phone-2" type="checkbox" name="contact-methods-2" value="telephone">
      <label class="ds-checkbox__label" for="check-contact-phone-2">Telephone</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input ds-checkbox__input--tile" id="check-contact-text-2" type="checkbox" name="contact-methods-2" value="text-message" disabled>
      <label class="ds-checkbox__label" for="check-contact-text-2">Text message</label>
    </div>
  </fieldset>
</form>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Choose any contact methods</legend>
  <div class="ds-checkbox">
    <input
      class="ds-checkbox__input"
      id="check-contact-email"
      type="checkbox"
      name="contact-methods"
      value="email"
      checked="checked"
    />
    <label class="ds-checkbox__label" for="check-contact-email"
      >Email</label
    >
  </div>
  <div class="ds-checkbox">
    <input
      class="ds-checkbox__input"
      id="check-contact-post"
      type="checkbox"
      name="contact-methods"
      value="post"
    />
    <label class="ds-checkbox__label" for="check-contact-post"
      >Post</label
    >
  </div>
  <div class="ds-checkbox">
    <input
      class="ds-checkbox__input"
      id="check-contact-phone"
      type="checkbox"
      name="contact-methods"
      value="telephone"
    />
    <label class="ds-checkbox__label" for="check-contact-phone"
      >Telephone</label
    >
  </div>
  <div class="ds-checkbox">
    <input
      class="ds-checkbox__input"
      id="check-contact-text"
      type="checkbox"
      name="contact-methods"
      value="text-message"
      disabled="disabled"
    />
    <label class="ds-checkbox__label" for="check-contact-text"
      >Text message</label
    >
  </div>
</fieldset>

<h3 class="site-preview-heading">Tile</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Choose any contact methods</legend>
    <div class="ds-checkbox">
      <input
        class="ds-checkbox__input ds-checkbox__input--tile"
        id="check-contact-email-2"
        type="checkbox"
        name="contact-methods-2"
        value="email"
        checked="checked"
      />
      <label class="ds-checkbox__label" for="check-contact-email-2"
        >Email
        <span class="ds-checkbox__label-description"
          >This is optional text that can be used to describe the label in more
          detail.</span
        ></label
      >
    </div>
    <div class="ds-checkbox">
      <input
        class="ds-checkbox__input ds-checkbox__input--tile"
        id="check-contact-post-2"
        type="checkbox"
        name="contact-methods-2"
        value="post"
      />
      <label class="ds-checkbox__label" for="check-contact-post-2"
        >Post</label
      >
    </div>
    <div class="ds-checkbox">
      <input
        class="ds-checkbox__input ds-checkbox__input--tile"
        id="check-contact-phone-2"
        type="checkbox"
        name="contact-methods-2"
        value="telephone"
      />
      <label class="ds-checkbox__label" for="check-contact-phone-2"
        >Telephone</label
      >
    </div>
    <div class="ds-checkbox">
      <input
        class="ds-checkbox__input ds-checkbox__input--tile"
        id="check-contact-text-2"
        type="checkbox"
        name="contact-methods-2"
        value="text-message"
        disabled="disabled"
      />
      <label class="ds-checkbox__label" for="check-contact-text-2"
        >Text message</label
      >
    </div>
  </fieldset>
</form>
```

## Guidance

### When to use the checkbox component

- **To display multiple answers.** When a user can select any number of choices from a list.
- **To allow users to toggle answers.** When a user needs to acknowledge acceptance of something (like terms of service) or switch between two opposite states, such as unchecked = “no” and checked = “yes.”

### When to consider something else

- **Single-select only.** If a user can only select one option from a list of many, use [radio buttons](radio-buttons.md) instead.

### Usability guidance

- **Make the label selectable.** Users should be able to select either the text label or the checkbox to select or deselect an option.
- **List options vertically.** Horizontal listings can make it difficult to tell which label pertains to which checkbox.
- **Use positive statements.** Negative language in labels can be counterintuitive. For example, use “I want to receive a promotional email” instead of “I don’t want to receive a promotional email.”
- **Use logical labels.** Make sure that the label makes both states — checked and unchecked — clear to the user. If that’s not possible, consider using a [radio button](radio-buttons.md) with two individual options instead. Then both states can have their own clearly marked label.
- **Use adequate touch targets.** Make sure selections are adequately spaced for touch screens. Consider using the tile variant for larger touch targets.
- **Don’t mix default and tile variants.** Pick one implementation and stick with it. When mixed, tiles can appear to indicate a bias or preference towards that option.
- **Use a logical order.** Make sure the selection options are organised in a meaningful way, like alphabetical or most-frequent to least-frequent. This helps users easily find the option they’re looking for.

### Accessibility guidance

Test the checkbox component in your own project.

The design system tested the checkbox component for accessibility. You should test your implementation, too.

[Use checkbox accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Use a fieldset and legend for a checkbox group.** Surround a related set of checkboxes with a `<fieldset>`. The `<legend>` provides context for the grouping. Don’t use fieldset and legend for a single check.
- **These custom checkboxes are accessible.** The custom checkboxes here are accessible to screen readers because the default checkboxes are moved off-screen with `position: absolute; left: -999em`.
- **Use semantic tags.** Each input should have a semantic tag for the `id` attribute, and its corresponding label should have the same value in its `for` attribute.

### Using the checkbox component

#### Checkbox settings

| Variable                            | Description                                      |
|-------------------------------------|--------------------------------------------------|
| ` $theme-checkbox-border-radius `   | Checkbox border radius for rounded corners.      |
| ` $theme-input-background-color `   | Background colour for radio and checkbox inputs. |
| ` $theme-input-tile-border-radius ` | Tile border radius for rounded corners.          |
| ` $theme-input-tile-border-width `  | Tile border thickness                            |

#### Checkbox variants

| Variant                     | Description                                                                                                                                                                                                                              |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-checkbox__input--tile` | Input tiles provide a larger interaction area and neatly group the label with the form control for readability. They’re useful in application forms and questionnaires, but may not be recommended when they create clutter on the page. |

## Package

- **Package usage:** `@forward "ds-checkbox";`
- **Dependencies:** `service-design-system-fonts`, `ds-fieldset`, `ds-legend`, `ds-input-list`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose more than one contact method. Source: PSDS-DOC-0015 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use labelled native checkboxes grouped under the question in a fieldset with a legend.

| Trigger | Expected experience | Verification |
|---|---|---|
| Toggle one option with Space or its label | Its checked state changes and the other choices retain their state. | Exercise this scenario in the host service and compare the observed result. |
| Review the group | Each selected method is identifiable by name and state before submission. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0114](#psds-test-0114) — Screen reader values for checkbox buttons match screen display.
- [PSDS-TEST-0115](#psds-test-0115) — Screen reader announces all labels.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0108"></a>`PSDS-TEST-0108` <a id="psds-req-0138"></a>`PSDS-REQ-0138` **Visible instructions explain checkbox requirements.** The checkbox has a visible label above it to indicate its purpose. For example, “Select your state.”

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

- <a id="psds-test-0109"></a>`PSDS-TEST-0109` <a id="psds-req-0139"></a>`PSDS-REQ-0139` **Checkbox labels are descriptive, brief and clear.** When you view or interact with the checkbox component on your page, all labels have short descriptions that are easy to understand and act on.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the checkbox component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the checkbox.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0110"></a>`PSDS-TEST-0110` <a id="psds-req-0140"></a>`PSDS-REQ-0140` **Focus indicator on checkbox is clearly visible.** When you use a keyboard to focus on a checkbox group, you will see a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0111"></a>`PSDS-TEST-0111` <a id="psds-req-0141"></a>`PSDS-REQ-0141` **Checkbox focus follows logical content order.** When you tab through the checkbox with a keyboard, the focus stays in order of the content as intended.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0112"></a>`PSDS-TEST-0112` <a id="psds-req-0142"></a>`PSDS-REQ-0142` **Users can access and select checkbox items using only a keyboard.** When you use a keyboard to navigate to the checkbox, you are able to move focus using `tab` and can select options with `spacebar`.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the checkbox component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0113"></a>`PSDS-TEST-0113` <a id="psds-req-0143"></a>`PSDS-REQ-0143` **Screen reader announces the checkbox group label and then announces each checkbox.** When listening to the checkbox button using a screen reader, you hear the question related to the checkbox read first. Then you will hear the checkbox group and labels within the checkbox and their checked state.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0114"></a>`PSDS-TEST-0114` <a id="psds-req-0144"></a>`PSDS-REQ-0144` **Screen reader values for checkbox buttons match screen display.** When using a screen reader, you can hear the same value for the checkbox button that is shown on the screen.

  WCAG [2.5.3 Label in name](https://www.w3.org/TR/WCAG21/#label-in-name)

- <a id="psds-test-0115"></a>`PSDS-TEST-0115` <a id="psds-req-0145"></a>`PSDS-REQ-0145` **Screen reader announces all labels.** When you use a screen reader and navigate to a checkbox you hear every label or title associated with that check box.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
