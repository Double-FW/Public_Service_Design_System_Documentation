# Colour

Document ID: `PSDS-DOC-0084`

The example palette below comes from the [U.S. Web Design System colour tokens](https://designsystem.digital.gov/design-tokens/color/overview/). A service can use its own brand palette. Approve each foreground, background and state in the component where people use it. A swatch has no contrast ratio on its own.

## Map the brand palette to roles

Name tokens by purpose, such as page surface, body text, link, action background, action text, focus indicator and error text. Map brand values to these roles once in the theme. For example, a pale brand colour can fill an information panel when paired with sufficiently dark text. Keep the panel heading or icon label meaningful when the fill disappears.

For each light and dark theme, record the component, state, foreground, actual adjacent background, measured ratio and outcome. Check default, hover, focus, selected, pressed and error states. Include translucent layers, gradients and images at the least favourable position where text can appear. If a pairing fails, change the role value, weight or surface and retest every component using it.

- Regular text needs at least 4.5:1 contrast. Large text (at least 18 pt regular or 14 pt bold) needs at least 3:1. Apply the criterion’s exceptions where relevant. [WCAG contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- Visual information needed to identify a control or its state, and meaningful parts of graphics, generally need at least 3:1 against adjacent colours. Check focus visibility and whether focus is obscured in the integrated page. [WCAG non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- Underline links in running text, label errors and use a check mark or another discernible cue for selection. Check that removing colour preserves the meaning.

## Support Windows contrast themes

Windows High Contrast Mode (WHCM), called *contrast themes* in Windows 11, lets people select their own colours. Keep native controls and allow the browser to apply that palette. Shadows and background fills can disappear. Give essential boundaries and focus indicators an outline or border. Use text or shapes for state and `currentColor` for single-colour SVG icons. Leave forced colour adjustment enabled by default.

```css
@media (forced-colors: active) {
  .service-action {
    color: ButtonText;
    background-color: ButtonFace;
    border: 1px solid ButtonText;
  }

  .service-action:focus-visible {
    outline: 2px solid Highlight;
    outline-offset: 2px;
  }
}
```

Use developer-tools emulation for an early check. For acceptance, enable a Windows contrast theme on a supported Windows browser. Try both a light and a dark contrast theme. Tab through links, buttons, inputs and dialogs. Trigger an error, select an option and inspect icons and chart keys. Verify that focus, selection, current location, errors and control boundaries remain identifiable. Check that text is readable on the user’s chosen surfaces and controls still work. Record the theme, browser, component, state and observed result. [CSS forced colours](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors)

## CSS properties

`background-color` and `color`

## Examples and usage

Utilities, values, and variants may be activated and deactivated in [advanced settings](#advanced-settings).

### Text colour

CSS property: `color`

- responsive
- active
- [hover](#state-variants)
- focus
- visited

#### Project theme colours Read more about project theme colours

.text-base-lightest \#f0f0f0

.text-base-lighter \#dfe1e2

.text-base-light \#a9aeb1

.text-base \#71767a

.text-base-dark \#565c65

.text-base-darker \#3d4551

.text-base-darkest \#1b1b1b

.text-ink \#1b1b1b

.text-primary-lighter \#d9e8f6

.text-primary-light \#73b3e7

.text-primary \#005ea2

.text-primary-vivid \#0050d8

.text-primary-dark \#1a4480

.text-primary-darker \#162e51

.text-secondary-lighter \#f3e1e4

.text-secondary-light \#f2938c

.text-secondary \#d83933

.text-secondary-vivid \#e41d3d

.text-secondary-dark \#b50909

.text-secondary-darker \#8b0a03

.text-accent-cool-lighter \#e1f3f8

.text-accent-cool-light \#97d4ea

.text-accent-cool \#00bde3

.text-accent-cool-dark \#28a0cb

.text-accent-cool-darker \#07648d

.text-accent-warm-lighter \#f2e4d4

.text-accent-warm-light \#ffbc78

.text-accent-warm \#fa9441

.text-accent-warm-dark \#c05600

.text-accent-warm-darker \#775540

### Greyscale palette

.text-white \#ffffff

.text-gray-5 \#f0f0f0

.text-gray-10 \#e6e6e6

.text-gray-30 \#adadad

.text-gray-50 \#757575

.text-gray-70 \#454545

.text-gray-90 \#171717

.text-black \#000000

### Basic palette

.text-red \#e52207

.text-orange \#e66f0e

.text-gold \#ffbe2e

.text-yellow \#fee685

.text-green \#538200

.text-mint \#04c585

.text-cyan \#009ec1

.text-blue \#0076d6

.text-indigo \#676cc8

.text-violet \#8168b3

.text-magenta \#d72d79

### Background colour

CSS property: background-color

- responsive
- active
- [hover](#state-variants)
- focus
- visited

### Project theme colours Read more about project theme colours

.bg-base-lightest \#f0f0f0

.bg-base-lighter \#dfe1e2

.bg-base-light \#a9aeb1

.bg-base \#71767a

.bg-base-dark \#565c65

.bg-base-darker \#3d4551

.bg-base-darkest \#1b1b1b

.bg-ink \#1b1b1b

.bg-primary-lighter \#d9e8f6

.bg-primary-light \#73b3e7

.bg-primary \#005ea2

.bg-primary-vivid \#0050d8

.bg-primary-dark \#1a4480

.bg-primary-darker \#162e51

.bg-secondary-lighter \#f3e1e4

.bg-secondary-light \#f2938c

.bg-secondary \#d83933

.bg-secondary-vivid \#e41d3d

.bg-secondary-dark \#b50909

.bg-secondary-darker \#8b0a03

.bg-accent-cool-lighter \#e1f3f8

.bg-accent-cool-light \#97d4ea

.bg-accent-cool \#00bde3

.bg-accent-cool-dark \#28a0cb

.bg-accent-cool-darker \#07648d

.bg-accent-warm-lighter \#f2e4d4

.bg-accent-warm-light \#ffbc78

.bg-accent-warm \#fa9441

.bg-accent-warm-dark \#c05600

.bg-accent-warm-darker \#775540

### Greyscale palette

.bg-white \#ffffff

.bg-gray-5 \#f0f0f0

.bg-gray-10 \#e6e6e6

.bg-gray-30 \#adadad

.bg-gray-50 \#757575

.bg-gray-70 \#454545

.bg-gray-90 \#171717

.bg-black \#000000

### Basic palette

.bg-red \#e52207

.bg-orange \#e66f0e

.bg-gold \#ffbe2e

.bg-yellow \#fee685

.bg-green \#538200

.bg-mint \#04c585

.bg-cyan \#009ec1

.bg-blue \#0076d6

.bg-indigo \#676cc8

.bg-violet \#8168b3

.bg-magenta \#d72d79

## Utility mixins

Utilities may be used in component Sass with **utility mixins**. Highlighted tokens are the design system design tokens that serve as the foundation for all design system styles. Each token is also a documentation link. Consult the Design tokens section for more information on tokens and how to use them in the design system.

| Utility     | Mixin          | Example                           |
|-------------|----------------|-----------------------------------|
| .text-color | u-text(colour) | @include u-text('primary-darker') |
| .bg-color   | u-bg(colour)   | @include u-bg('primary-darker')   |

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

Set up which breakpoints are available to the design system utilities by setting the `$theme-utility-breakpoints` variable in your the design system settings configuration.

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

Set whether a utility family outputs with responsive variants by setting the value of `$[utility_family]-settings.responsive` in your the design system settings configuration. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

      @use "service-design-system-core" with (
        $background-color-settings: (
          responsive: true
        )
      );


| Utility variable                       | Default |
|----------------------------------------|---------|
| \$background-color-settings.responsive | false   |
| \$color-settings.responsive            | false   |

### State variants

Use a state prefix separated with a `:` to target a utility in a specific state.

#### Example

.hover:bg-primary-vivid

#### Output

    .hover\:bg-primary-vivid:hover { background-color: #0052de; }

Set whether a utility outputs a specific state variant by setting the value of the `$[utility_family]-settings.[state]` variable in your the design system settings configuration. When modifying settings stored as a map, undefined map elements will keep their default values.

#### Example

    @use "service-design-system-core" with (
      $background-color-settings: (
        active: true
      )
    );


| Utility variable            | active | focus | hover | visited |
|-----------------------------|--------|-------|-------|---------|
| \$background-color-settings | false  | false | true  | false   |
| \$color-settings            | false  | false | true  | false   |

### Output control

Control whether or not to output any the design system utility family by setting the value of the `$[utility_family]-settings.output` variable in your the design system settings configuration.

A value of `true` will output the utility family and any variants. A value of `false` prevents the output of the family and any variants.

| Utility variable                   | Default |
|------------------------------------|---------|
| \$background-color-settings.output | true    |
| \$color-settings.output            | true    |

### Custom values

By default, the design system utilities output the standard values listed in the [standard output table](#examples-and-usage). Customise and refine any utility family’s specific values by editing the `$[utility_family]-manual-values` and `$[utility_family]-palettes` variables in your the design system settings configuration.

### Manual values

Specify manual values as unique `key:value` pairs using the `$[utility_family]-manual-values` map, where the `key` is the utility’s value suffix, and the `value` is what the utility will output.

#### Example

    $width-manual-values: (
      'tab': 4ch,
    );

#### Output

    .width-tab { width: 4ch; }

### Palettes

Palettes are predefined groups of values. Add palettes to the `$[utility_family]-palettes` list variable in your the design system settings configuration to add those values to the utility family.

#### Example

    $background-color-palettes: (
      'palette-color-red-medium',
      'palette-color-red-medium-vivid' // note: no trailing comma
    );

#### Output

    .bg-red-40 { background-color: #ed6b61; }
    .bg-red-50 { background-color: #d83731; }
    .bg-red-60 { background-color: #ab3a3a; }
    .bg-red-40v { background-color: #ff5c48; }
    .bg-red-50v { background-color: #e82207; }
    .bg-red-60v { background-color: #c31f0a; }

#### Global colour palettes

Any palette added to the `$global-color-palettes` list in your your the design system settings configuration will output in the background colour, text colour, border colour, and text decoration colour utilities.

#### Colour palettes

In the following table, family indicates a specific unquoted system colour family token (like `blue-warm`) as documented on the system colour tokens page.

| Palette name                               | Palette contents                                       |
|--------------------------------------------|--------------------------------------------------------|
| 'palette-color'                            | All colour tokens                                      |
| 'palette-color-default'                    | System default colour tokens                           |
| 'palette-color-theme'                      | All theme colour tokens                                |
| 'palette-color-state'                      | All state colour tokens                                |
| 'palette-color-grayscale'                  | gray-5, gray-10, gray-30, gray-50, gray-70, gray-90    |
| 'palette-color-basic'                      | All basic colours                                      |
| 'palette-color-system'                     | All grades in all system colour tokens                 |
| 'palette-color-system-family'              | All grades in the specified family                     |
| 'palette-color-system-family-light'        | Grades 5, 10, 20, 30                                   |
| 'palette-color-system-family-light-vivid'  | Grades 5v, 10v, 20v, 30v                               |
| 'palette-color-system-family-medium'       | Grades 40, 50, 60                                      |
| 'palette-color-system-family-medium-vivid' | Grades 40v, 50v, 60v                                   |
| 'palette-color-system-family-dark'         | Grades 70, 80, 90                                      |
| 'palette-color-system-family-dark-vivid'   | Grades 70v, 80v, 90v                                   |
| 'palette-color-system-family-standard'     | Grades 5, 10, 20, 30, 40, 50, 60, 70, 80, 90           |
| 'palette-color-system-family-vivid'        | Grades 5v, 10v, 20v, 30v, 40v, 50v, 60v, 70v, 80v, 90v |

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0607"></a>`PSDS-TEST-0607` Check computed foreground and background pairs in each state against the applicable contrast requirement. Verify state remains intelligible without colour.
2. <a id="psds-test-0608"></a>`PSDS-TEST-0608` Repeat the check after combining this utility with the host’s component styles and responsive rules. Record the viewport or user setting and observed result.
