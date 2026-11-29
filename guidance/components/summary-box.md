# Summary box

Document ID: `PSDS-DOC-0047`

A summary box highlights key information from a longer page or displays next steps.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<div class="ds-summary-box" role="region" aria-labelledby="summary-box-key-information">
  <div class="ds-summary-box__body">
    <h4 class="ds-summary-box__heading" id="summary-box-key-information">
      Key information
    </h4>
    <div class="ds-summary-box__text">
      <ul class="ds-list">
        <li>
          If you are under a winter storm warning,
          <a class="ds-summary-box__link" href="">find shelter</a> right away.
        </li>
        <li>
          Sign up for
          <a class="ds-summary-box__link" href="">your community’s warning system</a>.
        </li>
        <li>
          Learn the signs of, and basic treatments for,
          <a class="ds-summary-box__link" href="">frostbite</a> and
          <a class="ds-summary-box__link" href="">hypothermia</a>.
        </li>
        <li>
          Gather emergency supplies for your
          <a class="ds-summary-box__link" href="">home</a> and your
          <a class="ds-summary-box__link" href="">car</a>.
        </li>
      </ul>
    </div>
  </div>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<div
  class="ds-summary-box"
  role="region"
  aria-labelledby="summary-box-key-information"
>
  <div class="ds-summary-box__body">
    <h4 class="ds-summary-box__heading" id="summary-box-key-information">
      Key information
    </h4>
    <div class="ds-summary-box__text">
      <ul class="ds-list">
        <li>
          If you are under a winter storm warning,
          <a class="ds-summary-box__link" href="">find shelter</a> right away.
        </li>
        <li>
          Sign up for
          <a class="ds-summary-box__link" href=""
            >your community’s warning system</a
          >.
        </li>
        <li>
          Learn the signs of, and basic treatments for,
          <a class="ds-summary-box__link" href="">frostbite</a> and
          <a class="ds-summary-box__link" href="">hypothermia</a>.
        </li>
        <li>
          Gather emergency supplies for your
          <a class="ds-summary-box__link" href="">home</a> and your
          <a class="ds-summary-box__link" href="">car</a>.
        </li>
      </ul>
    </div>
  </div>
</div>
```

## Guidance

### When to use the summary box component

- **Summarise dense content.** If your page contains a lot of information, use the summary box to call out 3-5 key details that readers shouldn’t miss.
- **Highlight a short, actionable list.** If the page content describes a few steps or a checklist of items to remember, collect them in a summary box. Use five bullet points or less.

### When to consider something else

- **Internal page navigation.** Don’t use a summary box as a table of contents. If you’re listing headings for internal page navigation, use a simple unordered list of jump links or side navigation.
- **Your page is short.** The summary box gives users quick access to the most important information on a long page. If your page isn’t that long, a recap may feel redundant.
- **Your list needs more detail.** Summary boxes should be short. Use a process list, graphic list, or icon list in the body of the article when:
  - There are more than five bullet points.
  - Bullet points are longer than 20 words.
  - Bullet points require a header, image, or button.
- **Alerts or callouts.** you’re highlighting something new, rather than surfacing details from further down the page, use the [alert](alert.md) component, such as the [informative status alert](alert.md).

### Usability guidance

- **Select, split, and sequence to prioritise critical information.** First, select the most important information from the page. Then, split up the information into logical parts. Finally, sequence the parts in an order that makes sense to the reader.
- **Link to more information.** We suggest linking to further reading on the same page using an anchor link. To do this without confusing your readers, do your best to explain where the link will take them in the hyperlinked text and reiterate it with the subsequent heading.
- **Use smooth scrolling.** Show the reader that they haven’t left the page with smooth scrolling. If you opt for smooth scrolling, ensure the focus state is transferred appropriately.
- **Give the user a way to get back.** Provide a “back to top” link or sticky internal navigation.

### Accessibility guidance

Test the summary box component in your own project.

The design system tested the summary box component for accessibility. You should test your implementation, too.

[Use summary box accessibility tests](#accessibility-tests)

- **Write for your audience.** The summary box is meant to make it easier to understand page content. Don’t leave readers without access to critical information. Check your writing level to ensure it’s easy to read. Search for “readability level tool” to find tools that assess reading level.

### Using the summary box component

#### Summary box settings

| Variable                                | Description                                                                                                                                                                          |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-summary-box-background-color ` | Background colour of the Summary box.                                                                                                                                                |
| ` $theme-summary-box-border-color `     | Colour the border around the Summary box.                                                                                                                                            |
| ` $theme-summary-box-border-width `     | Width of the border around the Summary box.                                                                                                                                          |
| ` $theme-summary-box-border-radius `    | Border radius of the summary box.                                                                                                                                                    |
| ` $theme-summary-box-font-family `      | Font family of the content text.                                                                                                                                                     |
| ` $theme-summary-box-link-color `       | Colour of the links inside the content text. When set to “default”, links will get one of three values, based on contrast: \$theme-link-color, \$theme-link-reverse-color, or “ink”. |
| ` $theme-summary-box-text-color `       | Colour of the content text. When set to “default”, text will get one of two values, based on contrast: `$theme-text-reverse-color` or `$theme-text-color`.                           |

