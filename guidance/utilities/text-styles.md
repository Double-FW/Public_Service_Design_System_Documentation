# Text styles

Document ID: `PSDS-DOC-0095`

Use text styles to make service content easier to read, compare and act on. Choose the HTML that conveys the meaning first. Use the utility classes to change its presentation.

- [Style instructions, labels and links](#style-instructions-labels-and-links).
- [Format numbers and line breaks](#format-numbers-and-line-breaks).
- [Look up utility values](#utility-reference).
- [Verify the result](#accessibility-tests).

## Style instructions, labels and links

Use headings for structure, labels for fields, `strong` for importance and `em` for stress emphasis. When a price, date or status changes, name the old and new values in the text. A strikethrough can reinforce the change visually.

Use the core family and tested weights from [Font size and family](font-size-and-family.md). In the Verdana-based configuration, use regular weight for running text and bold for short emphasis. Confirm that a requested weight or style is present in the font and that its fallback remains readable. Use italic and tighter letter spacing sparingly. Keep long instructions and action labels in sentence case. Check mixed-case identifiers and language-specific casing when a transformation is intentional. See [CSS text transformation](https://www.w3.org/TR/css-text-3/#text-transform-property).

Keep links in running text visibly underlined so users can identify them without relying on colour. Check text and link contrast against their actual backgrounds, including hover and focus. Keep a separate, visible focus indicator. See [WCAG 2.2 Use of Colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) and [Outline](outline.md).

### Reference implementation for application instructions

Paste the example into an HTML page. The instruction uses semantic emphasis. The help link is visibly underlined and reaches a heading on the page. Tab to it and check that the outline is distinct from the underline. Remove the styles and check that the instruction, link and destination still make sense.

```html
<style>
  .application-instructions {
    font-family: Verdana, Tahoma, system-ui, sans-serif;
    line-height: 1.5;
    overflow-wrap: anywhere;
    max-inline-size: 66ch;
  }

  .application-instructions a {
    text-decoration: underline;
    text-decoration-color: currentColor;
    text-underline-offset: 0.15em;
  }

  .application-instructions a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section class="application-instructions" aria-labelledby="instructions-title">
  <h2 id="instructions-title">Before you apply</h2>
  <p><strong>Keep your application reference ready.</strong> You can find it
    in your confirmation message.</p>
  <p><a href="#reference-help">Get help finding your reference</a></p>
  <h3 id="reference-help">Help with your reference</h3>
  <p>If you cannot find it, ask the service team before starting a new application.</p>
</section>
```

## Format numbers and line breaks

<a id="psds-req-0031"></a>`PSDS-REQ-0031` Use tabular numerals where lining up digits helps people compare values in a column. The font must support the feature or already provide suitable numeral widths. Align comparable values within the column and keep their precision and units consistent. A table’s caption and headers explain the data. Whitespace and aligned digits help sighted comparison. See [CSS numeric font variants](https://www.w3.org/TR/css-fonts-4/#font-variant-numeric-prop).

Preserve line breaks where they matter, such as a postal address, and allow long lines to wrap. Keep `nowrap` for short content that can remain visible at narrow widths. For long references or code, test wrapping or provide a usable scrolling region when preserving a line is essential. See [Display and overflow](display.md#overflow-and-scrolling).

### Reference implementation for comparable amounts

The table presents two charges and a total. Each amount includes its currency symbol and two decimal places. End alignment makes the amounts easier to compare even if the font does not use tabular numerals. The headings identify both the charge and its amount.

```html
<style>
  .charge-summary {
    border-collapse: collapse;
    inline-size: 100%;
    max-inline-size: 28rem;
    font-family: Verdana, Tahoma, system-ui, sans-serif;
  }

  .charge-summary caption {
    text-align: start;
    font-weight: 700;
    margin-block-end: 0.5rem;
  }

  .charge-summary :is(th, td) {
    padding: 0.5em;
    text-align: start;
    overflow-wrap: anywhere;
    border-block-end: 1px solid currentColor;
  }

  .charge-summary .amount {
    text-align: end;
    font-variant-numeric: tabular-nums;
  }
</style>

<table class="charge-summary" lang="en-GB">
  <caption>Application charges in pounds sterling</caption>
  <thead>
    <tr><th scope="col">Charge</th><th scope="col" class="amount">Amount</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Processing fee</th><td class="amount">£1.10</td></tr>
    <tr><th scope="row">Document delivery</th><td class="amount">£8.88</td></tr>
  </tbody>
  <tfoot>
    <tr><th scope="row">Total</th><td class="amount"><strong>£9.98</strong></td></tr>
  </tfoot>
</table>
```

Use the same grouping, decimal and currency conventions throughout a comparison. Test the actual text and font on a narrow screen. See [Table](../components/table.md) for table structure and behaviour.

## Utility reference

### Font style

| Class | CSS produced |
|---|---|
| `.text-italic` | `font-style: italic` |
| `.text-no-italic` | `font-style: normal` |

### Font weight

| Class | Reference CSS |
|---|---|
| `.text-normal` | `font-weight: normal` |
| `.text-light`, `.text-bold` | The configured light and bold weights. The reference configuration uses 300 and 700 respectively. |
| `.text-thin`, `.text-medium`, `.text-semibold`, `.text-heavy` | Configured role weights. Enable the corresponding theme weights if the build needs these classes. The reference configuration leaves these four weights unset. |

### Letterspacing

| Class | CSS produced |
|---|---|
| `.text-ls-neg-3`, `.text-ls-neg-2`, `.text-ls-neg-1` | `letter-spacing: -0.03em`, `-0.02em`, `-0.01em` respectively |
| `.text-ls-auto` | `letter-spacing: initial` |
| `.text-ls-1`, `.text-ls-2`, `.text-ls-3` | `letter-spacing: 0.025em`, `0.1em`, `0.15em` respectively |

Start with the font’s usual spacing for prose. Check critical text at the smallest intended size, with a fallback font and with user spacing overrides. Avoid tightening text to fit a fixed box.

### Tabular numerals

| Class | CSS produced in the reference implementation |
|---|---|
| `.text-tabular` | `font-feature-settings: "tnum" 1, "kern" 1` |
| `.text-no-tabular` | `font-feature-settings: "kern" 1` |

Check whether your build emits the numeral classes and whether the chosen font supports the feature. For direct CSS, `font-variant-numeric: tabular-nums` expresses the intent. The `.text-no-tabular` class omits the low-level tabular request. If a separate `font-variant-numeric` declaration still requests tabular figures, reset that declaration as appropriate.

### Text decoration

| Class | CSS produced |
|---|---|
| `.text-underline` | `text-decoration: underline` |
| `.text-strike` | `text-decoration: line-through` |
| `.text-no-strike`, `.text-no-underline` | `text-decoration: none` on the element. Decorations drawn by an ancestor can still extend over the element. |

### Text decoration colour

Use `.underline-<token>` with a visible decoration, such as `.text-underline`, to set `text-decoration-color`. A colour class does not add the underline. Check the compiled result when combining decoration shorthand and colour classes. The following values describe the reference palette and can change with the theme. See [Colour examples](example_colours.md).

| Example class | Reference token | Reference colour |
|---|---|---|
| `.underline-base-lightest` | `gray-5` | `#f0f0f0` |
| `.underline-base-lighter` | `gray-cool-10` | `#dfe1e2` |
| `.underline-base-light` | `gray-cool-30` | `#a9aeb1` |
| `.underline-base` | `gray-cool-50` | `#71767a` |
| `.underline-base-dark` | `gray-cool-60` | `#565c65` |
| `.underline-base-darker` | `gray-cool-70` | `#3d4551` |
| `.underline-base-darkest` | `gray-90` | `#1b1b1b` |
| `.underline-ink` | `gray-90` | `#1b1b1b` |
| `.underline-primary-lighter` | `blue-10` | `#d9e8f6` |
| `.underline-primary-light` | `blue-30` | `#73b3e7` |
| `.underline-primary` | `blue-60v` | `#005ea2` |
| `.underline-primary-vivid` | `blue-warm-60v` | `#0050d8` |
| `.underline-primary-dark` | `blue-warm-70v` | `#1a4480` |
| `.underline-primary-darker` | `blue-warm-80v` | `#162e51` |
| `.underline-secondary-lighter` | `red-cool-10` | `#f3e1e4` |
| `.underline-secondary-light` | `red-30` | `#f2938c` |
| `.underline-secondary` | `red-50` | `#d83933` |
| `.underline-secondary-vivid` | `red-cool-50v` | `#e41d3d` |
| `.underline-secondary-dark` | `red-60v` | `#b50909` |
| `.underline-secondary-darker` | `red-70v` | `#8b0a03` |
| `.underline-accent-cool-lighter` | `blue-cool-5v` | `#e1f3f8` |
| `.underline-accent-cool-light` | `blue-cool-20v` | `#97d4ea` |
| `.underline-accent-cool` | `cyan-30v` | `#00bde3` |
| `.underline-accent-cool-dark` | `blue-cool-40v` | `#28a0cb` |
| `.underline-accent-cool-darker` | `blue-cool-60v` | `#07648d` |
| `.underline-accent-warm-lighter` | `orange-10` | `#f2e4d4` |
| `.underline-accent-warm-light` | `orange-20v` | `#ffbc78` |
| `.underline-accent-warm` | `orange-30v` | `#fa9441` |
| `.underline-accent-warm-dark` | `orange-50v` | `#c05600` |
| `.underline-accent-warm-darker` | `orange-60` | `#775540` |

### Uppercase and lowercase

| Class | CSS produced |
|---|---|
| `.text-uppercase`, `.text-lowercase` | `text-transform: uppercase` or `lowercase` respectively |
| `.text-no-uppercase`, `.text-no-lowercase` | `text-transform: none` |

### Vertical alignment

These classes affect inline-level boxes and table cells. Use [Flex](flex.md) or [Layout grid](layout-grid.md) for alignment of blocks in a layout. Use `sub` and `sup` elements when subscript or superscript conveys meaning, such as units or formulas.

| Class suffix after `.text-` | CSS value for `vertical-align` |
|---|---|
| `baseline`, `bottom`, `middle`, `sub`, `super`, `top` | The matching CSS value |
| `tbottom`, `ttop` | `text-bottom`, `text-top` respectively |

### Whitespace formatting

| Class | CSS produced | Effect |
|---|---|---|
| `.text-wrap` | `white-space: normal` | Collapse whitespace and allow ordinary wrapping. |
| `.text-no-wrap` | `white-space: nowrap` | Collapse whitespace and prevent ordinary wrapping. |
| `.text-pre` | `white-space: pre` | Preserve spaces and line breaks without ordinary wrapping. |
| `.text-pre-line` | `white-space: pre-line` | Preserve line breaks, collapse runs of spaces and allow wrapping. |
| `.text-pre-wrap` | `white-space: pre-wrap` | Preserve spaces and line breaks and allow wrapping. |

## Utility mixins

| Class family | Example Sass call |
|---|---|
| Style and weight | `@include u-text('italic');` or `@include u-text('bold');` |
| Letter spacing and numerals | `@include u-text('ls-1');` or `@include u-text('tabular');` |
| Decoration | `@include u-text('underline');` or `@include u-text('strike');` |
| Decoration colour | `@include u-underline('primary-vivid');` |
| Case, vertical alignment and whitespace | `@include u-text('uppercase');`, `@include u-text('ttop');` or `@include u-text('pre-line');` |

## Advanced settings

See [shared utility configuration](../utilities.md#configure-utility-output) for output, breakpoints, state variants, manual values and palettes. Check the compiled result when combining decoration and colour.

| Family settings | Output by default | Responsive by default | State variants by default |
|---|---|---|---|
| `$font-weight-settings` | Yes | Yes | Off |
| `$text-decoration-settings`, `$text-decoration-color-settings` | Yes | No | Hover only |
| `$font-style-settings`, `$letter-spacing-settings`, `$font-feature-settings`, `$text-transform-settings`, `$vertical-align-settings`, `$whitespace-settings` | Yes | No | Off |

Use `$text-decoration-color-palettes` to add approved colour groups. The reference rules also include values from the global colour palettes. See [Outline colour palettes](outline.md#colour-palettes) for the shared palette naming pattern. Check the font and compiled settings before relying on optional font weights or numeric features.

## Design and governance extensions

Check meaningful character differences, script coverage and fallback behaviour at the smallest and largest supported sizes. Test the same content and task when comparing different settings. Keep typography decisions consistent with the core family in [Font size and family](font-size-and-family.md), and use [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems) for evaluating typefaces and reading in context.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0650"></a>`PSDS-TEST-0650` Meaning and hierarchy | Read the instructions with CSS disabled and inspect headings and links with a screen reader. For styled statuses or changes in the host, read the displayed text and markup. | <a id="psds-req-0583"></a>`PSDS-REQ-0583` The words and HTML preserve the intended meaning. Important states and changes are understandable without a decoration or colour difference. |
| <a id="psds-test-0651"></a>`PSDS-TEST-0651` Link and focus states | Find the link in the instructions by sight and then by keyboard. Check its default, hover, visited and focus states where applicable. | <a id="psds-req-0584"></a>`PSDS-REQ-0584` The link is visibly identifiable in running text, its text remains readable, and keyboard focus is clear. |
| <a id="psds-test-0652"></a>`PSDS-TEST-0652` Numerals and table headers | Compare the charges with the core and fallback fonts. Read each value with a screen reader and compare its charge and column headers. | <a id="psds-req-0585"></a>`PSDS-REQ-0585` Amounts are readable and comparable. Their meaning remains clear from the text and headers if the digits do not have equal widths. |
| <a id="psds-test-0653"></a>`PSDS-TEST-0653` Reflow and whitespace | Check both examples at 320 CSS pixels or equivalent zoom for horizontally written content. Use a longer label, reference and amount in the host. | <a id="psds-req-0586"></a>`PSDS-REQ-0586` Wrapping preserves content and operation. Required text is not cut off by whitespace rules. |
| <a id="psds-test-0654"></a>`PSDS-TEST-0654` Text-spacing overrides | Apply line height of 1.5 times font size, paragraph spacing of twice font size, letter spacing of 0.12 times font size and word spacing of 0.16 times font size where those properties apply to the writing system. [WCAG 2.2 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) | <a id="psds-req-0587"></a>`PSDS-REQ-0587` Text and controls remain readable and usable. Spacing changes do not hide text or targets. |
| <a id="psds-test-0655"></a>`PSDS-TEST-0655` Localised case and glyphs | Test supported languages, scripts and fallback fonts, including content whose meaning depends on case or character distinction. | <a id="psds-req-0588"></a>`PSDS-REQ-0588` Necessary distinctions, labels and digits stay readable. Any deliberate case transformation follows the intended language. |
