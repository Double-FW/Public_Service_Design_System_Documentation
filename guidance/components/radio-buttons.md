# Radio buttons

Document ID: `PSDS-DOC-0040`

Radio buttons allow users to select exactly one choice from a group.

## About the radio buttons component

Radio buttons are a common way to allow users to make a single selection from a list of options. Since only one radio button can be selected at a time (within the same group), each available choice must be its own item and label. In contrast, [checkboxes](checkbox.md) may show a single label, with the checked/unchecked status of the item meaning opposite things. For example, a checkbox could have a single input/label and legend that says “I have read the terms and conditions.” Radio buttons would need two inputs/labels for the same legend, “No” and “Yes”.

Once a user selects one of the radio buttons in a group, the group can’t be easily reset to displaying no radio buttons selected. One possible solution would be to add a “none of the above” option to a radio button group, which would allow users to effectively unselect the other radio buttons in that group.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<fieldset class="ds-fieldset">
  <legend class="ds-legend ds-legend">Choose one contact method</legend>
  <div class="ds-radio">
    <input class="ds-radio__input" id="contact-email" type="radio" name="contact-methods" value="email" checked>
    <label class="ds-radio__label" for="contact-email">Email</label>
  </div>
  <div class="ds-radio">
    <input class="ds-radio__input" id="contact-post" type="radio" name="contact-methods" value="post">
    <label class="ds-radio__label" for="contact-post">Post</label>
  </div>
  <div class="ds-radio">
    <input class="ds-radio__input" id="contact-phone" type="radio" name="contact-methods" value="telephone">
    <label class="ds-radio__label" for="contact-phone">Telephone</label>
  </div>
  <div class="ds-radio">
    <input class="ds-radio__input" id="contact-text" type="radio" name="contact-methods" value="text-message" disabled>
    <label class="ds-radio__label" for="contact-text">Text message</label>
  </div>
</fieldset>
<h3 class="site-preview-heading">Tile</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Choose one contact method</legend>
    <div class="ds-radio">
      <input class="ds-radio__input ds-radio__input--tile" id="contact-email-2" type="radio" name="contact-methods-2" value="email" checked>
      <label class="ds-radio__label" for="contact-email-2">Email</label>
    </div>
    <div class="ds-radio">
      <input class="ds-radio__input ds-radio__input--tile" id="contact-post-2" type="radio" name="contact-methods-2" value="post">
      <label class="ds-radio__label" for="contact-post-2">Post
        <span class="ds-checkbox__label-description">This is optional text that can be used to describe the label in more
          detail.</span></label>
    </div>
    <div class="ds-radio">
      <input class="ds-radio__input ds-radio__input--tile" id="contact-phone-2" type="radio" name="contact-methods-2" value="telephone">
      <label class="ds-radio__label" for="contact-phone-2">Telephone</label>
    </div>
    <div class="ds-radio">
      <input class="ds-radio__input ds-radio__input--tile" id="contact-text-2" type="radio" name="contact-methods-2" value="text-message" disabled>
      <label class="ds-radio__label" for="contact-text-2">Text message</label>
    </div>
  </fieldset>
</form>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<fieldset class="ds-fieldset">
  <legend class="ds-legend ds-legend">Choose one contact method</legend>
  <div class="ds-radio">
    <input
      class="ds-radio__input"
      id="contact-email"
      type="radio"
      name="contact-methods"
      value="email"
      checked="checked"
    />
    <label class="ds-radio__label" for="contact-email"
      >Email</label
    >
  </div>
  <div class="ds-radio">
    <input
      class="ds-radio__input"
      id="contact-post"
      type="radio"
      name="contact-methods"
      value="post"
    />
    <label class="ds-radio__label" for="contact-post"
      >Post</label
    >
  </div>
  <div class="ds-radio">
    <input
      class="ds-radio__input"
      id="contact-phone"
      type="radio"
      name="contact-methods"
      value="telephone"
    />
    <label class="ds-radio__label" for="contact-phone"
      >Telephone</label
    >
  </div>
  <div class="ds-radio">
    <input
      class="ds-radio__input"
      id="contact-text"
      type="radio"
      name="contact-methods"
      value="text-message"
      disabled="disabled"
    />
    <label class="ds-radio__label" for="contact-text"
      >Text message</label
    >
  </div>
