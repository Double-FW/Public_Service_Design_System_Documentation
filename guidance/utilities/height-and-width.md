# Height and width

Document ID: `PSDS-DOC-0088`

Set dimensions where they help users read, operate or recognise something. Let ordinary service content grow with its text, and set limits where they improve layout without cutting off information.

- [Size content that needs to reflow](#size-content-that-needs-to-reflow).
- [Use fixed sizes and aspect ratios](#use-fixed-sizes-and-aspect-ratios).
- [Look up dimensions and tokens](#dimension-reference).
- [Check the result](#accessibility-tests).

## Size content that needs to reflow

Let paragraphs, labels, errors and controls grow in the block direction. Use a maximum inline size to limit the measure where the layout is wide, and let the box shrink to fit its container where the layout is narrow. For text measure, see [Paragraph styles](paragraph-styles.md). For layout across columns, see [Flex](flex.md) and [Layout grid](layout-grid.md).

Use a minimum size when a control or box needs room to work. Check that the minimum still fits at the narrowest supported width. A fixed minimum width can defeat a responsive layout. Where a flex item needs to shrink, use `min-inline-size: 0` if its content can safely wrap. In ordinary horizontal writing this is equivalent to a zero minimum width. Choose a logical property when the same sizing decision should follow the writing mode.

If a region genuinely needs a maximum height, ensure users can reach and scroll its contents and see the focused control. Let the whole page scroll where that gives users a simpler way to reach the content. See [Display and overflow](display.md#overflow-and-scrolling).

A percentage size uses its containing block as a reference. In particular, a percentage height may behave like `auto` if the containing block has no definite height. The existing `viewport` height token uses `100vh`. Test it with mobile browser bars and on-screen keyboards present. A flexible minimum block size is often a better fit for a full-page service layout than an exact viewport height. Where the host uses `svh` or `dvh`, check the available space as browser controls open and close. See [CSS viewport-percentage lengths](https://www.w3.org/TR/css-values-4/#viewport-relative-lengths).

### Reference implementation for a growing service notice

The notice fills the space available to it up to a maximum of 36 rem. There is no fixed height. Long instructions and reference numbers can wrap, and the link can grow beyond its minimum height when text is enlarged. The link reaches a heading on the page.

```html
<style>
  .service-notice {
    box-sizing: border-box;
    inline-size: 100%;
    max-inline-size: 36rem;
    padding: 1rem;
    border: 1px solid currentColor;
    overflow-wrap: anywhere;
  }

  .service-notice a {
    display: inline-block;
    box-sizing: border-box;
    max-inline-size: 100%;
    min-block-size: 2.75rem;
    padding: 0.5em 0.75em;
  }

  .service-notice a:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<section class="service-notice" aria-labelledby="notice-title">
  <h2 id="notice-title">Your application is saved</h2>
  <p>Keep this reference if you need help:
    EXAMPLE-APPLICATION-0123456789.</p>
  <p>You can continue from the step you last completed.</p>
  <p><a href="#next-step">Continue your application</a></p>
</section>

<h2 id="next-step">Next step</h2>
<p>Check which documents you need before continuing.</p>
```

## Use fixed sizes and aspect ratios

Use exact dimensions for content with predictable bounds, such as a short decorative mark. Size the control that contains an icon separately from the icon itself. Keep text, states and actions available when the decorative shape is removed or when the text grows.

### Aspect ratio

A ratio expresses width divided by height. Keep at least one dimension automatic if you expect a preferred aspect ratio to determine the other. For media, decide whether to show the whole item or crop it. Check the edges of the actual media for lost information, especially when the source contains meaningful detail. The existing `.add-aspect-*` utilities can clip the box and crop images. Keep text and controls outside that framing. See [CSS preferred aspect ratios](https://www.w3.org/TR/css-sizing-4/#aspect-ratio).

| Example class | Ratio | Use |
|---|---|---|
| `.add-aspect-9x16` | `9 / 16` | Portrait media. |
| `.add-aspect-1x1` | `1 / 1` | Square media. |
| `.add-aspect-4x3` | `4 / 3` | A standard landscape frame. |
| `.add-aspect-16x9` | `16 / 9` | A wide media frame. |
| `.add-aspect-2x1` | `2 / 1` | A wider frame such as a banner illustration. |

### Circle and square

| Class family | CSS effect | Use |
|---|---|---|
| `.circle-<size>` | Set equal width and height, with `border-radius: 50%`. | A circular decoration or a wrapper for a mark that fits within its bounds. |
| `.square-<size>` | Set equal width and height. | A square decoration or reserved slot for a graphic. |

### Reference implementation for a ratio frame and status marker

The framed decoration scales with the width of the card and maintains a 16:9 ratio. The circular marker grows with the heading text. The appointment status is in text outside both shapes. Removing the decoration or disabling CSS leaves the appointment status available.

```html
<style>
  .appointment-card {
    box-sizing: border-box;
    max-inline-size: 24rem;
    padding: 1rem;
    border: 1px solid currentColor;
  }

  .appointment-decoration {
    box-sizing: border-box;
    inline-size: 100%;
    aspect-ratio: 16 / 9;
    border: 1px solid currentColor;
    background: repeating-linear-gradient(
      135deg, transparent 0 1rem, currentColor 1rem calc(1rem + 1px)
    );
  }

  .appointment-marker {
    display: inline-block;
    box-sizing: border-box;
    inline-size: 0.75em;
    block-size: 0.75em;
    border: 2px solid currentColor;
    border-radius: 50%;
    margin-inline-end: 0.25em;
  }
</style>

<section class="appointment-card" aria-labelledby="appointment-title">
  <div class="appointment-decoration" aria-hidden="true"></div>
  <h2 id="appointment-title">
    <span class="appointment-marker" aria-hidden="true"></span>
    Appointment confirmed
  </h2>
  <p>Bring your application reference to the appointment.</p>
</section>
```

## Dimension reference

The dimension classes generate physical CSS properties. The tables show the documented default values. Check the compiled CSS for the exact unit and value in the host theme.

| Class family | CSS property | Example |
|---|---|---|
| `.height-<size>` | `height` | `.height-auto` allows automatic height. |
| `.width-<size>` | `width` | `.width-full` sets the width to `100%`. |
| `.maxh-<size>` | `max-height` | `.maxh-viewport` sets an upper bound of `100vh`. |
| `.maxw-<size>` | `max-width` | `.maxw-tablet` caps the box at the tablet size token. |
| `.minh-<size>` | `min-height` | `.minh-0` removes the lower bound from an earlier minimum. |
| `.minw-<size>` | `min-width` | `.minw-0` permits a flex child to shrink below its automatic minimum width. |

### Shared length tokens

| Suffix | Default size | Suffix | Default size |
|---|---:|---|---:|
| `1px` | 1 px | `2px` | 2 px |
| `05` | 4 px | `1` | 8 px |
| `105` | 12 px | `2` | 16 px |
| `205` | 20 px | `3` | 24 px |
| `4` | 32 px | `5` | 40 px |
| `6` | 48 px | `7` | 56 px |
| `8` | 64 px | `9` | 72 px |
| `10` | 80 px | `15` | 120 px |
| `card` | 160 px | `card-lg` | 240 px |
| `mobile` | 320 px | `mobile-lg` | 480 px |
| `tablet` | 640 px | `tablet-lg` | 880 px |
| `desktop` | 1024 px | `desktop-lg` | 1200 px |
| `widescreen` | 1400 px | | |

### Tokens by family

Here, **spacing scale** means the suffixes from `05` to `15` in the shared table. **Named sizes** means the inclusive sequence from the first to the last name listed in the row, in the order shown in that table.

| Class prefix | Shared tokens | Other suffixes and values |
|---|---|---|
| `.height-` | `1px`, `2px`, spacing scale, named sizes `card` through `mobile` | `0` = `0`, `auto` = `auto`, `full` = `100%`, `viewport` = `100vh` |
| `.width-` | `1px`, `2px`, spacing scale, all named sizes | `0` = `0`, `auto` = `auto`, `full` = `100%` |
| `.maxh-` | Spacing scale, named sizes `card` through `tablet-lg` | `none` = `none`, `viewport` = `100vh` |
| `.maxw-` | Spacing scale, all named sizes | `none` = `none`, `full` = `100%` |
| `.minh-` | `1px`, `2px`, spacing scale, named sizes `card` through `tablet-lg` | `0` = `0`, `full` = `100%`, `viewport` = `100vh` |
| `.minw-` | Spacing scale | `0` = `0` |
| `.circle-`, `.square-` | `2px`, spacing scale, named sizes `card` through `mobile` | |

Use `.maxw-none` or `.maxh-none` to clear an upper bound. For minimum dimensions, use an explicit, supported value such as `0` or use CSS `auto` to return to automatic minimum sizing. The minimum dimensions do not accept `none`.

## Utility mixins

| Class family | Example Sass call |
|---|---|
| `.height-<size>`, `.width-<size>` | `@include u-height('card');` or `@include u-width('auto');` |
| `.maxh-<size>`, `.maxw-<size>` | `@include u-maxh('viewport');` or `@include u-maxw('card-lg');` |
| `.minh-<size>`, `.minw-<size>` | `@include u-minh('viewport');` or `@include u-minw(0);` |
| `.add-aspect-<ratio>` | `@include add-aspect('16x9');` |
| `.circle-<size>`, `.square-<size>` | `@include u-circle('05');` or `@include u-square('05');` |

## Advanced settings

See [shared utility configuration](../utilities.md#configure-utility-output) for enabling variants, adding values and selecting palettes. Use the original CSS family names in settings, such as `max-width`, where the class prefix is abbreviated.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$width-settings` | Yes | Yes | Off |
| `$height-settings`, `$max-height-settings`, `$max-width-settings`, `$min-height-settings`, `$min-width-settings` | Yes | No | Off |
| `$add-aspect-settings`, `$circle-settings`, `$square-settings` | Yes | No | Off |

Dimension and shape families that use spacing values have palettes named `palette-<family>-default`, such as `palette-max-width-default`. Shared groups include `palette-units`, `palette-units-system`, `palette-units-system-breakpoints`, and the `ch`, `em` and percentage groups. Check the host build before relying on added tokens. The aspect utility has its own ratio settings.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0624"></a>`PSDS-TEST-0624` Reflow | Run the notice at 320 CSS pixels wide for horizontal writing, or at an equivalent zoom. Include a long reference and translated link label. [WCAG 2.2 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | <a id="psds-req-0564"></a>`PSDS-REQ-0564` Ordinary text and controls wrap without loss or horizontal page scrolling. |
| <a id="psds-test-0625"></a>`PSDS-TEST-0625` Enlarged text | Enlarge text to 200%. Check the heading, instructions and link. [WCAG 2.2 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | <a id="psds-req-0565"></a>`PSDS-REQ-0565` The notice and link grow as needed. Text and focus indicators stay visible, and the link still works. |
| <a id="psds-test-0626"></a>`PSDS-TEST-0626` Overflow and viewport sizing | Check host regions that use bounded or viewport-relative heights. Tab through the contents and open mobile browser controls and the on-screen keyboard where applicable. | <a id="psds-req-0566"></a>`PSDS-REQ-0566` Users can reach, read and operate all content, including the last control. Keyboard focus does not get clipped. |
| <a id="psds-test-0627"></a>`PSDS-TEST-0627` Ratio and cropping | Resize the appointment card and inspect the shape. Repeat in the host with the actual media and at narrow widths. | <a id="psds-req-0567"></a>`PSDS-REQ-0567` The decorative frame preserves its intended proportions. Cropping meaningful media does not remove information users need. |
| <a id="psds-test-0628"></a>`PSDS-TEST-0628` Status without decoration | Read the appointment card with a screen reader and inspect it without styling or with forced colours where supported. | <a id="psds-req-0568"></a>`PSDS-REQ-0568` The appointment status is still available as text. The decorations add no spoken content. |
