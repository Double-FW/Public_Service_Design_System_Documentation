# Address form

Document ID: `PSDS-DOC-0076`

Enter a standard this country mailing or shipping address.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form method="post" class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Mailing address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr title="required" class="ds-hint ds-hint--required">*</abbr>).
    </p>
    <label class="ds-label" for="mailing-address-1">Street address</label>
    <input class="ds-input" id="mailing-address-1" name="mailing-address-1">
    <label class="ds-label" for="mailing-address-2">Street address line 2</label>
    <input class="ds-input" id="mailing-address-2" name="mailing-address-2">
    <label class="ds-label" for="city">City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <input class="ds-input" id="city" name="city" required>
    <label class="ds-label" for="state">Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label>
    <select class="ds-select" id="state" name="state">
      <option value>- Select -</option>
      <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    <label class="ds-label" for="zip">Postcode</label>
    <input class="ds-input ds-input--medium" id="zip" name="zip">
    <label class="ds-label" for="urbanization">Locality (the local service area only)</label>
    <input class="ds-input" id="urbanization" name="urbanization">
  </fieldset>
</form>
```

### Code examples

``` html
<form method="post" class="ds-form ds-form--large">
  <fieldset class="ds-fieldset">
    <legend class="ds-legend ds-legend--large">Mailing address</legend>
    <p>
      Required fields are marked with an asterisk (<abbr
        title="required"
        class="ds-hint ds-hint--required"
        >*</abbr
      >).
    </p>
    <label class="ds-label" for="mailing-address-1">Street address</label>
    <input class="ds-input" id="mailing-address-1" name="mailing-address-1" />
    <label class="ds-label" for="mailing-address-2"
      >Street address line 2</label
    >
    <input class="ds-input" id="mailing-address-2" name="mailing-address-2" />
    <label class="ds-label" for="city"
      >City
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label
    >
    <input class="ds-input" id="city" name="city" required />
    <label class="ds-label" for="state"
      >Region
      <abbr title="required" class="ds-hint ds-hint--required">*</abbr></label
    >
    <select class="ds-select" id="state" name="state">
      <option value>- Select -</option>
      <option value="north">North Region</option>
      <option value="south">South Region</option>
      </select>
    <label class="ds-label" for="zip">Postcode</label>
    <input
      class="ds-input ds-input--medium"
      id="zip"
      name="zip"
    />
    <label class="ds-label" for="urbanization"
      >Locality (the local service area only)</label
    >
    <input class="ds-input" id="urbanization" name="urbanization" />
  </fieldset>
</form>
```

## Guidance

### When to use the address form template

- **You need separate data elements.** When you need to be able to parse out the specific parts of a mailing address.

### When to consider something else

- **Nonstandard addresses.** This template covers domestic this country addresses, including the service area territories and military outposts. If you need to collect addresses that may not fit this format, such as international addresses for citizens living overseas, you will need to use something else.
- **You don’t need separate data elements.** If you don’t need to be able to parse out the individual pieces of an address, consider letting users type the entire address into one large text area.

### Usability guidance

- Deprecated the design system 2.10.2 ~~**Don’t call out required fields.** Call out optional fields instead. Users can infer that non-optional fields are required.~~
- **Consider using an [input mask](../../components/input-mask.md).** In fields with a specific expected format, an input mask allows you to constrain and shape the information being entered into that format, without impairing the user’s ability to copy/paste or correct mistyping. If you use an input mask for the Postcode field, it should be \#####-#### so that the Postcode maps to users’ experience with Postcodes and is properly formatted, regardless of whether a user enters a five- or nine-digit Postcode. Input masks can help a user more confidently fill out restricted fields, reduce user anxiety about making a mistake, and reduce validation errors and web form abandonment, particularly on mobile devices.
- **Support both five- and nine-digit Postcodes.** Some addresses require a nine-digit Postcode. If you would like to use an input mask, it should be “#####-####” so that the text is properly formatted, regardless of whether a user enters a five- or nine-digit Postcode.

### Accessibility guidance

- As you customise this form template, make sure it continues to follow the [accessibility guidelines for form templates](../form-templates.md) and the [accessibility guidelines for form controls](../../components/form.md).

### Related

- [Address](../../patterns/create-a-user-profile/address.md) pattern

### Using the address form template

- We limit the characters in the Postcode field to numbers and the hyphen (-), following the pattern `pattern="[\d]{5}(-[\d]{4})?"`. If you need your Postcode field to allow non-this country postal codes that use a different pattern or require different characters, remove or edit the `pattern` property.

### Additional information

- the service team Publication 28 defines the mailing standards in the service area.

## Package

- **Package usage:** `@forward "ds-form-templates";`

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0586"></a>`PSDS-TEST-0586` Fill the address form with browser autofill and keyboard alone. Match each control to a visible label and appropriate autocomplete purpose.
2. <a id="psds-test-0587"></a>`PSDS-TEST-0587` Try a supported address with optional parts omitted, non-ASCII characters and long text. The form saves it and displays field-specific errors for invalid inputs.
