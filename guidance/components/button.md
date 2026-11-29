# Button

Document ID: `PSDS-DOC-0012`

A button draws attention to important actions with a large selectable surface.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<button class="ds-button" type="button">Default</button>
<button class="ds-button ds-button--hover" type="button">Hover</button>
<button class="ds-button ds-button--active" type="button">Active</button>
<button class="ds-button ds-focus" type="button">Focus</button>
<button class="ds-button" type="button" disabled>Disabled</button>
<button class="ds-button" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Secondary colour</h3>
<button class="ds-button ds-button--secondary" type="button">Default</button>
<button class="ds-button ds-button--secondary ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--secondary ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--secondary ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--secondary" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--secondary" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--secondary ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Accent cool colour</h3>
<button class="ds-button ds-button--accent-cool" type="button">
  Default
</button>
<button class="ds-button ds-button--accent-cool ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--accent-cool ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--accent-cool ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--accent-cool" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--accent-cool" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--accent-cool ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Accent warm colour</h3>
<button class="ds-button ds-button--accent-warm" type="button">
  Default
</button>
<button class="ds-button ds-button--accent-warm ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--accent-warm ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--accent-warm ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--accent-warm" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--accent-warm" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--accent-warm ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Base colour</h3>
<button class="ds-button ds-button--base" type="button">Default</button>
<button class="ds-button ds-button--base ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--base ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--base ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--base" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--base" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--base ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Outline</h3>
<button class="ds-button ds-button--outline" type="button">Default</button>
<button class="ds-button ds-button--outline ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--outline ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--outline ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--outline" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--outline" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--outline ds-button--unstyled" type="button">
  Unstyled button
</button>
<h3 class="site-preview-heading">Outline inverse</h3>
<div class="bg-base-darkest padding-1" style="max-width: fit-content">
  <button class="ds-button ds-button--outline ds-button--inverse" type="button">
    Default
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse ds-button--hover" type="button">
    Hover
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse ds-button--active" type="button">
    Active
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse ds-focus" type="button">
    Focus
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse" type="button" disabled>
    Disabled
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse" type="button" aria-disabled="true">
    aria-disabled
  </button>
  <button class="ds-button ds-button--outline ds-button--inverse ds-button--unstyled" type="button">
    Unstyled button
  </button>
</div>
<h3 class="site-preview-heading">Big button</h3>
<button class="ds-button ds-button--big" type="button">Default</button>
<button class="ds-button ds-button--big" type="button" disabled>
  Disabled
</button>
<button class="ds-button ds-button--big" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--big ds-button--unstyled" type="button">
  Unstyled button
</button>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<button class="ds-button" type="button">Default</button>
<button class="ds-button ds-button--hover" type="button">Hover</button>
<button class="ds-button ds-button--active" type="button">Active</button>
<button class="ds-button ds-focus" type="button">Focus</button>
<button class="ds-button" type="button" disabled="disabled">Disabled</button>
<button class="ds-button" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--unstyled" type="button">
  Unstyled button
</button>

<h3 class="site-preview-heading">Secondary colour</h3>
<button class="ds-button ds-button--secondary" type="button">Default</button>
<button
  class="ds-button ds-button--secondary ds-button--hover"
  type="button"
>
  Hover
</button>
<button
  class="ds-button ds-button--secondary ds-button--active"
  type="button"
>
  Active
</button>
<button class="ds-button ds-button--secondary ds-focus" type="button">
  Focus
</button>
<button
  class="ds-button ds-button--secondary"
  type="button"
  disabled="disabled"
>
  Disabled
</button>
<button
  class="ds-button ds-button--secondary"
  type="button"
  aria-disabled="true"
>
  aria-disabled
</button>
<button
  class="ds-button ds-button--secondary ds-button--unstyled"
  type="button"
>
  Unstyled button
</button>

<h3 class="site-preview-heading">Accent cool colour</h3>
<button class="ds-button ds-button--accent-cool" type="button">
  Default
</button>
<button
  class="ds-button ds-button--accent-cool ds-button--hover"
  type="button"
>
  Hover
</button>
<button
  class="ds-button ds-button--accent-cool ds-button--active"
  type="button"
>
  Active
</button>
<button class="ds-button ds-button--accent-cool ds-focus" type="button">
  Focus
</button>
<button
  class="ds-button ds-button--accent-cool"
  type="button"
  disabled="disabled"
>
  Disabled
</button>
<button
  class="ds-button ds-button--accent-cool"
  type="button"
  aria-disabled="true"
>
  aria-disabled
</button>
<button
  class="ds-button ds-button--accent-cool ds-button--unstyled"
  type="button"
>
  Unstyled button
</button>

<h3 class="site-preview-heading">Accent warm colour</h3>
<button class="ds-button ds-button--accent-warm" type="button">
  Default
</button>
<button
  class="ds-button ds-button--accent-warm ds-button--hover"
  type="button"
