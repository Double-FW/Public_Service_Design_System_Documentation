# Process list

Document ID: `PSDS-DOC-0038`

A process list displays the steps or stages of important instructions or processes.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Start a process</h4>
    <p class="margin-top-05">
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque.
    </p>
    <ul>
      <li>
        Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
        ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
        lorem non turpis.
      </li>
      <li>
        Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
        condimentum.
      </li>
      <li>Aliquam erat volutpat. Sed quis velit.</li>
    </ul>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Proceed to the second step</h4>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien.
    </p>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Complete the step-by-step process</h4>
    <p>
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
  </li>
</ol>
<h3 class="site-preview-heading">No text and custom sizing</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item padding-bottom-4">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Start a process.
    </p>
  </li>
  <li class="ds-process-list__item padding-bottom-4">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Proceed to the second step.
    </p>
  </li>
  <li class="ds-process-list__item">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Complete the step-by-step process.
    </p>
  </li>
</ol>
<h3 class="site-preview-heading">Custom sizing</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item padding-bottom-4">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Start a process.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum.
    </p>
  </li>
  <li class="ds-process-list__item padding-bottom-4">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Proceed to the second step.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat.
    </p>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Complete the step-by-step process.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque.
    </p>
  </li>
</ol>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Start a process</h4>
    <p class="margin-top-05">
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque.
    </p>
    <ul>
      <li>
        Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
        ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
        lorem non turpis.
      </li>
      <li>
        Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
        condimentum.
      </li>
      <li>Aliquam erat volutpat. Sed quis velit.</li>
    </ul>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Proceed to the second step</h4>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien.
    </p>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading">Complete the step-by-step process</h4>
    <p>
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
  </li>
</ol>

<h3 class="site-preview-heading">No text and custom sizing</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item padding-bottom-4">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Start a process.
    </p>
  </li>
  <li class="ds-process-list__item padding-bottom-4">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Proceed to the second step.
    </p>
  </li>
  <li class="ds-process-list__item">
    <p class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Complete the step-by-step process.
    </p>
  </li>
</ol>

<h3 class="site-preview-heading">Custom sizing</h3>
<ol class="ds-process-list">
  <li class="ds-process-list__item padding-bottom-4">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Start a process.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum.
    </p>
  </li>
  <li class="ds-process-list__item padding-bottom-4">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Proceed to the second step.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat.
    </p>
  </li>
  <li class="ds-process-list__item">
    <h4 class="ds-process-list__heading font-sans-xl line-height-sans-1">
      Complete the step-by-step process.
    </h4>
    <p class="font-sans-lg margin-top-1 text-light">
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque.
    </p>
  </li>
