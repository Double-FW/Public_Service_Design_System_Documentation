# Preferred language

Document ID: `PSDS-DOC-0070`

This pattern allows users to indicate the languages they prefer to use for either written or spoken communications.

## About this pattern

### What problem does this solve?

People may prefer to read, speak or sign in different languages. Collecting preferences helps the service communicate clearly and arrange interpretation where supported. A language choice can affect whether people understand instructions, respond in time or supply the required information.

### When to use this pattern

Use this pattern when collecting information on the preferred written or spoken language of a user, in order to provide documentation in their preferred language, consultation with a speaker of their preferred language, or translation/interpretation services.

### What’s the solution?

The pattern allows users to select their language preferences for both written and spoken communication and to indicate their preferred language if it is not in the list.

## Guidance

### What to do

- Do list the languages in their native spelling
- Capitalise the name of each language (for example, English, Español).
- Where appropriate, list supported sign languages in a section for signed or spoken communication. Follow the user’s preference when arranging interpretation.
- Do order the languages alphabetically by the common, native language name. For example:
  العربية (Arabic)
  简体字 (Chinese - Simplified)
  English
  Español (Spanish)
  Français (French)
  Italiano (Italian)
  Русский (Russian)
- Provide an “other” selection that allows the user to specify the specific language, if you are committed to supporting their language needs, such as in a health care setting.
- Do allow the user to select more than one language.
- Do consider providing an option for an individual to indicate “I need help completing this form,” if your program can support providing assistance. Some people with limited English-language skills or low literacy may not be able to complete the form themselves.

### What not to do

- Do not include languages other than those you can support.
- Do not use icons or graphics, since they may mean different things in different languages and cultures.
- Do not use flags or country codes to indicate languages. Flags do not map to languages; Arabic, for example, is spoken in many countries. It may not be universally understood that `ES` indicates Spanish.
- Do not assume that the language a user prefers to speak is the same language they prefer to read.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h4 class="site-preview-heading">Preferred language - Spoken</h4>
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">I prefer to communicate in these spoken or signed languages:</legend>
    <div class="ds-hint">Select all that apply</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="british-sign-language" type="checkbox" name="british-sign-language" value="bsl">
      <label class="ds-checkbox__label" for="british-sign-language">British Sign Language (BSL)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="arabic-spoken" type="checkbox" name="arabic-spoken" value="arabic-spoken">
      <label class="ds-checkbox__label" for="arabic-spoken">العربية - Arabic</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="chinese-spoken" type="checkbox" name="chinese-spoken" value="chinese-spoken">
      <label class="ds-checkbox__label" for="chinese-spoken">简体字 - Chinese (Simplified)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="english-spoken" type="checkbox" name="english-spoken" value="english-spoken">
      <label class="ds-checkbox__label" for="english-spoken">English</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="spanish-spoken" type="checkbox" name="spanish-spoken" value="spanish-spoken">
      <label class="ds-checkbox__label" for="spanish-spoken">Español - Spanish</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="french-spoken" type="checkbox" name="french-spoken" value="french">
      <label class="ds-checkbox__label" for="french-spoken">Français - French</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="russian-spoken" type="checkbox" name="russian-spoken" value="russian-spoken">
      <label class="ds-checkbox__label" for="russian-spoken">Русский - Russian</label>
    </div>
    <label class="ds-label" for="other-languages-spoken">Other languages</label>
    <div class="ds-hint" id="spHint">For example, Tagalog or Portuguese</div>
    <input class="ds-input ds-input--xl" id="other-languages-spoken" name="other-languages" aria-describedby="spHint">
  </fieldset>
  </form>
<h4 class="site-preview-heading">Preferred language - Written</h4>
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">I prefer to receive written communication in:</legend>
    <div class="ds-hint">Select all that apply</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="arabic-written" type="checkbox" name="arabic-written" value="arabic-written">
      <label class="ds-checkbox__label" for="arabic-written">العربية - Arabic</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="chinese-written" type="checkbox" name="chinese" value="chinese-written">
      <label class="ds-checkbox__label" for="chinese-written">简体字 - Chinese (Simplified)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="english-written" type="checkbox" name="english" value="english-written">
      <label class="ds-checkbox__label" for="english-written">English</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="spanish-written" type="checkbox" name="spanish" value="spanish-written">
      <label class="ds-checkbox__label" for="spanish-written">Español - Spanish</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="french-written" type="checkbox" name="french" value="french-written">
      <label class="ds-checkbox__label" for="french-written">Français - French</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="russian-written" type="checkbox" name="russian" value="russian-written">
      <label class="ds-checkbox__label" for="russian-written">Русский - Russian</label>
    </div>
    <label class="ds-label" for="other-languages-written">Other languages</label>
    <div class="ds-hint" id="wrHint">For example, Tagalog or Portuguese</div>
    <input class="ds-input ds-input--xl" id="other-languages-written" name="other-languages" aria-describedby="wrHint">
  </fieldset>
