# Font size and family

Document ID: `PSDS-DOC-0087`

Use Verdana by default or choose a tested brand typeface for public-service body text, headings and interface labels. Choose size, weight and spacing for the task and check them in the actual service. A readable label, a long set of instructions and an application reference can need different treatments.

- [Choose the family and fallback](#choose-the-family-and-fallback).
- [Set size and hierarchy](#set-size-and-hierarchy).
- [Configure utility tokens](#advanced-settings).
- [Verify the result](#accessibility-tests).

## Choose the family and fallback

Start with who will read the content, which languages and scripts the service supports, what users need to read or compare, and the devices and conditions in which they will do it. Compare the proposed family with Verdana on those tasks. Candidates include Segoe UI, Calibri, Aptos and a Google Fonts family such as Noto Sans with coverage for the required scripts. Availability, licence and suitability vary by platform and language. Evaluate whether it reads clearly at the intended sizes, whether its tone suits the service and whether it renders reliably. Assess those three questions separately.

### Font family

Use the role tokens for service content so the family can be configured consistently. Use the type tokens where the distinction between sans serif, serif and monospace is part of the example or requirement.

| Role | Family-only class | Font choice |
|---|---|---|
| Body text and instructions | `.font-family-body` | Approved service family if configured, then Verdana, then the system’s generic sans-serif. |
| Headings | `.font-family-heading` | The same core stack. Establish hierarchy with size, weight, spacing and semantic heading levels. |
| Controls, labels and errors | `.font-family-ui` | The same core stack. Check recognisable characters, legible labels and wrapping inside controls. |
| Code and command examples | `.font-family-code` | The configured monospace stack where it helps users distinguish characters or read code. |
| Alternate editorial treatment | `.font-family-alt` | The approved alternate family for the relevant content. Apply the same coverage and readability checks. |

The family-only classes also accept the type tokens `sans`, `serif` and `mono`. In this guide the `sans` type carries the core service stack. The other roles can retain the families appropriate to their purpose.

Use `Verdana, sans-serif` by default. For example, a service that selects Segoe UI uses `"Segoe UI", Verdana, sans-serif`. The final CSS generic family selects the browser’s configured sans-serif. The browser will use an available family that can render the text, and different characters can use different fonts. Compare the actual fallback with the chosen primary at the same intended size. Check differences in visible letter height, width and weight that can change wrapping or emphasis. Use a tested language-specific stack where the core stack lacks suitable coverage or shaping. Set the document language, mark passages where the language changes and specify the appropriate direction for right-to-left content. See [CSS font-family matching](https://www.w3.org/TR/css-fonts-4/#font-family-prop).

For a web font, keep text available while loading and test with the font request blocked. Respect browser font and spacing overrides. The example needs no font download. If the host plans to distribute font files, check its licence before packaging them.

## Set size and hierarchy

Use an effective size of at least **16 CSS pixels** as the starting point for most running text, in line with the [Typography guide](../components/typography.md#font-size). Use the repository’s body-text tokens 5–8 as the usual range, and check the rendered result with the chosen face and fallback. Smaller sizes can work for short secondary material, provided users can read it and enlarge it. Keep essential instructions, error messages and action labels at a comfortable reading size.

Set text sizes using relative units such as `rem`, and leave browser and user resizing available. Use semantic headings and labels for hierarchy. Keep heading text wrapping, use a unitless line height of at least 1.5 for extended prose, and let fields, buttons and text containers grow with their content. For long reading passages, aim for around 66 characters per line as a starting point and judge the actual result using service content and the supported scripts. The [Paragraph styles guide](paragraph-styles.md) covers measure, alignment and line height.

### Font size and family

| Utility family | CSS effect | Example |
|---|---|---|
| `.font-<role>-<size>` | Set the family for a role and its resolved font size. | `.font-body-sm` for body text using the configured `sm` size. |
| `.font-<type>-<size>` | Set a type-based family and its resolved font size. | `.font-sans-md` for a deliberate use of the core sans-serif type at `md`. |
| `.font-family-<role>` or `.font-family-<type>` | Set the family while retaining the inherited or independently defined size. | `.font-family-ui` to apply the core interface family. |

The existing role tokens are `alt`, `body`, `code`, `heading` and `ui`. The type tokens are `mono`, `sans` and `serif`. All eight families use the theme size suffixes `3xs`, `2xs`, `xs`, `sm`, `md`, `lg`, `xl`, `2xl` and `3xl`. Each combination remains available according to the configured palette. The rendered sizes can change with family metrics and theme settings. Use the compiled values from the deployed configuration when documenting a service’s actual type scale.

### Reference implementation for a service form

Paste this example into an HTML page. The heading, instructions, label and field use the same family stack. The label stays distinct through weight and placement. Enlarge the text or disable the primary font and then Verdana to check that the explanation and field remain usable.

```html
<style>
  .reference-entry {
    --font-core: var(--service-font-stack, Verdana, sans-serif);
    box-sizing: border-box;
    max-inline-size: 66ch;
    font-family: var(--font-core);
    font-size: 1rem;
    line-height: 1.5;
    text-align: start;
    overflow-wrap: anywhere;
  }

  .reference-entry h1 {
    font-size: 1.5rem;
    line-height: 1.3;
    margin-block: 0 0.75em;
  }

  .reference-entry p {
    margin-block: 0 1em;
  }

  .reference-entry label {
    display: block;
    font-weight: 700;
    margin-block-end: 0.25em;
  }

  .reference-entry input {
    box-sizing: border-box;
    inline-size: 100%;
    padding: 0.5em;
    font: inherit;
  }

  .reference-entry input:focus-visible {
    outline: 2px solid currentColor;
    outline-offset: 2px;
  }
</style>

<main class="reference-entry" lang="en-GB">
  <h1>Find your application</h1>
  <p>Use the reference from your confirmation message.</p>
  <label for="application-reference">Application reference</label>
  <p id="reference-hint">For example, IL1O0-298.</p>
  <input id="application-reference" name="application-reference"
         type="text" aria-describedby="reference-hint">
</main>
```

The sample reference deliberately combines potentially confusable letters and digits. Use actual service data formats when checking character recognition. A width of `66ch` caps the measure using the font’s zero glyph as a unit. Judge the resulting line length with actual prose.

## Utility mixins

| Utility | Example Sass call |
|---|---|
| `.font-<family>-<size>` | `@include u-font('body', 'sm');` |
| `.font-family-<family>` | `@include u-font-family('ui');` |

## Advanced settings

Set the core type once in the host’s typography configuration. Map the body, heading and UI roles to the core sans-serif type. The example uses the default Verdana configuration. When adopting a brand family, configure the host’s supported family token and set its fallback stack to Verdana and sans-serif. For a Sass build exposing these settings, the equivalent configuration is shown below. Use the actual package name in the host and confirm the emitted family stack and size values.

```scss
@use "service-design-system-core" with (
  $theme-font-type-sans: "verdana",
  $theme-font-sans-custom-stack: (sans-serif,),
  $theme-font-role-body: "sans",
  $theme-font-role-heading: "sans",
  $theme-font-role-ui: "sans",
);
```

See [shared utility configuration](../utilities.md#configure-utility-output) for breakpoints, state variants, manual values and palettes. Ship readable sizes at every supported width, including when a responsive font class is absent.

| Family settings | Output by default | Responsive by default | Active, focus, hover and visited by default |
|---|---|---|---|
| `$font-settings` | Yes | Yes | Off |
| `$font-family-settings` | Yes | No | Off |

### Font size and family palettes

| Palette | Tokens included |
|---|---|
| `palette-font-default` | Default combined family and theme-size tokens. |
| `palette-font-family-default` | Default family-only tokens. |
| `palette-font` | All font tokens across families. |
| `palette-font-system` or `palette-font-system-<family>` | All system sizes across type-based families or within the selected type, respectively. |
| `palette-font-system-<family>-<size>` | A system size for the selected family, using `micro` or `1`–`20`. |
| `palette-font-system-<family>-small` | `micro` and `1`–`3` for that family. |
| `palette-font-system-<family>-medium` | `4`–`8` for that family. |
| `palette-font-system-<family>-large` | `9`–`14` for that family. |
| `palette-font-system-<family>-larger` | `15`–`20` for that family. |
| `palette-font-theme`, `palette-font-theme-roles`, `palette-font-theme-types` | Theme sizes across all families, across role-based families, or across type-based families respectively. |
| `palette-font-theme-<family>` or `palette-font-theme-<family>-<size>` | All nine theme sizes for the selected family, or one named theme size. |

## Evaluate typography in context

Use [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md#4-choosing-and-evaluating-a-typeface) when reviewing glyph design, fallback coverage or a change of family. Compare the candidates with the same content, task and conditions. Test character recognition separately from reading a complete page so you can tell whether a problem comes from the glyphs or from the layout.

For critical strings, compare `I`, `l`, `1`, `O` and `0`, punctuation, diacritics and any easily confused pairs in the supported scripts. Read complete instructions and complete a representative service task. Record errors, comprehension, task completion and reported reading effort. Record preference separately when the service is assessing tone or brand fit. Include people from the intended audience and readers of the supported scripts.

## Accessibility tests

| Check | Procedure | Expected result |
|---|---|---|
| <a id="psds-test-0617"></a>`PSDS-TEST-0617` Hierarchy and labels | Inspect headings, body text, labels and errors at default size. Use a screen reader to find headings and read a form field with its hint. | <a id="psds-req-0557"></a>`PSDS-REQ-0557` Heading levels reflect the content hierarchy. The label and hint are associated with their field and remain visually distinguishable. |
| <a id="psds-test-0618"></a>`PSDS-TEST-0618` Fallback and script coverage | Test the approved primary, block or disable it to exercise Verdana, then disable both to exercise the generic fallback. Inspect the rendered font, then test real names, currencies, translated instructions and right-to-left text where supported. Test the weights used in the service. | <a id="psds-req-0558"></a>`PSDS-REQ-0558` Text remains readable. Required characters render, joining and direction work, and labels and controls still fit. |
| <a id="psds-test-0619"></a>`PSDS-TEST-0619` Character distinction | Ask representative readers to copy a reference or interpret a value using the smallest intended size and both the core and fallback families. | <a id="psds-req-0559"></a>`PSDS-REQ-0559` Record systematic misread characters and where users hesitate. Review the family, size or reference format if confusion affects the task. |
| <a id="psds-test-0620"></a>`PSDS-TEST-0620` Resize text | Enlarge text to 200% on a representative page. Read the instructions and use the controls. [WCAG 2.2 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | <a id="psds-req-0560"></a>`PSDS-REQ-0560` Text remains readable and functionality is available without clipping or overlap. |
| <a id="psds-test-0621"></a>`PSDS-TEST-0621` Reflow | Set the viewport to 320 CSS pixels wide, or use an equivalent zoom set-up for horizontally written content. Check instructions, labels, errors and actions. [WCAG 2.2 Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | <a id="psds-req-0561"></a>`PSDS-REQ-0561` The service content reflows without requiring horizontal page scrolling for ordinary text and controls. |
| <a id="psds-test-0622"></a>`PSDS-TEST-0622` Text spacing | Apply line height of 1.5 times font size, paragraph spacing of 2 times font size, letter spacing of 0.12 times font size and word spacing of 0.16 times font size where the writing system uses those properties. [WCAG 2.2 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) | <a id="psds-req-0562"></a>`PSDS-REQ-0562` Content and functionality remain available with the overrides applied. The service can retain its own default spacing. |
| <a id="psds-test-0623"></a>`PSDS-TEST-0623` Contrast | Check text against the actual background in each relevant state and theme. [WCAG 2.2 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | <a id="psds-req-0563"></a>`PSDS-REQ-0563` The text meets the applicable contrast threshold at the actual rendered size and weight. |
