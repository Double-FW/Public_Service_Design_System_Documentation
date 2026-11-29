# Icon list

Document ID: `PSDS-DOC-0025`

An icon list reinforces the meaning and visibility of individual list items with a leading icon.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1 margin-top-0">Default</h3>
    <ul class="ds-icon-list">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      Wash your hands for 20 seconds with soap
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Stay six feet away from others</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-red">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#cancel"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Avoid large gatherings</div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1 tablet:margin-top-0">Simple content</h3>
    <p class="margin-bottom-2">Benefits of joining Global Entry program:</p>
    <ul class="ds-icon-list ds-icon-list--primary">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">No processing lines</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      Access to expedited entry benefits in other countries
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Available at major this country airports</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Reduced wait times</div>
  </li>
</ul>
  </div>
</div>
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Rich content</h3>
    <ul class="ds-icon-list">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Donate cash when possible.</h4>
      <p>
        Financial contributions to recognised disaster relief organisations are
        the fastest, most flexible and most effective method of donating.
        Organisations on the ground know what items and quantities are needed,
        often buy in bulk with discounts and, if possible, purchase through
        businesses local to the disaster, which supports economic recovery.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Confirm what donations are needed.</h4>
      <p>
        Unneeded and unsolicited goods burden local organisations’ ability to
        meet survivors’ confirmed needs, drawing away valuable volunteer labor,
        transportation and warehouse space.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">
        Talk to trusted organisations about volunteering.
      </h4>
      <p>
        Financial contributions to recognised disaster relief organisations are
        the fastest, most flexible and most effective method of donating.
        Organisations on the ground know what items and quantities are needed,
        often buy in bulk with discounts and, if possible, purchase through
        businesses local to the disaster, which supports economic recovery.
      </p>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Custom size with rich content</h3>
    <p class="margin-bottom-2">Here are a few easy ways you can help reduce energy use and costs while spending more time at home.</p>
    <ul class="ds-icon-list ds-icon-list--size-lg">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Let the sun shine.</h4>
      <p>
        On sunny days, open your curtains to allow the sun to naturally warm the
        rooms of your home without using electricity. Natural sunlight can also
        lift your mood to help brighten your day. On warm days, close your
        curtains to help keep your house cool.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Adjust your schedule.</h4>
      <p>
        Instead of running high-energy-use appliances such as dishwashers and
        clothes dryers during mid-afternoon or early evening hours, operate them
        early in the morning or late at night. Some utilities charge less at
        off-peak times, which will help reduce your costs.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Fill it up.</h4>
      <p>
        Wash full loads, whether it’s clothes or dishes. Washing multiple small
        loads means you’re using and heating more water, which can increase your
        expenses. Using cold water for clothes washing can also help lower your
        costs.
      </p>
    </div>
  </li>
</ul>
  </div>
</div>
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Custom size</h3>
    <ul class="ds-icon-list ds-icon-list--size-lg">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Timing.</span> Is now the right time to start a
      business?
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Funding.</span> Do I have enough money to launch a
      business?
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Need.</span> Will this business fill a real need
      for my customers?
    </div>
  </li>
</ul>
  </div>
