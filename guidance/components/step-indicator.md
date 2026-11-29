# Step indicator

Document ID: `PSDS-DOC-0046`

A step indicator updates users on their progress through a multi-step process.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<div class="ds-step-indicator">
  <ol class="ds-step-indicator__segments">
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Personal information <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Household status <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--current" aria-current="true">
      <span class="ds-step-indicator__segment-label">Supporting documents</span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Signature <span class="ds-sr-only">not completed</span></span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Review and submit <span class="ds-sr-only">not completed</span></span>
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span><span class="ds-step-indicator__heading-text">Supporting documents</span>
    </h4>
  </div>
</div>
<h3 class="site-preview-heading">No labels</h3>
<div class="ds-step-indicator ds-step-indicator--no-labels">
  <ol class="ds-step-indicator__segments">
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Personal information <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Household status <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--current">
      <span class="ds-step-indicator__segment-label">Supporting documents</span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Signature <span class="ds-sr-only">not completed</span></span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Review and submit <span class="ds-sr-only">not completed</span></span>
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span><span class="ds-step-indicator__heading-text">Supporting documents</span>
    </h4>
  </div>
</div>
<h3 class="site-preview-heading">Centred</h3>
<div class="ds-step-indicator ds-step-indicator--center">
  <ol class="ds-step-indicator__segments">
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Personal information <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Household status <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--current" aria-current="true">
      <span class="ds-step-indicator__segment-label">Supporting documents</span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Signature <span class="ds-sr-only">not completed</span></span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Review and submit <span class="ds-sr-only">not completed</span></span>
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span><span class="ds-step-indicator__heading-text">Supporting documents</span>
    </h4>
  </div>
</div>
<h3 class="site-preview-heading">Counters</h3>
<div class="ds-step-indicator ds-step-indicator--counters">
  <ol class="ds-step-indicator__segments">
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Personal information <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Household status <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--current" aria-current="true">
      <span class="ds-step-indicator__segment-label">Supporting documents</span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Signature <span class="ds-sr-only">not completed</span></span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Review and submit <span class="ds-sr-only">not completed</span></span>
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span><span class="ds-step-indicator__heading-text">Supporting documents</span>
    </h4>
  </div>
</div>
<h3 class="site-preview-heading">Small counters</h3>
<div class="ds-step-indicator ds-step-indicator--counters-sm">
  <ol class="ds-step-indicator__segments">
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Personal information <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--complete">
      <span class="ds-step-indicator__segment-label">Household status <span class="ds-sr-only">completed</span></span>
    </li>
    <li class="ds-step-indicator__segment ds-step-indicator__segment--current" aria-current="true">
      <span class="ds-step-indicator__segment-label">Supporting documents</span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Signature <span class="ds-sr-only">not completed</span></span>
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label">Review and submit <span class="ds-sr-only">not completed</span></span>
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span><span class="ds-step-indicator__heading-text">Supporting documents</span>
    </h4>
  </div>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<div class="ds-step-indicator">
  <ol class="ds-step-indicator__segments">
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Personal information <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Household status <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--current"
      aria-current="true"
    >
      <span class="ds-step-indicator__segment-label"
        >Supporting documents</span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Signature <span class="ds-sr-only">not completed</span></span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Review and submit <span class="ds-sr-only">not completed</span></span
      >
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"
        ><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span
      ><span class="ds-step-indicator__heading-text"
        >Supporting documents</span
      >
    </h4>
  </div>
</div>

<h3 class="site-preview-heading">No labels</h3>
<div class="ds-step-indicator ds-step-indicator--no-labels">
  <ol class="ds-step-indicator__segments">
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Personal information <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Household status <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--current"
    >
      <span class="ds-step-indicator__segment-label"
        >Supporting documents</span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Signature <span class="ds-sr-only">not completed</span></span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Review and submit <span class="ds-sr-only">not completed</span></span
      >
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"
        ><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span
      ><span class="ds-step-indicator__heading-text"
        >Supporting documents</span
      >
    </h4>
  </div>
