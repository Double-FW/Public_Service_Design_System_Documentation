# Race and ethnicity

Document ID: `PSDS-DOC-0067`

The race and ethnicity pattern allows users to provide race and ethnicity information in the most accurate and respectful manner possible. Race and ethnicity are often integral to an individual’s sense of self, but they are complex topics; there is no generally accepted agreement that race is a real, biological attribute. Race and ethnicity can, however, be helpful information in assessing the civil rights impact of programmes and services, and this data is sometimes a required reporting element.

## About this pattern

### Background

People describe race and ethnicity in different ways. Categories are shaped by context and may change over time. Work with the people who will answer, and use categories appropriate to the service and the purpose of collection. Where reporting rules specify a classification, confirm the applicable rules and design a transparent mapping from self-described answers to the reporting categories.

### What problem does this solve?

Race and ethnicity can be challenging information for a user to provide, especially when choices are limited or do not align with how an individual self-identifies. Collecting race and ethnicity information can help illuminate issues of equity and disparities in incarceration rates, income, housing, employment, health care, education, and more. Respect for individual dignity should guide the methods for collecting data on race and ethnicity.

### When to use this pattern

Follow this pattern when asking for a user’s race and ethnicity as part of your service or program. Only ask for this information if you need it.

### What’s the solution?

Allow selection of more than one race and acknowledge people with multiple racial backgrounds. Provide direction on how to complete the form, for example, “Select one or more” or “Select all that apply” explanatory text. Whenever possible, allow respondents to self-identify their ethnicity through an open-ended text entry field.

## Guidance

### What to do

- Do explain why race and ethnicity information is being collected, and how this information will be used.
- Ask separate questions if the reporting purpose requires each concept. Explain how the responses are combined where a combined question is appropriate.
- Do allow users to select more than one race and ethnicity.
- Do allow an open-ended text entry field when ethnicity information is requested and use hint text to communicate that more than one ethnicity can be provided.
- Do include the ability to opt out of providing this information.
- Do consider gender-neutral options when listing ethnicities. As an example, Latino encompasses both Hispanic and Latin American ethnicities but has an implied masculine gender. Consider using `Hispanic` or `Latin American` instead. Gender-neutral options like `Latinx` have grown in use and adoption within the service provider, but this recommendation may change over time.

### What not to do

- Do not restrict choices to a single race or ethnicity.
- Use wording that clearly identifies which information each question asks for.
- Do not require the user to answer. Provide an option like “Prefer not to say.”
- Do not capture race or ethnicity information for operational or generalisation purposes. For example, understanding that a majority of your webinar attendees self-identify as Hispanic does not mean that Hispanic people enjoy webinars.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h4 class="site-preview-heading">Race and Ethnicity</h4>
<h5>Race</h5>
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Which of the following race classifications best describe you?</legend>
    <div class="ds-hint">Select all that apply. For example, "Black or African descent" and "White"</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="american-indian-or-alaska-native" type="checkbox" name="american-indian-or-alaska-native" value="american-indian-or-alaska-native">
      <label class="ds-checkbox__label" for="american-indian-or-alaska-native">American Indian or Alaska Native</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="asian" type="checkbox" name="asian" value="asian">
      <label class="ds-checkbox__label" for="asian">Asian</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="black-or-african-american" type="checkbox" name="black-or-african-american" value="black-or-african-american">
      <label class="ds-checkbox__label" for="black-or-african-american">Black or African descent</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="middle-eastern-or-north-african" type="checkbox" name="middle-eastern-or-north-african" value="middle-eastern-or-north-african">
      <label class="ds-checkbox__label" for="middle-eastern-or-north-african">Middle Eastern or North African</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="hawaiian-or-pacific-islander" type="checkbox" name="hawaiian-or-pacific-islander" value="hispanic-or-latinx">
      <label class="ds-checkbox__label" for="hawaiian-or-pacific-islander">Native Hawaiian or other Pacific Islander</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="white" type="checkbox" name="white" value="white">
      <label class="ds-checkbox__label" for="white">White</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="some-other-race" type="checkbox" name="some-other-race" value="some-other-race">
      <label class="ds-checkbox__label" for="some-other-race">Some other race</label>
    </div>
    <h5>Ethnicity</h5>
    <label class="ds-label" for="ethnic-identity">I identify my ethnicity as:</label>
    <div class="ds-hint" id="eiHint">You may report more than one ethnicity. For example, "Hmong and Italian"</div>
    <input class="ds-input ds-input--xl" id="ethnic-identity" name="ethnic-identity" aria-describedby="eiHint">
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="prefer-not-to-answer" type="checkbox" name="refer-not-to-answer" value="prefer-not-to-answer">
      <label class="ds-checkbox__label" for="prefer-not-to-answer">Prefer not to share my race and ethnicity</label>
    </div>
  </fieldset>
