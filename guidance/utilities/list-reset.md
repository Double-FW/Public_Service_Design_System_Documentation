# List reset

Document ID: `PSDS-DOC-0090`

Remove default list styling while retaining list semantics.

## Examples and usage

Utilities, values, and variants may be activated and deactivated in [advanced settings](#advanced-settings).

### List reset

Remove default markers and indentation when a design provides another clear visual grouping. Keep the list and list item elements so the relationship between the items is available to assistive technology. Keep visible numbering where the order matters.

#### Reference implementation

Paste this example into an HTML page. The CSS removes the bullets and indentation. The links still form a list, and the keyboard focus order follows the document order. The example uses `role="list"` to preserve list exposure in browsers that may suppress it when markers are removed.

```html
<style>
  .add-list-reset {
    list-style: none;
    margin-block: 0;
    padding-inline-start: 0;
  }

  .add-list-reset li + li {
    margin-block-start: 0.5rem;
  }
</style>

<section aria-labelledby="help-links-title">
  <h2 id="help-links-title">Help with your application</h2>
  <ul class="add-list-reset" role="list">
    <li><a href="#eligibility">Check eligibility</a></li>
    <li><a href="#documents">Get your documents ready</a></li>
  </ul>
</section>

<h2 id="eligibility">Eligibility</h2>
<p>Check whether you can apply before starting the form.</p>
<h2 id="documents">Documents</h2>
<p>Have your application reference ready.</p>
```

## Utility mixins

Utilities may be used in component Sass with **utility mixins**. Highlighted tokens are the design system design tokens that serve as the foundation for all design system styles. Each token is also a documentation link. Consult the Design tokens section for more information on tokens and how to use them in the design system.

| Utility         | Mixin          | Example                 |
|-----------------|----------------|-------------------------|
| .add-list-reset | add-list-reset | @include add-list-reset |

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


| Utility variable                     | Default |
|--------------------------------------|---------|
| \$add-list-reset-settings.responsive | false   |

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


| Utility variable          | active | focus | hover | visited |
|---------------------------|--------|-------|-------|---------|
| \$add-list-reset-settings | false  | false | false | false   |

### Output control

Control whether or not to output a utility family by setting the value of the `$[utility_family]-settings.output` variable in your design system settings.

A value of `true` will output the utility family and any variants. A value of `false` prevents the output of the family and any variants.

| Utility variable                 | Default |
|----------------------------------|---------|
| \$add-list-reset-settings.output | true    |

### Custom values

This utility does not support custom values.

## Accessibility tests

1. <a id="psds-test-0633"></a>`PSDS-TEST-0633` With CSS enabled, verify that the markers and indentation are removed and that the links still look like a group.
2. <a id="psds-test-0634"></a>`PSDS-TEST-0634` With a screen reader, verify that the list and both items are available, including in Safari with VoiceOver if that pairing is supported.
3. <a id="psds-test-0635"></a>`PSDS-TEST-0635` Tab through both links and activate them. Each link reaches its matching heading and keyboard focus remains visible.
