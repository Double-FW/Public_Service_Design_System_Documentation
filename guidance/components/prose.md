# Prose

Document ID: `PSDS-DOC-0039`

Format a block of running text.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="ds-line-length-example">
  <h3 class="site-preview-heading margin-top-0">Line length</h3>
  <section class="typography-example ds-prose margin-top-1">
    <p>
      <strong>75 characters (68ex) max-width:</strong> Example Park is
      set within California’s Sierra Nevada mountains. It’s famed for its giant,
      ancient sequoias, and for Tunnel View, the iconic vista of towering
      Bridalveil Fall and the granite cliffs of El Capitan and Half Dome.
    </p>
  </section>
</div>
<h3 class="site-preview-heading">Spacing</h3>
<section class="example-spacing ds-prose margin-top-1 font-sans-sm measure-3 bg-primary-lighter">
  <h1>Page heading</h1>
  <p class="ds-intro">
    Example Park straddles the border of the northern region
    and the southern region.
  </p>
  <h2>Section heading</h2>
  <h3>Section of the page</h3>
  <p>
    The sprawling landscape encompasses lush forests and an abundance of
    wildflowers that bloom year-round. Streams, rivers and waterfalls appear
    along hiking routes that include a segment of the Appalachian Trail.
  </p>
  <h4>Subsection of the page</h4>
  <p>
    World renowned for its diversity of plant and animal life, the beauty of its
    ancient mountains, and the quality of its remnants of Southern Appalachian
    mountain culture, this is a popular park.
  </p>
  <p>
    Right now scientists think that we only know about 17 percent of the plants
    and animals that live in the park, or about 17,000 species of a probable
    100,000 different organisms.
  </p>
  <h5>Subsection of the page</h5>
  <p>
    Entrance to Example Park is free. The park is one of
    the few national parks where no entrance fees are charged.
  </p>
  <ul>
    <li>Unordered list item</li>
    <li>Unordered list item</li>
    <li>
      Unordered list item
      <ul>
        <li>Nested unordered list item</li>
        <li>
          Nested unordered list item
          <ul>
            <li>3rd level nesting</li>
            <li>3rd level nesting</li>
            <li>3rd level nesting</li>
          </ul>
        </li>
        <li>Nested unordered list item</li>
        <li>Nested unordered list item</li>
      </ul>
    </li>
  </ul>
  <p>
    Right now scientists think that we only know about 17 percent of the plants
    and animals that live in the park, or about 17,000 species of a probable
    100,000 different organisms.
  </p>
  <ol>
    <li>Ordered list item</li>
    <li>
      Ordered list item
      <ol>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
      </ol>
    </li>
    <li>Ordered list item</li>
  </ol>
  <table>
    <caption>
      Bordered table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          A document written during the service workshop outlining the
          rights that local women should be entitled to as citizens.
        </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</section>
```

### Code examples

``` html
<div class="ds-line-length-example">
  <h3 class="site-preview-heading margin-top-0">Line length</h3>
  <section class="typography-example ds-prose margin-top-1">
    <p>
      <strong>75 characters (68ex) max-width:</strong> Example Park is
      set within California’s Sierra Nevada mountains. It’s famed for its giant,
      ancient sequoias, and for Tunnel View, the iconic vista of towering
      Bridalveil Fall and the granite cliffs of El Capitan and Half Dome.
    </p>
  </section>
</div>
<h3 class="site-preview-heading">Spacing</h3>
<section
  class="example-spacing ds-prose margin-top-1 font-sans-sm measure-3 bg-primary-lighter"
