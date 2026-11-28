# Time picker

A time picker helps users select a specific time.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="ds-form-group">
  <label class="ds-label" id="appointment-time-label" for="appointment-time">Appointment time</label>
  <div class="ds-hint" id="appointment-time-hint">
    Select a time from the dropdown. Type into the input to filter options.
  </div>
  <div class="ds-time-picker">
    <input class="ds-input" id="appointment-time" name="appointment-time" aria-describedby="appointment-time-label appointment-time-hint">
  </div>
</div>
```

### Code examples

``` html
<div class="ds-form-group">
  <label class="ds-label" id="appointment-time-label" for="appointment-time"
    >Appointment time</label
  >
  <div class="ds-hint" id="appointment-time-hint">
    Select a time from the dropdown. Type into the input to filter options.
  </div>
  <div class="ds-time-picker">
    <input
      class="ds-input"
      id="appointment-time"
      name="appointment-time"
      aria-describedby="appointment-time-label appointment-time-hint"
    />
  </div>
</div>
```

## Guidance

### When to use the time picker component

- **Scheduling.** Use the time picker to schedule a time from common, consistent increments, such as planning a meeting time in 30-minute blocks.

### When to consider something else

- **Exact time.** Plain text input is more appropriate for historical exact times, like time of birth.

### Usability guidance

- **Make sure to test.** Test select menus thoroughly with members of your target audience. Several usability experts suggest they should be the “UI of last resort.” Many users find them confusing and difficult to use.
- **Avoid dependent options.** Avoid making options in one select menu change based on the input to another. Users often don’t understand how choosing an item in one impacts another
- **Use a good default.** When most users will (or should) pick a particular option, make it the default: `<option selected="selected">Default</option>`.
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Offer a “submit” button at the end of the form instead. Users often change their choices multiple times. Auto-submission is also less accessible.

### Accessibility guidance

Test the time picker component in your own project.

The design system tested the time picker component for accessibility. You should test your implementation, too.

[Use time picker accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](../form/README.md).
- **Always use a label.** Make sure your select element has a label. Don’t replace it with the default menu option (for example, removing the “State” label and just having the menu read “Select a state” by default).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.

### Using the time picker component

- **Properties.** The following properties modify component functionality. These properties can be set or adjusted at any time before or after initialisation in order to have an effect.

  | Property      | Element          | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
  |---------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | `data-filter` | .usa-time-picker | The time picker will use this regular expression to filter the time picker options. You are declaring a case insensitive match over the entire option text, which means `^` and `$` are added automatically. You can specify the inputted query with `{{query}}`. You can also declare a custom query filter as a data property as well, which can be used in the custom filter (`data-number-filter="[0-9]"` and then using `data-filter="{{numberFilter}}.*"`). The default filter is `.*{{query}}.*`, which is a simple “find anywhere within the option” text. |

- **Initialisation properties.** The following properties update the component during initialization. These properties must be set before the component is initialised in order to have an effect.

  | Property        | Element          | Description                                                                                       |
  |-----------------|------------------|---------------------------------------------------------------------------------------------------|
  | `data-min-time` | .usa-time-picker | The start time used in the time picker in `hh:mm` 24-hour format. The default is `00:00`.         |
  | `data-max-time` | .usa-time-picker | The end time used for the time picker in `hh:mm` 24-hour format. The default is `23:59`.          |
  | `data-step`     | .usa-time-picker | The number of minutes between options. The minimum is `1` minute and the default is `30` minutes. |
  | `value`         | .usa-input       | The default value shown in the time picker.                                                       |

- **Procedures.** The following static procedures update the component after initialization. These are in addition to the primary methods referenced in the JS customisation documentation.

  | Procedure | Parameters       | Description                                             |
  |-----------|------------------|---------------------------------------------------------|
  | `enable`  | .usa-time-picker | The time picker component will be enabled.              |
  | `disable` | .usa-time-picker | The time picker component will be disabled / read-only. |

#### Time picker settings

*This component has no settings.*

#### Time picker variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-time-picker";`
- **Dependencies:** `service-design-system-fonts`, `ds-label`, `ds-hint`, `ds-input`, `ds-combo-box`

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- **Time picker display is consistent in mobile views.** When you view the time picker component on mobile devices and tablets, it displays in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- **Colour alone is not used to convey information.** When viewing the time picker, you do not have to rely on colour alone to understand information.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- **Instructions for the time picker are clear.** When you view the time picker, you find clear, simple instructions on how to select a time and what type of time format is expected.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the time picker component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- **Time picker elements are visible and functional when screen is magnified.** When you zoom in to 200%, the time picker is still readable, legible and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- **Using zoom does not obstruct the time picker.** When you zoom to 400%, you can see the time picker and options. It does not overlap with other content and no scrolling is needed.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the time picker component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the time picker.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- **Keyboard can operate the time picker.** When you navigate through the time picker with a keyboard, you can interact with every element inside it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- **Focus indicator is clearly visible.** When you use a keyboard to navigate through the time picker, there will be a visible outline or other clear indication around each element where the focus is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- **Tabbing into the time picker doesn’t trigger a change of context.** When you use a keyboard to access the time picker, there is no change until you activate with enter key or spacebar.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the time picker component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- **Screen reader announces all instructions.** When you use a screen reader and navigate through a time picker, you hear every instruction for how to select a time and for any options available.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- **Screen reader announces elements to match visual order on screen.** When you use a screen reader to tab into the time picker, elements are announced in the same order that they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- **Screen reader announces time picker component and time selection status.** When you use a screen reader with the time picker combo box, you hear the element labels, the role and the state. If there is a time already selected, you hear the selection.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
