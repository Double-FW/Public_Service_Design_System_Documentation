# Combo box

Document ID: `PSDS-DOC-0017`

A combo box helps users select an item from a large list of options.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<label class="ds-label" for="fruit">Select a fruit</label>
<div class="ds-combo-box">
  <select class="ds-select" name="fruit" id="fruit">
    <option value>Select a fruit</option>
    <option value="apple">Apple</option>
    <option value="apricot">Apricot</option>
    <option value="avocado">Avocado</option>
    <option value="banana">Banana</option>
    <option value="blackberry">Blackberry</option>
    <option value="blood orange">Blood orange</option>
    <option value="blueberry">Blueberry</option>
    <option value="boysenberry">Boysenberry</option>
    <option value="breadfruit">Breadfruit</option>
    <option value="buddhas hand citron">Buddha's hand citron</option>
    <option value="cantaloupe">Cantaloupe</option>
    <option value="clementine">Clementine</option>
    <option value="crab apple">Crab apple</option>
    <option value="currant">Currant</option>
    <option value="cherry">Cherry</option>
    <option value="custard apple">Custard apple</option>
    <option value="coconut">Coconut</option>
    <option value="cranberry">Cranberry</option>
    <option value="date">Date</option>
    <option value="dragonfruit">Dragonfruit</option>
    <option value="durian">Durian</option>
    <option value="elderberry">Elderberry</option>
    <option value="fig">Fig</option>
    <option value="gooseberry">Gooseberry</option>
    <option value="grape">Grape</option>
    <option value="grapefruit">Grapefruit</option>
    <option value="guava">Guava</option>
    <option value="honeydew melon">Honeydew melon</option>
    <option value="jackfruit">Jackfruit</option>
    <option value="kiwifruit">Kiwifruit</option>
    <option value="kumquat">Kumquat</option>
    <option value="lemon">Lemon</option>
    <option value="lime">Lime</option>
    <option value="lychee">Lychee</option>
    <option value="mandarine">Mandarine</option>
    <option value="mango">Mango</option>
    <option value="mangosteen">Mangosteen</option>
    <option value="marionberry">Marionberry</option>
    <option value="nectarine">Nectarine</option>
    <option value="orange">Orange</option>
    <option value="papaya">Papaya</option>
    <option value="passionfruit">Passionfruit</option>
    <option value="peach">Peach</option>
    <option value="pear">Pear</option>
    <option value="persimmon">Persimmon</option>
    <option value="plantain">Plantain</option>
    <option value="plum">Plum</option>
    <option value="pineapple">Pineapple</option>
    <option value="pluot">Pluot</option>
    <option value="pomegranate">Pomegranate</option>
    <option value="pomelo">Pomelo</option>
    <option value="quince">Quince</option>
    <option value="raspberry">Raspberry</option>
    <option value="rambutan">Rambutan</option>
    <option value="soursop">Soursop</option>
    <option value="starfruit">Starfruit</option>
    <option value="strawberry">Strawberry</option>
    <option value="tamarind">Tamarind</option>
    <option value="tangelo">Tangelo</option>
    <option value="tangerine">Tangerine</option>
    <option value="ugli fruit">Ugli fruit</option>
    <option value="watermelon">Watermelon</option>
    <option value="white currant">White currant</option>
    <option value="yuzu">Yuzu</option>
  </select>
