# Modal

Document ID: `PSDS-DOC-0035`

A modal disables page content and focuses the user’s attention on a single task or message.

## About the modal component

A modal prevents interaction with page content until the user completes an action or dismisses the modal. This intentionally interrupts the user’s workflow. **Use modals sparingly to minimise unnecessary disruptions.**

Modals should have a simple headline that explains its purpose. Use enough descriptive text to be clear what the user needs to do and why. Avoid using modals to display complex forms or large amounts of information.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="margin-y-3">
  <a href="#example-modal-1" class="ds-button" aria-controls="example-modal-1" data-open-modal>Open default modal</a>
  <div class="ds-modal" id="example-modal-1" aria-labelledby="modal-1-heading" aria-describedby="modal-1-description">
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-1-heading">
          Are you sure you want to continue?
        </h2>
        <div class="ds-prose">
          <p id="modal-1-description">
            You have unsaved changes that will be lost.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Continue without saving
              </button>
            </li>
            <li class="ds-button-group__item">
              <button type="button" class="ds-button ds-button--unstyled padding-105 text-center" data-close-modal>
                Go back
              </button>
            </li>
          </ul>
        </div>
      </div>
      <button type="button" class="ds-button ds-modal__close" aria-label="Close this window" data-close-modal>
        <svg class="ds-icon" aria-hidden="true" focusable="false" role="img">
          <use href="/assets/icons.svg#close"></use>
        </svg>
      </button>
    </div>
  </div>
</div>
<div class="margin-y-3">
  <a href="#example-modal-2" class="ds-button" aria-controls="example-modal-2" data-open-modal>Open large modal</a>
  <div class="ds-modal ds-modal--lg" id="example-modal-2" aria-labelledby="modal-2-heading" aria-describedby="modal-2-description">
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-2-heading">
          Are you sure you want to continue?
        </h2>
        <div class="ds-prose">
          <p id="modal-2-description">
            You have unsaved changes that will be lost.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Continue without saving
              </button>
            </li>
            <li class="ds-button-group__item">
              <button type="button" class="ds-button ds-button--unstyled padding-105 text-center" data-close-modal>
                Go back
              </button>
            </li>
          </ul>
        </div>
      </div>
      <button type="button" class="ds-button ds-modal__close" aria-label="Close this window" data-close-modal>
        <svg class="ds-icon" aria-hidden="true" focusable="false" role="img">
          <use href="/assets/icons.svg#close"></use>
        </svg>
      </button>
    </div>
  </div>
</div>
<div class="margin-y-3">
  <a href="#example-modal-3" class="ds-button" aria-controls="example-modal-3" data-open-modal>Open modal with forced action</a>
  <div class="ds-modal" id="example-modal-3" aria-labelledby="modal-3-heading" aria-describedby="modal-3-description" data-force-action>
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-3-heading">
          Your session will end soon.
        </h2>
        <div class="ds-prose">
          <p id="modal-3-description">
            You’ve been inactive for too long. Please choose to stay signed in
            or sign out. Otherwise, you’ll be signed out automatically in 5
            minutes.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Yes, stay signed in
              </button>
            </li>
            <li class="ds-button-group__item">
              <button type="button" class="ds-button ds-button--unstyled padding-105 text-center" data-close-modal>
                Sign out
              </button>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</div>
```

### Code examples

``` html
<div class="margin-y-3">
  <a
    href="#example-modal-1"
    class="ds-button"
    aria-controls="example-modal-1"
    data-open-modal
    >Open default modal</a
  >
  <div
    class="ds-modal"
    id="example-modal-1"
    aria-labelledby="modal-1-heading"
    aria-describedby="modal-1-description"
  >
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-1-heading">
          Are you sure you want to continue?
        </h2>
        <div class="ds-prose">
          <p id="modal-1-description">
            You have unsaved changes that will be lost.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Continue without saving
              </button>
            </li>
            <li class="ds-button-group__item">
              <button
                type="button"
                class="ds-button ds-button--unstyled padding-105 text-center"
                data-close-modal
              >
                Go back
              </button>
            </li>
          </ul>
        </div>
      </div>
      <button
        type="button"
        class="ds-button ds-modal__close"
        aria-label="Close this window"
        data-close-modal
      >
        <svg class="ds-icon" aria-hidden="true" focusable="false" role="img">
          <use href="/assets/icons.svg#close"></use>
        </svg>
      </button>
    </div>
  </div>
