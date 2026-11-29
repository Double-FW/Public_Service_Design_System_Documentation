# Date of birth

Document ID: `PSDS-DOC-0061`

Date of birth, and other memorable dates, can be an essential piece of information used to validate identity or eligibility for services or benefits. This pattern allows users to enter their date of birth or another memorable date (such as, birth of child, death of loved one) without friction.

## About this pattern

### What problem does this solve?

With many competing patterns for date formatting, users may become frustrated, confused, and more prone to make mistakes when entering a date of birth or other memorable date.

### When to use this pattern

Use this pattern when you need a user’s date of birth or another memorable date.

### What’s the solution?

Allowing a user to enter a memorable date using three clearly labelled fields provides the simplest and most inclusive digital experience. This is especially helpful when the date is in the past like a date of birth. By providing the Select component for month, and clearly labelled text input for date and year, users will understand what is being asked and not struggle to input the information or question what order the information should be entered in.

Mobile device users in particular may benefit from being able to type a year rather than using a scrolling date picker for date of birth or other memorable dates.

## Guidance

### What to do

- Do provide text entry fields for day and year inputs, and the Select component for month.
- Do label the fields clearly, including the month select. Some countries use a day/month/year format and it’s important that date and month are clearly distinguished to ensure correct date entry.
- Do use a "text" vs "numeric" input type.
- Do limit individual field character length.
- Do consider your data requirements. Use both client-side and server-side validation to support properly formatted dates if possible. If you are unable to parse date without two digits, provide an example that reflects a leading zero and use clear validation messaging if a single digit without a leading zero is entered.
- Do consider requiring a four-digit year to avoid potential confusion.

### What not to do

- Don't auto-advance focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- Do not use visual separators between fields.
- Do not auto-advance focus from field to field.
- Do not require leading zeros if possible.
- Do not use a date picker.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Date of Birth</legend>
  <span class="ds-hint" id="mdHint">For example: the example date</span>
  <div class="ds-memorable-date">
    <div class="ds-form-group ds-form-group--month ds-form-group--select">
      <label class="ds-label" for="date_of_birth_month">Month</label>
      <select class="ds-select" id="date_of_birth_month" name="date_of_birth_month" aria-describedby="mdHint">
        <option value="">- Select -</option>
        <option value="1">01 - January</option>
        <option value="2">02 - February</option>
        <option value="3">03 - March</option>
        <option value="4">04 - April</option>
        <option value="5">05 - May</option>
        <option value="6">06 - June</option>
        <option value="7">07 - July</option>
        <option value="8">08 - August</option>
        <option value="9">09 - September</option>
        <option value="10">10 - October</option>
        <option value="11">11 - November</option>
        <option value="12">12 - December</option>
      </select>
    </div>
    <div class="ds-form-group ds-form-group--day">
      <label class="ds-label" for="date_of_birth_day">Day</label>
      <input class="ds-input" aria-describedby="mdHint" id="date_of_birth_day" name="date_of_birth_day" maxlength="2" pattern="[0-9]*" inputmode="numeric" value="">
    </div>
    <div class="ds-form-group ds-form-group--year">
      <label class="ds-label" for="date_of_birth_year">Year</label>
      <input class="ds-input" aria-describedby="mdHint" id="date_of_birth_year" name="date_of_birth_year" minlength="4" maxlength="4" pattern="[0-9]*" inputmode="numeric" value="">
    </div>
  </div>
</fieldset>
```

### Code examples

``` html
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Date of Birth</legend>
  <span class="ds-hint" id="mdHint">For example: the example date</span>
  <div class="ds-memorable-date">
    <div class="ds-form-group ds-form-group--month ds-form-group--select">
      <label class="ds-label" for="date_of_birth_month">Month</label>
      <select class="ds-select" id="date_of_birth_month" name="date_of_birth_month" aria-describedby="mdHint">
        <option value>- Select -</option>
        <option value="1">01 - January</option>
        <option value="2">02 - February</option>
        <option value="3">03 - March</option>
        <option value="4">04 - April</option>
        <option value="5">05 - May</option>
        <option value="6">06 - June</option>
        <option value="7">07 - July</option>
        <option value="8">08 - August</option>
        <option value="9">09 - September</option>
        <option value="10">10 - October</option>
        <option value="11">11 - November</option>
        <option value="12">12 - December</option>
      </select>
    </div>
    <div class="ds-form-group ds-form-group--day">
      <label class="ds-label" for="date_of_birth_day">Day</label>
      <input class="ds-input" aria-describedby="mdHint" id="date_of_birth_day" name="date_of_birth_day"
        maxlength="2" pattern="[0-9]*" inputmode="numeric" value="" />
    </div>
    <div class="ds-form-group ds-form-group--year">
      <label class="ds-label" for="date_of_birth_year">Year</label>
      <input class="ds-input" aria-describedby="mdHint" id="date_of_birth_year" name="date_of_birth_year"
        minlength="4" maxlength="4" pattern="[0-9]*" inputmode="numeric" value="" />
    </div>
  </div>
</fieldset>
```

### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **Appropriate for most dates.** This pattern is appropriate for most dates but particularly past and memorable dates, and dates that appear on items like drivers licenses or passports. This pattern is especially applicable when there’s a high expectation of mobile device usage for form completion.
- **Consider a date picker for scheduling.** If users are trying to schedule something, the date picker might make more sense, especially when the day of the week or availability of timeslots is required. Be sure to also provide an option for text entry as well.

### Usability guidance

- **Label each field.** Be sure each field is properly labelled — some countries enter dates in day, month, year order.
- **Avoid the Select component for day or year.** It may be tempting to switch all or some of these text fields to the Select component, but these tend to be more difficult to use than text inputs.

### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../components/text-input.md).
- **Don’t auto-advance focus.** Do not use JavaScript to auto advance the focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- **Use “text” instead of “number” inputs.** Research indicates that numeric inputs still carry many usability problems. While dates and years are some of the few kinds of numbers that can work reliably with numeric inputs, the way the user enters the data may still differ from what the browser expects. Use `<input type="text" inputmode="numeric" pattern="[0-9]*">` to better support mobile users.
- **Always use a label on the Select component.** Don’t replace it with the default menu option (for example, removing the “Month” label and just having the menu read “Select a month” by default).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../../templates/form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

## Related components, patterns, and templates

- [Memorable date](../../components/memorable-date.md) component
- [Select](../../components/select.md) component
- [Text input](../../components/text-input.md) component
- [Phone number](phone-number.md) pattern
- [National Insurance number](national-insurance-number.md) pattern

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0530"></a>`PSDS-TEST-0530` Enter a valid date and a date with an impossible day. Group labelling identifies the date and the error explains what to correct.
2. <a id="psds-test-0531"></a>`PSDS-TEST-0531` Return to the form after an error. Each day, month and year value stays associated with its label and is restored.
