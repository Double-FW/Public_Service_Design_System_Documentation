# Outline

Document ID: `PSDS-DOC-0092`

Use an outline to draw attention to the edge of an element. An outline does not reserve layout space, so allow room for it around the box. Use a visible focus indicator on keyboard-operable controls and keep it distinguishable from any outline already present for status or decoration.

- [Make keyboard focus visible](#make-keyboard-focus-visible).
- [Use a persistent outline for emphasis](#use-a-persistent-outline-for-emphasis).
- [Look up outline utilities](#utility-reference).
- [Verify the result](#accessibility-tests).

## Make keyboard focus visible

Keep the browser’s focus indicator unless the design supplies a visible replacement. Apply the treatment across interactive controls and states. Check it on the actual surrounding surfaces, including tinted panels, dark themes and backgrounds changed by hover or selection. A focus indicator that the author styles should have at least 3:1 contrast against adjacent colours where the non-text contrast criterion applies. See [WCAG 2.2 Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) and [Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

An offset can separate the outline from the control’s own border. Check that the offset and the outline fit around the control at narrow widths, at zoom and near the edges of scroll containers. An ancestor that clips overflow can cut off the indicator. Check separately whether sticky or fixed page content hides the focused component itself. See [Display and overflow](display.md#overflow-and-scrolling) and [WCAG 2.2 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).

Keep a focus signal that works with forced colours. A box shadow alone is unreliable there because browsers can suppress it. Let the browser apply the user’s colours, and test the result with a supported forced-colours setting. See [CSS Forced Colours](https://www.w3.org/TR/css-color-adjust-1/#forced).

### Reference implementation for focus on two surfaces

Paste the example into an HTML page. Tab to each link. Each one receives a solid offset outline in a colour that contrasts with its panel. The links still look like links between focus changes and lead to headings on the page. In forced colours the example uses the system canvas and text colours for its surfaces and outline.

```html
<style>
  .service-focus-panel {
    padding: 1rem;
    margin-block: 0 1rem;
    background: #fff;
    color: #172942;
  }

  .service-focus-panel--dark {
    background: #172942;
    color: #fff;
  }

  .service-focus-panel a {
    display: inline-block;
    box-sizing: border-box;
    max-inline-size: 100%;
    color: inherit;
    text-decoration: underline;
    overflow-wrap: anywhere;
  }

  .service-focus-panel a:focus-visible {
    outline: 3px solid currentColor;
    outline-offset: 3px;
  }

  @media (forced-colors: active) {
    .service-focus-panel {
      background: Canvas;
      color: CanvasText;
    }

    .service-focus-panel a:focus-visible {
      outline-color: CanvasText;
    }
  }
</style>

<nav aria-label="Application actions">
  <div class="service-focus-panel">
    <a href="#continue-heading">Continue your application</a>
  </div>
  <div class="service-focus-panel service-focus-panel--dark">
    <a href="#help-heading">Get help with your application</a>
  </div>
</nav>

<h2 id="continue-heading">Continue your application</h2>
<p>Have your application reference ready.</p>
<h2 id="help-heading">Application help</h2>
<p>Check the support options if you cannot find your reference.</p>
```

## Use a persistent outline for emphasis

A persistent outline can highlight a notice or selected item. Give the state a text label or an appropriate control state so people can understand it independently of the outline. If an item is interactive, give keyboard focus its own visible treatment. In a dense layout where a permanent edge should affect the box dimensions, consider a [border](border.md).

### Reference implementation for an outlined notice

The outline marks the notice without changing its layout size. The heading communicates the status and the notice has no tab stop. The next action keeps its browser focus treatment.

```html
<style>
  .saved-application-notice {
    outline: 1px solid currentColor;
    padding: 1rem;
    margin: 0.25rem 0.25rem 1rem;
    overflow-wrap: anywhere;
  }
</style>

<section class="saved-application-notice" aria-labelledby="saved-notice-title">
  <h2 id="saved-notice-title">Application saved</h2>
  <p>You can return to the form later using your reference number.</p>
</section>

<p><a href="#save-help-heading">Find your reference number</a></p>
<h2 id="save-help-heading">Your reference number</h2>
<p>Look for it in your confirmation message.</p>
```

## Utility reference

### Outline

The width classes generate the `outline` shorthand with a solid style. The shorthand can reset an earlier colour declaration, so verify the resulting style when combining width and colour classes. The order of class names in the HTML does not set CSS precedence. Set `outline-offset` in the component’s focus styles when it needs an offset.

| Class | Reference CSS | Use |
|---|---|---|
| `.outline-0` | `outline: 0 solid` | Clear an outline where a separate, visible focus indicator still works for any interactive element. |
| `.outline-1px` | `outline: 1px solid` | Apply a thin line for emphasis or where it forms part of a tested focus treatment. |
| `.outline-2px` | `outline: 2px solid` | Apply a wider line, for example for a focus treatment. Test it in its actual context. |
| `.outline-05` | `outline: 4px solid` on the reference spacing scale | Apply a more prominent line where the surrounding layout has room. Check the compiled unit and value in the host theme. |

### Outline colour

Colour classes change only `outline-color`. Set a visible outline style and width where the colour is intended to be seen. Choose the colour against the surface where the line is drawn. See [Colour examples](example_colours.md).

| Class | Reference CSS | Use |
|---|---|---|
| `.outline-black` | `outline-color: #000` | For a light surface where the actual contrast is sufficient. |
| `.outline-white` | `outline-color: #fff` | For a dark surface where the actual contrast is sufficient. |
| `.outline-transparent` | `outline-color: transparent` | For deliberate visual treatment where no information depends on that line. Supply a visible focus treatment for interactive elements. |

## Utility mixins

| Class family | Example Sass call |
|---|---|
| `.outline-<width>` | `@include u-outline('05');` |
| `.outline-<colour-token>` | `@include u-outline-color('gold-30v');` |

## Advanced settings

See [shared utility configuration](../utilities.md#configure-utility-output) for output flags, responsive prefixes, state variants and manual values. Keep the focus style in component CSS or explicitly configure the focus variant your build needs.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$outline-settings` | Yes | No | Off |
| `$outline-color-settings` | Yes | No | Off |

The width family uses `$outline-palettes` with `palette-outline-default`. The colour family uses `$outline-color-palettes` with `palette-outline-color-default` and also includes values from the global colour palettes. Keep the default entries if the project still needs its existing classes.

### Colour palettes

The available colour groups include `palette-color-default`, `palette-color-theme`, `palette-color-state`, `palette-color-basic`, `palette-color-grayscale`, `palette-color-system` and `palette-color`. A family palette is named `palette-color-system-<family>`. Add a suffix such as `-light`, `-medium`, `-dark`, `-standard` or `-vivid` to select a subset. The light, medium and dark groups also have vivid versions. For example, `palette-color-system-red-medium` provides the medium red grades. Inspect the compiled class and test its contrast in context.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0641"></a>`PSDS-TEST-0641` Visible keyboard focus | Tab and Shift+Tab through controls on light and dark surfaces. Repeat with each control hovered or selected where applicable. | <a id="psds-req-0578"></a>`PSDS-REQ-0578` The focused control has a clear indicator for as long as it holds keyboard focus. Status and selection cues remain distinguishable. |
| <a id="psds-test-0642"></a>`PSDS-TEST-0642` Contrast | Measure a custom focus outline against the actual colours adjacent to it in each supported theme, including the surface inside any offset. | <a id="psds-req-0579"></a>`PSDS-REQ-0579` The focus indicator is discernible and meets the applicable 3:1 non-text contrast requirement. |
| <a id="psds-test-0643"></a>`PSDS-TEST-0643` Forced colours | Repeat keyboard navigation with forced colours enabled on a supported browser and operating system. Include a page that uses shadows for elevation or decoration. | <a id="psds-req-0580"></a>`PSDS-REQ-0580` The control with keyboard focus can still be identified through its outline or another visible treatment. |
| <a id="psds-test-0644"></a>`PSDS-TEST-0644` Clipping and overlap | Tab through a narrow layout and at zoom. Check scroll containers, edge controls and sticky or fixed layers. | <a id="psds-req-0581"></a>`PSDS-REQ-0581` The focused component stays reachable and is not completely hidden by author-created content. Its focus indicator remains visible. |
| <a id="psds-test-0645"></a>`PSDS-TEST-0645` Persistent emphasis | Read the outlined notice with CSS disabled and with a screen reader. Check keyboard navigation past it. | <a id="psds-req-0582"></a>`PSDS-REQ-0582` The heading communicates the status. The notice adds no tab stop and the next action keeps a visible focus indicator. |