</div>

  <div class="margin-y-3">
  <a
    href="#example-modal-2"
    class="ds-button"
    aria-controls="example-modal-2"
    data-open-modal
    >Open large modal</a
  >
  <div
    class="ds-modal ds-modal--lg"
    id="example-modal-2"
    aria-labelledby="modal-2-heading"
    aria-describedby="modal-2-description"
  >
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-2-heading">
          Are you sure you want to continue?
        </h2>
        <div class="ds-prose">
          <p id="modal-2-description">
            You have unsaved changes that will be lost.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Continue without saving
              </button>
            </li>
            <li class="ds-button-group__item">
              <button
                type="button"
                class="ds-button ds-button--unstyled padding-105 text-center"
                data-close-modal
              >
                Go back
              </button>
            </li>
          </ul>
        </div>
      </div>
      <button
        type="button"
        class="ds-button ds-modal__close"
        aria-label="Close this window"
        data-close-modal
      >
        <svg class="ds-icon" aria-hidden="true" focusable="false" role="img">
          <use href="/assets/icons.svg#close"></use>
        </svg>
      </button>
    </div>
  </div>
</div>

  <div class="margin-y-3">
  <a
    href="#example-modal-3"
    class="ds-button"
    aria-controls="example-modal-3"
    data-open-modal
    >Open modal with forced action</a
  >
  <div
    class="ds-modal"
    id="example-modal-3"
    aria-labelledby="modal-3-heading"
    aria-describedby="modal-3-description"
    data-force-action
  >
    <div class="ds-modal__content">
      <div class="ds-modal__main">
        <h2 class="ds-modal__heading" id="modal-3-heading">
          Your session will end soon.
        </h2>
        <div class="ds-prose">
          <p id="modal-3-description">
            You’ve been inactive for too long. Please choose to stay signed in
            or sign out. Otherwise, you’ll be signed out automatically in 5
            minutes.
          </p>
        </div>
        <div class="ds-modal__footer">
          <ul class="ds-button-group">
            <li class="ds-button-group__item">
              <button type="button" class="ds-button" data-close-modal>
                Yes, stay signed in
              </button>
            </li>
            <li class="ds-button-group__item">
              <button
                type="button"
                class="ds-button ds-button--unstyled padding-105 text-center"
                data-close-modal
              >
                Sign out
              </button>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</div>
