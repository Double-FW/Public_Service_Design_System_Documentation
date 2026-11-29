# Three or more languages

Document ID: `PSDS-DOC-0072`

This pattern helps users, especially those with limited English proficiency, select their preferred language when visiting a website available in three or more languages, like English, Spanish, and Arabic.

## About this pattern

### What problem does this solve?

Inconsistent placement and treatment of language selection interface components can be a barrier to users, especially those with limited English-language skills, preventing them from easily finding and accessing content in other languages.

### When to use this pattern

Use this pattern when the content is available in three or more languages and all content is available in each language.

### When to consider something else

When content is available in only two languages, see the [Select from two languages](two-languages.md) pattern. When only selected multilingual content is available in some languages, see the [Selected content available](selected-content.md) pattern.

### What’s the solution?

Place the language selector menu at the top of the screen above site navigation, allowing site visitors to use a dropdown menu to select their language of choice. Place the language selector on the top right for left-to-right languages and on the top left for right-to-left languages if possible.

## Guidance

### What to do

- Place the language menu button in the upper corner of the screen for consistency. If possible, flip the arrangement of the header for right-to-left languages. The language button should be positioned at the top right of the page for left-to-right languages and on the top left for right-to-left languages.
- Make the language access button a single, independent element.
- Include the language dropdown in the header so that it remains visible and in the same position as the user scrolls up and down a webpage if the website has a “sticky” or “fixed” header.
- Take users to an equivalent page that includes the same or similar content.
- Label the dropdown menu `Languages`.
- Capitalise the name of each language (for example, English, Español).
- Do order the languages alphabetically by the common, native language name. For example:
  العربية (Arabic)
  简体字 (Chinese - Simplified)
  English
  Español (Spanish)
  Français (French)
  Italiano (Italian)
  Pусский (Russian)

### What not to do

- Do not create a dead end for users by taking them to a page with little or no meaningful content.
- Strongly consider whether including icons or graphics on the language selection button offers communication value, as these may represent different concepts to different cultures.
- Do not use flags or country codes to indicate languages. Flags do not map to languages; Arabic, for example, is spoken in many countries. The country code `ES` may not be universally understood to indicate Spanish.
- Avoid auto-redirecting language based on detecting location or browser settings. This can be confusing and disorienting.
- Do not combine this element with other navigation items.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<a class="media__link" href="/example">
  <img src="/assets/example-image.svg" alt="Language selector button with the text Languages shows hover state and a dropdown menu with language options. The selected language in the dropdown is underlined on hover.">
</a>
<a class="ds-button site-button" href="/example">
  Demo Language selector with three or more languages
</a>
```

### Code examples

``` html
<div class="ds-language-container ds-language--small">
  <ul class="ds-language__primary ds-accordion">
    <li class="ds-language__primary-item">
      <button class="ds-button ds-language__link" role="button" aria-expanded="false"
        aria-controls="language-options">
        Languages
      </button>
      <ul id="language-options" class="ds-language__submenu" hidden="true">
        <li class="ds-language__submenu-item">
          <a href="/example" title="العربية | Arabic"><span lang="ar"
            xml:lang="ar"><strong>العربية</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="简体字 | Chinese (Simplified)"><span lang="zh"
            xml:lang="zh"><strong>简体字</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="English | English"><span lang="en"
            xml:lang="en"><strong>English</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="Español | Spanish"><span lang="es"
            xml:lang="es"><strong>Español</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="Français | French"><span lang="fr"
            xml:lang="fr"><strong>Français</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="Italiano | Italian"><span lang="it"
            xml:lang="it"><strong>Italiano</strong></span></a>
        </li>
        <li class="ds-language__submenu-item">
          <a href="/example" title="Pусский | Russian"><span lang="ru"
            xml:lang="ru"><strong>Pусский</strong></span></a>
        </li>
      </ul>
    </li>
  </ul>
</div>
```

### Usability guidance

- Consider including a **prominent in-page notice or link** in addition to the link in the header, in order to increase visibility for the user.
- **Ensure there’s enough colour contrast** between the button, the text inside the button, and the site background to ensure readability.

### Accessibility

- If the text will be visually presented as a button but coded as a link, it is recommended to **add ARIA role=”button”** so that screen readers announce it as a button. Additionally, JavaScript will also need to be added so that keyboard users can activate the button using both the Enter and Spacebar keys. See [Understanding Success Criterion 4.1.2 - Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-rsv.html) for more information.
- **Use the HTML `lang` attributes** to set the language of the page (`<html lang='en'>`, for example). See [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html) for more information.
- <a id="psds-req-0028"></a>`PSDS-REQ-0028` **All logically related items and links** must be presented as an HTML unordered list.

## Related components, patterns, and templates

- [Button](../../components/button.md) component
- [Header](../../components/header.md) component
- [Language selector](../../components/language-selector.md) component
- [Find selected multilingual content](selected-content.md) pattern
- [Select from two languages](two-languages.md) pattern

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0558"></a>`PSDS-TEST-0558` Open the language list with keyboard and touch. It exposes each language name, current selection and corresponding destination.
2. <a id="psds-test-0559"></a>`PSDS-TEST-0559` Choose a language and inspect the destination document language and title. Reopen the selector and verify the update.
