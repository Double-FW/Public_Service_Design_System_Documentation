# Float

Document ID: `PSDS-DOC-0086`

Allow surrounding content to wrap around an item.

## CSS properties

float

## Examples and usage

Utilities, values, and variants may be activated and deactivated in [advanced settings](#advanced-settings).

### Float

Use a float when prose should wrap beside a small piece of supporting content. Keep the floated content in the reading order where it makes sense. For columns of equally important content, use [Flex](flex.md) or the [Layout grid](layout-grid.md).

| Example class | CSS | Result |
| --- | --- | --- |
| `.float-left` | `float: left` | Following text wraps to the right of the item. |
| `.float-right` | `float: right` | Following text wraps to the left of the item. |
| `.float-none` | `float: none` | The item stays in normal flow. |

#### Reference implementation

Paste this example into an HTML page. At container widths above 32 rem, the estimate sits beside the paragraph. At narrower widths, it stays above the paragraph. The text box gives the float a visible boundary without an image.

```html
<style>
  .application-note {
    container-type: inline-size;
    display: flow-root;
  }

  .application-note strong {
    display: block;
    box-sizing: border-box;
    max-inline-size: 100%;
    border: 1px solid currentColor;
    padding: 0.5rem;
    overflow-wrap: anywhere;
  }

  @container (width > 32rem) {
    .application-note strong {
      float: inline-start;
      inline-size: 10rem;
      margin-inline-end: 1rem;
      margin-block-end: 0.5rem;
    }
  }
</style>

<section class="application-note" aria-labelledby="application-note-title">
  <h2 id="application-note-title">Before you apply</h2>
  <strong>Allow 10 minutes</strong>
  <p>Have your application reference ready. You can save your answers and
    return later if you need to check any details.</p>
</section>
```

The example uses the logical value `inline-start`, which follows the writing direction. Use physical left or right only when that position is intentional in each supported language.

## Utility mixins

Utilities may be used in component Sass with **utility mixins**. Highlighted tokens are the design system design tokens that serve as the foundation for all design system styles. Each token is also a documentation link. Consult the Design tokens section for more information on tokens and how to use them in the design system.

| Utility        | Mixin            | Example                  |
|----------------|------------------|--------------------------|
| .float-`value` | u-float(`value`) | @include u-float('left') |

### Using utility mixins

- Use single-quoted strings in utility mixins. Do not quote numbers or px values, with the exception of half (`05`) values like `'05'`, `'105'`, and `'205'` which should be treated as strings.
- String tokens for half values (`05`) and negative values (like `neg-1`)may also be written with their unquoted number token equivalent: `0.5`, `1.5`, `2.5`, `2.5`, `-1`, `-1.5`, etc
- If multiple utilities share the same prefix (ex: `.text-` or `.flex-`) or a single utility accepts multiple kinds of values (ex: `.border` accepts both border weight and border colour), their shared mixin can accept multiple comma-separated values: `u-text('primary-darkest', 'no-underline', 'bold')` or `u-border-top(2px, 'accent-warm')`.
- Output any utility mixin as `!important` by appending `!important` to the mixin’s argument list: `u-bg('red-warm-50v', !important)`.

## Advanced settings

### Responsive variants

Add a responsive breakpoint prefix separated with a `:` to target a utility at a responsive breakpoint and higher, following a mobile-first methodology.

#### Example

.tablet:padding-y-2

#### Output

    @media screen and (min-width: 640px) {
      .tablet\:padding-y-2 {
        padding-top: 1rem;
        padding-bottom: 1rem;
      }
    }

Set up which breakpoints are available to the design system utilities by setting the `$theme-utility-breakpoints` variable in your design system settings.

| Breakpoint name | Width  | Default |
|-----------------|--------|---------|
| card            | 160px  | false   |
| card-lg         | 240px  | false   |
| mobile          | 320px  | false   |
| mobile-lg       | 480px  | true    |
| tablet          | 640px  | true    |
| tablet-lg       | 880px  | false   |
| desktop         | 1024px | true    |
| desktop-lg      | 1200px | false   |
| widescreen      | 1400px | false   |

Set whether a utility family outputs with responsive variants by setting the value of `$[utility_family]-settings.responsive` in your design system settings. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

      @use "service-design-system-core" with (
        $background-color-settings: (
          responsive: true
        )
      );


| Utility variable            | Default |
|-----------------------------|---------|
| \$float-settings.responsive | false   |

### State variants

Use a state prefix separated with a `:` to target a utility in a specific state.

#### Example

.hover:bg-primary-vivid

#### Output

    .hover\:bg-primary-vivid:hover { background-color: #0052de; }

Set whether a utility outputs a specific state variant by setting the value of the `$[utility_family]-settings.[state]` variable in your design system settings. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

    @use "service-design-system-core" with (
      $background-color-settings: (
        active: true
      )
    );


| Utility variable | active | focus | hover | visited |
|------------------|--------|-------|-------|---------|
| \$float-settings | false  | false | false | false   |

### Output control

Control whether or not to output a utility family by setting the value of the `$[utility_family]-settings.output` variable in your design system settings.

A value of `true` will output the utility family and any variants. A value of `false` prevents the output of the family and any variants.

| Utility variable        | Default |
|-------------------------|---------|
| \$float-settings.output | true    |

### Custom values

By default, the design system utilities output the standard values listed in the [standard output table](#examples-and-usage). Customise and refine any utility family’s specific values by editing the `$[utility_family]-manual-values` and `$[utility_family]-palettes` variables in your design system settings.

### Manual values

Specify manual values as unique `key:value` pairs using the `$[utility_family]-manual-values` map, where the `key` is the utility’s value suffix, and the `value` is what the utility will output.

#### Example

    $width-manual-values: (
      'tab': 4ch,
    );

#### Output

    .width-tab { width: 4ch; }

### Palettes

Palettes are predefined groups of values. Add palettes to the `$[utility_family]-palettes` list variable in your design system settings to add those values to the utility family.

There are no custom palettes associated with this utility.

## Accessibility tests

1. <a id="psds-test-0614"></a>`PSDS-TEST-0614` Render the example at a container width above and below 32 rem. The estimate sits beside the paragraph at the wider width and above it at the narrower width.
2. <a id="psds-test-0615"></a>`PSDS-TEST-0615` Switch the writing direction to right-to-left and enlarge text. The estimate moves to the inline start edge at the wider width, and the text remains readable without clipping.
3. <a id="psds-test-0616"></a>`PSDS-TEST-0616` Read the example using a screen reader. The heading, estimate and paragraph follow the same order as the markup.