>
  Hover
</button>
<button
  class="ds-button ds-button--accent-warm ds-button--active"
  type="button"
>
  Active
</button>
<button class="ds-button ds-button--accent-warm ds-focus" type="button">
  Focus
</button>
<button
  class="ds-button ds-button--accent-warm"
  type="button"
  disabled="disabled"
>
  Disabled
</button>
<button
  class="ds-button ds-button--accent-warm"
  type="button"
  aria-disabled="true"
>
  aria-disabled
</button>
<button
  class="ds-button ds-button--accent-warm ds-button--unstyled"
  type="button"
>
  Unstyled button
</button>

<h3 class="site-preview-heading">Base colour</h3>
<button class="ds-button ds-button--base" type="button">Default</button>
<button class="ds-button ds-button--base ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--base ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--base ds-focus" type="button">
  Focus
</button>
<button class="ds-button ds-button--base" type="button" disabled="disabled">
  Disabled
</button>
<button class="ds-button ds-button--base" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--base ds-button--unstyled" type="button">
  Unstyled button
</button>

<h3 class="site-preview-heading">Outline</h3>
<button class="ds-button ds-button--outline" type="button">Default</button>
<button class="ds-button ds-button--outline ds-button--hover" type="button">
  Hover
</button>
<button class="ds-button ds-button--outline ds-button--active" type="button">
  Active
</button>
<button class="ds-button ds-button--outline ds-focus" type="button">
  Focus
</button>
<button
  class="ds-button ds-button--outline"
  type="button"
  disabled="disabled"
>
  Disabled
</button>
<button
  class="ds-button ds-button--outline"
  type="button"
  aria-disabled="true"
>
  aria-disabled
</button>
<button
  class="ds-button ds-button--outline ds-button--unstyled"
  type="button"
>
  Unstyled button
</button>

<h3 class="site-preview-heading">Outline inverse</h3>
<div class="bg-base-darkest padding-1" style="max-width: fit-content">
  <button
    class="ds-button ds-button--outline ds-button--inverse"
    type="button"
  >
    Default
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse ds-button--hover"
    type="button"
  >
    Hover
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse ds-button--active"
    type="button"
  >
    Active
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse ds-focus"
    type="button"
  >
    Focus
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse"
    type="button"
    disabled="disabled"
  >
    Disabled
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse"
    type="button"
    aria-disabled="true"
  >
    aria-disabled
  </button>
  <button
    class="ds-button ds-button--outline ds-button--inverse ds-button--unstyled"
    type="button"
  >
    Unstyled button
  </button>
</div>

<h3 class="site-preview-heading">Big button</h3>
<button class="ds-button ds-button--big" type="button">Default</button>
<button class="ds-button ds-button--big" type="button" disabled="disabled">
  Disabled
</button>
<button class="ds-button ds-button--big" type="button" aria-disabled="true">
  aria-disabled
</button>
<button class="ds-button ds-button--big ds-button--unstyled" type="button">
  Unstyled button