</form>
```

### Code examples

``` html
<h4 class="site-preview-heading">Race and Ethnicity</h4>
<h5>Race</h5>
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend">Which of the following race classifications best describe you?</legend>
    <div class="ds-hint">Select all that apply. For example, "Black or African descent" and "White"</div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="american-indian-or-alaska-native" type="checkbox"
        name="american-indian-or-alaska-native" value="american-indian-or-alaska-native" />
      <label class="ds-checkbox__label" for="american-indian-or-alaska-native">American Indian or Alaska Native</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="asian" type="checkbox" name="asian"
        value="asian" />
      <label class="ds-checkbox__label" for="asian">Asian</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="black-or-african-american" type="checkbox" name="black-or-african-american"
        value="black-or-african-american" />
      <label class="ds-checkbox__label" for="black-or-african-american">Black or African descent</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="middle-eastern-or-north-african" type="checkbox"
        name="middle-eastern-or-north-african" value="middle-eastern-or-north-african" />
      <label class="ds-checkbox__label" for="middle-eastern-or-north-african">Middle Eastern or North African</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="hawaiian-or-pacific-islander" type="checkbox" name="hawaiian-or-pacific-islander"
        value="hispanic-or-latinx" />
      <label class="ds-checkbox__label" for="hawaiian-or-pacific-islander">Native Hawaiian or other Pacific Islander</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="white" type="checkbox" name="white"
        value="white" />
      <label class="ds-checkbox__label" for="white">White</label>
    </div>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="some-other-race" type="checkbox" name="some-other-race"
        value="some-other-race" />
      <label class="ds-checkbox__label" for="some-other-race">Some other race</label>
    </div>
    <h5>Ethnicity</h5>
    <label class="ds-label" for="ethnic-identity">I identify my ethnicity as:</label>
    <div class="ds-hint" id="eiHint">You may report more than one ethnicity. For example, "Hmong and Italian"</div>
    <input class="ds-input ds-input--xl" id="ethnic-identity" name="ethnic-identity" aria-describedby="eiHint">
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="prefer-not-to-answer" type="checkbox" name="refer-not-to-answer"
        value="prefer-not-to-answer" />
      <label class="ds-checkbox__label" for="prefer-not-to-answer">Prefer not to share my race and ethnicity</label>
    </div>
  </fieldset>
</form>
```

### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **If you don’t need a controlled vocabulary.** If you don’t need to restrict the list of races and ethnicities to a specified data collection requirement, consider allowing for user self-identification with an open-ended text field. Users should also have the ability to opt out of providing this information.
- **For statistical or administrative reporting.** If the service needs a fixed classification, record its purpose and the mapping from self-described responses. Retain only the level of detail the service needs.
- **If you are collecting information on a family.** Do not assume that partners or dependents of the person completing the form will identify as the same race or ethnicity.
- **If you will be displaying race and/or ethnicity in a list.** Always treat racial and ethnic groups as proper nouns and capitalise them. Consider the order list items appear to avoid the perception of bias or favouritism.

### Usability guidance

- **If you’re only collecting information on race.** Do allow users to select all races that apply with clear hint text, for example, “Select all that apply”.
- **If you’re collecting race and ethnicity information.** Strongly consider using checkboxes for race combined with an open-ended text input for ethnicity self-identification. Do allow users to select all races that apply, and multiple ethnicities, with clear hint text, for example, “Select all that apply” and “You may report more than one ethnicity”.
- **Do allow users to opt out of providing race and ethnicity information** with a “Prefer not to answer” option.
- **Example categories. Select the list with the communities using the service:**
  - American Indian or Alaska Native
  - Asian
  - Black or African descent
  - Native Hawaiian or Other Pacific Islander
  - White

### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../components/text-input.md).
- **Use a fieldset and legend for a checkbox group.** Surround a related set of checkboxes with a `<fieldset>`. The `<legend>` provides context for the grouping. Don’t use fieldset and legend for a single check.
- **These custom checkboxes are accessible.** The custom checkbox component is accessible to screen readers because the default checkbox is moved off-screen with `position: absolute; left: -999em`.
- **Use a semantic tag.** The checkbox should have a semantic tag for the `id` attribute, and its corresponding label should have the same value in its `for` attribute.
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../../templates/form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

## Related components, patterns, and templates

- [Checkbox](../../components/checkbox.md) component
- [Text input](../../components/text-input.md) component

## Design and governance extensions

- Record purpose, minimisation, access and retention. Use synthetic data for fixtures and keep disclosures, raw identifiers and live user records out of training. [Data ethics and disability](https://github.com/Double-FW/Data_Ethics_and_Disability)

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0548"></a>`PSDS-TEST-0548` Enter representative synthetic answers, multiple answers where supported, and a declined answer. Options are labelled and optional answers can be left blank.
2. <a id="psds-test-0549"></a>`PSDS-TEST-0549` Review the stated purpose and verify access controls and the use of aggregated or synthetic data in testing.
