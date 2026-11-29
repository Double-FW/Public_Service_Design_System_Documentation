# Layout grid

Document ID: `PSDS-DOC-0089`

Use the 12-column layout grid to align sections of a public service page. The grid utilities use flexbox. Start with a single column and introduce more columns where each section has enough room for its content and controls.

- [Plan the source order and page structure](#how-it-works).
- [Choose column widths and breakpoints](#responsive-classes).
- [Apply offsets and gutters](#offsetting-columns).
- [Check the resulting layout](#accessibility-tests).

## How it works

Put the content in the order users need to read or act on it. Keep instructions before the controls they explain. A change of breakpoint can change how many columns are visible in a row while preserving that sequence. Use headings and landmarks to convey structure. Grid classes apply layout and carry no semantic meaning. See [WCAG 2.2 Meaningful Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html).

### Containers, rows and columns

| Class | Effect | When to use it |
|---|---|---|
| `.grid-container` | Centres content, adds site padding and caps its width at the configured container token. | Align a page section with the rest of the service. |
| `.grid-container-<breakpoint>` | Uses a named maximum width, such as `.grid-container-tablet-lg`. | Give one section a different measure. The suffix sets a width limit, so it is independent of any breakpoint prefix. |
| `.grid-row` | Creates a wrapping flex row. | Group the direct children that form the columns. |
| `.grid-col-1` through `.grid-col-12` | Set a nominal width of 1 to 12 twelfths of the row. | Use a deliberate proportion, such as `.grid-col-8` for primary content and `.grid-col-4` for a companion panel. |

The documented default container cap is the `desktop` token, equivalent to 1024 px on the default scale. A full-width section can use a row without a capped container. Provide its own inline padding so content and focus indicators have room at the page edges.

## Responsive classes

Apply an unprefixed class for the smallest layout. Use a prefix like `tablet:` to apply a different class from the named breakpoint upwards. In the documented default configuration, `tablet:` starts at 640 CSS pixels. A column with just `tablet:grid-col-4` is full width below that breakpoint. If it also has `grid-col-6`, it takes half the row below the breakpoint and a third from the breakpoint upwards.

Check that the host build generates the prefix you chose. Test near the breakpoint with real content, enlarged text and translated labels. Where the columns become cramped, keep them stacked longer or choose a wider span. See [responsive variants](#responsive-variants).

### Reference implementation for a review page

The application details come first, with help second. Below 640 CSS pixels, the two sections stack. At wider widths, the details take eight grid units and help takes four. The CSS implements those class names within this example, so the example can be pasted into an HTML page without importing a stylesheet. The two links lead to headings on the same page.

```html
<style>
  .application-review {
    box-sizing: border-box;
    max-inline-size: 64rem;
    margin-inline: auto;
    padding-inline: 1rem;
    overflow-wrap: anywhere;
  }

  .application-review .grid-row {
    display: flex;
    flex-wrap: wrap;
    row-gap: 1rem;
    margin-inline: -0.5rem;
  }

  .application-review .grid-col-12 {
    box-sizing: border-box;
    flex: 0 0 auto;
    inline-size: 100%;
    min-inline-size: 0;
    padding-inline: 0.5rem;
  }

  .review-panel {
    padding: 0.75rem;
    border: 1px solid currentColor;
  }

  .application-review a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }

  @media (min-width: 640px) {
    .application-review .tablet\:grid-col-8 {
      inline-size: calc(100% * 8 / 12);
    }

    .application-review .tablet\:grid-col-4 {
      inline-size: calc(100% * 4 / 12);
    }
  }
</style>

<main class="application-review">
  <h1>Review your application</h1>
  <div class="grid-row">
    <section class="grid-col-12 tablet:grid-col-8" aria-labelledby="details-title">
      <div class="review-panel">
        <h2 id="details-title">Application details</h2>
        <p>Check your contact details before sending the application.</p>
        <p><a href="#contact-details">Review contact details</a></p>
      </div>
    </section>
    <section class="grid-col-12 tablet:grid-col-4" aria-labelledby="help-title">
      <div class="review-panel">
        <h2 id="help-title">Application help</h2>
        <p>You can get help if you are unsure what to provide.</p>
        <p><a href="#help-options">Find help options</a></p>
      </div>
    </section>
  </div>

  <h2 id="contact-details">Contact details</h2>
  <p>Check the email address you want to use for updates.</p>
  <h2 id="help-options">Help options</h2>
  <p>Have your application reference ready when you ask for help.</p>
</main>
```

## Auto layout columns

| Class | Effect | When to use it |
|---|---|---|
| `.grid-col-auto` | Sizes itself to its content where space is available and can shrink. | Reserve space for short supporting content, such as a status label. |
| `.grid-col` or `.grid-col-fill` | Shares the space available to fill columns. | Let related items consume the available row width. Several fill columns can share it equally when their content fits. |

A long unbroken value can make a column overflow even when its nominal width is small. Let the item shrink when appropriate and wrap the text, rather than hiding a reference number or truncating an action. See [Flex](flex.md#size-and-align-the-items).

### Reference implementation for a status row

At wider widths, the label takes the space it needs and the explanation fills the rest. The minimum basis on the explanation lets it wrap onto its own line when space is tight. This example uses plain CSS to demonstrate the auto and fill pattern with a minimum suitable for its content. It also preserves the group’s reading order when it wraps.

```html
<style>
  .application-status {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    gap: 0.5rem 1rem;
    overflow-wrap: anywhere;
  }

  .status-label {
    flex: 0 1 auto;
    min-inline-size: 0;
  }

  .status-explanation {
    flex: 1 1 18rem;
    min-inline-size: 0;
    margin: 0;
  }
</style>

<section aria-labelledby="application-status-title">
  <h2 id="application-status-title">Application status</h2>
  <div class="application-status">
    <strong class="status-label">Awaiting documents</strong>
    <p class="status-explanation">
      You can add your supporting documents after you receive your reference.
    </p>
  </div>
</section>
```

## Offsetting columns

Use `.grid-offset-1` through `.grid-offset-12` to add a left margin of 1 to 12 twelfths of the row in the base implementation. For example, `tablet:grid-col-8 tablet:grid-offset-4` leaves four grid units before an eight-unit column from the tablet breakpoint in a left-to-right layout. Applying the offset only at the breakpoint leaves the full width available to a stacked column on narrow layouts. Use `.grid-offset-none`, or its responsive equivalent, to reset the margin.

Check whether a physical left offset makes sense in right-to-left layouts. If the intent is to leave space at the start of the line, use a logical inline-start margin or a verified direction-aware implementation. Use offsets for alignment and keep the content in its logical sequence.

## Column wrapping

A numbered column normally moves onto a new line when its span plus any offset and preceding columns exceed the available 12 units. For example, an eight-unit column followed by a six-unit column cannot share the same line at their nominal widths. When starting a new line is intentional, use a separate row or an explicit full-width column so the grouping is predictable.

## Gutters

Use gutters to separate columns without changing their intended proportions. In the reference grid implementation the gutter adds inline padding to the columns and compensating negative margins to the row. Keep enough padding on the parent for those margins. Check for horizontal overflow and clipped focus indicators when nesting rows or increasing gutters. For separation between wrapped rows, set block-axis spacing separately.

| Class | Effect |
|---|---|
| `.grid-gap` | Uses the configured responsive gutter. The documented defaults are 2 spacing units below `desktop` and 4 from `desktop` upwards. |
| `.grid-gap-sm`, `.grid-gap-md`, `.grid-gap-lg` | Use the configured small, medium or large gutter. |
| `.grid-gap-0` | Removes the gutter. |
| `.grid-gap-2px`, `.grid-gap-05`, `.grid-gap-1` through `.grid-gap-6` | Use the named spacing token as the gutter. |

Check the compiled gutter sizes before comparing variants. The large named gutter is configurable independently of the desktop value of `.grid-gap`.

## Theme settings

| Setting | Purpose |
|---|---|
| `$theme-grid-container-max-width` | Sets the default container cap. |
| `$theme-site-margins-mobile-width`, `$theme-site-margins-width`, `$theme-site-margins-breakpoint` | Set the inline container padding at narrow and wide widths and the point at which it changes. The documented defaults are 2 spacing units, 4 spacing units and `desktop`. |
| `$theme-column-gap-mobile`, `$theme-column-gap-desktop` | Set the narrow and wide values of the responsive `.grid-gap`. |
| `$theme-column-gap-sm`, `$theme-column-gap-md`, `$theme-column-gap-lg` | Set the three named gutter values. The reference implementation defaults to 2 px, 2 spacing units and 3 spacing units respectively. |

## Utility mixins

| Class family | Example Sass call | Accepted values |
|---|---|---|
| `.grid-container`, `.grid-container-<breakpoint>` | `@include grid-container;` or `@include grid-container('tablet');` | `card`, `card-lg`, `mobile`, `mobile-lg`, `tablet`, `tablet-lg`, `desktop`, `desktop-lg`, `widescreen` |
| `.grid-row` | `@include grid-row;` | No argument |
| `.grid-col`, `.grid-col-<width>` | `@include grid-col;` or `@include grid-col(6);` | `auto`, `fill`, `1`–`12` |
| `.grid-gap`, `.grid-gap-<size>` | `@include grid-gap;` or `@include grid-gap('lg');` | `sm`, `md`, `lg`, `0`, `2px`, `05`, `1`–`6` |
| `.grid-offset-<width>` | `@include grid-offset(4);` | `none`, `1`–`12` |

## Advanced settings

### Responsive variants

See [shared utility configuration](../utilities.md#configure-utility-output) for the breakpoint settings and how to write prefixed selectors. Confirm which grid variants the host emits before depending on a prefixed class.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0629"></a>`PSDS-TEST-0629` Breakpoints and reflow | Check the review page just below and at 640 CSS pixels, then at 320 CSS pixels or equivalent zoom for horizontally written content. Repeat with longer translated labels. [WCAG 2.2 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | <a id="psds-req-0569"></a>`PSDS-REQ-0569` The sections stack below the breakpoint and appear side by side from it upwards. Text and controls remain available without horizontal page scrolling. |
| <a id="psds-test-0630"></a>`PSDS-TEST-0630` Reading and focus order | Read the stacked and side-by-side layouts with a screen reader. Tab forward and backwards through the review links. [WCAG 2.2 Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) | <a id="psds-req-0570"></a>`PSDS-REQ-0570` Application details and their link precede application help and its link. Each link reaches its heading and focus stays visible. |
| <a id="psds-test-0631"></a>`PSDS-TEST-0631` Sizing to content | Narrow the status row, enlarge text and replace the explanation with a longer one. | <a id="psds-req-0571"></a>`PSDS-REQ-0571` The explanation takes the remaining space where it fits and wraps below the label when needed. Text stays readable. |
| <a id="psds-test-0632"></a>`PSDS-TEST-0632` Gutters and offsets | In the host layout, test its largest gutter and any nested rows, then inspect any offset at narrow widths. Repeat in right-to-left content where supported. | <a id="psds-req-0572"></a>`PSDS-REQ-0572` Columns remain within the page. Gutters preserve separation and focus visibility, and offsets leave space at the intended edge. |