</fieldset>

<h3 class="site-preview-heading">Tile</h3>
<form class="ds-form">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Choose one contact method</legend>
    <div class="ds-radio">
      <input
        class="ds-radio__input ds-radio__input--tile"
        id="contact-email-2"
        type="radio"
        name="contact-methods-2"
        value="email"
        checked="checked"
      />
      <label class="ds-radio__label" for="contact-email-2"
        >Email</label
      >
    </div>
    <div class="ds-radio">
      <input
        class="ds-radio__input ds-radio__input--tile"
        id="contact-post-2"
        type="radio"
        name="contact-methods-2"
        value="post"
      />
      <label class="ds-radio__label" for="contact-post-2"
        >Post
        <span class="ds-checkbox__label-description"
          >This is optional text that can be used to describe the label in more
          detail.</span
        ></label
      >
    </div>
    <div class="ds-radio">
      <input
        class="ds-radio__input ds-radio__input--tile"
        id="contact-phone-2"
        type="radio"
        name="contact-methods-2"
        value="telephone"
      />
      <label class="ds-radio__label" for="contact-phone-2"
        >Telephone</label
      >
    </div>
    <div class="ds-radio">
      <input
        class="ds-radio__input ds-radio__input--tile"
        id="contact-text-2"
        type="radio"
        name="contact-methods-2"
        value="text-message"
        disabled="disabled"
      />
      <label class="ds-radio__label" for="contact-text-2"
        >Text message</label
      >
    </div>
  </fieldset>
</form>
```

## Guidance

### When to use the radio buttons component

- **To display a single selection.** When users need to select only one option from a set of mutually exclusive choices.

### When to consider something else

- **Multiple selections.** If users need to select more than one option or if there’s only one item to select, use [checkboxes](checkbox.md) instead.
- **Limited space.** Consider a [select component](select.md) if you don’t have enough space to list out all available options.
- **Selecting none.** If users should be able to select zero of the options or change their mind and unselect an option, consider using checkboxes. You can also choose to add a “none of the above” option to the radio button group instead.

### Usability guidance

- **Use the label as a target.** Users should be able to select either the text label or the radio button to select or deselect an option.
- **List items vertically.** Vertically-listed options are easier to read than those that are listed horizontally. A horizontal layout can make it difficult to tell which label belongs to which radio button.
- **Use adequate spacing.** Make sure selections are adequately spaced for touch screens. Consider using the tile variant for larger touch targets.
- **Set default values with caution.** Setting a default value can bias a decision, seem pushy, or alienate users who don’t fit your assumptions. Only use a default selection if you have data to back it up.
- **Don’t mix default and tile variants.** Pick one implementation and stick with it. When mixed, tiles can appear to indicate a bias or preference towards that option.
- **Use a logical order.** Make sure the selection options are organised in a meaningful way, like alphabetical or most-frequent to least-frequent. This helps users easily find the option they’re looking for.

### Accessibility guidance

Test the radio buttons component in your own project.

The design system tested the radio buttons component for accessibility. You should test your implementation, too.

[Use radio buttons accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Use fieldset and legend.** Group related radio buttons together with `<fieldset>` and describe the group with `<legend>`.
- **Use proper labels and attributes.** Each radio button should have a `<label>`. Associate the two by matching the `<label>`’s `for` attribute to the `<input>`’s `id` attribute.

### Using the radio buttons component

#### Radio buttons settings

| Variable                            | Description                                      |
|-------------------------------------|--------------------------------------------------|
| ` $theme-input-background-color `   | Background colour for radio and checkbox inputs. |
| ` $theme-input-tile-border-radius ` | Tile border radius for rounded corners.          |
| ` $theme-input-tile-border-width `  | Tile border thickness.                           |

#### Radio buttons variants

| Variant                  | Description                                                                                                                                                                                                                              |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-radio__input--tile` | Input tiles provide a larger interaction area and neatly group the label with the form control for readability. They’re useful in application forms and questionnaires, but may not be recommended when they create clutter on the page. |

