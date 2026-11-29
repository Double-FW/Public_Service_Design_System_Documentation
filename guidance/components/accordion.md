# Accordion

Document ID: `PSDS-DOC-0007`

An accordion is a list of headers that hide or reveal additional content when selected.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Borderless</h3>
<div class="ds-accordion">
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="true" aria-controls="a1">
      Check eligibility
    </button>
  </h4>
  <div id="a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="a2">
      Get your documents ready
    </button>
  </h4>
  <div id="a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="a3">
      Send your application
    </button>
  </h4>
  <div id="a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="a4">
      Track your progress
    </button>
  </h4>
  <div id="a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="a5">
      Ask for help
    </button>
  </h4>
  <div id="a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>
<h3 class="site-preview-heading">Bordered</h3>
<div class="ds-accordion ds-accordion--bordered">
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="true" aria-controls="b-a1">
      Check eligibility
    </button>
  </h4>
  <div id="b-a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="b-a2">
      Get your documents ready
    </button>
  </h4>
  <div id="b-a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="b-a3">
      Send your application
    </button>
  </h4>
  <div id="b-a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="b-a4">
      Track your progress
    </button>
  </h4>
  <div id="b-a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="b-a5">
      Ask for help
    </button>
  </h4>
  <div id="b-a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>
<h3 class="site-preview-heading">Multiselectable</h3>
<div class="ds-accordion ds-accordion--multiselectable" data-allow-multiple>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="true" aria-controls="m-a1">
      Check eligibility
    </button>
  </h4>
  <div id="m-a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="m-a2">
      Get your documents ready
    </button>
  </h4>
  <div id="m-a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="m-a3">
      Send your application
    </button>
  </h4>
  <div id="m-a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="m-a4">
      Track your progress
    </button>
  </h4>
  <div id="m-a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button type="button" class="ds-accordion__button" aria-expanded="false" aria-controls="m-a5">
      Ask for help
    </button>
  </h4>
  <div id="m-a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Borderless</h3>
<div class="ds-accordion">
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="true"
      aria-controls="a1"
    >
      Check eligibility
    </button>
  </h4>
  <div id="a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="a2"
    >
      Get your documents ready
    </button>
  </h4>
  <div id="a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="a3"
    >
      Send your application
    </button>
  </h4>
  <div id="a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="a4"
    >
      Track your progress
    </button>
  </h4>
  <div id="a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="a5"
    >
      Ask for help
    </button>
  </h4>
  <div id="a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>

<h3 class="site-preview-heading">Bordered</h3>

<div class="ds-accordion ds-accordion--bordered">
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="true"
      aria-controls="b-a1"
    >
      Check eligibility
    </button>
  </h4>
  <div id="b-a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="b-a2"
    >
      Get your documents ready
    </button>
  </h4>
  <div id="b-a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="b-a3"
    >
      Send your application
    </button>
  </h4>
  <div id="b-a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="b-a4"
    >
      Track your progress
    </button>
  </h4>
  <div id="b-a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="b-a5"
    >
      Ask for help
    </button>
  </h4>
  <div id="b-a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>

<h3 class="site-preview-heading">Multiselectable</h3>

<div class="ds-accordion ds-accordion--multiselectable" data-allow-multiple>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="true"
      aria-controls="m-a1"
    >
      Check eligibility
    </button>
  </h4>
  <div id="m-a1" class="ds-accordion__content ds-prose">
    <p>
      Check the eligibility questions before you start. You can return to the questions at any time.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="m-a2"
    >
      Get your documents ready
    </button>
  </h4>
  <div id="m-a2" class="ds-accordion__content ds-prose">
    <p>
      Have your application reference and any supporting documents ready.
    </p>
    <ul>
      <li>This is a list item</li>
      <li>Another list item</li>
    </ul>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="m-a3"
    >
      Send your application
    </button>
  </h4>
  <div id="m-a3" class="ds-accordion__content ds-prose">
    <p>
      Review the information you have entered before sending your application.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="m-a4"
    >
      Track your progress
    </button>
  </h4>
  <div id="m-a4" class="ds-accordion__content ds-prose">
    <p>
      Use the reference number from your confirmation to check your progress.
    </p>
  </div>
  <h4 class="ds-accordion__heading">
    <button
      type="button"
      class="ds-accordion__button"
      aria-expanded="false"
      aria-controls="m-a5"
    >
      Ask for help
    </button>
  </h4>
  <div id="m-a5" class="ds-accordion__content ds-prose">
    <p>
      Contact the service team if you need help completing your application.
    </p>
  </div>
