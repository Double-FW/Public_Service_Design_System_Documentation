# Select

Document ID: `PSDS-DOC-0043`

A select component allows users to choose one option from a temporary modal menu.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form class="ds-form">
  <label class="ds-label" for="options">Dropdown label</label>
  <select class="ds-select" name="options" id="options">
    <option value>- Select -</option>
    <option value="value1">Option A</option>
    <option value="value2">Option B</option>
    <option value="value3">Option C</option>
  </select>
</form>
```

### Code examples

``` html
<form class="ds-form">
  <label class="ds-label" for="options">Dropdown label</label>
  <select class="ds-select" name="options" id="options">
    <option value>- Select -</option>
    <option value="value1">Option A</option>
    <option value="value2">Option B</option>
    <option value="value3">Option C</option>
  </select>
</form>
```

## Guidance

### When to use the select component

- **Use sparingly.** Use the select component only when a user needs to choose from about seven to 15 possible options and you have limited space to display the options.

### When to consider something else

- **Fewer than seven options.** Use radio buttons instead.
- **More than 15 options.** If the list of options is very long, consider using a [combo box](combo-box.md).
- **Multi-select.** If you need to allow users to choose more than one option at once. Users often don’t understand how to choose multiple items from select elements. Use checkboxes instead.
- **Site navigation.** Use the navigation components instead.

### Usability guidance

- **Make sure to test.** Test select menus thoroughly with members of your target audience. Several usability experts suggest they should be the “UI of last resort.” Many users find them confusing and difficult to use.
- **Avoid dependent options.** Avoid making options in one select menu change based on the input to another. Users often don’t understand how choosing an item in one impacts another.
- **Use a good default.** When most users will (or should) pick a particular option, make it the default: `<option selected="selected">Default</option>`
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is chosen. Offer a “submit” button at the end of the form instead. Users often change their choices multiple times. Auto-submission is also less accessible.

### Accessibility guidance

Test the select component in your own project.

The design system tested the select component for accessibility. You should test your implementation, too.

[Use select accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Always use a label.** Make sure your select element has a label. Don’t replace it with the default menu option (for example, removing the “State” label and just having the menu read “Select a state” by default).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.

## Package

- **Package usage:** `@forward "ds-select";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`, `ds-input`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose one service area. Source: PSDS-DOC-0043 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled native select with meaningful option text. Make any placeholder distinguishable from a valid choice.

| Trigger | Expected experience | Verification |
|---|---|---|
| Open and choose an option | The selected value is visible and exposed through the platform control. | Exercise this scenario in the host service and compare the observed result. |
| Continue or return to edit | The chosen area persists, and changing selection alone avoids unexpected navigation. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0427](#psds-test-0427) — Content doesn’t change until the user takes an action to change it.
- [PSDS-TEST-0428](#psds-test-0428) — Select components are identified consistently.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0416"></a>`PSDS-TEST-0416` <a id="psds-req-0437"></a>`PSDS-REQ-0437` **Select component works on mobile devices.** On mobile devices and tablets, the select component should work in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0417"></a>`PSDS-TEST-0417` <a id="psds-req-0438"></a>`PSDS-REQ-0438` **Select text and background meet colour contrast requirements.** When you use ANDI or another colour contrast analyzer on select, contrast between the text and the background is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0418"></a>`PSDS-TEST-0418` <a id="psds-req-0439"></a>`PSDS-REQ-0439` **Select component has appropriate labels and instructions.** When you view or interact with the select component on your page, it is accompanied by a descriptive label.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0419"></a>`PSDS-TEST-0419` <a id="psds-req-0440"></a>`PSDS-REQ-0440` **Select component offers visual and auditory instructions.** When you view or interact with the select component, you hear details about the purpose of the input with a screen reader and see them on the page. The instructions are specific to the component’s intent (e.g., “Select a state”, “Select a fruit”).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the select component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0420"></a>`PSDS-TEST-0420` <a id="psds-req-0441"></a>`PSDS-REQ-0441` **Select component remains functional when screen is magnified.** When you view the select and zoom to 400%, the select list remains both visible and functional.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the select component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the select.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0421"></a>`PSDS-TEST-0421` <a id="psds-req-0442"></a>`PSDS-REQ-0442` **All features of the select element are keyboard operable.** When using a keyboard, you are able to tab into the select element, arrow down to select an option, and hit enter to select.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0422"></a>`PSDS-TEST-0422` <a id="psds-req-0443"></a>`PSDS-REQ-0443` **The focus indicator appears around every element in the select component.** When navigating to select, you can see the focus indicator appear around the select component and on options within the select dropdown.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0423"></a>`PSDS-TEST-0423` <a id="psds-req-0444"></a>`PSDS-REQ-0444` **Navigating to select doesn’t trigger a change of context.** When you interact with the select component, the context of the component doesn’t change. For example, landing on select doesn’t cause a window to open or focus to jump to another field.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the select component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0424"></a>`PSDS-TEST-0424` <a id="psds-req-0445"></a>`PSDS-REQ-0445` **Screen reader announces select dropdown items in a list.** When you navigate with arrow keys, `enter` and `spacebar` key while using a screen reader, you hear the drop down label and items in the list.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0425"></a>`PSDS-TEST-0425` <a id="psds-req-0446"></a>`PSDS-REQ-0446` **Select options are read in the same order that they appear on the page.** When you use a screen reader and navigate through the dropdown list, you hear each text option in the same order in which they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0426"></a>`PSDS-TEST-0426` <a id="psds-req-0447"></a>`PSDS-REQ-0447` **Screen reader provides information about the purpose of the select.** When you are using a screen reader, you will know the common purpose of the select option (e.g., “Select your state”).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0427"></a>`PSDS-TEST-0427` <a id="psds-req-0448"></a>`PSDS-REQ-0448` **Content doesn’t change until the user takes an action to change it.** When using a screen reader to navigate to the select, if you don’t take a prompted action, the content stays the same.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

- <a id="psds-test-0428"></a>`PSDS-TEST-0428` <a id="psds-req-0449"></a>`PSDS-REQ-0449` **Select components are identified consistently.** When using a screen reader to navigate a page with multiple select components, each of them is announced as a select.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)