</div>
```

### Code examples

``` html
<label class="ds-label" for="fruit">Select a fruit</label>
<div class="ds-combo-box">
  <select class="ds-select" name="fruit" id="fruit">
    <option value>Select a fruit</option>
    <option value="apple">Apple</option>
    <option value="apricot">Apricot</option>
    <option value="avocado">Avocado</option>
    <option value="banana">Banana</option>
    <option value="blackberry">Blackberry</option>
    <option value="blood orange">Blood orange</option>
    <option value="blueberry">Blueberry</option>
    <option value="boysenberry">Boysenberry</option>
    <option value="breadfruit">Breadfruit</option>
    <option value="buddhas hand citron">Buddha's hand citron</option>
    <option value="cantaloupe">Cantaloupe</option>
    <option value="clementine">Clementine</option>
    <option value="crab apple">Crab apple</option>
    <option value="currant">Currant</option>
    <option value="cherry">Cherry</option>
    <option value="custard apple">Custard apple</option>
    <option value="coconut">Coconut</option>
    <option value="cranberry">Cranberry</option>
    <option value="date">Date</option>
    <option value="dragonfruit">Dragonfruit</option>
    <option value="durian">Durian</option>
    <option value="elderberry">Elderberry</option>
    <option value="fig">Fig</option>
    <option value="gooseberry">Gooseberry</option>
    <option value="grape">Grape</option>
    <option value="grapefruit">Grapefruit</option>
    <option value="guava">Guava</option>
    <option value="honeydew melon">Honeydew melon</option>
    <option value="jackfruit">Jackfruit</option>
    <option value="kiwifruit">Kiwifruit</option>
    <option value="kumquat">Kumquat</option>
    <option value="lemon">Lemon</option>
    <option value="lime">Lime</option>
    <option value="lychee">Lychee</option>
    <option value="mandarine">Mandarine</option>
    <option value="mango">Mango</option>
    <option value="mangosteen">Mangosteen</option>
    <option value="marionberry">Marionberry</option>
    <option value="nectarine">Nectarine</option>
    <option value="orange">Orange</option>
    <option value="papaya">Papaya</option>
    <option value="passionfruit">Passionfruit</option>
    <option value="peach">Peach</option>
    <option value="pear">Pear</option>
    <option value="persimmon">Persimmon</option>
    <option value="plantain">Plantain</option>
    <option value="plum">Plum</option>
    <option value="pineapple">Pineapple</option>
    <option value="pluot">Pluot</option>
    <option value="pomegranate">Pomegranate</option>
    <option value="pomelo">Pomelo</option>
    <option value="quince">Quince</option>
    <option value="raspberry">Raspberry</option>
    <option value="rambutan">Rambutan</option>
    <option value="soursop">Soursop</option>
    <option value="starfruit">Starfruit</option>
    <option value="strawberry">Strawberry</option>
    <option value="tamarind">Tamarind</option>
    <option value="tangelo">Tangelo</option>
    <option value="tangerine">Tangerine</option>
    <option value="ugli fruit">Ugli fruit</option>
    <option value="watermelon">Watermelon</option>
    <option value="white currant">White currant</option>
    <option value="yuzu">Yuzu</option>
  </select>
