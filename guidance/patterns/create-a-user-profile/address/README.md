# Address

The physical and mailing address patterns help users enter their address successfully.

## About these patterns

### What problems do these patterns solve?

While most addresses in the service area follow a specific pattern, there are unique variations in some rural areas, this country territories, and military posts. In addition, some people are unhoused or in temporary housing, and may need to specify a mailing address that is different from their physical address — particularly in disaster relief and recovery situations.

## Physical address

### When to use this pattern

Use this pattern when you need the physical location of a person and you need to parse out the specific parts of the address. This may be important when determining benefits eligibility, for disaster recovery purposes, or other reasons. Since physical addresses may be new, temporary, or not currently served by the service team consider asking for a mailing address, too. Physical addresses may be where a building or property is located, or potentially where a displaced individual is currently located. Mailing addresses are where postal mail must be sent.

### When to consider something else

This example uses a domestic address structure. For international addresses, adapt fields and validation to the destination.

### What’s the solution

Provide all the fields needed for a user to provide a physical address, even less conventional attributes like a location code.

### Guidance

#### What to do

- Do support long text fields.
- Do support a rich array of diacritics, accents, and alternative characters.
- Do allow both upper and lowercase letters throughout each field.
- Allow users to enter hyphens, apostrophes, special characters, and blank spaces in each name field.
- Consider using the autocomplete attribute on address input fields to allow the browser to autofill information that has been previously entered.
- Provide rich information cues in dropdowns. For example, for state dropdowns, use `NR - North Region` and `SR - South Region`, rather than the state code alone.
- Include a district or sublocality field only where delivery or eligibility depends on it.
- If your program does not serve the armed forces or this country territories, you may want to provide links to related resources for these users if such resources exist.

#### What not to do

- Don't auto-advance focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- Do not limit addresses to conventionally formatted addresses. Some rural areas and the service area territories have unusually formatted addresses.
- Do not assume that people can receive mail at their physical location. People in some communities can only receive mail at post office boxes.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Physical address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr title="required" class="ds-hint ds-hint--required">*</abbr>).
    </p>
    <label class="ds-label" for="physical-address-1">Street address</label>
    <input class="ds-input" id="physical-address-1" name="physical-address-1">
    <label class="ds-label" for="physical-address-2">Street address line 2</label>
    <input class="ds-input" id="physical-address-2" name="physical-address-2">
    <label class="ds-label" for="physical-city">City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="physical-city" name="physical-city" required="">
    <label class="ds-label" for="physical-state">Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <div class="ds-combo-box">
      <select class="ds-select" id="physical-state" name="state">
        <option value="">- Select -</option>
        <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    </div>
    <label class="ds-label" for="physical-zip">postcode</label>
    <input class="ds-input ds-input--medium" id="physical-zip" name="physical-zip">
    <label class="ds-label" for="physical-urbanization">Locality (a local area only)</label>
    <input class="ds-input" id="physical-urbanization" name="physical-urbanization">
    <label class="ds-label" for="location-code">location code</label>
    <div class="ds-hint" id="gpcHint">For example, PGX4+XX</div>
    <input class="ds-input" id="location-code" name="location-code" aria-describedby="gpcHint">
  </fieldset>
</form>
```

### Code examples

``` html
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Physical address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr title="required"
        class="ds-hint ds-hint--required">*</abbr>).
    </p>
    <label class="ds-label" for="physical-address-1">Street address</label>
    <input class="ds-input" id="physical-address-1" name="physical-address-1" />
    <label class="ds-label" for="physical-address-2">Street address line 2</label>
    <input class="ds-input" id="physical-address-2" name="physical-address-2" />
    <label class="ds-label" for="physical-city">City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="physical-city" name="physical-city" required />
    <label class="ds-label" for="physical-state">Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <div class="ds-combo-box">
      <select class="ds-select" id="physical-state" name="state">
        <option value>- Select -</option>
        <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    </div>
    <label class="ds-label" for="physical-zip">postcode</label>
    <input class="ds-input ds-input--medium" id="physical-zip" name="physical-zip" />
    <label class="ds-label" for="physical-urbanization">Locality (a local area only)</label>
    <input class="ds-input" id="physical-urbanization" name="physical-urbanization" />
    <label class="ds-label" for="location-code">location code</label>
    <div class="ds-hint" id="gpcHint">For example, PGX4+XX</div>
    <input class="ds-input" id="location-code" name="location-code" aria-describedby="gpcHint" />
  </fieldset>
