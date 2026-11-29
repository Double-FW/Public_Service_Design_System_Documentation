# Tooltip

Document ID: `PSDS-DOC-0052`

A tooltip is a short descriptive message that appears when a user hovers or focuses on an element.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Standard tooltip</h3>
<div class="padding-8">
  <div class="margin-4">
    <button type="button" class="ds-button ds-tooltip" data-position="top" title="Top">
      Show on top
    </button>
  </div>
  <div class="margin-4">
    <button type="button" class="ds-button ds-tooltip" data-position="right" title="Right">
      Show on right
    </button>
  </div>
  <div class="margin-4">
    <button type="button" class="ds-button ds-tooltip" data-position="left" title="Left">
      Show on left
    </button>
  </div>
  <div class="margin-4">
    <button type="button" class="ds-button ds-tooltip" data-position="bottom" title="Bottom">
      Show on bottom
    </button>
  </div>
</div>
<h3 class="site-preview-heading">Tooltip with utility classes</h3>
<div class="grid-row padding-8">
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button type="button" class="ds-button ds-tooltip" data-position="top" data-classes="width-full tablet:width-auto" title="Top">
      Show on top
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button type="button" class="ds-button ds-tooltip" data-position="bottom" data-classes="width-full tablet:width-auto" title="Bottom">
      Show on bottom
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button type="button" class="ds-button ds-tooltip" data-position="right" data-classes="width-full tablet:width-auto" title="Right">
      Show on right
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button type="button" class="ds-button ds-tooltip" data-position="left" data-classes="width-full tablet:width-auto" title="Left">
      Show on left
    </button>
  </div>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Standard tooltip</h3>
<div class="padding-8">
  <div class="margin-4">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="top"
      title="Top"
    >
      Show on top
    </button>
  </div>
  <div class="margin-4">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="right"
      title="Right"
    >
      Show on right
    </button>
  </div>
  <div class="margin-4">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="left"
      title="Left"
    >
      Show on left
    </button>
  </div>
  <div class="margin-4">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="bottom"
      title="Bottom"
    >
      Show on bottom
    </button>
  </div>
</div>

<h3 class="site-preview-heading">Tooltip with utility classes</h3>
<div class="grid-row padding-8">
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="top"
      data-classes="width-full tablet:width-auto"
      title="Top"
    >
      Show on top
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="bottom"
      data-classes="width-full tablet:width-auto"
      title="Bottom"
    >
      Show on bottom
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="right"
      data-classes="width-full tablet:width-auto"
      title="Right"
    >
      Show on right
    </button>
  </div>
  <div class="tablet:grid-col-3 margin-top-2 text-center">
    <button
      type="button"
      class="ds-button ds-tooltip"
      data-position="left"
      data-classes="width-full tablet:width-auto"
      title="Left"
    >
      Show on left
    </button>
  </div>