</ol>
```

## Guidance

### When to use the process list component

- **Displaying high-level sequential steps.** Use process lists to create a clear hierarchy and help users easily differentiate between individual steps or stages in a process.

### When to consider something else

- **Multi-page forms or wizards.** Use the [step indicator](step-indicator.md) component to help users work through a form or process that spans several different pages.
- **When showing current status or progress.** Use the [step indicator](step-indicator.md) component to show the user the current step in a multi-step process.
- **In-page navigation.** Use the [side navigation](side-navigation.md) component to display the “sub-navigation” within a section or page of the website.
- **The steps are non-sequential.** Use [unordered lists](list.md), graphic lists (coming soon), or icon lists (coming soon) to display text that doesn’t have a clear, logical order to it.
- **The listed content is meant to improve readability of a complex sentence.** Use the [ordered and unordered list](list.md) components to break up sentences and paragraphs with lists. These lists are part of the general content of the page and don’t need the typographical hierarchy or visual impact of the process list.

### Usability guidance

- **Be thoughtful about the number of steps.** A process list should include between three and ten steps to prevent it from getting too unwieldy or confusing.
- **Use consistent headings.** Headings should be written with a parallel structure (e.g., all start with an action verb, etc.), including consistent end punctuation, and should be short enough to fit on one line, if possible.
- **Add other types of content as needed.** The body of each list item can be used to display additional rich text content including HTML, images, and other components like buttons, images, simple lists, links, and tables.

### Accessibility guidance

Test the process list component in your own project.

The design system tested the process list component for accessibility. You should test your implementation, too.

[Use process list accessibility tests](#accessibility-tests)

- **Use semantic heading levels.** Though our default code uses an `<h4>`, use the correct heading level with the class name `ds-process-list__heading` in your own implementation.

### Using the process list component

- **Use counters to reinforce step progression.** The counter pattern (step numbers in a circle) attracts more attention to the indicator bar, but more strongly communicates step-by-step progression. Use counters when you want to reinforce step progression. Omit them if testing proves that this reinforcement is unnecessary for your audience.
- **Omit labels with verbose content.** Aim for clear and crisp labels. Omit labels to save space or if the step names are too long to comfortably fit in the step indicator.
- **Use the centred variant with centred content and headings.** The centred variant is designed to complement centred content and headings. If you have left-aligned content and headings, use the default alignment.
- **Centre the heading with utilities.** Use the `flex-justify-center` utility on `ds-step-indicator__header` to centre the heading.
- **Centred counters need narrower gaps and a thinner segment.** If you use a centred variant with counters, you should use a narrower gap (2px is a good starting point) to increase the continuity between segments. A narrower counter gap (again, 2px is a good starting point) can also improve legibility. Centred counters can also benefit from a thinner segment, as the centred variant focusses emphasis on the counter instead of the segment.
- **Pending text should use gray.** Pending text should use the grey family that complements the background and the pending segment colors. Use warm greys with warm backgrounds and segments, and cool greys with cool backgrounds and segments.
- **Pending segments can use grey or complete family.** Pending segments can use grey, just as with pending text, but they can also use a light grade of the complete colour family.
- **The current colour can be a contrast color.** The current colour can be in the same family as the complete colour or it can be a contrast colour that distinguishes itself from the complete color.
- **Thicker segments use wider counter gaps.** It can be distracting to use a thick segment with a narrow counter gap. Use a gap of at least 0.5 units on a 1 unit segment.
- **Avoid wide counter gaps.** Counter gaps cap improve legibility of the counters, but wide counter gaps hurt the overall continuity between the counters and the segments.

#### Process list settings

| Variable                                         | Description                                                                                                      |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| ` $theme-process-list-counter-background-color ` | Background colour of the counter circle.                                                                         |
| ` $theme-process-list-counter-border-color `     | Colour of the border around the counter circle.                                                                  |
| ` $theme-process-list-counter-border-width `     | Size of the border around the counter circle.                                                                    |
| ` $theme-process-list-counter-font-family `      | Font family of the counter text.                                                                                 |
| ` $theme-process-list-counter-font-size `        | Font size of the counter text.                                                                                   |
| ` $theme-process-list-counter-gap-color `        | Colour of gap between counter and connector. This should the same as the background colour behind the component. |
| ` $theme-process-list-counter-gap-width `        | Size of gap between counter and connector.                                                                       |
| ` $theme-process-list-counter-size `             | Size of the counter circle.                                                                                      |
| ` $theme-process-list-counter-text-color `       | Colour of the number text inside the counter circle.                                                             |
| ` $theme-process-list-connector-color `          | Colour of the connector line between counter circles.                                                            |
| ` $theme-process-list-connector-width `          | Width of the connector line between counter circles.                                                             |
| ` $theme-process-list-font-family `              | Font family of the content text.                                                                                 |
| ` $theme-process-list-font-size `                | Font size of the content text.                                                                                   |
| ` $theme-process-list-heading-color `            | Colour of the heading text.                                                                                      |
| ` $theme-process-list-heading-font-family `      | Font family of the heading text.                                                                                 |
| ` $theme-process-list-heading-font-size `        | Font size of the heading text.                                                                                   |

#### Process list variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-process-list";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Understand how to complete a service process. Source: PSDS-DOC-0038 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use an ordered list with a meaningful heading for each stage. Use nested lists only for subordinate tasks.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read the stages in order | Stage names, instructions and subordinate steps stay associated. | Exercise this scenario in the host service and compare the observed result. |
| Follow a stage action | The link identifies its purpose and the person can return to the process instructions. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0366](#psds-test-0366) — Screen reader announces list name and nested lists.
- [PSDS-TEST-0367](#psds-test-0367) — Screen reader announces location of process list and order of steps to match visual order on screen.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0362"></a>`PSDS-TEST-0362` <a id="psds-req-0383"></a>`PSDS-REQ-0383` **Headings are structured in a logical order.** When you interact with a process list, you understand headings move in a logical order. For example, headings move from `h2` to `h3`.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0363"></a>`PSDS-TEST-0363` <a id="psds-req-0384"></a>`PSDS-REQ-0384` **Circled numbers, text, and background in the process list meet colour contrast requirements.** When you use a colour contrast checker to view the process list, contrast between text, the number colour and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0364"></a>`PSDS-TEST-0364` <a id="psds-req-0385"></a>`PSDS-REQ-0385` **All headings are clear and descriptive.** When you view the process list, the headings are clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0365"></a>`PSDS-TEST-0365` <a id="psds-req-0386"></a>`PSDS-REQ-0386` **Step content is written in plain language.** When you read content and steps in the process list, the information is easy to understand. Steps are written at the appropriate level for the audience.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.1.5 Reading level](https://www.w3.org/TR/WCAG21/#reading-level)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the process list component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0366"></a>`PSDS-TEST-0366` <a id="psds-req-0387"></a>`PSDS-REQ-0387` **Screen reader announces list name and nested lists.** When you interact with a process list with a screen reader, you hear the list label, the list item names, and how many list items there are.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0367"></a>`PSDS-TEST-0367` <a id="psds-req-0388"></a>`PSDS-REQ-0388` **Screen reader announces location of process list and order of steps to match visual order on screen.** When you use a screen reader to tab into the process list, the number of list items are announced before the first step in the process is described.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