#### Summary box variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-summary-box";`
- **Dependencies:** `service-design-system-fonts`, `ds-list`

## Component semantics contract

Version 1.0 for web services. **Task:** Find key eligibility conditions. Source: PSDS-DOC-0047 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a descriptive heading and structured content in a labelled region where appropriate. Give any next-step link a meaningful name.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read the summary in isolation | The conditions and next action make sense without surrounding layout. | Exercise this scenario in the host service and compare the observed result. |
| Follow the next-step link | Keyboard focus is visible and the named destination matches the action. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0462](#psds-test-0462) — Keyboard actions can access all summary box functionality.
- [PSDS-TEST-0463](#psds-test-0463) — Screen reader announces summary box region.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0456"></a>`PSDS-TEST-0456` <a id="psds-req-0477"></a>`PSDS-REQ-0477` **Summary box headings are in the correct heading structure of the page.** When you navigate to a summary box, you can see (and hear with a screen reader) that headings follow proper heading structure within the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0457"></a>`PSDS-TEST-0457` <a id="psds-req-0478"></a>`PSDS-REQ-0478` **Summary box background and text meet contrast requirements.** When you use a colour contrast checker to view the summary box, the text and background within it have at least a 4.5:1 contrast.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0458"></a>`PSDS-TEST-0458` <a id="psds-req-0479"></a>`PSDS-REQ-0479` **Links provide direct location description.** When you read the text of any link in the summary box, you can understand where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0459"></a>`PSDS-TEST-0459` <a id="psds-req-0480"></a>`PSDS-REQ-0480` **All headings are clear and descriptive.** When you view the summary box, the headings are clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0460"></a>`PSDS-TEST-0460` <a id="psds-req-0481"></a>`PSDS-REQ-0481` **Summary box content is written in plain language.** When you read the content in the summary box, the information is easy to understand. Content is written at the appropriate level for the audience.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.1.5 Reading level](https://www.w3.org/TR/WCAG21/#reading-level)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the summary box component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0461"></a>`PSDS-TEST-0461` <a id="psds-req-0482"></a>`PSDS-REQ-0482` **Summary box content is visible and functional when screen is magnified.** When you zoom in to 200% in a summary box, text is still readable, legible, and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the summary box component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the summary box.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0462"></a>`PSDS-TEST-0462` <a id="psds-req-0483"></a>`PSDS-REQ-0483` **Keyboard actions can access all summary box functionality.** You can engage with any links provided in a summary box and perform all other functions in the component using only your keyboard.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the summary box component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0463"></a>`PSDS-TEST-0463` <a id="psds-req-0484"></a>`PSDS-REQ-0484` **Screen reader announces summary box region.** When using a screen reader to access the summary box, you hear “summary box” (or region in JAWS).

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