</form>
```

#### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **People without fixed addresses.** Some people do not have fixed addresses. Consider providing other options for reaching them.
- **Physical vs. mailing address.** If you do need an address, determine if you need a physical address or a mailing address, or both. Physical addresses are most important for determining benefits eligibility or for disaster response. Mailing addresses are important for correspondence.
- **Both physical and mailing address.** If you need both the physical and mailing address, consider providing a checkbox for `same as physical address` to auto-populate the mailing address.
- **Location codes.** Consider whether Location codes are appropriate for your audience. Location codes identify a physical location, including those that are not identifiable by a typical postal address. They can be used to identify physical locations that are very remote, where addresses are not available, where someone doesn’t have a fixed address (such as a person who is unhoused), or during an emergency.
- **Local address rules.** Confirm which administrative areas and address fields the destination requires.

#### Usability guidance

- **Match the format to the destination.** Accept the spacing, punctuation and length used in the addresses the service supports. Avoid a mask for formats that vary.
- **Avoid dropdowns that require long scrolling.** If possible, let users type their state or territories’ abbreviation when they reach the state dropdown menu, instead of having to scroll and select.
- **Provide rich information cues in dropdowns.** For example, for state dropdowns, use `NR - North Region` and `SR - South Region`, rather than the state code alone.

#### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../../components/text-input/README.md).
- **Don’t auto-advance focus.** Do not use JavaScript to auto advance the focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../../../templates/form-templates/README.md) and the [accessibility guidelines for form controls](../../../components/form/README.md).

## Mailing address

### When to use this pattern

Use this pattern when you need to provide written correspondence or materials to a person and need to parse out the elements of the address. For many people this may be the same address as their physical address.

### When to consider something else

This example uses a domestic address structure. For international addresses, adapt fields and validation to the destination.

### What’s the solution

Provide all the fields a user needs to successfully enter a mailing address.

### Guidance

#### What to do

- Do support long text fields.
- Do support a rich array of diacritics, accents, and alternative characters.
- Do allow both upper and lowercase letters throughout each field.
- Allow users to enter hyphens, apostrophes, special characters, and blank spaces in each name field.
- Consider using the autocomplete attribute on address input fields to allow the browser to autofill information that has been previously entered.
- Provide rich information cues in dropdowns. For example, for state dropdowns, use `NR - North Region` and `SR - South Region`, rather than the state code alone.
- Include a district or sublocality field only where delivery or eligibility depends on it.
- If the armed forces and the service area territories are not included, you may want to provide a link to their resources for clarity.

#### What not to do

- Don't auto-advance focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- Do not limit addresses to conventionally formatted addresses. Some rural areas and the service area territories have unusually formatted addresses.
- Do not assume that people can receive mail at their physical location. People in some communities can only receive mail at post office boxes.

### Reference implementation

``` html
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Mailing address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr title="required" class="ds-hint ds-hint--required">*</abbr>).
    </p>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="mailing-physical-address-same" type="checkbox" name="Both mailing address and physical address are the same" value="mailing-physical-address-same">
      <label class="ds-checkbox__label" for="mailing-physical-address-same">Same as physical
        address</label>
    </div>
    <label class="ds-label" for="mailing-address-1">Street address
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="mailing-address-1" name="mailing-address-1" required="">
    <label class="ds-label" for="mailing-address-2">Street address line 2</label>
    <input class="ds-input" id="mailing-address-2" name="mailing-address-2">
    <label class="ds-label" for="city">City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="city" name="city" required="">
    <label class="ds-label" for="state">Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <div class="ds-combo-box">
      <select class="ds-select" id="state" name="state">
        <option value="">- Select -</option>
        <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    </div>
    <label class="ds-label" for="zip">postcode</label>
    <input class="ds-input ds-input--medium" id="zip" name="zip">
    <label class="ds-label" for="urbanization">Locality (a local area only)</label>
    <input class="ds-input" id="urbanization" name="urbanization">
  </fieldset>
