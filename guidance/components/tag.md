# Tag

Document ID: `PSDS-DOC-0049`

A tag draws attention to new or categorised content elements.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default tag</h3>
<span class="ds-tag">Info</span>
<h3 class="site-preview-heading">Big tag</h3>
<span class="ds-tag ds-tag--big">Big</span>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default tag</h3>
<span class="ds-tag">Info</span>

<h3 class="site-preview-heading">Big tag</h3>
<span class="ds-tag ds-tag--big">Big</span>
```

## Guidance

### When to use the tag component

- **To draw attention to new, important content.** Tags can focus attention on important content on that might otherwise be missed.
- **To filter results with one or more tags.**
- **To indicate the number of new or unread items within a container.** For example, to indicate the number of unread emails within a person’s inbox.

### When to consider something else

- **Confusion with buttons.** Avoid tags if they might appear in the same area of the page as buttons.
- **New or updated content.** To call attention to new or updated content, consider changing the background colour of the object itself or experiment with changing the font weight.
- **When users already expect content to be updated frequently.** For example, on a site dedicated to breaking news. In this case placing the new content at the top may be enough.

### Usability guidance

- **Users frequently confuse tags as buttons.** Always conduct usability testing to make sure your particular implementation is not causing frustration.
- **If your tags aren’t interactive, disable hover, focus, and active styles.**
- **Don’t mix interactive and static tags.** Once you establish a pattern for how tags behave on your site, users will expect that behaviour every time.
- **Don’t overdo it.** If everything on a page is called out as important, nothing commands unique attention.

### Accessibility guidance

Test the tag component in your own project.

The design system tested the tag component for accessibility. You should test your implementation, too.

[Use tag accessibility tests](#accessibility-tests)

- **Use ARIA live regions to highlight dynamically loaded content.** When tags are used to call out new content that is dynamically loaded onto a page, be sure to use ARIA live regions to alert screen readers of the change.

### Using the tag component

#### Tag settings

*This component has no settings.*

#### Tag variants

| Variant        | Description                                 |
|----------------|---------------------------------------------|
| `.ds-tag--big` | A tag with increased padding and font size. |

## Package

- **Package usage:** `@forward "ds-tag";`
- **Dependencies:** `service-design-system-fonts`

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0475"></a>`PSDS-TEST-0475` <a id="psds-req-0496"></a>`PSDS-REQ-0496` **Colour alone is not used to convey meaning.** When viewing a tag, you never have to rely on colour alone to determine part of its meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0476"></a>`PSDS-TEST-0476` <a id="psds-req-0497"></a>`PSDS-REQ-0497` **Tag content meets colour contrast requirements.** When you use ANDI colour contrast analyzer on a tag, the contrast between the text and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0477"></a>`PSDS-TEST-0477` <a id="psds-req-0498"></a>`PSDS-REQ-0498` **Tag meets colour contrast requirements against the content background.** When you use ANDI colour contrast analyzer on a tag, the contrast between the tag and surrounding background is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the tag component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0478"></a>`PSDS-TEST-0478` <a id="psds-req-0499"></a>`PSDS-REQ-0499` **Tags are visible and functional when screen is magnified.** When you zoom in to 200%, you can use the tag components with no loss of information.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
