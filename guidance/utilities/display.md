# Display

Document ID: `PSDS-DOC-0083`

Use these utilities to control how service content is laid out, shown, scrolled and positioned.

- [Layout and visibility](#layout-and-visibility) explains display modes, hidden content and opacity.
- [Overflow and scrolling](#overflow-and-scrolling) explains clipping and keyboard access.
- [Positioning and layering](#positioning-and-layering) explains containing blocks, insets and overlap.

## Layout and visibility

Use the HTML element that represents the content or action. Set its display mode to match the layout. Changes to layout should preserve a meaningful reading and keyboard order. Use native table elements for tabular information.

### Display

| Example class | CSS produced | When to use it |
|---|---|---|
| `.display-block` | `display: block` | Give an item its own line in normal flow. |
| `.display-inline` | `display: inline` | Keep content within a line of text. |
| `.display-inline-block` | `display: inline-block` | Keep a box in line while allowing its width and height to be set. |
| `.display-flex` | `display: flex` | Lay out a block of related items with [Flex](flex.md). |
| `.display-inline-flex` | `display: inline-flex` | Lay out related children within an inline box. |
| `.display-none` | `display: none` | Remove content from the visual layout and interaction while it is unavailable. |
| `.display-table`, `.display-table-row`, `.display-table-cell` | `display: table`, `table-row`, `table-cell` respectively | Use table-like layout for boxes where that layout behaviour is required. |

When a user closes a panel with focus inside it, move focus to the control or another location that makes sense in the flow. When a breakpoint hides one version of a control, confirm the same action is available at that width.

### Opacity

Opacity affects the entire element, including its children. Use it for a deliberate visual effect and check text and control contrast against the resulting background. At zero opacity, an otherwise interactive element can still receive focus or pointer input. Use a mechanism such as `display: none` for content that should be unavailable. See [CSS Color](https://www.w3.org/TR/css-color-4/#transparency).

| Example class | CSS produced | When to use it |
|---|---|---|
| `.opacity-0` | `opacity: 0` | Make a box transparent, for example during a visual transition. Manage interaction separately. |
| `.opacity-10` through `.opacity-90` in steps of 10 | `opacity: 0.1` through `0.9` | Apply partial transparency where the resulting contrast still works. |
| `.opacity-100` | `opacity: 1` | Restore full opacity. |

## Overflow and scrolling

Let content reflow where possible. Use a bounded scrolling region where it helps users work with the content. Verify that a keyboard user can reach the region or a control inside it, scroll to the end and leave it. Add `tabindex="0"` to the region if the target browsers and its contents otherwise provide no usable keyboard route. Give a significant region a visible heading and an accessible name. See [Scrollable content can be reached with sequential focus navigation](https://www.w3.org/WAI/standards-guidelines/act/rules/0ssw9k/).

| Example class | CSS produced | When to use it |
|---|---|---|
| `.overflow-visible` | `overflow: visible` | Let overflow paint outside the box where overlapping nearby content is safe. |
| `.overflow-hidden` | `overflow: hidden` | Clip content where cutting it off is intentional. Check for clipped text, controls and focus indicators. |
| `.overflow-scroll` | `overflow: scroll` | Create a scroll container where scrolling is intentional even if current content fits. |
| `.overflow-auto` | `overflow: auto` | Allow scrolling when content exceeds the box. |
| `.overflow-x-<value>`, `.overflow-y-<value>` | `overflow-x: <value>`, `overflow-y: <value>` | Apply any of the four values above to one physical axis. |

Inspect the two computed axis values together. For example, `visible` on one axis computes to `auto` when the other axis is set to `scroll` or `auto`. See [CSS Overflow](https://www.w3.org/TR/css-overflow-3/#overflow-properties).

### Reference implementation for keyboard scrolling

The guidance panel has a limited height and contains text with no focusable children. Tab to the panel, check the focus indicator, use the arrow keys to reach the last paragraph and Tab again to reach **Continue to the next step**. The page also works with CSS disabled.

```html
<style>
  .guidance-scroll {
    max-block-size: 7rem;
    overflow: auto;
    border: 1px solid currentColor;
    padding: 0.75rem;
  }

  .guidance-scroll:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section class="guidance-scroll" tabindex="0" aria-labelledby="documents-title">
  <h2 id="documents-title">Documents to prepare</h2>
  <p>Have your application reference ready. You can find it on the confirmation
    page or in the message you received when you first applied.</p>
  <p>Check that you have a document showing your current address. You can save
    your answers and return if you need time to find it.</p>
  <p>If you cannot find a document, the next step explains what else you can
    provide.</p>
</section>

<p><a href="#next-step">Continue to the next step</a></p>
<h2 id="next-step">Other documents you can provide</h2>
<p>Check the alternatives before you submit your application.</p>
```

## Positioning and layering

Keep the source order meaningful when moving boxes visually. Test pinned, fixed and sticky elements over actual content. At narrow widths and enlarged text, make sure users can still read the page and see the control that has focus. See [WCAG 2.2 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).

### Position

| Example class | CSS produced | When to use it |
|---|---|---|
| `.position-static` | `position: static` | Use normal flow without inset offsets. |
| `.position-relative` | `position: relative` | Keep a box in flow and provide an anchor for an absolutely positioned descendant. An inset can move the box without changing its original space. |
| `.position-absolute` | `position: absolute` | Take a box out of flow and position it relative to its containing block. |
| `.position-fixed` | `position: fixed` | Take a box out of flow and keep it fixed as the page scrolls. It typically uses the viewport as its reference. Check whether an ancestor such as a transformed wrapper establishes another containing block. |
| `.position-sticky` | `position: sticky` | Keep a box in flow and let it stick to an edge while scrolling within its bounds. Choose the inset and verify which ancestor supplies the scrollport. |

For sticky positioning, use an inset such as `inset-block-start: 0` for the start of the block axis. An overflow rule on an ancestor can change where the box sticks. See [CSS Positioned Layout](https://www.w3.org/TR/css-position-3/#sticky-pos).

### Reference implementation for a sticky review heading

Scroll the **Review your application** region. Its heading stays at the top of that region while the answers move. Tab to **Change contact details** and **Change supporting documents** and verify that the heading does not cover either link. The example uses a scroll padding offset for the short heading. In an integrated page, check the offset against its actual height at zoom and in translated content.

```html
<style>
  .review-scroll {
    max-block-size: 12rem;
    overflow: auto;
    scroll-padding-block-start: 4rem;
    border: 1px solid currentColor;
  }

  .review-scroll:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }

  .review-title {
    position: sticky;
    inset-block-start: 0;
    z-index: 1;
    margin: 0;
    padding: 0.5rem;
    background: Canvas;
    color: CanvasText;
    border-block-end: 1px solid currentColor;
  }

  .review-answers {
    padding: 0.5rem 1rem;
  }

  @media (max-width: 25rem), (max-height: 25rem) {
    .review-scroll {
      max-block-size: none;
      overflow: visible;
      scroll-padding-block-start: 0;
    }

    .review-title {
      position: static;
    }
  }
</style>

<section class="review-scroll" tabindex="0" aria-labelledby="review-title">
  <h2 id="review-title" class="review-title">Review your application</h2>
  <div class="review-answers">
    <h3>Contact details</h3>
    <p>You asked to receive updates by email.</p>
    <p><a href="#edit-contact">Change contact details</a></p>
    <h3>Supporting documents</h3>
    <p>You will provide your documents at your appointment.</p>
    <p><a href="#edit-documents">Change supporting documents</a></p>
  </div>
</section>

<h2 id="edit-contact">Change contact details</h2>
<p>Choose how you would like to receive updates.</p>
<h2 id="edit-documents">Change supporting documents</h2>
<p>Choose how you would like to provide your documents.</p>
```

On a narrow or short viewport the region reflows into the page and the heading scrolls with the answers. If your implementation switches to normal page flow at some widths, verify whether the region still needs its own tab stop.

### Relative position

The physical inset classes use `top-<token>`, `right-<token>`, `bottom-<token>` and `left-<token>`. Each sets the named property, for example `.top-neg-3` produces `top: -24px` in the documented default settings. They apply according to the element’s positioning mode. Use logical CSS properties such as `inset-inline-start` when the edge should follow the writing direction.

| Token | Value | Token | Value |
|---|---|---|---|
| `auto` | `auto` | `0` | `0` |
| `neg-3` | `-24px` | `1px` | `1px` |
| `neg-205` | `-20px` | `2px` | `2px` |
| `neg-2` | `-16px` | `05` | `4px` |
| `neg-105` | `-12px` | `1` | `8px` |
| `neg-1` | `-8px` | `105` | `12px` |
| `neg-05` | `-4px` | `2` | `16px` |
| `neg-2px` | `-2px` | `205` | `20px` |
| `neg-1px` | `-1px` | `3` | `24px` |
| | | `full` | `100%` |

Pixel figures describe the documented default scale. Check the compiled CSS for the actual unit and value in your theme.

### Pin

Use pin for absolute positioning against one or more edges of a containing block. For sticky or fixed positioning, use the appropriate `position` value and set the inset independently.

| Example class | CSS produced | When to use it |
|---|---|---|
| `.pin-top`, `.pin-bottom`, `.pin-left`, `.pin-right` | `position: absolute` and the named inset set to `0` | Align an absolutely positioned box to one physical edge. |
| `.pin-x` | `position: absolute`, `left: 0`, `right: 0` | Align to both horizontal edges. |
| `.pin-y` | `position: absolute`, `top: 0`, `bottom: 0` | Align to both vertical edges. |
| `.pin-all` | `position: absolute` and all four insets set to `0` | Align to all edges of the containing block. |
| `.pin-none` | `position: static` and all four insets set to `auto` | Restore normal flow and reset the offsets. |

Combine compatible pin classes when needed, such as `.pin-top` with `.pin-x` for the top and both sides. When overriding a pin at a breakpoint, check the compiled cascade and the resulting position.

### Z-index

A `z-index` value orders boxes in the relevant stacking context. A larger value on a child cannot move it above a different stacking context that sits above its parent. Use the host design system’s layer tokens and check the result in its intended context.

| Example class | CSS produced | When to use it |
|---|---|---|
| `.z-auto` | `z-index: auto` | Reset to automatic stacking. |
| `.z-0` | `z-index: 0` | Assign an explicit zero layer and check the resulting stacking context. |
| `.z-100`, `.z-200`, `.z-300`, `.z-400`, `.z-500` | `z-index: 100`, `200`, `300`, `400`, `500` respectively | Apply a layer from the configured scale. |
| `.z-top` | `z-index: 99999` | Use the highest documented token where the project’s layer contract calls for it. |
| `.z-bottom` | `z-index: -100` | Place a layer below zero within the relevant stacking context. Check that required content remains visible. |

## Utility mixins

These examples use the design system Sass mixins. The HTML examples above include their own CSS and can be read and tried independently.

| Class family | Example mixin call |
|---|---|
| `.display-<value>` | `@include u-display('block');` |
| `.opacity-<value>` | `@include u-opacity(0);` |
| `.overflow-<value>`, `.overflow-x-<value>`, `.overflow-y-<value>` | `@include u-overflow-x('auto');` |
| `.position-<value>` | `@include u-position('relative');` |
| `.top-<token>`, `.right-<token>`, `.bottom-<token>`, `.left-<token>` | `@include u-top('05');` |
| `.pin-<value>` | `@include u-pin-x;` |

## Advanced settings

See the [shared utility configuration](../utilities.md#configure-utility-output) for Sass options, breakpoints, state variants, manual values and palettes.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$display-settings` | Yes | Yes | Off |
| `$opacity-settings`, `$overflow-settings`, `$position-settings` | Yes | No | Off |
| `$top-settings`, `$right-settings`, `$bottom-settings`, `$left-settings` | Yes | No | Off |
| `$pin-settings`, `$z-index-settings` | Yes | No | Off |

The value-based families use a default palette named `palette-<family>-default`, for example `palette-display-default`. The pin classes use the explicit set of options in the Pin table.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0602"></a>`PSDS-TEST-0602` Visibility and focus | Open and close content that contains a focusable control. Tab forward and back and check the screen-reader reading order. Repeat at a breakpoint that changes visibility. | <a id="psds-req-0547"></a>`PSDS-REQ-0547` Unavailable controls are absent from tab and reading order. If a focused control is hidden, focus moves to a meaningful visible location. |
| <a id="psds-test-0603"></a>`PSDS-TEST-0603` Keyboard scrolling | Run the documents example. Tab to the region, scroll it with the keyboard, then continue tabbing. Repeat within the host page. | <a id="psds-req-0548"></a>`PSDS-REQ-0548` All three paragraphs can be read. The focus indicator is visible and the next Tab reaches the link after the region. |
| <a id="psds-test-0604"></a>`PSDS-TEST-0604` Sticky behaviour | Scroll the review region and tab to each Change link at ordinary and enlarged text sizes, including a short or narrow viewport. | <a id="psds-req-0549"></a>`PSDS-REQ-0549` The heading sticks only when there is space for it. The focused control and its indicator remain visible. |
| <a id="psds-test-0605"></a>`PSDS-TEST-0605` Fixed elements and overlap | In the host page, use keyboard navigation with any fixed controls, banners or other layers present. Repeat at zoom with content wrapped across lines. | <a id="psds-req-0550"></a>`PSDS-REQ-0550` All controls remain reachable and visible, including when a fixed element and a sticky element overlap the same area. |
| <a id="psds-test-0606"></a>`PSDS-TEST-0606` Transparency and clipping | Inspect normal, hover, focus and unavailable states with keyboard and pointer. Repeat with enlarged text. | <a id="psds-req-0551"></a>`PSDS-REQ-0551` An invisible control never receives focus or pointer input when unavailable. Text and controls stay readable without critical content or focus indicators being clipped. |
