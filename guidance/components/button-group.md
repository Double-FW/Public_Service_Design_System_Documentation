# Button group

Document ID: `PSDS-DOC-0011`

A button group collects similar or related actions.

## Default button group

The default button group arranges each button as a separate element with a gap between them. On mobile devices, the buttons are arranged vertically.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<ul class="ds-button-group">
  <li class="ds-button-group__item">
    <a href="#" class="ds-button ds-button--outline">Back</a>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Continue</button>
  </li>
</ul>
```

### Code examples

``` html
<ul class="ds-button-group">
  <li class="ds-button-group__item">
    <a href="#" class="ds-button ds-button--outline">Back</a>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Continue</button>
  </li>
</ul>
```

### Guidance

#### When to use the default button group

- **Actions have a contextual relationship.** For example, the default button group can be used when a form has both a primary and alternative action.
- **Stepping through linear content.** Buttons in a button group can be used for directional navigation and actions (e.g., “Back,” “Next,” “Continue,” “Skip,” “Cancel.”).

#### When to consider something else

- **If actions are not related.** Consider how placement and alternative structure of unrelated actions can improve usability over placing all actions in a group.
- **When mixing destructive and non-destructive actions.** This can lead to input mistakes.
- **Linking to content.** Buttons in button groups should not be used when text links would be simpler and more contextually appropriate. Grouped buttons such as “Next” and “Previous” are acceptable when content is organised sequentially.

#### Usability guidance

- **Avoid burden of choice.** Try not to present the user with too many options.

#### Accessibility guidance

Test the button group component in your own project.

The design system tested the button group component for accessibility. You should test your implementation, too.

[Use button group accessibility tests](#accessibility-tests)

- **Convey relationship.** If not using a list element, give the parent element `role="group"` in order to convey to screen readers that actions are part of a group. If using as part of a toolbar, use `role="toolbar"`.

#### Using the default button group

- Buttons inside of a button group follow the same guidelines as the [button component](button.md).
- Button groups support any style and size.
- Because the button group uses `flexbox`, there are several ways to modify how the default button group is displayed.
  - The default button group will display as a column on smaller screen sizes. To override this behaviour and display buttons in a row for all screen sizes, use the [flex-row](../utilities/flex.md#flex-direction) utility.
  - On smaller screens, the first button in the source order will appear at the top of column. You can change this behaviour using the order utility. The [order](../utilities/flex.md#order) utility includes [responsive advanced settings](../utilities/flex.md#advanced-settings) that allow it to target specific screen sizes.
  - Instead of each button appearing on the left-hand side on larger screens (or if you used flex-row), you can use [flex-justify](../utilities/flex.md#flex-justify) to justify the buttons

### Package

- **Package usage:** `@forward "ds-button-group";`
- **Dependencies:** `ds-button`

## Segmented button group

Segmented button groups display a set of discrete buttons in a row as a single element.

### Reference implementation

``` html
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Map
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Map
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">
      Satellite
    </button>
  </li>
</ul>
<div class="bg-base-darkest padding-1" style="max-width: fit-content">
  <ul class="ds-button-group ds-button-group--segmented">
    <li class="ds-button-group__item">
      <button type="button" class="ds-button ds-button--outline ds-button--inverse">
        Map
      </button>
    </li>
    <li class="ds-button-group__item">
      <button type="button" class="ds-button ds-button--outline ds-button--inverse">
        Hybrid
      </button>
    </li>
    <li class="ds-button-group__item">
      <button type="button" class="ds-button ds-button--outline ds-button--inverse">
        Satellite
      </button>
    </li>
  </ul>
</div>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">
      Satellite
    </button>
  </li>
</ul>
```

### Code examples

``` html
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Map
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-cool">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Map
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--accent-warm">
      Satellite
    </button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--base">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--big">Satellite</button>
  </li>
</ul>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">Hybrid</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--outline">
      Satellite
    </button>
  </li>
</ul>
<div class="bg-base-darkest padding-1" style="max-width: fit-content">
  <ul class="ds-button-group ds-button-group--segmented">
    <li class="ds-button-group__item">
      <button
        type="button"
        class="ds-button ds-button--outline ds-button--inverse"
      >
        Map
      </button>
    </li>
    <li class="ds-button-group__item">
      <button
        type="button"
        class="ds-button ds-button--outline ds-button--inverse"
      >
        Hybrid
      </button>
    </li>
    <li class="ds-button-group__item">
      <button
        type="button"
        class="ds-button ds-button--outline ds-button--inverse"
      >
        Satellite
      </button>
    </li>
  </ul>
</div>
<ul class="ds-button-group ds-button-group--segmented">
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">Map</button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">
      Hybrid
    </button>
  </li>
  <li class="ds-button-group__item">
    <button type="button" class="ds-button ds-button--secondary">
      Satellite
    </button>
  </li>
