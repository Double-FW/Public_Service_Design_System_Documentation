# File input

Document ID: `PSDS-DOC-0021`

File input allows users to attach one or multiple files.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Input accepts a single file</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-single">Input accepts a single file</label>
  <input id="file-input-single" class="ds-file-input" type="file" name="file-input-single">
</div>
<h3 class="site-preview-heading">Input accepts only specific file types</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-specific">Input accepts only specific file types</label>
  <span class="ds-hint" id="file-input-specific-hint">Select PDF or TXT files</span>
  <input id="file-input-specific" class="ds-file-input" type="file" name="file-input-specific" aria-describedby="file-input-specific-hint" accept=".pdf,.txt" multiple>
</div>
<h3 class="site-preview-heading">Input accepts any kind of image</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-wildcard">Input accepts any kind of image</label>
  <span class="ds-hint" id="file-input-wildcard-hint">Select any type of image format</span>
  <input id="file-input-wildcard" class="ds-file-input" type="file" name="file-input-wildcard" aria-describedby="file-input-wildcard-hint" accept="image/*" multiple>
</div>
<h3 class="site-preview-heading">Input accepts multiple files</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-multiple">Input accepts multiple files</label>
  <span class="ds-hint" id="file-input-multiple-hint">Select one or more files</span>
  <input id="file-input-multiple" class="ds-file-input" type="file" name="file-input-multiple" aria-describedby="file-input-multiple-hint" multiple>
</div>
<h3 class="site-preview-heading">Input has an error</h3>
<div class="ds-form-group ds-form-group--error">
  <label class="ds-label ds-label--error" for="file-input-error">Input has an error</label>
  <span class="ds-hint" id="file-input-error-hint">Select any valid file</span>
  <span class="ds-error-message" id="file-input-error-alert">Display a helpful error message </span><input id="file-input-error" class="ds-file-input" type="file" name="file-input-error" aria-describedby="file-input-error-hint">
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Input accepts a single file</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-single"
    >Input accepts a single file</label
  >
  <input
    id="file-input-single"
    class="ds-file-input"
    type="file"
    name="file-input-single"
  />
</div>

<h3 class="site-preview-heading">Input accepts only specific file types</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-specific"
    >Input accepts only specific file types</label
  >
  <span class="ds-hint" id="file-input-specific-hint"
    >Select PDF or TXT files</span
  >
  <input
    id="file-input-specific"
    class="ds-file-input"
    type="file"
    name="file-input-specific"
    aria-describedby="file-input-specific-hint"
    accept=".pdf,.txt"
    multiple="multiple"
  />
</div>

<h3 class="site-preview-heading">Input accepts any kind of image</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-wildcard"
    >Input accepts any kind of image</label
  >
  <span class="ds-hint" id="file-input-wildcard-hint"
    >Select any type of image format</span
  >
  <input
    id="file-input-wildcard"
    class="ds-file-input"
    type="file"
    name="file-input-wildcard"
    aria-describedby="file-input-wildcard-hint"
    accept="image/*"
    multiple="multiple"
  />
</div>

<h3 class="site-preview-heading">Input accepts multiple files</h3>
<div class="ds-form-group">
  <label class="ds-label" for="file-input-multiple"
    >Input accepts multiple files</label
  >
  <span class="ds-hint" id="file-input-multiple-hint"
    >Select one or more files</span
  >
  <input
    id="file-input-multiple"
    class="ds-file-input"
    type="file"
    name="file-input-multiple"
    aria-describedby="file-input-multiple-hint"
    multiple="multiple"
  />
</div>

<h3 class="site-preview-heading">Input has an error</h3>
<div class="ds-form-group ds-form-group--error">
  <label class="ds-label ds-label--error" for="file-input-error"
    >Input has an error</label
  >
  <span class="ds-hint" id="file-input-error-hint">Select any valid file</span>
  <span class="ds-error-message" id="file-input-error-alert"
    >Display a helpful error message </span
  ><input
    id="file-input-error"
    class="ds-file-input"
    type="file"
    name="file-input-error"
    aria-describedby="file-input-error-hint"
  />
