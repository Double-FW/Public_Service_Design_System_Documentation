# List

Document ID: `PSDS-DOC-0033`

A list organises information into discrete sequential sections.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="grid-row grid-gap">
  <div class="mobile-lg:grid-col-4">
    <h3 class="site-preview-heading margin-0">Unordered list</h3>
    <ul class="ds-list">
      <li>Unordered list item</li>
      <li>Unordered list item</li>
      <li>Unordered list item</li>
    </ul>
  </div>
  <div class="mobile-lg:grid-col-4 margin-top-4 mobile-lg:margin-top-0">
    <h3 class="site-preview-heading margin-0">Ordered list</h3>
    <ol class="ds-list">
      <li>Ordered list item</li>
      <li>Ordered list item</li>
      <li>Ordered list item</li>
    </ol>
  </div>
  <div class="mobile-lg:grid-col-4 margin-top-4 mobile-lg:margin-top-0">
    <h3 class="site-preview-heading margin-0">Unstyled list</h3>
    <ul class="ds-list ds-list--unstyled">
      <li>Unstyled list item</li>
      <li>Unstyled list item</li>
      <li>Unstyled list item</li>
    </ul>
  </div>
</div>
```

### Code examples

``` html
<div class="grid-row grid-gap">
  <div class="mobile-lg:grid-col-4">
    <h3 class="site-preview-heading margin-0">Unordered list</h3>
    <ul class="ds-list">
      <li>Unordered list item</li>
      <li>Unordered list item</li>
      <li>Unordered list item</li>
    </ul>
  </div>
  <div class="mobile-lg:grid-col-4 margin-top-4 mobile-lg:margin-top-0">
    <h3 class="site-preview-heading margin-0">Ordered list</h3>
    <ol class="ds-list">
      <li>Ordered list item</li>
      <li>Ordered list item</li>
      <li>Ordered list item</li>
    </ol>
  </div>
  <div class="mobile-lg:grid-col-4 margin-top-4 mobile-lg:margin-top-0">
    <h3 class="site-preview-heading margin-0">Unstyled list</h3>
    <ul class="ds-list ds-list--unstyled">
      <li>Unstyled list item</li>
      <li>Unstyled list item</li>
      <li>Unstyled list item</li>
    </ul>
  </div>
</div>
```

## Guidance

### When to use the list component

- **Ordered list:** Use an ordered list when you need to display text in some ranking, hierarchy, or series of steps.
- **Unordered list:** Use unordered lists to display text in no specific order.

### When to consider something else

- **If you need to communicate long lists of narrative text.**

### Usability guidance

- **Use sentence case and begin lists with a capital letter.**
- **Use punctuation appropriate to the text.** Do not leave sentences without periods.

### Accessibility guidance

Test the list component in your own project.

The design system tested the list component for accessibility. You should test your implementation, too.

[Use list accessibility tests](#accessibility-tests)

### Using the list component

- **Remove list styles with the unstyled variant.** For unstyled lists, either add the `.ds-list--unstyled` class or use the Sass mixin: `@include unstyled-list`.

#### List settings

*This component has no settings.*

#### List variants

| Variant              | Description         |
|----------------------|---------------------|
| `.ds-list--unstyled` | Remove list styles. |

## Package

- **Package usage:** `@forward "ds-list";`

## Component semantics contract

Version 1.0 for web services. **Task:** Read a sequence of required documents. Source: PSDS-DOC-0033 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use an ordered list when sequence matters and an unordered list for peers. Represent each item as a list item.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read item by item | List structure, order and nesting are available visually and to assistive technology. | Exercise this scenario in the host service and compare the observed result. |
| Resize or reflow | Markers and item text remain associated and the sequence remains intact. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0322](#psds-test-0322) — Screen reader correctly reads unordered lists.
- [PSDS-TEST-0323](#psds-test-0323) — Screen reader correctly reads ordered lists.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the list component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0319"></a>`PSDS-TEST-0319` <a id="psds-req-0342"></a>`PSDS-REQ-0342` **Text retains functionality when screen is magnified.** When you zoom into 200%, you can still see all list content.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the list component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0320"></a>`PSDS-TEST-0320` <a id="psds-req-0343"></a>`PSDS-REQ-0343` **Screen reader announces list.** When you listen to a list with a screen reader, the screen reader announces that it is a list and tells you how many items are in the list. For example, “List; four items.”

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0321"></a>`PSDS-TEST-0321` <a id="psds-req-0344"></a>`PSDS-REQ-0344` **Screen reader announces list items in the correct order.** When you listen to a list with a screen reader, the screen reader announces list items in the same order that they appear on the screen (e.g., top to bottom for English pages).

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0322"></a>`PSDS-TEST-0322` <a id="psds-req-0345"></a>`PSDS-REQ-0345` **Screen reader correctly reads unordered lists.** When you listen to an unordered list with a screen reader, you hear “bullet item name” or “bullet” before each list item.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0323"></a>`PSDS-TEST-0323` <a id="psds-req-0346"></a>`PSDS-REQ-0346` **Screen reader correctly reads ordered lists.** When you listen to an ordered list with a screen reader, you hear the number announced before each list item (e.g., “Two; list item text”).

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
