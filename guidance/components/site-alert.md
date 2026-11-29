# Site alert

Document ID: `PSDS-DOC-0045`

A site alert communicates urgent sitewide information.

## About the site alert component

When your service provider has urgent information to share with the public, it’s essential that it stands out from other content on the site. A site alert prominently displays critical, time-sensitive warnings or directions across every page so that users see it whenever they visit the site. Using the same site alert treatment across service provider helps create a consistent and predictable way for users to find urgent information across all public service websites.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Standard informational site alert</h3>
<section class="ds-site-alert ds-site-alert--info" aria-label="Site alert,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Short alert message</h4>
      <p class="ds-alert__text">
        Additional context and followup information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Standard emergency site alert</h3>
<section class="ds-site-alert ds-site-alert--emergency" aria-label="Site alert,,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Emergency alert message</h4>
      <p class="ds-alert__text">
        Additional context and followup information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Site alert with no header</h3>
<section class="ds-site-alert ds-site-alert--emergency ds-site-alert--no-heading" aria-label="Site alert,,,,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Site alert with list </h3>
<section class="ds-site-alert ds-site-alert--emergency" aria-label="Site alert,,,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Emergency alert message</h4>
      <ul class="ds-list">
        <li>
          The primary emergency message and
          <a class="ds-link" href="/example">a link</a> for
          supporting context.
        </li>
        <li>
          Another message,
          <a class="ds-link" href="/example">and another link</a>.
        </li>
        <li>A final emergency message.</li>
      </ul>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Slim site alert</h3>
<section class="ds-site-alert ds-site-alert--emergency ds-site-alert--slim" aria-label="Site alert,,,,,,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Site alert with no icon</h3>
<section class="ds-site-alert ds-site-alert--emergency ds-site-alert--no-icon" aria-label="Site alert,,,,,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
```

### Code examples

``` html
<h3 class="site-preview-heading">Standard informational site alert</h3>

<section class="ds-site-alert ds-site-alert--info" aria-label="Site alert,">
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Short alert message</h4>
      <p class="ds-alert__text">
        Additional context and followup information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>

<h3 class="site-preview-heading">Standard emergency site alert</h3>

<section
  class="ds-site-alert ds-site-alert--emergency"
  aria-label="Site alert,,"
>
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Emergency alert message</h4>
      <p class="ds-alert__text">
        Additional context and followup information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>

<h3 class="site-preview-heading">Site alert with no header</h3>

<section
  class="ds-site-alert ds-site-alert--emergency ds-site-alert--no-heading"
  aria-label="Site alert,,,,"
>
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>

<h3 class="site-preview-heading">Site alert with list </h3>

<section
  class="ds-site-alert ds-site-alert--emergency"
  aria-label="Site alert,,,"
>
  <div class="ds-alert">
    <div class="ds-alert__body">
      <h4 class="ds-alert__heading">Emergency alert message</h4>
      <ul class="ds-list">
        <li>
          The primary emergency message and
          <a class="ds-link" href="/example">a link</a> for
          supporting context.
        </li>
        <li>
          Another message,
          <a class="ds-link" href="/example">and another link</a>.
        </li>
        <li>A final emergency message.</li>
      </ul>
    </div>
  </div>
</section>
<h3 class="site-preview-heading">Slim site alert</h3>

<section
  class="ds-site-alert ds-site-alert--emergency ds-site-alert--slim"
  aria-label="Site alert,,,,,,"
>
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>

<h3 class="site-preview-heading">Site alert with no icon</h3>

<section
  class="ds-site-alert ds-site-alert--emergency ds-site-alert--no-icon"
  aria-label="Site alert,,,,,"
>
  <div class="ds-alert">
    <div class="ds-alert__body">
      <p class="ds-alert__text">
        <strong>Short alert message.</strong> Additional context and followup
        information including
        <a class="ds-link" href="/example">a link</a>.
      </p>
    </div>
  </div>