</div>
```

## Guidance

### When to use the file input component

- **Documents are required.** Ask users to provide files when it’s necessary.

### When to consider something else

- **Documents are optional.** Avoid asking users to provide documents if you don’t require them.
- **Asynchronous upload.** The file input component doesn’t support asynchronous uploading. Files will `POST` only on form submission.
- **Asking for large files.** Be mindful that some users might have limited connectivity or data plans.

### Usability guidance

- **Allow multiple file formats.** Not everyone has access to the same software. Be flexible with file types to avoid unnecessary software requirements.
- **Prefer one file per input.** Some users might not know how to select multiple files in a file browser.
- **Use hint text to highlight input restrictions.** Create an element with the `ds-hint` class to explain any file restrictions, such as document types or file size.

### Accessibility guidance

Test the file input component in your own project.

The design system tested the file input component for accessibility. You should test your implementation, too.

[Use file input accessibility tests](#accessibility-tests)

- **Use proper labels and attributes.** Each file input should have a `label` element. Associate the label to your input by defining the value of the label’s `for` attribute with the input’s `id`.
- **Use as a progressive enhancement.** The file input component should be a progressive enhancement of `<input type="file" />`. If the component doesn’t initialise, it should still work and appear like a standard `file` input.

### Using the file input component

- **Initialisation properties.** JavaScript will create most elements for file input. To get a file input to initialise, add the class name `ds-file-input` to `<input type="file" />`.
- **Interaction.** When a user selects or drags documents to the file input, the file name and a thumbnail preview are listed.
- **Limit accepted file types with the `accept` attribute.** Add the `accept` attribute to the `input` element when you want to limit the types of files your input can accept. If a user selects a file that does not match the specified type, the file will not be attached and the file input will display an error message. Learn more about the accept attribute \[mozilla.org\].
- **Internet Explorer and older versions of Edge.** These browsers do not support dragging items to a file input. Instructions to drag files are removed for these browsers.
- **Customising the error message.** Add the data attribute `data-errorMessage` to `ds-file-input` to include a custom error message.

#### File input settings

*This component has no settings.*

#### File input variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-file-input";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Attach evidence to an application. Source: PSDS-DOC-0021 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled native file input. Describe allowed formats, size and number of files before selection.

| Trigger | Expected experience | Verification |
|---|---|---|
| Choose a supported file | Display its name and distinguish selection from a completed upload. Keyboard users can use the file chooser. | Exercise this scenario in the host service and compare the observed result. |
| Choose an unsupported file | Explain which file failed and how to replace it. Preserve other valid attachments where supported. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0194](#psds-test-0194) — Screen reader announces all labels.
- [PSDS-TEST-0195](#psds-test-0195) — Screen readers identify file input boxes the same way when more than one is on a page.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0181"></a>`PSDS-TEST-0181` <a id="psds-req-0207"></a>`PSDS-REQ-0207` **File input works on mobile devices.** When you use a mobile device or tablets, file inputs should work in both portrait and landscape views with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0182"></a>`PSDS-TEST-0182` <a id="psds-req-0208"></a>`PSDS-REQ-0208` **Colour is not the only method used to convey meaning.** When you view the file input component, focus indicators, text labels, field descriptions and messaging all help establish meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0183"></a>`PSDS-TEST-0183` <a id="psds-req-0209"></a>`PSDS-REQ-0209` **File input text meets colour contrast requirements.** When you use a colour contrast checker to view the file input, contrast between the text colour and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0184"></a>`PSDS-TEST-0184` <a id="psds-req-0210"></a>`PSDS-REQ-0210` **File input elements have proper contrast.** When you use a colour contrast analyzer, the contrast between the file input and all of its elements is at least 3:1 from their respective surrounding backgrounds.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0185"></a>`PSDS-TEST-0185` <a id="psds-req-0211"></a>`PSDS-REQ-0211` **Error text indicates an incorrect file type.** When you drag an incorrect file type into the file upload box, text appears describing the error.

  WCAG [3.3.1 Error identification](https://www.w3.org/TR/WCAG21/#error-identification)

- <a id="psds-test-0186"></a>`PSDS-TEST-0186` <a id="psds-req-0212"></a>`PSDS-REQ-0212` **Instructions for file type and use are present.** When you view a file input box, you see clear, brief instructions for selecting and uploading the correct file type.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the file input component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0187"></a>`PSDS-TEST-0187` <a id="psds-req-0213"></a>`PSDS-REQ-0213` **File input box is visible and functional when screen is magnified.** When you zoom in to 200%, the file input box and content remain visible and retain functionality.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the file input component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the file input.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0188"></a>`PSDS-TEST-0188` <a id="psds-req-0214"></a>`PSDS-REQ-0214` **Focus indicator is clearly visible.** When you use a keyboard to focus on a file input box you will see a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0189"></a>`PSDS-TEST-0189` <a id="psds-req-0215"></a>`PSDS-REQ-0215` **File can be input with only a keyboard.** You can successfully upload a file using only a keyboard. No mouse or dragging action is required.

  WCAG [2.5.7 Dragging movements (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#dragging-movements)

- <a id="psds-test-0190"></a>`PSDS-TEST-0190` <a id="psds-req-0216"></a>`PSDS-REQ-0216` **Content doesn’t change until the user takes an action to change it.** When you access the file input with a keyboard, content stays the same until you use keys to make changes.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the file input component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0191"></a>`PSDS-TEST-0191` <a id="psds-req-0217"></a>`PSDS-REQ-0217` **Screen reader announces file input.** Screen reader announces file input. When you navigate with arrow keys and the tab key while using a screen reader, you hear the prompt to “drag file here or choose from folder” and you hear any related hints, instructions, or errors.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0192"></a>`PSDS-TEST-0192` <a id="psds-req-0218"></a>`PSDS-REQ-0218` **Fields and labels are read in the same order that they appear on the page.** When you use a screen reader and navigate through file input labels and fields, you hear each text label and field announced in the same order in which they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0193"></a>`PSDS-TEST-0193` <a id="psds-req-0219"></a>`PSDS-REQ-0219` **File input field announces purpose.** When you tab into the file input using a screen reader, you hear messaging that helps you identify where you need to input the file for upload.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0194"></a>`PSDS-TEST-0194` <a id="psds-req-0220"></a>`PSDS-REQ-0220` **Screen reader announces all labels.** When you use a screen reader and navigate to a file input using arrow and tab keys, you hear labels and status messaging for selection state.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0195"></a>`PSDS-TEST-0195` <a id="psds-req-0221"></a>`PSDS-REQ-0221` **Screen readers identify file input boxes the same way when more than one is on a page.** When you tab to a file input on a page that has other file inputs, you will hear “file input” every time you tab into a new one.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)