</div>
```

### Code examples

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1 margin-top-0">Default</h3>
    <ul class="ds-icon-list">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      Wash your hands for 20 seconds with soap
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Stay six feet away from others</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-red">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#cancel"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Avoid large gatherings</div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1 tablet:margin-top-0">Simple content</h3>
    <p class="margin-bottom-2">Benefits of joining Global Entry program:</p>
    <ul class="ds-icon-list ds-icon-list--primary">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">No processing lines</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      Access to expedited entry benefits in other countries
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Available at major this country airports</div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#thumb_up_alt"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">Reduced wait times</div>
  </li>
</ul>
  </div>
</div>
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Rich content</h3>
    <ul class="ds-icon-list">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Donate cash when possible.</h4>
      <p>
        Financial contributions to recognised disaster relief organisations are
        the fastest, most flexible and most effective method of donating.
        Organisations on the ground know what items and quantities are needed,
        often buy in bulk with discounts and, if possible, purchase through
        businesses local to the disaster, which supports economic recovery.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Confirm what donations are needed.</h4>
      <p>
        Unneeded and unsolicited goods burden local organisations’ ability to
        meet survivors’ confirmed needs, drawing away valuable volunteer labor,
        transportation and warehouse space.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-ink">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#check_circle"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">
        Talk to trusted organisations about volunteering.
      </h4>
      <p>
        Financial contributions to recognised disaster relief organisations are
        the fastest, most flexible and most effective method of donating.
        Organisations on the ground know what items and quantities are needed,
        often buy in bulk with discounts and, if possible, purchase through
        businesses local to the disaster, which supports economic recovery.
      </p>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Custom size with rich content</h3>
    <p class="margin-bottom-2">Here are a few easy ways you can help reduce energy use and costs while spending more time at home.</p>
    <ul class="ds-icon-list ds-icon-list--size-lg">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Let the sun shine.</h4>
      <p>
        On sunny days, open your curtains to allow the sun to naturally warm the
        rooms of your home without using electricity. Natural sunlight can also
        lift your mood to help brighten your day. On warm days, close your
        curtains to help keep your house cool.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Adjust your schedule.</h4>
      <p>
        Instead of running high-energy-use appliances such as dishwashers and
        clothes dryers during mid-afternoon or early evening hours, operate them
        early in the morning or late at night. Some utilities charge less at
        off-peak times, which will help reduce your costs.
      </p>
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-green">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#attach_money"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <h4 class="ds-icon-list__title">Fill it up.</h4>
      <p>
        Wash full loads, whether it’s clothes or dishes. Washing multiple small
        loads means you’re using and heating more water, which can increase your
        expenses. Using cold water for clothes washing can also help lower your
        costs.
      </p>
    </div>
  </li>
</ul>
  </div>
</div>
<div class="grid-row grid-gap">
  <div class="tablet:grid-col">
    <h3 class="site-preview-heading border-top-1px border-base-light padding-top-1">Custom size</h3>
    <ul class="ds-icon-list ds-icon-list--size-lg">
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Timing.</span> Is now the right time to start a
      business?
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Funding.</span> Do I have enough money to launch a
      business?
    </div>
  </li>
  <li class="ds-icon-list__item">
    <div class="ds-icon-list__icon text-blue">
      <svg class="ds-icon" aria-hidden="true" role="img">
        <use href="/assets/icons.svg#help"></use>
      </svg>
    </div>
    <div class="ds-icon-list__content">
      <span class="text-bold">Need.</span> Will this business fill a real need
      for my customers?
    </div>
  </li>
</ul>
  </div>
</div>
```

## Guidance

### When to use the icon list component

- **Do-and-don’t lists.** Icon lists help reinforce the message of a list item using a visual cue as a progressive enhancement. This can be effective in a list, or pair of lists, that describe actions users should do or not do. A pair of icons with clear and opposite meaning, like `check_circle` () and `cancel` (), create an effective do-and-don’t list.
- **Features and metadata.** Use an icon list to enhance a list of features, like a campsite’s amenities or other lists where icons might help users understand content at a glance.
- **Important tasks or requirements.** Use an icon list to help users find, distinguish, and verify related steps or tasks that can be completed in any order, like a checklist of items to pack or documents to complete.
- **Printable checklists.** Users may wish to print a page and use it as a physical checklist. This kind of static checklist is not an interactive form. Use an icon like `check_box_outline_blank` () to provide a space for physical checking.

### When to consider something else

- **Multi-step forms or wizards.** The [step indicator](step-indicator.md) is best for communicating progress through a form or process that spans several different pages.
- **Sequential steps.** Use a standard ordered list or [process list](process-list.md) if the items must be completed sequentially.
- **Using complex iconography or graphics.** Use the graphic list if you plan on using different large, complex, or multicolored images with each list item. The icon should only reinforce the text of the list item. If the image needs to convey unique meaning, this is a job for an illustration not an icon.
- **Improving readability of running text.** The standard [unordered list](list.md) is best for displaying simple lists that are part of running text.

### Usability guidance

- **Use consistent headings.** Headings should be written with parallel structure. For example, start each with an action verb. When possible, keep headings short enough to fit on one or two lines.
- **Add rich content sparingly.** Each list item can display rich text content like HTML, images, and even other components. Be succinct. Too much complexity distracts from the impact of an icon list.
- **Use similar icons.** Use the same icon for each list item unless variation is meaningful, as with our `check_circle` icon () and `cancel` icon (). Icons should come from the same icon library and have a similar look and feel.

### Accessibility guidance

Test the icon list component in your own project.

The design system tested the icon list component for accessibility. You should test your implementation, too.