</div>
```

## Guidance

### When to use the combo box component

- **More than 15 options.** Use a combo box when there are more than 15 choices in a drop-down list. With so many options, users may find it difficult to navigate with scrolling only.
- **Limited space.** Use a combo box for presenting options when screen real estate is limited.

### When to consider something else

- **Limited choices.** When the number of options is small, you can continue to use a `select` or `radio` element.

### Usability guidance

- **Use option strings familiar to users.** The combo box filters by matching strings. Include option text that includes familiar strings or spellings (for example, if using the combobox with a state list, include the postal abbreviation in the option text: District of Columbia (DC)).
- **Make sure to test.** Test select menus thoroughly with members of your target audience. Several usability experts suggest they should be the “UI of last resort.” Many users find them confusing and difficult to use.
- **Avoid dependent options.** Avoid making options in one select menu change based on the input to another. Users often don’t understand how choosing an item in one impacts another
- **Use a good default.** When most users will (or should) pick a particular option, make it the default: `<option selected="selected">Default</option>`.
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Offer a “submit” button at the end of the form instead. Users often change their choices multiple times. Auto-submission is also less accessible.

### Accessibility guidance

Test the combo box component in your own project.

The design system tested the combo box component for accessibility. You should test your implementation, too.

[Use combo box accessibility tests](#accessibility-tests)

- **Known assistive technology issues.** Testing with people using assistive technology revealed usability concerns that require additional investigation. At this time, consider using a [Select component](select.md) instead of a Combo box. More research and testing is planned to better understand and address these accessibility issues. If you would like to contribute to improving this component, please join our community and share your feedback.
- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Always use a label.** Make sure your select element has a label. Don’t replace it with the default menu option (for example, removing the “State” label and just having the menu read “Select a state” by default).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.

### Using the combo box component

- **Properties.** The following properties modify component functionality. These properties can be set or adjusted at any time before or after initialisation in order to have an effect.

  | Property      | Element        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
  |---------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | `data-filter` | .usa-combo-box | The combo box will use this regular expression to filter the combo box options. You are declaring a case insensitive match over the entire option text, which means `^` and `$` are added automatically. You can specify the inputted query with `{{query}}`. You can also declare a custom query filter as a data property as well, which can be used in the custom filter (`data-number-filter="[0-9]"` and then using `data-filter="{{numberFilter}}.*"`). The default filter is `.*{{query}}.*`, which is a simple “find anywhere within the option” text. |

- <a id="psds-req-0005"></a>`PSDS-REQ-0005` **Initialisation properties.** The following properties update the component during initialization. These properties must be set before the component is initialised in order to have an effect.

  | Property             | Element        | Description                                                                                                                                         |
  |----------------------|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
  | `required`           | select         | The combo box component will be required in terms of native form validation.                                                                        |
  | `disabled`           | select         | The combo box component will be disabled / read-only. You can re-enable it by executing the enable procedure on the component.                      |
  | `data-placeholder`   | .usa-combo-box | To update the placeholder text of the combo box, use the `data-placeholder` attribute. We recommend using a label or hint instead of a placeholder. |
  | `data-default-value` | .usa-combo-box | The combo box will set this value as the default selection if it is found within the select options.                                                |

- **Procedures.** The following static procedures update the component after initialization. These are in addition to the primary methods referenced in the JS customisation documentation.

  | Procedure | Parameters     | Description                                           |
  |-----------|----------------|-------------------------------------------------------|
  | `enable`  | .usa-combo-box | The combo box component will be enabled.              |
  | `disable` | .usa-combo-box | The combo box component will be disabled / read-only. |

#### Combo box settings

*This component has no settings.*

#### Combo box variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-combo-box";`
- **Dependencies:** `ds-select`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Select a locality from a long list. Source: PSDS-DOC-0017 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Label the editable combobox, expose expansion and associate its listbox. Keep the active suggestion distinct from the committed value.