</section>
```

## Guidance

### When to use the site alert component

- **Critical system notifications.** Use a site alert to deliver a static system status update, such as notices about unavailable services or content. Site alerts should appear by default and not in response to an action.
- **Messages that should be displayed on every page.** A site alert makes critical information obvious and findable on every page.

### When to consider something else

- **Responding to user actions.** Use the [alert](alert.md) component for page-level validation messages (like error messages on a form) or to inform a user that a task was completed successfully.
- **Validating form input.** On most forms, especially longer forms, validation messages should appear inline with error messages at the top of the form.

### Usability guidance

- **Place prominently.** Use a full-width site alert positioned near the top of the page so it’s one of the first things users see.
- **Avoid stacking multiple site alerts.** If you need to convey more than one message, provide a list of links within a single site alert instead of multiple, stacked alerts.
- **Avoid overwhelming use of color.** It may be tempting to make heavy use of bright red or orange to draw attention to an emergency-related site alert. However, these colours can produce strong negative emotional reactions such as fear or panic. Positioning the banner at the top of the screen provides enough weight that such strong colours may not be necessary.

### Accessibility guidance

Test the site alert component in your own project.

The design system tested the site alert component for accessibility. You should test your implementation, too.

[Use site alert accessibility tests](#accessibility-tests)

- **Don’t visually hide alert messages and then make them visible when they are needed.** Users of older assistive technologies may still be able to perceive hidden alert messages. Fully remove alert messages when they’re not needed.
- **Include a descriptive ARIA label.** Add an `aria-label` or `aria-labelledby` attribute to the `.ds-site-alert` element to ensure that your site alert appears in the landmarks menu. A well-written label can help assistive technology users easily find and understand the top-level information of your site alert.
- **Add an ARIA role to dynamically-updated site alerts.** For important, time-sensitive site alerts that will receive new content mid-session, for example if your site pushes out an updated emergency alert, add an ARIA `role` attribute that will notify users of changes. To do this, choose the appropriate `role` from the [ARIA roles table](#site-alert-aria-roles) and add it to the `.ds-site-alert` element.

#### Site alert ARIA roles

| Attribute       | Use Case                                                                                                                          |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------|
| `role="alert"`  | Important messages that demand the user's immediate attention. Use this role sparingly because it interrupts the user's workflow. |
| `role="status"` | Messages that provide advisory information but do not have the same urgency as alerts.                                            |

Reference: [WAI-ARIA](https://www.w3.org/TR/wai-aria-1.1/#alert)

### Using the site alert component

#### Site alert settings

| Variable                        | Description                              |
|---------------------------------|------------------------------------------|
| ` $theme-site-alert-max-width ` | Maximum width of the site alert content. |

#### Site alert variants

| Variant                     | Description                                  |
|-----------------------------|----------------------------------------------|
| `.ds-site-alert--info`      | Displays an information site alert.          |
| `.ds-site-alert--emergency` | Displays an emergency site alert.            |
| `.ds-site-alert--slim`      | Display a slimmer version of the site alert. |
| `.ds-site-alert--no-icon`   | Display an site alert without an icon.       |

## Package

- **Package usage:** `@forward "ds-site-alert";`
- **Dependencies:** `ds-alert`

## Component semantics contract

Version 1.0 for web services. **Task:** Find out about a service-wide disruption. Source: PSDS-DOC-0045 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a named region with a heading, consequence and route to updates. Choose announcement urgency according to when the message appears.

| Trigger | Expected experience | Verification |
|---|---|---|
| Load a page during disruption | The message is discoverable early in reading order and gives a concrete next step. | Exercise this scenario in the host service and compare the observed result. |
| Change the disruption notice during use | Communicate the update once at the appropriate urgency while preserving focus on the current task. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0445](#psds-test-0445) — Screen reader announces site alert region.
- [PSDS-TEST-0446](#psds-test-0446) — Screen reader announces role values.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0439"></a>`PSDS-TEST-0439` <a id="psds-req-0460"></a>`PSDS-REQ-0460` **Colour alone is not used to convey meaning.** When viewing a site alert, you never have to rely on colour alone to determine part of its meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0440"></a>`PSDS-TEST-0440` <a id="psds-req-0461"></a>`PSDS-REQ-0461` **Site alert content meets colour contrast requirements.** When you use ANDI colour contrast analyzer on the alert, the contrast between the text and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0441"></a>`PSDS-TEST-0441` <a id="psds-req-0462"></a>`PSDS-REQ-0462` **All headings are clear and descriptive.** When you view the site alert, the heading is clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0442"></a>`PSDS-TEST-0442` <a id="psds-req-0463"></a>`PSDS-REQ-0463` **The site alert icon has a consistent meaning across pages.** When you use a screen reader or view the page, the site alert’s icon and layout convey similar meaning across all pages where its used.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the site alert component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0443"></a>`PSDS-TEST-0443` <a id="psds-req-0464"></a>`PSDS-REQ-0464` **Site alert remains visible and functional when screen is magnified.** When you zoom to 400%, you can still read content in the alert and surrounding area easily.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the site alert component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0444"></a>`PSDS-TEST-0444` <a id="psds-req-0465"></a>`PSDS-REQ-0465` **Screen reader announces the site alert in logical order.** When you use a screen reader and reach the site alert, the content in the alert follows the visual location on the page and is not announced out of order. Note: By default the site alert should be the first thing heard and coded with `role="alert"` or `aria-live="assertive"`.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0445"></a>`PSDS-TEST-0445` <a id="psds-req-0466"></a>`PSDS-REQ-0466` **Screen reader announces site alert region.** When using a screen reader to access a site alert, you hear the role of the region or landmark announced.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.6 Identify purpose](https://www.w3.org/TR/WCAG21/#identify-purpose)

- <a id="psds-test-0446"></a>`PSDS-TEST-0446` <a id="psds-req-0467"></a>`PSDS-REQ-0467` **Screen reader announces role values.** When you use a screen reader to access a site alert, you hear the appropriate role announced. For example, time-sensitive alerts with `role="alert"` will announce “alert”.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