</div>
```

## Guidance

### When to use the tooltip component

- **Helpful, non-critical information.** Use tooltips to strengthen an existing message.
- **Enhance confidence.** Use tooltips to increase certainty about an interaction.
- **Brief descriptions.** Tooltips perform best with succinct helper text.
- **Lack of space.** Tooltips are useful as a last resort for space-constrained UI. Explore other options for keeping content visible without a tooltip.

### When to consider something else

- **Critical information.** Don’t hide information necessary for completing a task behind an tooltip interaction.
- **Lengthy descriptions.** Tooltips are microcopy, and should be brief. Don’t use a tooltip if you need a lot of text.
- **Redundant content.** Don’t use a tooltip when its content is repetitive or if usability is obvious.
- **Sufficient space.** If content can fit outside a tooltip, don’t use a tooltip.

### Usability guidance

- **Make tooltips discoverable.** A hidden tooltip is unusable. Use tooltips only on elements that appear interactive, like buttons or links.
- **Avoid collisions.** Be careful not introduce conflicting hover or focus events.
- **Use consistently.** If using tooltips in one context, use in all similar contexts.
- **Don’t block content.** Use the `data-position` attribute to prevent the tooltip from covering other page elements.

### Accessibility guidance

Test the tooltip component in your own project.

The design system tested the tooltip component for accessibility. You should test your implementation, too.

[Use tooltip accessibility tests](#accessibility-tests)

- **Use as `title` attribute.** Tooltips are progressive enhancements for the `title` attribute, and will display as the `title` attribute if the component doesn’t initialize.
- **Keyboard accessibility.** Tooltips make `title` attributes keyboard accessible.

### Using the tooltip component

- Any element with the class name `ds-tooltip` and a `title` attribute will become a tooltip.
- Place tooltips on elements with as few child elements as possible.
- Elements or text that show a tooltip when hovered or focused will not wrap onto a new line and will get `tabindex="0"` for keyboard interaction.
- By default, tooltips appear on the top of their related element.
- Use the `data-position` attribute to indicate the tooltip’s position in relation to the related element:
  - `data-position="top"`: On top, horizontally centered. If the `data-position` attribute is omitted, the tooltip will appear on top by default.
  - `data-position="bottom"`: Below, horizontally centred
  - `data-position="right"`: To the right, vertically centred
  - `data-position="left"`: To the left, vertically centred
- Tooltips are protected from viewport clipping. If clipping is detected, the tooltip is positioned on the opposite side as `data-position` attribute indicates. If the tooltip is still clipped, it is positioned on top of the element, with its width constrained to the width its related element. Only then does the tooltip wrap to multiple lines.
- JavaScript generated most of the tooltip’s markup. Apply [utility classes](../utilities.md) to any tooltip’s wrapping element, by including them inside a `data-classes` attribute, separated by spaces.

#### Tooltip settings

| Variable                            | Description                   |
|-------------------------------------|-------------------------------|
| ` $theme-tooltip-background-color ` | Background colour of tooltip. |
| ` $theme-tooltip-font-color `       | Text colour of tooltip.       |
| ` $theme-tooltip-font-size `        | Font size of tooltip.         |

#### Tooltip variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-tooltip";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Read a short explanation of a control. Source: PSDS-DOC-0052 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Give the trigger an independent accessible name and associate the tooltip as its description. Keep essential instructions available on touch.

| Trigger | Expected experience | Verification |
|---|---|---|
| Focus or hover the trigger | Reveal the explanation without moving focus. Pointer users can move onto the tooltip and read it. | Exercise this scenario in the host service and compare the observed result. |
| Dismiss with Escape | Hide the tooltip while focus stays on the trigger and the original action remains available. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0510](#psds-test-0510) — Screen reader announces tooltip content.
- [PSDS-TEST-0511](#psds-test-0511) — Tooltip content is read in a logical order.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0499"></a>`PSDS-TEST-0499` <a id="psds-req-0520"></a>`PSDS-REQ-0520` **Colour is not the only method used to communicate the purpose of the tooltip.** When you view the tooltip, the text, and never colour alone, convey its purpose.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0500"></a>`PSDS-TEST-0500` <a id="psds-req-0521"></a>`PSDS-REQ-0521` **Appropriate colour contrast between tooltip text and background.** When you view the tooltip and use ANDI or colour contrast analyzer to look at the hex colours, contrast between the background and text is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0501"></a>`PSDS-TEST-0501` <a id="psds-req-0522"></a>`PSDS-REQ-0522` **Appropriate colour contrast between tooltip and page background.** When you view the tooltip and use ANDI or colour contrast analyzer to look at the hex colours, contrast between the tooltip component itself and any adjacent background content is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0502"></a>`PSDS-TEST-0502` <a id="psds-req-0523"></a>`PSDS-REQ-0523` **You can hover over tooltip content.** When you move the pointer over an active tooltip, the tooltip stays open.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

- <a id="psds-test-0503"></a>`PSDS-TEST-0503` <a id="psds-req-0524"></a>`PSDS-REQ-0524` **Active tooltips can be dismissed without moving the mouse or keyboard focus away from the tooltip trigger.** When you press the `escape` key while the tooltip is active, the tooltip closes.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

- <a id="psds-test-0504"></a>`PSDS-TEST-0504` <a id="psds-req-0525"></a>`PSDS-REQ-0525` **Active tooltips stay open until they are dismissed.** Active tooltips close only when you move focus away from the tooltip trigger or press the `escape` key.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the tooltip component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0505"></a>`PSDS-TEST-0505` <a id="psds-req-0526"></a>`PSDS-REQ-0526` **Using zoom does not obstruct the tooltip or other content.** When you zoom to 200%, the tooltip content remains visible and does not overlap with other content.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0506"></a>`PSDS-TEST-0506` <a id="psds-req-0527"></a>`PSDS-REQ-0527` **Tooltip remains visible and functional when screen is magnified.** When you zoom to 200%, you can still read content in the tooltip and surrounding area easily.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the tooltip component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the tooltip.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0507"></a>`PSDS-TEST-0507` <a id="psds-req-0528"></a>`PSDS-REQ-0528` **Tooltips can be accessed with only a keyboard.** When you tab to an element that has a tooltip, the tooltip activates.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0508"></a>`PSDS-TEST-0508` <a id="psds-req-0529"></a>`PSDS-REQ-0529` **The tooltip does not trap the user or move the user around the page unwillingly.** When you open a tooltip, you can navigate in and out of the trigger component without difficulty.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0509"></a>`PSDS-TEST-0509` <a id="psds-req-0530"></a>`PSDS-REQ-0530` **Focus indicator is clearly visible around trigger element.** When you tab into an element with a tooltip, a visible focus indicator appears around that element.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the tooltip component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0510"></a>`PSDS-TEST-0510` <a id="psds-req-0531"></a>`PSDS-REQ-0531` **Screen reader announces tooltip content.** When you focus on the tooltip trigger, the screen reader announces the tooltip content.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0511"></a>`PSDS-TEST-0511` <a id="psds-req-0532"></a>`PSDS-REQ-0532` **Tooltip content is read in a logical order.** When you listen to the tooltip with a screen reader, you first hear the trigger element content, then the tooltip content, followed by the next content on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