| Trigger | Expected experience | Verification |
|---|---|---|
| Type and navigate suggestions | Filtering preserves the query. Arrow keys move the active suggestion and its name is available to assistive technology. | Exercise this scenario in the host service and compare the observed result. |
| Commit or dismiss | Enter commits the active option. Escape closes the list without silently committing a highlighted option. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0143](#psds-test-0143) — Screen reader announces label, role, value, and state for combo box.
- [PSDS-TEST-0144](#psds-test-0144) — Screen reader announces a default selection without opening the list.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0129"></a>`PSDS-TEST-0129` <a id="psds-req-0159"></a>`PSDS-REQ-0159` **Combo box works on mobile devices.** On mobile devices and tablets, combo box should work in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0130"></a>`PSDS-TEST-0130` <a id="psds-req-0160"></a>`PSDS-REQ-0160` **Colour is not the only method used to convey meaning.** When viewing a combo box, you never have to rely only on colour to understand content.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0131"></a>`PSDS-TEST-0131` <a id="psds-req-0161"></a>`PSDS-REQ-0161` **Text content inside the combo box has proper contrast.** When viewing the combo box, the text content within it has 4.5:1 contrast for both selected and deselected states.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0132"></a>`PSDS-TEST-0132` <a id="psds-req-0162"></a>`PSDS-REQ-0162` **Combo box icon elements have proper contrast.** When you use a colour contrast analyzer, the contrast between the clear content “x” button and dropdown arrow is at least 3:1 from their respective surrounding backgrounds.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0133"></a>`PSDS-TEST-0133` <a id="psds-req-0163"></a>`PSDS-REQ-0163` **Combo box has appropriate labels and instructions.** When you view or interact with the combo box component on your page, it is accompanied by a descriptive label.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0134"></a>`PSDS-TEST-0134` <a id="psds-req-0164"></a>`PSDS-REQ-0164` **Page context does not change before form submission.** Unless notified beforehand, page content stays the same until you submit the form. If selection results are opened within a new window, an advanced warning should be given alongside combo box instructions.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the combo box component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0135"></a>`PSDS-TEST-0135` <a id="psds-req-0165"></a>`PSDS-REQ-0165` **Using zoom does not obstruct the combo box.** When you zoom to 400%, you can see the combo box input and initial dropdown options. It does not overlap with other content and no scrolling is needed to see the dropdown has opened.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the combo box component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the combo box.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0136"></a>`PSDS-TEST-0136` <a id="psds-req-0166"></a>`PSDS-REQ-0166` **Focus indicator is clearly visible around combo box.** When you tab into a combo box, a visible outline or other clear indication of focus appears around the combo box and options within.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0137"></a>`PSDS-TEST-0137` <a id="psds-req-0167"></a>`PSDS-REQ-0167` **Tabbing into the combo box doesn’t trigger a change of context.** When using a keyboard to access the combo box, there is no change until you activate with enter key or spacebar.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

- <a id="psds-test-0138"></a>`PSDS-TEST-0138` <a id="psds-req-0168"></a>`PSDS-REQ-0168` **Keyboard actions can access all combo box functionality.** You can type, select, clear input and perform all other functions in a combo box element using only your keyboard.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the combo box component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0139"></a>`PSDS-TEST-0139` <a id="psds-req-0169"></a>`PSDS-REQ-0169` **Screen reader announces type and number of options.** When interacting with the combo box with a screen reader, you hear the component’s label, the option names, and how many options there are.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0140"></a>`PSDS-TEST-0140` <a id="psds-req-0170"></a>`PSDS-REQ-0170` **Screen reader announces “combo box” upon initial interaction.** When you tab onto a combo box with a screen reader, you hear “combo box” along with instructions needed to complete the combo box.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0141"></a>`PSDS-TEST-0141` <a id="psds-req-0171"></a>`PSDS-REQ-0171` **Screen readers identify combo boxes the same way when more than one is on a page.** When you tab to a combo box on a page that has other combo boxes, you will hear “combo box” every time you tab to a new combo box.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

- <a id="psds-test-0142"></a>`PSDS-TEST-0142` <a id="psds-req-0172"></a>`PSDS-REQ-0172` **Combo box offers visual and auditory instructions.** When you use the combo box component, you hear details about the purpose of the input with a screen reader and see them on the page. The instructions are specific to the form’s intent (e.g., “Select a state”, “Select a fruit”).

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

- <a id="psds-test-0143"></a>`PSDS-TEST-0143` <a id="psds-req-0173"></a>`PSDS-REQ-0173` **Screen reader announces label, role, value, and state for combo box.** When you tab to a combo box, you hear its label, that it is a combo box, its expanded or collapsed state, and the current value if the field has one. For example, “Select a fruit, combo box, collapsed.” If a value is present, you also hear that value (for example, “Blackberry”).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0144"></a>`PSDS-TEST-0144` <a id="psds-req-0174"></a>`PSDS-REQ-0174` **Screen reader announces a default selection without opening the list.** Test a combo box that already has a value (`data-default-value` or an equivalent preset). When you tab to it while collapsed, you hear the current value. You should not have to expand the list to learn what is selected.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