```

## Guidance

### When to use the modal component

- **Confirmation.** Use modals to force the user to complete a task or make a decision that requires their full attention outside of the main workflow. These modals are usually triggered by a user action on the page and offer more than one option to proceed — such as a “yes” and “no” button. They are commonly used to confirm user actions or tasks that can’t be undone.

  Examples:

  - “Your work isn’t saved. Do you want to proceed?”
  - “Are you sure you want to cancel?”

- **Acknowledgement before continuing.** These modals are used as a “gate” to prevent users from moving forward without acknowledging or answering specific information in the modal. A key differentiator of these modals is that a user should not be able to close the modal or escape without making a selection — this means the “close” button should be disabled on these modals. It also means there needs to be a clear way to accept or reject the content in the modal.

  Examples:

  - “By using this website, you are agreeing to our privacy policy.”
  - “Your session is about to timeout. Do you need more time?”
  - “Are you 65 or older?”

- **Explanatory content without disrupting a process.** A modal can be used to display information without taking users away from a process or task. These modals usually show optional information to help a user gain further understanding about what they’re doing — for instance, displaying a privacy policy while creating an account or viewing an in-depth definition or explanation while filling out a form. Typically these modals don’t require a user to take action other than closing it.

### When to consider something else

- **Every time!** Before using a modal, consider whether there’s another component that might be less disruptive for the user. Modals should be a last resort.

- **Multi-step process.** Avoid complicated user flows in a modal that may take the user away from the original page. A multi-step process is better suited to an individual page, guiding the user and accommodating complexities in the user flow.

- **Error, success, or warning messages.** When these relate to a form field, these are better displayed in the context of the page (such as showing an error next to a missing required field). When these relate to page-level messages (such as confirming that a form has been successfully submitted), they should appear as an [alert](alert.md) at the top of the page where the user is taken next.

### Usability guidance

- **Users should trigger modals.** Modals should appear as a result of an action made by the user or (less commonly) inactivity. A modal should not surprise the user, so don’t automatically display them. Some **exceptions** would be to alert the user that their authenticated session in a web application is about to expire due to inactivity or if information needs to be displayed when arriving at a webpage for the first time (like accepting the use of cookies).

- **Choose the modal size that fits your content.** There are two sizes to choose from: default and large. If a modal’s content can’t fit without scrolling, you may need to use the large variant or consider moving the content to its own page.

- **Use clear header and button text.** The header should clearly state what’s happening or what action the modal is prompting the user to do. The button text should indicate what will happen when selected and avoid ambiguity. For example, if a modal asks “Do you want to cancel?” the button options should not be “yes” and “cancel” — instead use something like “Yes, cancel” and “No, don’t cancel.”

- **Limit in-modal interactions.** Avoid using components other than buttons inside the modal. Components such as accordions and form fields often don’t scale well for mobile users and they can easily lose context that they’re viewing a modal. If you need to include links that navigate away from a modal to another webpage, refer to our link guidance about how to handle external links.

- **Consider what happens when the modal is dismissed.** The page underneath should not reload or change to new content.

- **Avoid long content that requires scrolling.** If a lot of content is needed, make sure it’s clear that users have to scroll to see all of it. Lengthy content can be problematic because it pushes buttons out of a user’s initial view, which may cause confusion.

- **Don’t roadblock external links with a modal window or dialog box.** Allow users to follow external links without taking a separate action to acknowledge leaving your site. Roadblock notices result in a poor user experience and are redundant with both the link’s destination context and your site’s policies and notices page (see [Link guidance](link.md)).

### Accessibility guidance

Test the modal component in your own project.

The design system tested the modal component for accessibility. You should test your implementation, too.

[Use modal accessibility tests](#accessibility-tests)

- **Label the modal with its heading.** Use `aria-labelledby=”[id]”` on `.ds-modal` to read out the modal title when opening the modal. The `[id]` should match the value of the `id` attribute on the `ds-modal__heading` element.

- **Share more context with `aria-describedby`.** Optionally, you may also use `aria-describedby=”[id]”` on `.ds-modal` to associate descriptive text to the modal window so that it’s read when opening the modal. The `id` should belong to a paragraph or a brief piece of content.

- **Include the “X” close button at the end of the modal code.** CSS will display `.ds-modal__close` at the top right of the modal window, but placing the close button at the bottom of the modal will prevent some screen readers from reading the close button first and allow users to navigate directly to the main content instead.

- **Ensure keyboard focus is trapped inside the modal.** When using a keyboard to test the modal, ensure focus does not move to the page behind it.

### Using the modal component

- <a id="psds-req-0017"></a>`PSDS-REQ-0017` **Use unique ids.** Each `.ds-modal` must have a unique `id` so that openers can associate them with their `aria-controls` attribute.

- **Openers.** A single modal can have multiple openers. Each opener requires `data-open-modal` and `aria-controls=”[modal_id]”` attributes. Openers can be coded as either `<button>` or `<a>` elements. Using `<a>` helps link to modals in the event JavaScript fails.

- **Closers.** Place a `data-close-modal` attribute on any button that will close a modal. Closers may have event listeners attached to them. Code closers as `<button type="button">`.

- **Disabling close when an action is required.** In instances that a user must make a choice before continuing, you want to prevent them from closing the modal without taking action. Add `data-force-action` attribute to `.ds-modal` to prevent the user from closing the modal without taking an action.

**Note:** We recommend loading `service-design-system-init.js` when using banner, header, or modal components to assist in preventing flashes of unstyled content (FOUC) as well as cumulative layout shift (CLS). This small JavaScript file (less than 1 KB minified) helps the browser know if the design system JavaScript library is loading properly.

To add `service-design-system-init` to your site, simply copy `service-design-system-init.js` into your site assets from either the `service-design-system-core/src/js` package or the `dist/js` directory in the downloadable package. Then, reference the file in the `<head>` of your HTML files. Alternatively, you can inline its contents directly into a `<script>` tag in your HTML files.

#### Modal settings

| Variable                              | Description                                              |
|---------------------------------------|----------------------------------------------------------|
| ` $theme-modal-border-radius `        | The border radius of the modal window.                   |
| ` $theme-modal-default-max-width `    | Maximum width of default modal window.                   |
| ` $theme-modal-lg-max-width `         | Maximum width of large modal window.                     |
| ` $theme-modal-lg-content-max-width ` | Maximum width of content area within large modal window. |

#### Modal variants

| Variant         | Description                                                                                      |
|-----------------|--------------------------------------------------------------------------------------------------|
| `.ds-modal--lg` | Add `.ds-modal--lg` to `.ds-modal` for a larger window and larger heading size on wider screens. |

## Package

- **Package usage:** `@forward "ds-modal";`
- **Dependencies:** `service-design-system-fonts`, `ds-button`

See the [worked component semantics contract](../templates/component-semantics-contract.md#modal-pilot--discard-changes).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0336"></a>`PSDS-TEST-0336` <a id="psds-req-0359"></a>`PSDS-REQ-0359` **Modal is visible in multiple screen orientations.** When you view a modal on mobile, the modal is visible in portrait and landscape views.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0337"></a>`PSDS-TEST-0337` <a id="psds-req-0360"></a>`PSDS-REQ-0360` **Modal content meets colour contrast requirements.** When you use a colour contrast checker on modal elements, contrast between text and background colour is at least 4:5.1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0338"></a>`PSDS-TEST-0338` <a id="psds-req-0361"></a>`PSDS-REQ-0361` **Close icon meets colour contrast requirements.** When you use a colour contrast analyzer to look at the “close” icon, the colour of the “x” to close the modal against the background colour has a contrast of at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0339"></a>`PSDS-TEST-0339` <a id="psds-req-0362"></a>`PSDS-REQ-0362` **Headings and labels are descriptive.** When you view a modal, headings and interactive elements with labels are clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the modal component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0340"></a>`PSDS-TEST-0340` <a id="psds-req-0363"></a>`PSDS-REQ-0363` **Modal content is visible at 400% zoom.** When you zoom in at 400%, modal content is still visible.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the modal component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the modal.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0341"></a>`PSDS-TEST-0341` <a id="psds-req-0364"></a>`PSDS-REQ-0364` **Active modals can be dismissed without using the mouse.** When a modal is open, you can close it by pressing the escape key or by tabbing to the close button and activating it with “space” or “enter”.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

- <a id="psds-test-0342"></a>`PSDS-TEST-0342` <a id="psds-req-0365"></a>`PSDS-REQ-0365` **Modal content elements are accessible using a keyboard.** When you use a keyboard to navigate in a modal, you can interact with all elements and content within the modal.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0343"></a>`PSDS-TEST-0343` <a id="psds-req-0366"></a>`PSDS-REQ-0366` **Modal focus stays inside of the modal.** When you use a keyboard to navigate into a modal, focus stays inside the modal until you close the modal.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0344"></a>`PSDS-TEST-0344` <a id="psds-req-0367"></a>`PSDS-REQ-0367` **Focus returns to the expected element after the modal is closed.** When you use a keyboard to close a modal, focus returns to the element that triggered the modal.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0345"></a>`PSDS-TEST-0345` <a id="psds-req-0368"></a>`PSDS-REQ-0368` **Focus follows a logical order inside the modal.** When you tab inside a modal with your keyboard, focus on modal interactive elements stays in logical order in relation to other content. The close button is last focusable element.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0346"></a>`PSDS-TEST-0346` <a id="psds-req-0369"></a>`PSDS-REQ-0369` **Focus indicator is clearly visible.** When you use a keyboard to focus in a modal, interactive elements will have a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0347"></a>`PSDS-TEST-0347` <a id="psds-req-0370"></a>`PSDS-REQ-0370` **Focused content is always visible.** When you use a keyboard to navigate through a modal, the focused element is always at least partially visible.

  WCAG [2.4.11 Focus Not Obscured (Minimum) (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the modal component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0348"></a>`PSDS-TEST-0348` <a id="psds-req-0371"></a>`PSDS-REQ-0371` **Screen reader announces modal headings.** When you use a screen reader and navigate through a modal, the modal heading level is announced to indicate the purpose of the modal.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0349"></a>`PSDS-TEST-0349` <a id="psds-req-0372"></a>`PSDS-REQ-0372` **Screen reader announces modal content in logical order.** When you use a screen reader and navigate through a modal, the announced content matches the visual presentation.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
