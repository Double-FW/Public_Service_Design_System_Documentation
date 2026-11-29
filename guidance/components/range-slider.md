# Range slider

Document ID: `PSDS-DOC-0041`

A range slider allows users to choose an approximate number from a range.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form class="ds-form">
  <label class="ds-label" for="ds-range">Range slider</label>
  <span class="ds-hint" id="range-hint">Move the slider to change the value</span>
  <input id="ds-range" class="ds-range" type="range" min="" max="" step="" value="20" aria-describedby="range-hint">
</form>
```

### Code examples

``` html
<form class="ds-form">
  <label class="ds-label" for="ds-range">Range slider</label>
  <span class="ds-hint" id="range-hint"
    >Move the slider to change the value</span
  >
  <input
    id="ds-range"
    class="ds-range"
    type="range"
    min=""
    max=""
    step=""
    value="20"
    aria-describedby="range-hint"
  />
</form>
```

## Guidance

### When to use the range slider component

- **When the range is more important than precision.** For instance, it could be more important for a target price selector to communicate where the target price falls within a certain range than the precise dollar amount selected.
- **When a relative value is more important than an exact value.** For instance, a volume slider is typically more focussed on the relative loudness of the output rather than the specific decibel level.

### When to consider something else

- Use a regular text input if a user needs to enter a precise number.

### Usability guidance

- **Highlight the control when selected.** The slider control should change colour to indicate it is active when a user selects it.
- <a id="psds-req-0018"></a>`PSDS-REQ-0018` **The control must be draggable.** Users should be able to drag the slider control or select somewhere along the slider itself to change the value.
- **Label the limits of the range.** When appropriate, label the ends of the slider with the limits of the range (for example: “0/100”, “small/large” or “less expensive/more expensive”).
- **Don’t be too granular.** In a range slider, the relative value is more important than the specific value, so set the step attribute so it’s not too granular. By setting the step to a value of 10-20% of the total range you prevent unnecessary precision and cognitive strain in your users. For example, set `step="10"` in a total range of 100.

### Accessibility guidance

Test the range slider component in your own project.

The design system tested the range slider component for accessibility. You should test your implementation, too.

[Use range slider accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).

### Using the range slider component

- Set the `min` and `max` attribute of the `input` element to correspond to the instructions or labels that accompany the slider.

#### Range slider initialisation properties

| Property                | Description                                                                                                                                                                                                                                                                                | Default                |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| `data-text-unit`        | Adds a unit to screen reader callouts. The unit will be read after the current value. For example, adding a value of “stars” enables a readout like “3.5 stars of 5.”                                                                                                                      | *Undefined by default* |
| `data-text-preposition` | Changes the preposition between current value and max value in screen reader readouts. For example, adding a value with the Spanish translation “de” enables a readout “like 20 de 100”. When adding a range slider to a non-English page, be sure to update the preposition as necessary. | of                     |

#### Range slider settings

*This component has no settings.*

#### Range slider variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-range";`
- **Dependencies:** `service-design-system-fonts`, `ds-label`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose an approximate distance. Source: PSDS-DOC-0041 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled range control exposing its minimum, maximum, step and current value. Include units in the value description.

| Trigger | Expected experience | Verification |
|---|---|---|
| Adjust by keyboard or pointer | The displayed and accessible values change together within the supported range. | Exercise this scenario in the host service and compare the observed result. |
| Reach a limit | The value stops at the boundary and the person can move focus onward. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0392](#psds-test-0392) — Screen readers announce the range slider component and its function in the form or page.
- [PSDS-TEST-0393](#psds-test-0393) — Screen readers announce the value and limit of the range slider.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0382"></a>`PSDS-TEST-0382` <a id="psds-req-0403"></a>`PSDS-REQ-0403` **Range slider provides multiple ways to indicate value.** When operating the range slider, there are visible indicators of value in numbers or words that reflect the position of the slider button.

  WCAG [1.3.3 Sensory characteristics](https://www.w3.org/TR/WCAG21/#sensory-characteristics)

- <a id="psds-test-0383"></a>`PSDS-TEST-0383` <a id="psds-req-0404"></a>`PSDS-REQ-0404` **Range slider display is consistent on mobile devices.** When you view the range slider component on mobile devices and tablets, it displays in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0384"></a>`PSDS-TEST-0384` <a id="psds-req-0405"></a>`PSDS-REQ-0405` **Range slider elements have proper contrast.** When you use a colour contrast analyzer, the contrast between the outline of the range slider button and slider bar is at least 3:1 from their respective surrounding backgrounds.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0385"></a>`PSDS-TEST-0385` <a id="psds-req-0406"></a>`PSDS-REQ-0406` **Value can be selected using only a keyboard.** You can successfully select a value using only a keyboard. No mouse or dragging action is required.

  WCAG [2.5.7 Dragging movements (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#dragging-movements)

- <a id="psds-test-0386"></a>`PSDS-TEST-0386` <a id="psds-req-0407"></a>`PSDS-REQ-0407` **Touch target size for all clickable elements meets height and width requirements.** The size and spacing of the touch target are at least 24 pixels wide and 24 pixels tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

- <a id="psds-test-0387"></a>`PSDS-TEST-0387` <a id="psds-req-0408"></a>`PSDS-REQ-0408` **Users can see information about how to operate the range slider.** Clear, readable information about how to operate the range slider appears above the component.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the range slider component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0388"></a>`PSDS-TEST-0388` <a id="psds-req-0409"></a>`PSDS-REQ-0409` **Using zoom does not obstruct the range slider.** When you zoom to 400%, you can see and use all elements of the range slider. It does not overlap with other content and no scrolling is needed to operate it.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the range slider component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the range slider.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0389"></a>`PSDS-TEST-0389` <a id="psds-req-0410"></a>`PSDS-REQ-0410` **Keyboard actions can access all range slider functionality.** You can use only a keyboard to operate the range slider to increase or decrease the value or type a value into the text field (if available).

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0390"></a>`PSDS-TEST-0390` <a id="psds-req-0411"></a>`PSDS-REQ-0411` **Range slider does not trap keyboard focus.** When you navigate through the range slider with a keyboard, you can easily move into and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0391"></a>`PSDS-TEST-0391` <a id="psds-req-0412"></a>`PSDS-REQ-0412` **Focus indicator is clearly visible around range slider elements.** When using the range slider, a visible indicator indicates the button touch target.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the range slider component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0392"></a>`PSDS-TEST-0392` <a id="psds-req-0413"></a>`PSDS-REQ-0413` **Screen readers announce the range slider component and its function in the form or page.** When using a screen reader, you hear the name of the component and any relationship the slider has to the form in general. For example, “Select a temperature range” or “Select your satisfaction level with this survey.” You also hear if the range slider is a required element and what purpose or function the range slider has within the form.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0393"></a>`PSDS-TEST-0393` <a id="psds-req-0414"></a>`PSDS-REQ-0414` **Screen readers announce the value and limit of the range slider.** When you interact with a range slider with a screen reader, you hear the slider label, the total amount available in the range, and the current value (for example, “50 out of 100”).

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