## Package

- **Package usage:** `@forward "ds-radio";`
- **Dependencies:** `service-design-system-fonts`, `ds-fieldset`, `ds-legend`, `ds-input-list`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose one application route. Source: PSDS-DOC-0040 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a named group of native radio buttons with distinct visible labels and one shared field name.

| Trigger | Expected experience | Verification |
|---|---|---|
| Move among choices with arrow keys | Selection follows native radio behaviour and only one option is checked. | Exercise this scenario in the host service and compare the observed result. |
| Review before submitting | The question and chosen answer are available together. Changing the choice updates dependent content predictably. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0380](#psds-test-0380) — Screen reader values for radio buttons match screen display.
- [PSDS-TEST-0381](#psds-test-0381) — Screen reader announces number and focus position inside radio button group.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0372"></a>`PSDS-TEST-0372` <a id="psds-req-0393"></a>`PSDS-REQ-0393` **Radio button labels are descriptive, brief and clear.** When you view radio buttons, all labels have short descriptions that are easy to understand and act on.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0373"></a>`PSDS-TEST-0373` <a id="psds-req-0394"></a>`PSDS-REQ-0394` **Touch target size for all clickable elements meets height and width requirements.** The size and spacing of the touch target are at least 24px wide and 24px tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

- <a id="psds-test-0374"></a>`PSDS-TEST-0374` <a id="psds-req-0395"></a>`PSDS-REQ-0395` **Visible instructions explain radio button requirements.** Each radio button group has a visible label above it to indicate its purpose. For example, “Select your state.”

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the radio buttons component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the radio buttons.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0375"></a>`PSDS-TEST-0375` <a id="psds-req-0396"></a>`PSDS-REQ-0396` **Radio button focus can be moved and selection can be selected or deselected.** When you use the spacebar and arrow keys on a keyboard, you can toggle between selections and clearly see when the choice is selected or not.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

- <a id="psds-test-0376"></a>`PSDS-TEST-0376` <a id="psds-req-0397"></a>`PSDS-REQ-0397` **Radio button focus follows logical content order.** When you tab through the radio button group with a keyboard, the focus stays in order of the content as intended.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0377"></a>`PSDS-TEST-0377` <a id="psds-req-0398"></a>`PSDS-REQ-0398` **Radio buttons are still fully functional using only keystrokes.** When you use a keyboard to navigate to the radio button option, you are able to move focus, check and uncheck buttons, and move focus into and out of the radio group. If none of the radio buttons are checked, focus is set on the first radio button in the group.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0378"></a>`PSDS-TEST-0378` <a id="psds-req-0399"></a>`PSDS-REQ-0399` **Focus indicator on radio button is clearly visible.** When you use a keyboard to focus on a radio button group, you will see a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the radio buttons component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0379"></a>`PSDS-TEST-0379` <a id="psds-req-0400"></a>`PSDS-REQ-0400` **Screen reader announces question before any radio button and then related elements.** When listening to the radio button using a screen reader, you hear the question related to the radio button read first. Then you will hear the radio button and label and its checked state.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0380"></a>`PSDS-TEST-0380` <a id="psds-req-0401"></a>`PSDS-REQ-0401` **Screen reader values for radio buttons match screen display.** When using a screen reader, you can hear the same value for the radio button that is shown on the screen.

  WCAG [2.5.3 Label in name](https://www.w3.org/TR/WCAG21/#label-in-name)

- <a id="psds-test-0381"></a>`PSDS-TEST-0381` <a id="psds-req-0402"></a>`PSDS-REQ-0402` **Screen reader announces number and focus position inside radio button group.** When you use a screen reader and navigate to a radio button group, you hear focus position, and how many other button options there are within that group.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
