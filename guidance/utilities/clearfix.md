# Clearfix

Document ID: `PSDS-DOC-0082`

Contain floated content within its parent.

## Examples and usage

Utilities, values, and variants may be activated and deactivated in [advanced settings](#advanced-settings).

### Clearfix

Contain floats when a parent needs its background or border to enclose floated content. For an existing float-based layout, the clearfix rule below adds a clearing box after the children. Where the host supports it, `display: flow-root` on the parent also establishes a formatting context that contains its floats. See [CSS Display](https://www.w3.org/TR/css-display-3/#valdef-display-flow-root).

#### Reference implementation

Paste this example into an HTML page. The border encloses the floated label, and the paragraph after the box starts below it. Temporarily remove the `clearfix` class to see the border collapse around the floated child.

```html
<style>
  .status-box { border: 1px solid currentColor; padding: 0.5rem; }
  .status-label { float: inline-start; padding: 0.5rem; }
  .clearfix::after { clear: both; content: ""; display: block; }
</style>

<div class="status-box clearfix">
  <strong class="status-label">Application saved</strong>
</div>
<p>You can return to the form later.</p>
```

## Default output

| Utility   | Output                                                |
|-----------|-------------------------------------------------------|
| .clearfix | ::after { clear: both; content: ""; display: block; } |

## Utility mixins

Utilities may be used in component Sass with **utility mixins**. Highlighted tokens are the design system design tokens that serve as the foundation for all design system styles. Each token is also a documentation link. Consult the Design tokens section for more information on tokens and how to use them in the design system.

| Utility  | Mixin    | Example           |
|----------|----------|-------------------|
| .clearfix | clearfix | @include clearfix |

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


| Utility variable               | Default |
|--------------------------------|---------|
| \$clearfix-settings.responsive | false   |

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


| Utility variable    | active | focus | hover | visited |
|---------------------|--------|-------|-------|---------|
| \$clearfix-settings | false  | false | false | false   |

### Output control

Control whether or not to output a utility family by setting the value of the `$[utility_family]-settings.output` variable in your design system settings.

A value of `true` will output the utility family and any variants. A value of `false` prevents the output of the family and any variants.

| Utility variable           | Default |
|----------------------------|---------|
| \$clearfix-settings.output | true    |

### Custom values

This utility does not support custom values.

## Accessibility tests

1. <a id="psds-test-0599"></a>`PSDS-TEST-0599` Inspect the example with and without the clearfix class. With the class applied, the parent border encloses the floated label and the following paragraph starts below it.
2. <a id="psds-test-0600"></a>`PSDS-TEST-0600` At a narrow width and with enlarged text, check that the label remains visible and the following paragraph is readable.
3. <a id="psds-test-0601"></a>`PSDS-TEST-0601` Read the example with a screen reader. The status precedes the instruction and the clearing box contributes no content.
