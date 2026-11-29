# Flex

Document ID: `PSDS-DOC-0085`

Use flexbox to arrange items along one axis. It suits groups of actions, service summaries and content that needs to wrap as space changes. Use the [Layout grid](layout-grid.md) when items need to align across both rows and columns.

- [Choose a direction and wrap](#choose-a-direction-and-wrap) for the group.
- [Size and align the items](#size-and-align-the-items) using their content and available space.
- [Preserve reading and focus order](#preserve-reading-and-focus-order) at every width.

## Choose a direction and wrap

Start with the order in which people need to read the content or use the controls. Enable flex layout on the parent, for example with `.display-flex` or `.display-inline-flex`. Apply direction, wrapping and group alignment to that parent. Apply sizing, individual alignment and order to its direct children. See [Display](display.md) for the display utility.

A row follows the inline axis and a column follows the block axis. A row can run right to left in a right-to-left interface. Describe outcomes in terms of start and end when the layout follows the text direction.

### Flex direction

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-row` | `flex-direction: row` | Arrange related items along the inline axis, such as a group of actions that fits beside a status message. |
| `.flex-column` | `flex-direction: column` | Arrange items along the block axis, such as instructions stacked above a set of actions. |

### Flex wrap

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-wrap` | `flex-wrap: wrap` | Let items move onto another line as space runs out. Use a gap so the relationship between the rows remains clear. |
| `.flex-no-wrap` | `flex-wrap: nowrap` | Keep items on one line when they can fit or when the layout provides a tested way to reach any overflowing content. See [Overflow and scrolling](display.md#overflow-and-scrolling). |

#### Reference implementation for wrapping service actions

Paste this example into an HTML page. With enough space, the status and action list sit on the same line, with the actions at the inline end. Narrow the containing area or enlarge the text and the groups can move onto separate lines. The links remain in their source order and each reaches a heading on the page.

```html
<style>
  .application-summary,
  .application-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem 1rem;
  }

  .application-summary {
    justify-content: space-between;
  }

  .application-summary p,
  .application-actions {
    margin: 0;
  }

  .application-summary > *,
  .application-actions > li {
    min-inline-size: 0;
    overflow-wrap: anywhere;
  }

  .application-actions {
    padding: 0;
    list-style: none;
  }

  .application-actions a {
    display: inline-block;
    box-sizing: border-box;
    max-inline-size: 100%;
    padding: 0.5rem;
  }

  .application-actions a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section aria-labelledby="saved-title">
  <h2 id="saved-title">Your saved application</h2>
  <div class="application-summary">
    <p>Progress saved. You can return later.</p>
    <ul class="application-actions" role="list">
      <li><a href="#continue-application">Continue application</a></li>
      <li><a href="#application-help">Get help with your application</a></li>
    </ul>
  </div>
</section>

<h2 id="continue-application">Continue application</h2>
<p>Have your application reference ready.</p>
<h2 id="application-help">Application help</h2>
<p>Ask the service team if you need help finding your reference.</p>
```

The list retains its list elements. The example adds `role="list"` for browsers that may omit list semantics when visible markers are removed. See [List reset](list-reset.md).

## Size and align the items

Choose how items share space after accounting for their content. Long reference numbers or URLs can still make a flex item wider than the available space. Where that happens, allow the item to shrink in the appropriate axis and allow its text to wrap. In a row, `min-inline-size: 0` on the item and `overflow-wrap: anywhere` for long text can help. Verify this with real labels, translated content and enlarged text. See [CSS Flexbox automatic minimum size](https://www.w3.org/TR/css-flexbox-1/#min-size-auto).

### Flex

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-1` through `.flex-12` | `flex: <number> 1 0%`, where the number is 1 through 12 | Distribute available main-axis space using growth weights. Content constraints and minimum sizes can affect the final proportions. |
| `.flex-fill` | `flex: 1 1 0%` | Give an item an equal growth weight with other items that use `.flex-fill` or `.flex-1`. |
| `.flex-auto` | `flex: 0 1 auto` | Start at the item’s main size, based on its size or content, and allow it to shrink. It does not grow to consume spare space. |

The numbered classes set growth factors. They are different from the column counts in the [Layout grid](layout-grid.md).

### Flex align

Use `align-items` to align children across the cross axis. In a horizontal row this normally affects vertical alignment.

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-align-start` | `align-items: flex-start` | Align items to the start edge, such as the top of panels with different amounts of content. |
| `.flex-align-center` | `align-items: center` | Centre related items across the cross axis. |
| `.flex-align-end` | `align-items: flex-end` | Align items to the end edge where that shared edge helps users scan the group. |
| `.flex-align-stretch` | `align-items: stretch` | Stretch items across the line when their cross-axis size is automatic. |
| `.flex-align-baseline` | `align-items: baseline` | Line up text baselines in items that use different type sizes. |

### Flex align self

Use `align-self` to override group alignment for one item.

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-align-self-start`, `.flex-align-self-end` | `align-self: flex-start`, `flex-end` respectively | Align one item to the start or end of the cross axis. |
| `.flex-align-self-center` | `align-self: center` | Centre one item while retaining the group alignment for the others. |
| `.flex-align-self-stretch` | `align-self: stretch` | Stretch one item when its cross-axis size is automatic. |
| `.flex-align-self-baseline` | `align-self: baseline` | Align one item’s text baseline with those of other participating items. |

### Flex justify

Use `justify-content` to distribute spare space along the main axis. In a row with wrapping, it applies to each line. Use a gap or other clear grouping cue where widely spaced controls could appear unrelated.

| Example class | CSS produced | When to use it |
|---|---|---|
| `.flex-justify-start` | `justify-content: flex-start` | Group items at the start of the line. |
| `.flex-justify-center` | `justify-content: center` | Centre a group along the main axis. |
| `.flex-justify-end` | `justify-content: flex-end` | Group items at the end of the line. |
| `.flex-justify` | `justify-content: space-between` | Place the first and last items at opposing edges when spare space is available. |

#### Reference implementation for flexible panels

The application details and support panels appear side by side above 42 rem. At that width, the details panel has twice the growth weight of the support panel. At narrower widths the panels stack. The long reference can wrap, and the details panel remains first in both layouts.

```html
<style>
  .case-panels {
    container-type: inline-size;
  }

  .case-columns {
    display: flex;
    flex-direction: column;
    gap: 1rem;
  }

  .case-details,
  .case-support {
    min-inline-size: 0;
    border: 1px solid currentColor;
    padding: 0.75rem;
    overflow-wrap: anywhere;
  }

  @container (width > 42rem) {
    .case-columns {
      flex-direction: row;
      align-items: flex-start;
    }

    .case-details { flex: 2 1 0%; }
    .case-support { flex: 1 1 0%; }
  }
</style>

<div class="case-panels">
  <div class="case-columns">
    <section class="case-details" aria-labelledby="case-details-title">
      <h2 id="case-details-title">Application details</h2>
      <p>Reference: EXAMPLE-APPLICATION-REFERENCE-0123456789</p>
      <p>Your application is awaiting review.</p>
    </section>
    <section class="case-support" aria-labelledby="case-support-title">
      <h2 id="case-support-title">Support</h2>
      <p>Keep your reference ready if you contact the service team.</p>
    </section>
  </div>
</div>
```

## Preserve reading and focus order

### Order

The `order` property changes the visual arrangement of flex items. It leaves their source order in place. Set the logical reading and interaction sequence in the HTML, including when layouts change at breakpoints. Avoid using `order` or a reverse direction to put instructions after the control they explain or to change the apparent sequence of actions. See [CSS Flexbox reordering and accessibility](https://www.w3.org/TR/css-flexbox-1/#order-accessibility) and [WCAG 2.2 Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html).

| Example class | CSS produced | When to use it |
|---|---|---|
| `.order-0` through `.order-11` | `order: 0` through `order: 11` | Set the relative visual placement of items whose meaning and interaction sequence remain clear. Items with the same value follow source order. |
| `.order-first` | `order: -1` | Place a presentational item ahead of items with higher order values. |
| `.order-last` | `order: 999` | Place a presentational item after items with lower order values. |
| `.order-initial` | `order: initial` | Restore the CSS initial value of zero. |

## Utility mixins

| Class family | Example Sass mixin call |
|---|---|
| `.flex-<number>`, `.flex-fill`, `.flex-auto` | `@include u-flex('fill');` |
| `.flex-row`, `.flex-column` | `@include u-flex('row');` |
| `.flex-wrap`, `.flex-no-wrap` | `@include u-flex('wrap');` |
| `.flex-align-<value>` | `@include u-flex('align-center');` |
| `.flex-align-self-<value>` | `@include u-flex('align-self-center');` |
| `.flex-justify`, `.flex-justify-<value>` | `@include u-flex('justify');` |
| `.order-<value>` | `@include u-order('last');` |

## Advanced settings

See [shared utility configuration](../utilities.md#configure-utility-output) for output flags, breakpoints, state variants, manual values and palettes. The standalone examples use standard CSS. In a host project, check which classes and responsive variants its build generates.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$flex-settings`, `$flex-direction-settings`, `$flex-wrap-settings` | Yes | No | Off |
| `$align-items-settings`, `$align-self-settings`, `$justify-content-settings` | Yes | No | Off |
| `$order-settings` | Yes | Yes | Off |

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0609"></a>`PSDS-TEST-0609` Wrapping actions | In the first example, make the containing area narrow and enlarge text. Tab through both links. | <a id="psds-req-0552"></a>`PSDS-REQ-0552` Actions wrap without overlapping or disappearing. Tab reaches Continue before Get help, and both focus indicators remain visible. |
| <a id="psds-test-0610"></a>`PSDS-TEST-0610` Flexible panel sizes | Use the second example above and below 42 rem of container width. Repeat at 320 CSS pixels and with enlarged text. | <a id="psds-req-0553"></a>`PSDS-REQ-0553` Panels sit side by side when wide and stack when narrow. The reference wraps without clipping or forcing horizontal page scroll. |
| <a id="psds-test-0611"></a>`PSDS-TEST-0611` Reading order | Read both examples with a screen reader and then disable CSS and read their content in source order. Repeat on an integrated page if it uses `order` or a reverse direction. | <a id="psds-req-0554"></a>`PSDS-REQ-0554` The content remains meaningful. Instructions precede the controls they describe, and actions that depend on each other remain in a usable order. |
| <a id="psds-test-0612"></a>`PSDS-TEST-0612` Localisation and direction | Repeat the wrap and panel tests with longer translated text and a right-to-left page where supported. | <a id="psds-req-0555"></a>`PSDS-REQ-0555` Labels remain readable, inline start follows the writing direction, and alignment preserves the intended content relationships. |
| <a id="psds-test-0613"></a>`PSDS-TEST-0613` Alignment and focus | Test aligned actions with different label lengths at the narrowest supported width. Tab forward and backwards. | <a id="psds-req-0556"></a>`PSDS-REQ-0556` Targets remain distinct, labels are readable and no focus indicator is clipped. |