</div>
```

## Guidance

### When to use the accordion component

- **If users will only need a few specific pieces of content within a page.**
- **If you have only a small space to display a lot of content.**

### When to consider something else

- **If users need to see most or all of the information on a page.** Use well-formatted text instead.
- **If there is not enough content to warrant condensing.** Accordions increase cognitive load and interaction cost because users have to make decisions about what headers to click on.

### Usability guidance

- **Make the entire header selectable.** Allow users to click anywhere in the header area to expand or collapse the content; a larger target is easier to manipulate.
- **Give interactive elements enough space.** Make sure interactive elements within the collapsible region are far enough from the headers that users don’t accidentally trigger a collapse. (The exact distance depends on the device.)

### Accessibility guidance

Test the accordion component in your own project.

The design system tested the accordion component for accessibility. You should test your implementation, too.

[Use accordion accessibility tests](#accessibility-tests)

- **Code header areas in the accordion as buttons.** Using a `<button type="button">` assures accordions are usable with both screen readers and keyboards.
- **Use meaningful expansion button labels.** Aim for informative labels like “Explore public service compliance checklists” rather than vague ones like “Click here.”
- **Use `aria-controls` to associate an accordion button with its related content.** Connect an accordion button control with its appropriate content region by referencing the controlled element’s `id` in the button’s `aria-controls` attribute.
- **Use unique ids.** Each button has a unique name, `aria-controls="[id]"`, that associates the control with the appropriate region by referencing the controlled element’s `id`.
- **Accordions use javascript to set the `hidden` values of their content areas.** Each content area will have its `hidden` attribute set by the component, depending on its corresponding button’s `aria-expanded` attribute. To ensure your content is accessible in the event that the JavaScript does not load or is disabled, you should not manually set `hidden` on any of your content areas.
- **You do not need to add text alternatives for the collapsed and expanded accordion states.** These states are set programmatically with JavaScript.

### Using the accordion component

- **Multiselectable accordion groups.** Add the `data-allow-multiple` attribute to any `ds-accordion` to create a multiselectable accordion group.
- **Default an accordion button to open.** Add the `aria-expanded="true"` attribute to any `ds-accordion__button` to have that section open by default at page load. When the accordion is initialised, the JavaScript will automatically add `aria-expanded="false"` attribute to all other accordion buttons.
- **Accordion icon position.** The expand/collapse icon defaults to the start side of the accordion. “Start” refers to the reading order of the language — this means for languages that are read left to right (English, Spanish, etc.), the expand/collapse icon will default to the left. For languages that are read right to left (Arabic, Hebrew, etc.), the expand/collapse icon will default to the right. Previous to the design system 3.14.0, the icon defaulted to the end side.
- **Set icon position.** To change accordion icon placement everywhere an accordion appears, use the `$theme-accordion-icon-position` setting (`"start"` or `"end"`). To change icon placement for a single accordion, add `ds-accordion--icon-start` or `ds-accordion--icon-end` to the accordion root.

#### Accordion settings

| Variable                                     | Description                                                                                                                                                                                                                                                                   |
|----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-accordion-background-color `        | Background colour of the accordion content.                                                                                                                                                                                                                                   |
| ` $theme-accordion-border-width `            | Border width of the bordered accordion.                                                                                                                                                                                                                                       |
| ` $theme-accordion-border-color `            | Border colour of the bordered accordion.                                                                                                                                                                                                                                      |
| ` $theme-accordion-button-background-color ` | Background colour of the accordion button.                                                                                                                                                                                                                                    |
| ` $theme-accordion-font-family `             | Font family of the accordion.                                                                                                                                                                                                                                                 |
| ` $theme-accordion-icon-position `           | Logical side of the expand/collapse icon on accordion buttons. Allowed values are `"start"` (default) or `"end"`. The default changed from `"end"` in earlier versions. Per-accordion modifiers (`ds-accordion--icon-start`, `ds-accordion--icon-end`) override this setting. |