[Use icon list accessibility tests](#accessibility-tests)

- **Don’t rely on the icons alone to convey meaning.** Use text and context to establish the meaning of your list, and use the icon to reinforce that meaning as a progressive enhancement.
- **Use colours with accessible contrast.** While the icons in an icon list might be considered decorative progressive enhancement, aim for accessible AA contrast. This assures legibility on printed pages as well.
- **Hide most icons from screen readers.** This component uses the `aria-hidden="true"` and `role=”img”` attributes because the icons are used solely as a visual progressive enhancement. The icon’s meaning is redundant with the list content.
- **If you wish to expose icons to screen readers:**
  - Provide descriptive text for each icon.

  - Remove the `aria-hidden="true"` attribute and add a `aria-labelledby` attribute with a value that matches the `id` of a title element added inside the svg.

    ``` html
    <a href="/example">
    <svg aria-labelledby="social-channel-two-title" role="img">
      <title id="social-channel-two-title">The service-design-system Social channel two account</title>
      <use href="/assets/icons.svg#social-channel-two"></use>
    </svg>
    </a>
    ```

### Using the icon list component

#### Icon list settings

| Variable                               | Description                       |
|----------------------------------------|-----------------------------------|
| ` $theme-icon-list-font-family `       | Font family of the content text.  |
| ` $theme-icon-list-title-font-family ` | Font family of the content title. |

#### Icon list variants

| Variant                                          | Description                                                                                                                                              |
|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-icon-list--[color]`                         | Change the colour of all the list’s icons by updating \[colour\] to any theme or state colour token.                                                     |
| `ds-icon-list--size-[size]`                      | Change the size of the text and icon by updating \[size\] to a font size token.                                                                          |
| `[responsive_variant]:ds-icon-list--size-[size]` | Add a responsive breakpoint prefix separated with a `:` to target a utility at a responsive breakpoint and higher, following a mobile-first methodology. |

## Package

- **Package usage:** `@forward "ds-icon-list";`
- **Dependencies:** `service-design-system-fonts`, `ds-input`

## Component semantics contract

Version 1.0 for web services. **Task:** Read evidence requirements with supporting icons. Source: PSDS-DOC-0025 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a semantic list and visible text for each item. Hide redundant icons from assistive technology and supply text for any extra meaning.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read down the list | Each requirement is heard or read once, with any meaningful status attached to the correct item. | Exercise this scenario in the host service and compare the observed result. |
| View without icons | The requirements and their order remain understandable. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0245](#psds-test-0245) — Text and icons retain functionality when screen is magnified.
- [PSDS-TEST-0246](#psds-test-0246) — Screen reader announces icon meaning and purpose when needed.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0240"></a>`PSDS-TEST-0240` <a id="psds-req-0263"></a>`PSDS-REQ-0263` **Descriptive alt text identifies icon purpose.** When you view icons in an icon list component, you can mouse over an icon to see its meaning or purpose. Decorative icons will have no alt text.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0241"></a>`PSDS-TEST-0241` <a id="psds-req-0264"></a>`PSDS-REQ-0264` **Colour alone is not used to convey information.** When you view an icon list, you never have to rely on colour alone to understand the meaning of the icons being used.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0242"></a>`PSDS-TEST-0242` <a id="psds-req-0265"></a>`PSDS-REQ-0265` **Icons meet colour contrast requirements.** When you look at an icon list and use ANDI or another colour contrast analyzer to look at the hex numbers, contrast between the icons and the background is at least 3:1.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0243"></a>`PSDS-TEST-0243` <a id="psds-req-0266"></a>`PSDS-REQ-0266` **Icon list content is written in plain language.** When you read the content in the icon list, the information is easy to understand. Content is written at the appropriate level for the audience.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.1.5 Reading level](https://www.w3.org/TR/WCAG21/#reading-level)

- <a id="psds-test-0244"></a>`PSDS-TEST-0244` <a id="psds-req-0267"></a>`PSDS-REQ-0267` **Icons used in an icon list are used the same way across the site.** When you see or tab to any icon list, icons used will always be represent the same thing in other lists on other parts of the website.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the icon list component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0245"></a>`PSDS-TEST-0245` <a id="psds-req-0268"></a>`PSDS-REQ-0268` **Text and icons retain functionality when screen is magnified.** When you zoom in to 200%, icons and text are readable and retain all of their functionality.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the icon list component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0246"></a>`PSDS-TEST-0246` <a id="psds-req-0269"></a>`PSDS-REQ-0269` **Screen reader announces icon meaning and purpose when needed.** When you listen to icon descriptions in a list using a screen reader, you can understand their meaning. Alt text descriptions indicate purpose.

  **This test is only relevant if your icons have meaning and you choose to expose them to screen readers. Visit [icon list accessibility guidance](#accessibility-guidance) for more information.** Be sure to test this in your project.

  WCAG [1.3.6 Identify purpose](https://www.w3.org/TR/WCAG21/#identify-purpose)