</ul>
```

### Guidance

#### When to use the segmented button group

- **Categorically related controls.** For example, segmented buttons can be used as a switch between different views.

#### When to consider something else

- **No clear relationship.** Consider how placement and alternative structure of unrelated controls can improve usability over placing all actions in a group.
- **If there are more than three buttons.** Be mindful of how a long list of buttons might appear on small screens. An alternative type of control might be more suitable.

#### Usability guidance

- **Avoid ambiguity of current state.** Make sure current states are clearly communicated and understood.

#### Accessibility guidance

Test the button group component in your own project.

The design system tested the button group component for accessibility. You should test your implementation, too.

[Use button group accessibility tests](#accessibility-tests)

- **Convey relationship.** If not using a list element, give the parent element `role="group"` in order to convey to screen readers that actions are part of a group. If using as part of a toolbar, use `role="toolbar"`.
- **Use `aria-label` to give the buttons a useful name.** Some contexts may require additional context provided to screen readers.
- **Use the `<button type="button">` element.** Don’t use `<a>` because it’s a link. Don’t use `<span>` because screen readers won’t know it’s a usable button.

#### Using the segmented button group

- Buttons inside of a button group follow the same guidelines as the [button component](button.md).
- Button groups support any style and size.
- Don’t mix differently-sized buttons (like a default button and a big button) in the same group.
- Use short, descriptive button labels to describe controls.
- Use default buttons as a current state and outline buttons as a non-current state. The segmented button group works with all button variants. However, you may need to create custom styles to distinguish state for some button variants.

### Package

- **Package usage:** `@forward "ds-button-group";`
- **Dependencies:** `ds-button`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose whether to submit or save. Source: PSDS-DOC-0011 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use separately named native buttons in a logical sequence. Where the group needs a name, derive it from a visible heading.

| Trigger | Expected experience | Verification |
|---|---|---|
| Tab through the actions | Focus follows the displayed order, with each action distinguishable by its name. | Exercise this scenario in the host service and compare the observed result. |
| Activate Save draft | Only saving takes place. The feedback identifies what happened and how to return. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0074](#psds-test-0074) — Buttons are announced in the same order that they appear on the page.
- [PSDS-TEST-0075](#psds-test-0075) — Screen reader announces labels and state of each element.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0063"></a>`PSDS-TEST-0063` <a id="psds-req-0093"></a>`PSDS-REQ-0093` **Colour is not the only method used to convey button meaning.** When you view buttons in a group, you can see and read text, and do not have to rely on colour alone for meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0064"></a>`PSDS-TEST-0064` <a id="psds-req-0094"></a>`PSDS-REQ-0094` **Button group content meets colour contrast requirements.** When you use ANDI colour contrast analyzer on a button in a group, the contrast between the text and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0065"></a>`PSDS-TEST-0065` <a id="psds-req-0095"></a>`PSDS-REQ-0095` **The width of each button is at least 44 px.** When you select “inspect element” to review a button’s size, you can see the total width of the button is at least 44 pixels wide.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.5.5 Target size](https://www.w3.org/TR/WCAG21/#target-size)

- <a id="psds-test-0066"></a>`PSDS-TEST-0066` <a id="psds-req-0096"></a>`PSDS-REQ-0096` **Content and buttons don’t change until the user takes an action.** When navigating into a button group, the content stays the same on initial interaction. Nothing else happens until you take action to interact.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the button group component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0067"></a>`PSDS-TEST-0067` <a id="psds-req-0097"></a>`PSDS-REQ-0097` **Using zoom does not obstruct the button group.** When you zoom to 400%, you can see the button group and scroll up and down. It does not overlap with other content and there is no loss of information on the page.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the button group component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the button group.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0068"></a>`PSDS-TEST-0068` <a id="psds-req-0098"></a>`PSDS-REQ-0098` **Keyboard actions can access all button group functionality.** You can navigate back and forth between buttons in the button group and perform all other functions using only your keyboard.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0069"></a>`PSDS-TEST-0069` <a id="psds-req-0099"></a>`PSDS-REQ-0099` **Button group does not trap keyboard focus.** When you use your keyboard to tab back and forth in a button group, you can easily move in and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0070"></a>`PSDS-TEST-0070` <a id="psds-req-0100"></a>`PSDS-REQ-0100` **Button focus follows logical content order.** When you tab through the button group with a keyboard, the focus stays in order of the content as intended.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0071"></a>`PSDS-TEST-0071` <a id="psds-req-0101"></a>`PSDS-REQ-0101` **Focus indicator is clearly visible on button group.** When you use a keyboard to tab into the buttons in a group, the selected button has a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0072"></a>`PSDS-TEST-0072` <a id="psds-req-0102"></a>`PSDS-REQ-0102` **Focus indicators have proper size, perimeter, and contrast.** When you use a keyboard to tab into a button group, the focus indicator has proper size, perimeter and contrast.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the button group component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0073"></a>`PSDS-TEST-0073` <a id="psds-req-0103"></a>`PSDS-REQ-0103` **Screen reader announces buttons in group.** When you use a screen reader to navigate into a button group, the button labels you hear match the visual labels on the screen.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0074"></a>`PSDS-TEST-0074` <a id="psds-req-0104"></a>`PSDS-REQ-0104` **Buttons are announced in the same order that they appear on the page.** When you navigate to the first button in a group using a screen reader and tab back and forth between buttons, the announced button labels match the visual presentation.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0075"></a>`PSDS-TEST-0075` <a id="psds-req-0105"></a>`PSDS-REQ-0105` **Screen reader announces labels and state of each element.** When you use a screen reader and tab through a button group, you hear the element “button” or “link” and that it is part of a group. You will also hear if a link has been visited or not.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