>
  <h1>Page heading</h1>
  <p class="ds-intro">
    Example Park straddles the border of the northern region
    and the southern region.
  </p>
  <h2>Section heading</h2>
  <h3>Section of the page</h3>
  <p>
    The sprawling landscape encompasses lush forests and an abundance of
    wildflowers that bloom year-round. Streams, rivers and waterfalls appear
    along hiking routes that include a segment of the Appalachian Trail.
  </p>
  <h4>Subsection of the page</h4>
  <p>
    World renowned for its diversity of plant and animal life, the beauty of its
    ancient mountains, and the quality of its remnants of Southern Appalachian
    mountain culture, this is a popular park.
  </p>
  <p>
    Right now scientists think that we only know about 17 percent of the plants
    and animals that live in the park, or about 17,000 species of a probable
    100,000 different organisms.
  </p>
  <h5>Subsection of the page</h5>
  <p>
    Entrance to Example Park is free. The park is one of
    the few national parks where no entrance fees are charged.
  </p>
  <ul>
    <li>Unordered list item</li>
    <li>Unordered list item</li>
    <li>
      Unordered list item
      <ul>
        <li>Nested unordered list item</li>
        <li>
          Nested unordered list item
          <ul>
            <li>3rd level nesting</li>
            <li>3rd level nesting</li>
            <li>3rd level nesting</li>
          </ul>
        </li>
        <li>Nested unordered list item</li>
        <li>Nested unordered list item</li>
      </ul>
    </li>
  </ul>
  <p>
    Right now scientists think that we only know about 17 percent of the plants
    and animals that live in the park, or about 17,000 species of a probable
    100,000 different organisms.
  </p>
  <ol>
    <li>Ordered list item</li>
    <li>
      Ordered list item
      <ol>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
        <li>Nested ordered list item</li>
      </ol>
    </li>
    <li>Ordered list item</li>
  </ol>
  <table>
    <caption>
      Bordered table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          A document written during the service workshop outlining the
          rights that local women should be entitled to as citizens.
        </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</section>
<style scoped>
  .example-spacing * {
    background-color: white;
  }
</style>
```

## Guidance

### Accessibility guidance

Test the prose component in your own project.

The design system tested the prose component for accessibility. You should test your implementation, too.

[Use prose accessibility tests](#accessibility-tests)

### Using the prose component

- `ds-prose` is meant for blocks of text where it’s more difficult to add custom classes to individual elements, like a blog post where the content is coming out of markdown or a CMS.
- Adding `ds-prose` to any container adds the design system default heading and body text styling to the following **direct-child elements**:
  - `h1`-`h6`
  - `p`
  - `ul` and `ol`, *plus* child `li`
  - `table`, *plus* child `thead`, `th`, `td`, and `caption`
- Customise line-length by changing the value of `$theme-text-measure` and `$theme-lead-measure` in your the design system settings configuration. Each setting accepts a measure token.
  - `$theme-text-measure`
  - `$theme-lead-measure`

#### Prose settings

*This component has no settings.*

#### Prose variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-prose";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Read and navigate an explanation of eligibility. Source: PSDS-DOC-0039 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use paragraphs, meaningful headings, lists and native links matching the content structure.

| Trigger | Expected experience | Verification |
|---|---|---|
| Navigate by heading | The heading sequence conveys the structure and each section has a meaningful title. | Exercise this scenario in the host service and compare the observed result. |
| Enlarge text or change spacing | The reading sequence is preserved and content remains readable without overlap. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0370](#psds-test-0370) — Users can navigate between sections using only a keyboard.
- [PSDS-TEST-0371](#psds-test-0371) — Heading levels are logical.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0368"></a>`PSDS-TEST-0368` <a id="psds-req-0389"></a>`PSDS-REQ-0389` **Content is written in plain language.** Content is easy to understand. It is written at the appropriate [grade level](https://www.w3.org/TR/WCAG21/#reading-level). Complex words are defined by a glossary or other method.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.1.5 Reading level](https://www.w3.org/TR/WCAG21/#reading-level)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the prose component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0369"></a>`PSDS-TEST-0369` <a id="psds-req-0390"></a>`PSDS-REQ-0390` **Text retains functionality when screen is magnified.** When you zoom in to 200%, text and tables with text retain all of their functionality.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the prose component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the prose.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0370"></a>`PSDS-TEST-0370` <a id="psds-req-0391"></a>`PSDS-REQ-0391` **Users can navigate between sections using only a keyboard.** You can navigate easily among headings, text sections, and links, even without a mouse.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the prose component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0371"></a>`PSDS-TEST-0371` <a id="psds-req-0392"></a>`PSDS-REQ-0392` **Heading levels are logical.** All header tags contain appropriate heading text that describes the content nested below it. Headings are nested appropriately. For example, there is only one `h1` per page, and no heading levels get skipped (e.g., no `h4`s nested directly under `h2`s without an `h3` between them).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
