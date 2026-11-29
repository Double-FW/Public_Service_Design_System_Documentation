# Two languages

Document ID: `PSDS-DOC-0073`

This pattern helps users, especially those with limited English proficiency, select their preferred language when visiting a website in two languages, like English and Spanish.

## About this pattern

### What problem does this solve?

Inconsistent placement and language selection interface components can be a barrier to users with limited English-language skills, preventing them from easily finding and accessing content in another language.

### When to use this pattern

Use this pattern when the content is available in two languages.

### When to consider something else

- When content is available in three or more languages, see the [Select from three or more languages](three-or-more-languages.md) pattern.
- When only selected multilingual content is available in some languages, see the [Selected content available](selected-content.md) pattern.

### What’s the solution?

Place the language selector button at the top of the screen above site navigation to allow the user to toggle between two languages. Place the toggle on the top right of the page for left-to-right-languages and on the top left of the page for right-to-left languages, if possible.

## Guidance

### What to do

- Place the language menu button in the upper corner of the screen for consistency. If possible, flip the arrangement of the header for right-to-left languages. The language button should be positioned at the top right of the page for left-to-right languages and on the top left for right-to-left languages.
- Make the language access button a single, independent element.
- Include the language toggle in the header so that it remains visible and in the same position as the user scrolls up and down a webpage if the website has a “sticky” or “fixed” header.
- Take users to an equivalent page that includes the same or similar content.
- Capitalise the name of each language (for example, English, Español).
- Strongly consider labelling the name in the common, native language like Español (Spanish) or 简体字 (Chinese - Simplified).

### What not to do

- Do not create a dead end for users by taking them to a page with little or no meaningful content.
- Strongly consider whether including icons or graphics on the language selection button offers communication value, as these may represent different concepts to different cultures.
- Do not use flags or country codes to indicate languages. Flags do not map to languages; Arabic, for example, is spoken in many countries. The country code `ES` may not be universally understood to indicate Spanish.
- Avoid auto-redirecting language based on detecting location or browser settings. This can be confusing and disorienting.
- Do not combine this element with other navigation items.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<a class="media__link display-block" href="/example">
  <img src="/assets/example-image.svg" alt="Language selector button with the text Español shows default, hover, and active states" class="maxw-full width-mobile">
</a>
<a class="ds-button site-button" href="/example">
  Demo Language selector with two languages
</a>
```

### Code examples

``` html
<div class="ds-language-container">
  <button class="ds-button" role="button">
    <span lang="es" xml:lang="es">Español</span>
  </button>
</div>
```

### Usability guidance

- **Ensure there’s enough colour contrast** between the button, the text inside the button, and the site background to ensure readability.

### Accessibility

- **Customization.** As you customise, make sure you follow [accessibility guidelines for buttons](../../components/button.md#guidance).
- If the text will be visually presented as a button but coded as a link, it is recommended to **add ARIA role=”button”** so that screen readers announce it as a button. Additionally, JavaScript will also need to be added so that keyboard users can activate the button using both the Enter and Spacebar keys. See [Understanding Success Criterion 4.1.2 - Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/ensure-compat-rsv.html) for more information.
- **Use the HTML `lang` attributes** to set the language of the page (`<html lang='en'>`, for example). See [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html) for more information.
- Consider including a **prominent in-page notice or link** in addition to the link in the header, in order to increase visibility for the user.

## Related components, patterns, and templates

- [Button](../../components/button.md) component
- [Header](../../components/header.md) component
- [Language selector](../../components/language-selector.md) component
- [Find selected multilingual content](selected-content.md) pattern
- [Select from three or more languages](three-or-more-languages.md) pattern

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0560"></a>`PSDS-TEST-0560` Activate the other-language link with keyboard and screen reader. Its own language is identified and the destination is the equivalent translated content.
2. <a id="psds-test-0561"></a>`PSDS-TEST-0561` Switch back and check that the selected state and current page title are accurate in each language.
