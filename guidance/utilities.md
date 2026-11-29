# Utilities

Document ID: `PSDS-DOC-0096`

Utilities are simple HTML classes typically scoped to a single CSS property, like `border-style` or `background-color`. Utilities can be used additively to style an object from scratch or to override a style defined in component CSS.

## Introducing utilities

Utilities are simple HTML classes typically scoped to a single CSS property, like `border-style` or `background-color`. Utilities can be used additively to style an object from scratch or to override a style defined in component CSS. Utilities allow designers and developers to build and test new designs and components without abstracting their work into traditional semantic names or altering production CSS.

They also make it possible to create element-specific overrides without writing high-specificity variants into component CSS.

## Utility naming

Most the design system utilities are built to assign a single CSS property a single value. Our utilities are named `.[base]-[value]`, where `[base]` is often the name of the CSS property the utility targets and the parts of the utility name are separated by a hyphen. For example, `margin-top-2`. Our utility classes are designed to make sense at a glance to anyone familiar with standard CSS properties.

For a complete list of the utilities and their bases, see each utility’s documentation page, or [the Modules table, below](#modules).

The utility values are drawn from your project theme-settings tokens but can be extended to include additional values drawn from our palette of common units (like px, em, ch, and percentages) as well as the broader the design system system palette of colours, grid spacing, and font scale. (Each utility’s **Advanced settings** section provides more information on customization.)

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th scope="col">the design system utility</th>
<th scope="col">Sass</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<th scope="row" data-title="Utility">.bg-primary-darker</th>
<td data-title="Sass">background-color: colour('primary-darker')</td>
</tr>
<tr class="even">
<th scope="row" data-title="Utility">.bg-red-50v</th>
<td data-title="Sass">background-color: colour('red-50v')</td>
</tr>
<tr class="odd">
<th scope="row" data-title="Utility">.text-underline</th>
<td data-title="Sass">text-decoration: underline</td>
</tr>
<tr class="even">
<th scope="row" data-title="Utility">.margin-x-auto</th>
<td data-title="Sass">margin-left: auto;<br />
margin-right: auto;<br />
</td>
</tr>
<tr class="odd">
<th scope="row" data-title="Utility">.padding-bottom-1</th>
<td data-title="Sass">padding-bottom: units(1)</td>
</tr>
</tbody>
</table>

## Utilities package, modules, and settings

The design system provides a useful default set of utilities that developers can extend and modify in their project’s settings to suit their project’s needs and their development preferences.

Utilities are included by default as part of the `service-design-system` bundle package that most projects use. (Read more about packages here.)

If you unbundle your project’s packages, include utilities with the `service-design-system-utilities` package. This package includes all of the design system utilities available to the design system. Each utility is configured differently — some have responsive and state variants enabled. Each utility’s default output is documented on its documentation page.

The entire package is 198 KB uncompressed.

Include the `service-design-system-utilities` package in your project’s Sass entry point with a module forward:

    @forward "service-design-system-utilities";

### Settings

You can further customise utility output with the design system settings. Add settings from the table below to your `service-design-system-core` module initialization. For more information on configuring the design system settings, visit the settings page. Here’s an example:

    @use "service-design-system-core" with (
      $utilities-use-important: true,
      $output-these-utilities:(
        "background-color",
        "color",
        "display",
        "margin",
        "padding",
      ),
      $theme-utility-breakpoints: (
        "mobile-lg": false,
      ),
      $color-settings: (
        "hover": false,
      ),
      $color-palettes: (
        "palette-color-theme"
      ),
    );

| Name                     | Variable                            | Default                              | Type     | Description                                                                                                                                   |
|--------------------------|-------------------------------------|--------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Utilities use !important | `$utilities-use-important`          | false                                | boolean  | Output all utilities with `!important`. This can be necessary if you intend utilities to override existing styles.                            |
| Utilities uselist        | `$output-these-utilities`           | default                              | list     | Include a list of all utility modules to output. Ex: `("align-items", "border", "margin", "padding")`. `default` includes all utilities.      |
| Utility breakpoints      | `$theme-utility-breakpoints`        |                                      | map      | Set which mobile-first breakpoints are output for the utilities.                                                                              |
| Utility breakpoints      | "card"                              | false                                | boolean  | Starts at `160px`. |
| Utility breakpoints      | "card-lg"                           | false                                | boolean  | Starts at `240px`. |
| Utility breakpoints      | "mobile"                            | false                                | boolean  | Starts at `320px`. |
| Utility breakpoints      | "mobile-lg"                         | true                                 | boolean  | Starts at `480px`. |
| Utility breakpoints      | "tablet"                            | true                                 | boolean  | Starts at `640px`. |
| Utility breakpoints      | "tablet-lg"                         | false                                | boolean  | Starts at `880px`. |
| Utility breakpoints      | "desktop"                           | true                                 | boolean  | Starts at `1024px`. |
| Utility breakpoints      | "desktop-lg"                        | false                                | boolean  | Starts at `1200px`. |
| Utility breakpoints      | "widescreen"                        | false                                | boolean  | Starts at `1400px`. |
| <a id="psds-req-0032"></a>`PSDS-REQ-0032` Custom breakpoints       | `$theme-utility-breakpoints-custom` |                                      | map      | Set additional custom mobile-first breakpoints to be output for the utilities. Values must be passed in with `px` values inside a Sass map.   |
| Global colour palettes   | `$global-color-palettes`            |                                      | palettes | Any palettes added to this list will output in the following utilities: `background-color`, `border-color`, `color`, `text-decoration-color`. |
| Utility settings         | `$[utility-module]-settings`        |                                      | map      | Control the output of a \[utility-module\] and its responsive and state variants.                                                             |
| Utility settings         | "output"                            | —                                    | boolean  | Output the utility.                                                                                                                           |
| Utility settings         | "responsive"                        | —                                    | boolean  | Output the responsive variants.                                                                                                               |
| Utility settings         | "active"                            | —                                    | boolean  | Output the `active:` state variant.                                                                                                           |
| Utility settings         | "focus"                             | —                                    | boolean  | Output the `focus:` state variant.                                                                                                            |
| Utility settings         | "hover"                             | —                                    | boolean  | Output the `hover:` state variant.                                                                                                            |
| Utility settings         | "visited"                           | —                                    | boolean  | Output the `visited:` state variant.                                                                                                          |
| Utility palettes         | `$[utility-module]-palettes`        | "palette-\[utility-module\]-default" | palettes | Utilities output with the values set in the palettes list.                                                                                    |
| Utility manual values    | `$[utility-module]-manual-values`   |                                      | map      | Utilities output with the tokens and values set in the manual values map.                                                                     |
| Utility manual values    | \[token name\]                      | \[token value\]                      | map      | Add a map of manual tokens and values in the form `name: value`.                                                                              |

### Configure utility output

Use the settings map for each family to choose which classes the compiler generates. The [Display guide](utilities/display.md) and other family guides list their own defaults.

| Option | How to use it |
|---|---|
| `output` | Set to `false` to omit a utility family and its variants from the output. |
| `responsive` | Enable it for a family to generate classes for the configured mobile-first breakpoints. |
| `active`, `focus`, `hover`, `visited` | Enable only the state variants needed for the design. Check the browser’s restrictions on which properties can change in a visited-link style. |
| `$<family>-manual-values` | Add a map from class suffix to CSS value. |
| `$<family>-palettes` | List the predefined groups of values to include for that family. Keep the default palette in the list when the project still needs its default tokens. |

The following Sass configuration enables responsive display classes, adds an inset token and retains the default inset palette.

```scss
@use "service-design-system-core" with (
  $display-settings: (responsive: true),
  $top-manual-values: ("notice": 3rem),
  $top-palettes: ("palette-top-default"),
);
```

With the documented default breakpoints, the compiler emits a rule for `tablet:display-block` that applies from `640px` upwards. The example inset value produces `.top-notice { top: 3rem; }`. Use the actual package name from the host project and check the compiled selectors and values. In HTML, write a variant class as `tablet:display-block`. Escape the colon as `.tablet\:display-block` when targeting it in CSS.

### Modules

Each utility module referenced in [the settings section, above](#settings), can accept one of the utility module names outlined in the following table. The more utilities your project uses, the larger the utilities CSS will be.

The size of each module will change based on its module settings. For instance, if a module is set to output responsive classes and state variants, it will be much larger than if it includes only the base classes and no variants.

| Utility module name   | Class base     | Gzip size | Default full size |
|-----------------------|----------------|-----------|-------------------|
| add-aspect            | add-aspect-    | 0.08 KB   | 0.44 KB           |
| add-list-reset        | add-list-reset | 0.02 KB   | 0.12 KB           |
| align-items           | flex-          | 0.04 KB   | 0.24 KB           |
| align-self            | flex-          | 0.06 KB   | 0.31 KB           |
| background-color      | bg-            | 1.0 KB    | 5.4 KB            |
| border                | border-        | 4.35 KB   | 23.5 KB           |
| border-color          | border-        | 4.35 KB   | 23.5 KB           |
| border-radius         | border-        | 1.61 KB   | 8.7 KB            |
| border-style          | border-        | 0.03 KB   | 0.14 KB           |
| border-width          | border-        | 0.56 KB   | 3 KB              |
| bottom                | bottom-        | 0.18 KB   | 0.96 KB           |
| box-shadow            | shadow-        | 0.06 KB   | 0.33 KB           |
| circle                | circle-        | 0.19 KB   | 1 KB              |
| clearfix              | clearfix       | 0.02 KB   | 0.09 KB           |
| colour                | text-          | 0.37 KB   | 2 KB              |
| cursor                | cursor-        | 0.07 KB   | 0.39 KB           |
| display               | display-       | 0.28 KB   | 1.5 KB            |
| flex                  | flex-          | 0.06 KB   | 0.33 KB           |
| flex-direction        | flex-          | 0.02 KB   | 0.1 KB            |
| flex-wrap             | flex-          | 0.02 KB   | 0.1 KB            |
| float                 | float-         | 0.02 KB   | 0.1 KB            |
| font                  | font-          | 2.41 KB   | 13 KB             |
| font-family           | font-family-   | 0.37 KB   | 2 KB              |
| font-feature          | text-          | 0.03 KB   | 0.14 KB           |
| font-style            | text-          | 0.02 KB   | 0.11 KB           |
| font-weight           | text-          | 0.1 KB    | 0.54 KB           |
| height                | height-        | 0.11 KB   | 0.6 KB            |
| justify-content       | flex-          | 0.18 KB   | 0.95 KB           |
| left                  | left-          | 0.08 KB   | 0.44 KB           |
| letter-spacing        | text-ls-       | 0.05 KB   | 0.28 KB           |
| line-height           | line-height-   | 1.61 KB   | 8.7 KB            |
| margin                | margin-        | 0.8 KB    | 4.35 KB           |
| margin-horizontal     | margin-        | 4.02 KB   | 21.75 KB          |
| margin-vertical       | margin-        | 4.02 KB   | 21.75 KB          |
| max-height            | maxh-          | 0.12 KB   | 0.65 KB           |
| max-width             | maxw-          | 0.13 KB   | 0.72 KB           |
| measure               | measure-       | 0.18 KB   | 0.98 KB           |
| min-height            | minh-          | 0.13 KB   | 0.72 KB           |
| min-width             | minw-          | 0.07 KB   | 0.4 KB            |
| opacity               | opacity-       | 0.24 KB   | 1.3 KB            |
| order                 | order-         | 0.26 KB   | 1.4 KB            |
| outline               | outline-       | 0.03 KB   | 0.18 KB           |
| outline-color         | outline-       | 0.56 KB   | 3 KB              |
| overflow              | overflow-      | 0.09 KB   | 0.46 KB           |
| padding               | padding-       | 4.02 KB   | 21.75 KB          |
| pin                   | pin-           | 0.06 KB   | 0.35 KB           |
| position              | position-      | 0.04 KB   | 0.21 KB           |
| right                 | right-         | 0.09 KB   | 0.47 KB           |
| square                | square-        | 0.14 KB   | 0.73 KB           |
| text-align            | text-          | 0.03 KB   | 0.16 KB           |
| text-decoration       | underline-     | 0.06 KB   | 0.32 KB           |
| text-decoration-color | text-          | 2.33 KB   | 12.6 KB           |
| text-indent           | text-indent-   | 0.19 KB   | 1 KB              |
| text-transform        | text-          | 0.04 KB   | 0.2 KB            |
| top                   | top-           | 0.07 KB   | 0.4 KB            |
| vertical-align        | text-          | 0.06 KB   | 0.32 KB           |
| whitespace            | text-          | 0.04 KB   | 0.2 KB            |
| width                 | width-         | 0.56 KB   | 3 KB              |
| z-index               | z-             | 0.04 KB   | 0.22 KB           |

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0656"></a>`PSDS-TEST-0656` Use one utility in each intended display state and breakpoint. The computed styling is scoped as intended and reading order and keyboard access remain intact.
2. <a id="psds-test-0657"></a>`PSDS-TEST-0657` Combine the utilities with component styles and verify custom text spacing, zoom and forced colours at the page level.