</form>
```

### Code examples

``` html
<h4 class="site-preview-heading">Preferred language - Spoken</h4>
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">I prefer to communicate in these spoken or signed languages:</legend>
    <div class="ds-hint">Select all that apply</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="british-sign-language" type="checkbox" name="british-sign-language"
        value="arabic" />
      <label class="ds-checkbox__label" for="british-sign-language">British Sign Language (BSL)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="arabic-spoken" type="checkbox"
        name="arabic-spoken" value="arabic-spoken" />
      <label class="ds-checkbox__label" for="arabic-spoken">العربية - Arabic</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="chinese-spoken" type="checkbox" name="chinese-spoken"
        value="chinese-spoken" />
      <label class="ds-checkbox__label" for="chinese-spoken">简体字 - Chinese (Simplified)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="english-spoken" type="checkbox" name="english-spoken"
        value="english-spoken" />
      <label class="ds-checkbox__label" for="english-spoken">English</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="spanish-spoken" type="checkbox" name="spanish-spoken"
        value="spanish-spoken" />
      <label class="ds-checkbox__label" for="spanish-spoken">Español - Spanish</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="french-spoken" type="checkbox"
        name="french-spoken" value="french" />
      <label class="ds-checkbox__label" for="french-spoken">Français - French</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="russian-spoken" type="checkbox" name="russian-spoken"
        value="russian-spoken" />
      <label class="ds-checkbox__label" for="russian-spoken">Русский - Russian</label>
    </div>
    <label class="ds-label" for="other-languages-spoken">Other languages</label>
    <div class="ds-hint" id="spHint">For example, Tagalog or Portuguese</div>
    <input class="ds-input ds-input--xl" id="other-languages-spoken" name="other-languages" aria-describedby="spHint" >
  </fieldset>
  </form>
  <h4 class="site-preview-heading">Preferred language - Written</h4>
  <form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">I prefer to receive written communication in:</legend>
    <div class="ds-hint">Select all that apply</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="arabic-written" type="checkbox" name="arabic-written" value="arabic-written" />
      <label class="ds-checkbox__label" for="arabic-written">العربية - Arabic</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="chinese-written" type="checkbox" name="chinese" value="chinese-written" />
      <label class="ds-checkbox__label" for="chinese-written">简体字 - Chinese (Simplified)</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="english-written" type="checkbox" name="english" value="english-written" />
      <label class="ds-checkbox__label" for="english-written">English</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="spanish-written" type="checkbox" name="spanish" value="spanish-written" />
      <label class="ds-checkbox__label" for="spanish-written">Español - Spanish</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="french-written" type="checkbox" name="french" value="french-written" />
      <label class="ds-checkbox__label" for="french-written">Français - French</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="russian-written" type="checkbox" name="russian" value="russian-written" />
      <label class="ds-checkbox__label" for="russian-written">Русский - Russian</label>
    </div>
    <label class="ds-label" for="other-languages-written">Other languages</label>
    <div class="ds-hint" id="wrHint">For example, Tagalog or Portuguese</div>
    <input class="ds-input ds-input--xl" id="other-languages-written" name="other-languages" aria-describedby="wrHint" >
  </fieldset>
</form>
```

### Considerations

- Strongly consider providing language to **reassure the user that there are no penalties** associated with accessing information or completing forms in languages other than English. Some people with limited English-language skills have concerns about stigma or that use of a language other than English will impact their immigration status, program eligibility, or future opportunities.
- Once a user has saved a preference setting other than English, default to their preferred language for future mail or email communications whenever possible.
- Consider that individuals may have **other challenges in addition to limited English proficiency**, and may require other types of support.
- Translation and navigation functions in languages other than English should still meet appropriate accessibility standards to ensure equal access.

### Accessibility

- **Use the HTML lang attributes** to set the language of the page (`<html lang='en'>`, for example). See [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html) for more information.

## Related components, patterns, and templates

- [Checkbox](../../components/checkbox.md) component
- [Text input](../../components/text-input.md) component
- [Contact preferences](../create-a-user-profile/contact-preferences.md) pattern
- [Find selected multilingual content](selected-content.md) pattern
- [Select from three or more languages](three-or-more-languages.md) pattern
- [Select from two languages](two-languages.md) pattern

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0554"></a>`PSDS-TEST-0554` Choose a preferred language and return to the service. The selected language is honoured where supported and can be changed or cleared.
2. <a id="psds-test-0555"></a>`PSDS-TEST-0555` Distinguish language preference from the consent and implementation of any separate communication option.