</div>

<h3 class="site-preview-heading">Centred</h3>
<div class="ds-step-indicator ds-step-indicator--center">
  <ol class="ds-step-indicator__segments">
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Personal information <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Household status <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--current"
      aria-current="true"
    >
      <span class="ds-step-indicator__segment-label"
        >Supporting documents</span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Signature <span class="ds-sr-only">not completed</span></span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Review and submit <span class="ds-sr-only">not completed</span></span
      >
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"
        ><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span
      ><span class="ds-step-indicator__heading-text"
        >Supporting documents</span
      >
    </h4>
  </div>
</div>

<h3 class="site-preview-heading">Counters</h3>
<div class="ds-step-indicator ds-step-indicator--counters">
  <ol class="ds-step-indicator__segments">
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Personal information <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Household status <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--current"
      aria-current="true"
    >
      <span class="ds-step-indicator__segment-label"
        >Supporting documents</span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Signature <span class="ds-sr-only">not completed</span></span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Review and submit <span class="ds-sr-only">not completed</span></span
      >
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"
        ><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span
      ><span class="ds-step-indicator__heading-text"
        >Supporting documents</span
      >
    </h4>
  </div>
</div>

<h3 class="site-preview-heading">Small counters</h3>
<div class="ds-step-indicator ds-step-indicator--counters-sm">
  <ol class="ds-step-indicator__segments">
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Personal information <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--complete"
    >
      <span class="ds-step-indicator__segment-label"
        >Household status <span class="ds-sr-only">completed</span></span
      >
    </li>
    <li
      class="ds-step-indicator__segment ds-step-indicator__segment--current"
      aria-current="true"
    >
      <span class="ds-step-indicator__segment-label"
        >Supporting documents</span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Signature <span class="ds-sr-only">not completed</span></span
      >
    </li>
    <li class="ds-step-indicator__segment">
      <span class="ds-step-indicator__segment-label"
        >Review and submit <span class="ds-sr-only">not completed</span></span
      >
    </li>
  </ol>
  <div class="ds-step-indicator__header">
    <h4 class="ds-step-indicator__heading">
      <span class="ds-step-indicator__heading-counter"
        ><span class="ds-sr-only">Step</span>
        <span class="ds-step-indicator__current-step">3</span>
        <span class="ds-step-indicator__total-steps">of 5</span> </span
      ><span class="ds-step-indicator__heading-text"
        >Supporting documents</span
      >
    </h4>
  </div>
