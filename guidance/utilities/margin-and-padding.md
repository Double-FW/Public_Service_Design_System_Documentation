# Margin and padding

Document ID: `PSDS-DOC-0091`

Use spacing to show which content and controls belong together. Margin creates space outside a box. Padding creates space between its contents and border. A container’s gap creates space between its children.

- [Choose spacing that supports the task](#choose-spacing-that-supports-the-task).
- [Run the form and action examples](#examples-and-usage).
- [Look up classes and values](#utility-reference).
- [Verify the result](#accessibility-tests).

## Choose spacing that supports the task

Place a label, hint, field and error close enough to read as a group. Leave more space between separate questions than within each question. Decide which element owns that spacing so the boundary does not change accidentally when two components meet.

| Need | Use | Check |
|---|---|---|
| Separate neighbouring blocks, such as two questions. | A margin on one edge, or a gap on a parent that lays out the blocks. | The gap remains predictable when headings, errors or other optional content appear. |
| Inset text inside a panel. | Padding on the panel. | At narrow widths and zoom, the text retains enough room to wrap and the panel fits its container. |
| Enlarge the clickable area of a control. | Padding or a minimum dimension on the interactive element itself. | Measure the actual pointer target. A margin outside a control does not enlarge it. |
| Keep related actions separate when they wrap. | A gap on a wrapping flex container. | The controls retain a consistent separation on each line. |
| Centre a box with a maximum width. | Automatic inline margins when the box has spare available width. | The box still fits when its text or its containing area changes. |

Adjoining vertical margins in normal block flow can collapse, so two margins do not necessarily add together. Use a gap on a [flex](flex.md) container for explicit sibling spacing, or use a single margin rule for the boundary. Do not use a spacing rule to force a different reading sequence. See [CSS collapsing margins](https://www.w3.org/TR/CSS22/box.html#collapsing-margins).

The utility suffixes `left` and `right` refer to physical edges. Use logical properties such as `margin-inline-start`, `padding-inline` and `margin-block-end` when spacing should follow the writing direction. Verify placement with right-to-left content where the service supports it. See [CSS logical margins and padding](https://www.w3.org/TR/css-logical-1/#box).

Use a negative margin only for a deliberate layout effect, such as compensating for column padding in a known gutter pattern. Check for overlap, clipped focus and content extending beyond the viewport. Padding takes non-negative values. See [Layout grid gutters](layout-grid.md#gutters).

## Examples and usage

### Reference implementation for grouped form fields

Padding insets the fields from the border. A larger margin separates the two questions. The spacing within each question keeps the label, hint and control together. Paste the example into an HTML page, enlarge the text and narrow the viewport. Each field remains available and its label still identifies it.

```html
<style>
  .contact-panel {
    box-sizing: border-box;
    max-inline-size: 36rem;
    padding: 1rem;
    border: 1px solid currentColor;
    overflow-wrap: anywhere;
  }

  .contact-panel .contact-field + .contact-field {
    margin-block-start: 1.5rem;
  }

  .contact-field label {
    display: block;
    font-weight: 700;
    margin-block-end: 0.25rem;
  }

  .contact-field p {
    margin-block: 0 0.5rem;
  }

  .contact-field input {
    box-sizing: border-box;
    inline-size: 100%;
    padding: 0.5em;
    font: inherit;
  }

  .contact-field input:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section class="contact-panel" aria-labelledby="contact-title">
  <h2 id="contact-title">Contact details</h2>
  <div class="contact-field">
    <label for="contact-email">Email address</label>
    <p id="email-hint">We will send updates about your application here.</p>
    <input id="contact-email" name="email" type="email"
           autocomplete="email" aria-describedby="email-hint">
  </div>
  <div class="contact-field">
    <label for="contact-telephone">Telephone number (optional)</label>
    <p id="telephone-hint">We will call only if we need to check a detail.</p>
    <input id="contact-telephone" name="telephone" type="tel"
           autocomplete="tel" aria-describedby="telephone-hint">
  </div>
</section>
```

### Reference implementation for wrapping actions

The links have padding on their interactive boxes. The flex gap keeps the boxes apart even when they wrap. Both links go to headings in the example. At narrow widths or with longer labels, check that each link remains easy to select and its focus indicator is visible.

```html
<style>
  .saved-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
  }

  .saved-actions a {
    display: inline-flex;
    align-items: center;
    box-sizing: border-box;
    min-block-size: 2.75rem;
    min-inline-size: 0;
    max-inline-size: 100%;
    padding-block: 0.5em;
    padding-inline: 0.75em;
    border: 1px solid currentColor;
    overflow-wrap: anywhere;
  }

  .saved-actions a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section aria-labelledby="saved-title">
  <h2 id="saved-title">Your application is saved</h2>
  <div class="saved-actions">
    <a href="#continue-title">Continue your application</a>
    <a href="#support-title">Get help with your reference</a>
  </div>
</section>

<h2 id="continue-title">Continue your application</h2>
<p>Have your documents ready before you continue.</p>
<h2 id="support-title">Help with your reference</h2>
<p>You can find your reference in your confirmation message.</p>
```

## Utility reference

Combine the family, optional side modifier and token. For example, `.margin-bottom-2` sets the physical bottom margin, and `.padding-x-2` sets physical left and right padding.

| Sides | Example margin class | Example padding class |
|---|---|---|
| All sides | `.margin-2` | `.padding-2` |
| Top | `.margin-top-2` | `.padding-top-2` |
| Right | `.margin-right-2` | `.padding-right-2` |
| Bottom | `.margin-bottom-2` | `.padding-bottom-2` |
| Left | `.margin-left-2` | `.padding-left-2` |
| Left and right | `.margin-x-2` | `.padding-x-2` |
| Top and bottom | `.margin-y-2` | `.padding-y-2` |

| Token | Reference size | Token | Reference size |
|---|---:|---|---:|
| `0` | 0 | `1px` | 1 px |
| `2px` | 2 px | `05` | 4 px |
| `1` | 8 px | `105` | 12 px |
| `2` | 16 px | `205` | 20 px |
| `3` | 24 px | `4` | 32 px |
| `5` | 40 px | `6` | 48 px |
| `7` | 56 px | `8` | 64 px |
| `9` | 72 px | `10` | 80 px |
| `15` | 120 px | | |

The reference sizes express the default scale in pixels. Check the compiled value and unit in your theme.

### Margin

A `neg-` prefix on a non-zero length sets the corresponding negative value. For example, `.margin-left-neg-05` sets a 4 px negative left margin on the reference scale. The reference margin palettes provide negative lengths for all sides and for the side and axis modifiers. Their horizontal and vertical palettes also include `auto`. Use `.margin-x-auto` to centre a box horizontally where the layout gives it extra inline space. In a flex layout, an automatic margin can absorb available space on its side. The effect depends on the layout.

The reference margin palettes include the font-relative tokens `05em`, `1em`, `105em` and `2em`. The horizontal palette also includes `card`, `card-lg` and `mobile`. Confirm which values your build generates before using a class.

### Padding

Use the zero or positive values from the table. To adjust a target, apply the class to the interactive element. When spacing a group of controls, check the separation between targets after wrapping and at zoom. See [WCAG 2.2 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) for the target-size and spacing rules and their exceptions.

## Utility mixins

| Class family | Example Sass mixin call |
|---|---|
| `.margin-<token>`, `.margin-<side>-<token>` | `@include u-margin(2);` or `@include u-margin-x('auto');` |
| `.padding-<token>`, `.padding-<side>-<token>` | `@include u-padding(1);` or `@include u-padding-y('05');` |

The side modifier applies to the physical edges listed above. Use the project’s approved spacing values when applying logical properties directly in CSS.

## Advanced settings

### Responsive variants

See [shared utility configuration](../utilities.md#configure-utility-output) for breakpoint prefixes, state variants, manual values and palettes. A class such as `tablet:padding-y-2` applies the vertical padding from the configured tablet breakpoint upwards. Verify where spacing changes with the longest expected content.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$margin-settings` | Yes | Yes | Off |
| `$padding-settings` | Yes | Yes | Off |

Use `$margin-palettes`, `$margin-horizontal-palettes` and `$margin-vertical-palettes` for the corresponding margin families. Their defaults are `palette-margin-default`, `palette-margin-horizontal-default` and `palette-margin-vertical-default`. The padding family uses `$padding-palettes` and `palette-padding-default`. Add project values with `$margin-manual-values` or `$padding-manual-values`. Keep each palette’s default entry where existing classes still depend on it.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0636"></a>`PSDS-TEST-0636` Grouping and relationships | Read the first example in order, then navigate to each input with a screen reader. Add a longer hint in the host form. | <a id="psds-req-0573"></a>`PSDS-REQ-0573` The visible spacing keeps each hint with its label and input. The label and hint are programmatically associated with the intended field. |
| <a id="psds-test-0637"></a>`PSDS-TEST-0637` Reflow and enlargement | Run both examples at 320 CSS pixels or equivalent zoom for horizontally written content. Separately enlarge text to 200%. Repeat with longer labels. [WCAG 2.2 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) and [Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | <a id="psds-req-0574"></a>`PSDS-REQ-0574` Text and controls fit without overlap or lost functionality, and ordinary content needs no horizontal page scroll. |
| <a id="psds-test-0638"></a>`PSDS-TEST-0638` Text-spacing overrides | Apply line height of 1.5 times the font size, paragraph spacing of 2 times the font size, letter spacing of 0.12 times the font size and word spacing of 0.16 times the font size where those properties apply to the writing system. [WCAG 2.2 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) | <a id="psds-req-0575"></a>`PSDS-REQ-0575` Text and controls can grow. All content and functions remain available. |
| <a id="psds-test-0639"></a>`PSDS-TEST-0639` Focus and touch targets | Tab through the fields and links. At the narrowest width, inspect each target’s clickable dimensions and separation and use both links. | <a id="psds-req-0576"></a>`PSDS-REQ-0576` Focus is visible and unclipped. The links remain independently operable and each reaches the intended heading. |
| <a id="psds-test-0640"></a>`PSDS-TEST-0640` Direction and overlap | Test directional spacing in a right-to-left layout where supported. At every relevant breakpoint, check any negative-margin placement with enlarged text. | <a id="psds-req-0577"></a>`PSDS-REQ-0577` Space follows the intended edge. Content, focus indicators and adjacent controls remain visible and usable. |