</button>
```

## Guidance

### When to use the button component

- **Important actions.** Use buttons for the most important actions you want users to take on your site, such as `Download`, `Sign up` or `Log out`.

### When to consider something else

- **Linking between a site’s pages.** Use regular links instead.
- **If the action is less popular or less important.** Less popular or less important actions may be visually styled as links.

### Usability guidance

- **Use standard buttons for actions that go a next step.**
- **Use outline buttons for actions that happen on the current page.**
- **Give an important action a distinctive style.** Style the button most users should select in a way that distinguishes it from other buttons on the page. Try using the `ds-button--big` variant or the most visually distinct colour variant.
- **Make sure buttons look selectable.** Use colour variations to distinguish static, hover, and active states.
- **Avoid using too many buttons on a page.**
- **Use sentence-case capitalisation for button labels.**
- **Keep button text short.** Button text should be as short as possible with action words that clearly explain what will happen when the button is selected (for example, `Download`, `View`, or `Sign up`).
- **Lead with a verb.** Make the first word of the button’s text a verb. For example, instead of `Complaint filing`, label the button `File a complaint`.
- **Icons can be helpful.** Consider adding an icon to signal specific actions (`Download`, `Open in a new window`, etc).

### Accessibility guidance

Test the button component in your own project.

The design system tested the button component for accessibility. You should test your implementation, too.

[Use button accessibility tests](#accessibility-tests)

- **Buttons should display a visible focus state when users tab to them.**
- **Use standard markup.** Avoid using `<div>` or `<img>` tags to create buttons. Screen readers don’t automatically know either is a usable button.
- **Screen readers handle buttons and links differently.** When styling links to look like buttons, remember that screen readers handle links slightly differently than they do buttons. Pressing the Space key triggers a button, but pressing the Enter key triggers a link.
- <a id="psds-req-0004"></a>`PSDS-REQ-0004` **Keep unavailable actions understandable.** Explain why an action is unavailable and how to make it available. A native `disabled` button is removed from the tab order. An `aria-disabled="true"` button stays in the tab order, but your application must prevent activation by mouse, keyboard, and other input methods.

### Using the button component

- **Always set the type attribute.** Define the purpose and behaviour of a button with the `type` attribute. The `type` attribute can accept three values: `submit`, `button`, and `reset`. If no type attribute is defined, the button will behave as a `submit` button.
- **Use the `disabled` or `aria-disabled` attributes to turn on disabled button styles.**
- **Add button styles to links.** To use a button style on a link, add the `ds-button` class to your link. Add an additional button variant class to access variant styles.
- **Disabled styles do not replace disabled behaviour.** The native `disabled` attribute prevents activation of a `<button>`. `aria-disabled="true"` communicates the state and applies the design system styles, but does not prevent activation by itself. Add application logic to prevent the action. The `disabled` attribute does not disable an `<a>` element.

#### Button settings

| Variable                        | Description                                                                                                     |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------|
| ` $theme-button-border-radius ` | Button border radius for rounded corners.                                                                       |
| ` $theme-button-font-family `   | Font family of the button.                                                                                      |
| ` $theme-button-icon-gap `      | Size of the gap between the button’s text and icon.                                                             |
| ` $theme-button-small-width `   | Width of small buttons. Used to define the size of the header search button and small language selector button. |
| ` $theme-button-stroke-width `  | Stroke width of outline button variants.                                                                        |

#### Button variants

| Variant                   | Description                               |
|---------------------------|-------------------------------------------|
| `.ds-button--secondary`   | Button uses `secondary` color.            |
| `.ds-button--accent-cool` | Button uses `accent-cool` color.          |
| `.ds-button--accent-warm` | Button uses `accent-warm` color.          |
| `.ds-button--base`        | Button uses `base` color.                 |
| `.ds-button--outline`     | Transparent button with a colour stroke.  |
| `.ds-button--inverse`     | Light colour button for dark backgrounds. |
| `.ds-button--big`         | A bigger button.                          |
| `.ds-button--unstyled`    | A button that looks like a link.          |

## Package

- **Package usage:** `@forward "ds-button";`
- **Dependencies:** `service-design-system-fonts`

See the [worked component semantics contract](../templates/component-semantics-contract.md#button-pilot--save-a-draft).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0076"></a>`PSDS-TEST-0076` <a id="psds-req-0106"></a>`PSDS-REQ-0106` **Button text conveys its meaning.** When you view the button on a page and determine the button’s purpose, the text (not colour alone) conveys the button’s meaning.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0077"></a>`PSDS-TEST-0077` <a id="psds-req-0107"></a>`PSDS-REQ-0107` **Buttons meet colour contrast requirements.** When you view the button on a page and use ANDI or colour contrast analyzer to look at the hex colours, contrast between the button background and text is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0078"></a>`PSDS-TEST-0078` <a id="psds-req-0108"></a>`PSDS-REQ-0108` **Buttons are at least 44 pixels wide.** When you right click on the button and select “inspect element” to review the button’s computed value, the width of the button is at least 44 px.

  WCAG [2.5.5 Target size](https://www.w3.org/TR/WCAG21/#target-size)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the button component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0079"></a>`PSDS-TEST-0079` <a id="psds-req-0109"></a>`PSDS-REQ-0109` **Buttons are visible and functional when screen is magnified.** When you zoom the screen to 200%, you can scroll through buttons with no loss of information.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the button component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the button.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0080"></a>`PSDS-TEST-0080` <a id="psds-req-0110"></a>`PSDS-REQ-0110` **Buttons do not trap focus.** When you use a keyboard to tab into a button and click `tab` again, you don’t get stuck in the button.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0081"></a>`PSDS-TEST-0081` <a id="psds-req-0111"></a>`PSDS-REQ-0111` **Focus indicators are clearly visible.** When you use a keyboard to tab into a button, the button has a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0082"></a>`PSDS-TEST-0082` <a id="psds-req-0112"></a>`PSDS-REQ-0112` **Focus indicators have proper size, perimeter, and contrast.** When you use a keyboard to tab into a button, the focus indicator has proper size, perimeter and contrast.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the button component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0083"></a>`PSDS-TEST-0083` <a id="psds-req-0113"></a>`PSDS-REQ-0113` **Screen reader announces buttons in the same order that they appear on the page.** When you use a screen reader and navigate from button to button on a page (using the `B` shortcut key or `tab` key), you hear the buttons announced in the same order that they appear on the page.

  **This can only be tested in the context of your page.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0084"></a>`PSDS-TEST-0084` <a id="psds-req-0114"></a>`PSDS-REQ-0114` **Screen reader announces the button role.** When you use a screen reader and navigate from button to button on a page (using the `B` shortcut key or `tab` key), you hear the role “button”.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