</form>
```

### Code examples

``` html
<form class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Mailing address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr title="required"
        class="ds-hint ds-hint--required">*</abbr>).
    </p>
    <div class="ds-checkbox">
      <input class="ds-checkbox__input" id="mailing-physical-address-same" type="checkbox"
        name="Both mailing address and physical address are the same" value="mailing-physical-address-same" />
      <label class="ds-checkbox__label" for="mailing-physical-address-same">Same as physical
        address</label>
    </div>
    <label class="ds-label" for="mailing-address-1">Street address
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="mailing-address-1" name="mailing-address-1" required />
    <label class="ds-label" for="mailing-address-2">Street address line 2</label>
    <input class="ds-input" id="mailing-address-2" name="mailing-address-2" />
    <label class="ds-label" for="city">City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="city" name="city" required />
    <label class="ds-label" for="state">Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <div class="ds-combo-box">
      <select class="ds-select" id="state" name="state">
        <option value>- Select -</option>
        <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    </div>
    <label class="ds-label" for="zip">postcode</label>
    <input class="ds-input ds-input--medium" id="zip" name="zip" />
    <label class="ds-label" for="urbanization">Locality (a local area only)</label>
    <input class="ds-input" id="urbanization" name="urbanization" />
  </fieldset>
</form>
```

#### Considerations

- **Confirm you need this information.** As with all personal information, consider whether you need to collect it at all. Clearly explain the reason for asking for the information and what will be done to secure the user’s privacy.
- **People without fixed addresses.** Some people do not have fixed addresses. Consider providing other options for them to be reached.
- **Physical vs. mailing address.** If you do need an address, determine if you need a physical address or a mailing address, or both. Physical addresses are most important for determining benefits eligibility or for disaster response. Mailing addresses are important for correspondence.
- **Both physical and mailing address.** If you need both the physical and mailing address, consider providing a checkbox for `same as physical address` to auto-populate the mailing address.

#### Usability guidance

- **Match the format to the destination.** Accept the spacing, punctuation and length used in the addresses the service supports. Avoid a mask for formats that vary.
- **Avoid dropdowns that require long scrolling.** If possible, let users type their state or territories’ abbreviation when they reach the state dropdown menu, instead of having to scroll and select.
- **Provide rich information cues in dropdowns.** For example, for state dropdowns, use `NR - North Region` and `SR - South Region`, rather than the state code alone.

#### Accessibility

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](../../../components/text-input/README.md).
- **Don’t auto-advance focus.** Do not use JavaScript to auto advance the focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- **Customization.** As you customise, make sure you follow [accessibility guidelines for form templates](../../../templates/form-templates/README.md) and the [accessibility guidelines for form controls](../../../components/form/README.md).

## Related components, patterns, and templates

- [Checkbox](../../../components/checkbox/README.md) component
- [Input mask](../../../components/input-mask/README.md) component
- [Select](../../../components/select/README.md) component
- [Text input](../../../components/text-input/README.md) component
- [Name](../name/README.md) pattern
- [Address form](../../../templates/form-templates/address-form/README.md) template

## Accessibility tests

These are suggested checks for the integrated design.

1. Try a long address, an address containing accents and punctuation, and a postal address that differs from the physical location. Each supported address can be entered without truncation.
2. Operate any same-address checkbox with keyboard and screen reader. Verify which fields appear, what is copied and how to edit the mailing address.