</div>
```

## Guidance

### When to use the step indicator component

- **Multiple steps and screens.** Use the step indicator when the user is working through a form or process that will span several different pages that can be organised into three or more high-level steps or chapters. This helps users understand the progression of long forms and reduces uncertainty as they complete each screen.
- **Linear progression.** The step indicator is designed to complement standard back/next navigation in a linear sequence, not to be navigation of its own.

### When to consider something else

- **Long forms with conditional logic.** Consider another approach if the number of steps might change due to user input.
- **Nonlinear progression.** The step indicator isn’t appropriate for nonlinear forms or interactions that might be completed in any order.
- **Very short forms.** Don’t use a step indicator for short forms without chapters or sections. If a form or process has fewer than three sections, don’t use a step indicator.

### Usability guidance

- **Indicate where a user is in the process.** Use a colour and text treatment for the current step segment that is distinct from both the completed and pending step segments. The current segment should be the most visually prominent segment in the step indicator. Pending segments should be the least visually prominent of the segments, but should still maintain accessible contrast and not appear disabled.
- **Use short or single-word labels.** If labelling the step indicators, stick to very short words.
- **Provide navigation separately.** Use navigation like a [button group](button-group.md) to step forward and backward through a form.
- **Place a heading directly below the step indicator.** Each step needs an explicit heading. The step indicator segments (even with labels and counters) are not sufficient as a heading for a page or screen.
- **Display step and total left of the heading.** Using text like “\[step\] of \[total\]” next to the heading reinforces the number of total steps and helps users keep track of their location in the overall process.

### Accessibility guidance

Test the step indicator component in your own project.

The design system tested the step indicator component for accessibility. You should test your implementation, too.

[Use step indicator accessibility tests](#accessibility-tests)

- **Use semantic heading levels.** Though our default code uses an `<h4>`, use the correct heading level in your own implementation.
- **Use visually hidden text on labels.** Use visually hidden text make the completion status of each step explicit.
- **Indicate the current step.** When using labelled segments, use `aria-current="true"` on the list item representing the current step.
- **Hide unlabeled segments.** There is no content inside the segments when labels aren’t used, so it is safe to add `aria-hidden="true"` to the element with the class name `ds-step-indicator__segments`.

### Using the step indicator component

- **Use counters to reinforce step progression.** The counter pattern (step numbers in a circle) attracts more attention to the indicator bar, but more strongly communicates step-by-step progression. Use counters when you want to reinforce step progression. Omit them if testing proves that this reinforcement is unnecessary for your audience.
- **Omit labels with verbose content.** Aim for clear and crisp labels. Omit labels to save space or if the step names are too long to comfortably fit in the step indicator.
- **Use the centred variant with centred content and headings.** The centred variant is designed to complement centred content and headings. If you have left-aligned content and headings, use the default alignment.
- **Centre the heading with utilities.** Use the `flex-justify-center` utility on `ds-step-indicator__header` to centre the heading.
- **Centred counters need narrower gaps and a thinner segment.** If you use a centred variant with counters, you should use a narrower gap (2px is a good starting point) to increase the continuity between segments. A narrower counter gap (again, 2px is a good starting point) can also improve legibility. Centred counters can also benefit from a thinner segment, as the centred variant focusses emphasis on the counter instead of the segment.
- **Pending text should use gray.** Pending text should use the grey family that complements the background and the pending segment colors. Use warm greys with warm backgrounds and segments, and cool greys with cool backgrounds and segments.
- **Pending segments can use grey or complete family.** Pending segments can use grey, just as with pending text, but they can also use a light grade of the complete colour family.
- **The current colour can be a contrast color.** The current colour can be in the same family as the complete colour or it can be a contrast colour that distinguishes itself from the complete color.
- **Thicker segments use wider counter gaps.** It can be distracting to use a thick segment with a narrow counter gap. Use a gap of at least 0.5 units on a 1 unit segment.
- **Avoid wide counter gaps.** Counter gaps can improve legibility of the counters, but wide counter gaps hurt the overall continuity between the counters and the segments.

#### Step indicator settings

| Variable                                          | Description                                                                                                               |
|---------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| ` $step-indicator-background-color `              | Background colour of the component and the gaps around the counters.                                                      |
| ` $theme-step-indicator-counter-gap `             | Gap between the counter and the segment.                                                                                  |
| ` $theme-step-indicator-counter-border-width `    | Size of the border around the pending steps.                                                                              |
| ` $theme-step-indicator-font-family `             | Font family of the labels and counter numbers.                                                                            |
| ` $theme-step-indicator-heading-font-family `     | Font family of the heading.                                                                                               |
| ` $theme-step-indicator-heading-color `           | Colour of the heading.                                                                                                    |
| ` $theme-step-indicator-heading-font-size `       | Font size of the heading on screens of **\$theme-step-indicator-min-width** and larger.                                   |
| ` $theme-step-indicator-heading-font-size-small ` | Font size of the heading on screens smaller than **\$theme-step-indicator-min-width**.                                    |
| ` $theme-step-indicator-label-font-size `         | Font size of segment labels.                                                                                              |
| ` $theme-step-indicator-min-width `               | Width at which the component displays large-width features.                                                               |
| ` $theme-step-indicator-segment-color-pending `   | Colour of pending step segments. Use a grade of 40 more than **\$step-indicator-background-color**.                       |
| ` $theme-step-indicator-segment-color-complete `  | Colour of complete step segments. Use a grade of at least 60.                                                             |
| ` $theme-step-indicator-segment-color-current `   | Colour of the current step segments. Use a grade at least 20 less than **\$theme-step-indicator-segment-color-complete**. |
| ` $theme-step-indicator-segment-gap `             | Gap between step segments.                                                                                                |
| ` $theme-step-indicator-segment-height `          | Height of the step segment. Note that the mobile segment height is always 1 unit.                                         |
| ` $theme-step-indicator-text-pending-color `      | The text colour of pending steps. Use a grey grade of 60 more than the **\$step-indicator-background-color**.             |

#### Step indicator variants

| Variant                           | Description                              |
|-----------------------------------|------------------------------------------|
| `.ds-step-indicator--no-labels`   | Don’t show step labels.                  |
| `.ds-step-indicator--counters`    | Show step counters.                      |
| `.ds-step-indicator--counters-sm` | Show small step counters                 |
| `.ds-step-indicator--center`      | Centre counters and labels in each step. |

## Package

- **Package usage:** `@forward "ds-step-indicator";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-helpers`

## Component semantics contract

Version 1.0 for web services. **Task:** Know where an application stands. Source: PSDS-DOC-0046 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Represent stages as an ordered list and expose the current step and status in text. Keep navigation separate unless a stage is a genuine link.

| Trigger | Expected experience | Verification |
|---|---|---|
| Reach the next stage | Update the current step, page heading and progress text together. | Exercise this scenario in the host service and compare the observed result. |
| Return to an earlier stage | The indicator reflects the actual stage and the person can distinguish completed and remaining work. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0454](#psds-test-0454) — Screen reader announces steps in the same order they appear on the page.
- [PSDS-TEST-0455](#psds-test-0455) — Screen reader announces step indicator list and status.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0447"></a>`PSDS-TEST-0447` <a id="psds-req-0468"></a>`PSDS-REQ-0468` **Colour is not the only method used to convey information.** When you view the steps of the step indicator, heading text helps you understand what step you are on.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0448"></a>`PSDS-TEST-0448` <a id="psds-req-0469"></a>`PSDS-REQ-0469` **Step indicator text and background meet colour contrast requirements.** When you use a colour contrast checker, contrast between the text and background is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0449"></a>`PSDS-TEST-0449` <a id="psds-req-0470"></a>`PSDS-REQ-0470` **Step indicator bars meet colour contrast requirements.** When you use a colour contrast checker to view the step indicator bars, contrast between the bars and background colours is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0450"></a>`PSDS-TEST-0450` <a id="psds-req-0471"></a>`PSDS-REQ-0471` **All headings are clear and descriptive.** When you view the step indicator, headings that state the current step are clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0451"></a>`PSDS-TEST-0451` <a id="psds-req-0472"></a>`PSDS-REQ-0472` **Step indicator appears in the same location across pages.** When you navigate to different pages of a form, the step indicator is in the same place on each page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the step indicator component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0452"></a>`PSDS-TEST-0452` <a id="psds-req-0473"></a>`PSDS-REQ-0473` **Step indicator steps are visible at 400%.** When you zoom in at 400%, step indicator steps are still visible. Content does not overlap.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the step indicator component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0453"></a>`PSDS-TEST-0453` <a id="psds-req-0474"></a>`PSDS-REQ-0474` **Screen reader announces steps in indicator.** When you use a screen reader, you hear the current value of the step indicator.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0454"></a>`PSDS-TEST-0454` <a id="psds-req-0475"></a>`PSDS-REQ-0475` **Screen reader announces steps in the same order they appear on the page.** When you navigate through the step indicator with a screen reader and arrow keys, each announced step matches the visual label.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0455"></a>`PSDS-TEST-0455` <a id="psds-req-0476"></a>`PSDS-REQ-0476` **Screen reader announces step indicator list and status.** When you navigate through the step indicator list with a screen reader and arrow keys, you hear how many list items are within the indicator. If you navigate to an incomplete step, you will hear an incomplete status.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