#### Accordion variants

| Variant                     | Description                                                                        |
|-----------------------------|------------------------------------------------------------------------------------|
| `.ds-accordion--bordered`   | Display a border around accordion content.                                         |
| `.ds-accordion--icon-start` | Default. Force the expand/collapse icon to the start side.                         |
| `.ds-accordion--icon-end`   | Force the expand/collapse icon to the end side. Use to match the previous default. |

## Package

- **Package usage:** `@forward "ds-accordion";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Find evidence needed for an application. Source: PSDS-DOC-0007 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a heading containing a button named “Evidence you need”. Associate it with its panel and expose expanded state.

| Trigger | Expected experience | Verification |
|---|---|---|
| Activate with Enter, Space or touch | Reveal the panel, update the state and keep focus on the heading button. | Exercise this scenario in the host service and compare the observed result. |
| Collapse and continue | Hide the panel from reading and tab order. The next Tab reaches the next available control. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0024](#psds-test-0024) — Screen reader announces “expanded” state with expected keys.
- [PSDS-TEST-0025](#psds-test-0025) — Screen reader announces “collapsed” state with expected keys.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the accordion component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0003"></a>`PSDS-TEST-0003` <a id="psds-req-0033"></a>`PSDS-REQ-0033` **No need to scroll horizontally when screen is magnified.** When you zoom to 200%, accordion panels do not require horizontal scrolling.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0004"></a>`PSDS-TEST-0004` <a id="psds-req-0034"></a>`PSDS-REQ-0034` **Focus indicator is clear when screen is magnified.** When you zoom to 200% and navigate through items with the tab key, each item has a focus highlight that is clear and visible.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0005"></a>`PSDS-TEST-0005` <a id="psds-req-0035"></a>`PSDS-REQ-0035` **Content does not get cut off when screen is magnified.** When you zoom to 200%, no content is cut off.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0006"></a>`PSDS-TEST-0006` <a id="psds-req-0036"></a>`PSDS-REQ-0036` **Content does not overlap when screen is magnified.** When you zoom to 200%, no text or images in the content overlap.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0007"></a>`PSDS-TEST-0007` <a id="psds-req-0037"></a>`PSDS-REQ-0037` **Content is not obscured by page elements when screen is magnified.** When you zoom to 200%, the accordion panels are not obscured by any other page elements (like pop-ups or images).

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the accordion component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the accordion.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0008"></a>`PSDS-TEST-0008` <a id="psds-req-0038"></a>`PSDS-REQ-0038` **Interactive elements work after tabbing.** When you use the `tab` key to navigate into an open accordion panel, each interactive item inside that panel (like a link) is selectable.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0009"></a>`PSDS-TEST-0009` <a id="psds-req-0039"></a>`PSDS-REQ-0039` **Accordion panel opens with keyboard interaction.** When you use the `enter` key or the `spacebar` on a closed panel, the panel opens (expands).

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0010"></a>`PSDS-TEST-0010` <a id="psds-req-0040"></a>`PSDS-REQ-0040` **Accordion panel closes with keyboard interaction.** When you use the `enter` key or the `spacebar` on an open panel, the panel closes (collapses).

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0011"></a>`PSDS-TEST-0011` <a id="psds-req-0041"></a>`PSDS-REQ-0041` **Accordion panel does not toggle on hover.** When you hover or focus on any accordion panel, the panel neither opens nor closes.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0012"></a>`PSDS-TEST-0012` <a id="psds-req-0042"></a>`PSDS-REQ-0042` **Focus moves out of the accordion without closing the panel.** When you navigate out of the accordion, it does not close.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0013"></a>`PSDS-TEST-0013` <a id="psds-req-0043"></a>`PSDS-REQ-0043` **Focus moves forward with keyboard interaction.** When you navigate through items with the `tab` key, the order in which the visible focus proceeds from item to item is logical. (For example, the focus doesn’t skip a link or accordion heading.)

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0014"></a>`PSDS-TEST-0014` <a id="psds-req-0044"></a>`PSDS-REQ-0044` **Focus moves backwards with keyboard interaction.** When you navigate through items with `shift` + `tab`, the visible focus moves to the previous focusable elements without skipping any items.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0015"></a>`PSDS-TEST-0015` <a id="psds-req-0045"></a>`PSDS-REQ-0045` **Focus stays on the panel header.** When you use the enter key or the `spacebar` on a closed panel, the focus highlight stays on the panel header.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0016"></a>`PSDS-TEST-0016` <a id="psds-req-0046"></a>`PSDS-REQ-0046` **Focus indicator is clear on the accordion panel.** When you tab onto an accordion panel, the focus highlight is clear and visible.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0017"></a>`PSDS-TEST-0017` <a id="psds-req-0047"></a>`PSDS-REQ-0047` **Focus indicator is clear on interactive items.** When you navigate through interactive content items (like links) with the tab key, each item has a focus highlight that is clear and visible.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the accordion component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0018"></a>`PSDS-TEST-0018` <a id="psds-req-0048"></a>`PSDS-REQ-0048` **Focus moves in a logical order when using a screen reader.** When you use a screen reader and navigate between accordion panels, the order in which the focus proceeds from item to item is logical. (For example, the focus doesn’t skip a link or accordion heading.)

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0019"></a>`PSDS-TEST-0019` <a id="psds-req-0049"></a>`PSDS-REQ-0049` **Focus indicator is visible when using a screen reader.** When you use a screen reader and navigate between accordion panels, the virtual cursor (or JAWS focus) moves from one header to the next.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0020"></a>`PSDS-TEST-0020` <a id="psds-req-0050"></a>`PSDS-REQ-0050` **Heading levels are logical.** When you use a screen reader and navigate through the accordion panel headings, the heading levels are the correct level for the page outline.

  **This can only be tested in the context of your page.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0021"></a>`PSDS-TEST-0021` <a id="psds-req-0051"></a>`PSDS-REQ-0051` **Heading levels are consistent.** When you use a screen reader and navigate through the accordion panel headings, each accordion panel’s heading level is the same. (Typically this is a heading level 2 or 3.)

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0022"></a>`PSDS-TEST-0022` <a id="psds-req-0052"></a>`PSDS-REQ-0052` **Screen reader announces “collapsed” state.** When you use a screen reader and navigate to a closed panel, the screen reader announces that the content is “collapsed.”

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0023"></a>`PSDS-TEST-0023` <a id="psds-req-0053"></a>`PSDS-REQ-0053` **Screen reader announces “expanded” state.** When you use a screen reader and navigate to an open panel, the screen reader announces that the content is “expanded.”

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0024"></a>`PSDS-TEST-0024` <a id="psds-req-0054"></a>`PSDS-REQ-0054` **Screen reader announces “expanded” state with expected keys.** When you use a screen reader and use the `enter` key or the `spacebar` on a closed panel, the screen reader announces that the content is “expanded.”

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0025"></a>`PSDS-TEST-0025` <a id="psds-req-0055"></a>`PSDS-REQ-0055` **Screen reader announces “collapsed” state with expected keys.** When you use a screen reader and use the `enter` key or the `spacebar` on an open panel, the screen reader announces that the content is “collapsed.”

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
