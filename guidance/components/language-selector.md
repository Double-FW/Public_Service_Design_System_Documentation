# Language selector

Document ID: `PSDS-DOC-0031`

The consistent placement, interface, and behaviour of the language selection component allows users to easily find and access content in the language the user is most comfortable in.

## Language selector pattern guidance

For more specific guidance about language selection design patterns, see the [Select a language](../patterns/select-a-language.md) pattern family. This pattern family includes several language selection patterns that use this component:

- [Select between two languages](../patterns/select-a-language/two-languages.md)
- [Select from three or more languages](../patterns/select-a-language/three-or-more-languages.md)
- [Find selected content in other languages](../patterns/select-a-language/selected-content.md)

## Language selector with two languages

Allow users to select their preferred language when visiting a website in two languages.

### Guidance

#### When to use the language selector with two languages component

- **Two languages are available.** Help users find information in their preferred language when equivalent translated content is available in two languages.

#### When to consider something else

- **Limited translated content is available.** Consider using something else if the entirety of your content is not translated to a second language.

#### Accessibility guidance

- **There should be enough colour contrast between the button, the text inside the button, and the background to ensure readability.**
- **The language of each page should be identified using the HTML lang attribute** (`<html lang="en">`, for example). Please see [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html).

### Package

- **Package usage:** `@forward "ds-language-selector";`

## Language selector with three or more languages

Give users the ability to select their preferred language when visiting a website available in three or more languages.

### Guidance

#### When to use the language selector with three or more languages component

- **Content is available in three or more languages.** Use this component if your site offers equivalent content in three or more languages.

#### When to consider something else

- **Incomplete content translations.** If your site includes content in three or more languages but the majority of content is not available in each language.

#### Accessibility guidance

- **There should be enough colour contrast between the button, the text inside the button, and the background to ensure readability.**
- **The language of each page should be identified using the HTML lang attribute (`<html lang="en">`, for example).** Please see [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html).
- <a id="psds-req-0016"></a>`PSDS-REQ-0016` **All logically related items/links must be presented as an HTML unordered list.** Please see [H48: Using ol, ul and dl for lists or groups of links](https://www.w3.org/WAI/WCAG21/Techniques/html/H48.html).
- **Language links should contain a span element with the lang attribute.** Every language link in the language selector dropdown that is different from content of the current page, should be defined using the lang attribute on a `<span>` tag wrapping the relevant text (e.g., `<span lang="es">Hola</span> means Hello.`). Please see [H58: Using language attributes to identify changes in the human language](https://www.w3.org/WAI/WCAG21/Techniques/html/H58.html).

#### Using the language selector with three or more languages component

- **The language button uses the `.ds-button` class** and can be customised using the many available [button variants](button.md#button-variants).
- **For the in-header example**, the language button uses the `ds-button--small` variant to match the size of the search button.
- **The language selector dropdown utilises the [accordion component](accordion.md)** which is also a dependency in the [header component](header.md) and is used by the navigation dropdowns in all example headers.
- **Customise the language button as needed for your implementation.**

### Package

- **Package usage:** `@forward "ds-language-selector";`

## Language selector unstyled

Use the unstyled version of the language button if your implementation calls for a link, or must be placed in a secondary navigation section with other links.

### Guidance

#### When to use the language selector unstyled component

- **Limited space.** The unstyled version of the language button is good solution if you have limited space in your area of placement.
- **Secondary navigation.** You may also use it in a secondary or maintenance navigation section as long as the navigation remains visible on desktop and mobile.

#### When to consider something else

- **Button groupings.** Consider using a styled language button if your area of placement contains other buttons.

#### Accessibility guidance

- **There should be enough colour contrast between the text of the link and the background to ensure readability.**
- **Provide a visual element that shows when the text is a link.** For example, permanently underline text or when hovering.
- **The language of each page should be identified using the HTML lang attribute (`<html lang="en">`, for example).** Please see [H57: Using the language attribute on the HTML element](https://www.w3.org/WAI/WCAG21/Techniques/html/H57.html).
- **All logically related items/links must be presented as an HTML unordered list.** Please see [H48: Using ol, ul and dl for lists or groups of links](https://www.w3.org/WAI/WCAG21/Techniques/html/H48.html).
- **Language links should contain a span element with the lang attribute.** Every language link in the language selector dropdown, that is different from content of the current page, should be defined using the lang attribute on a `<span>` tag wrapping the relevant text (e.g., `<span lang="es">Hola</span> means Hello.`). Please see [H58: Using language attributes to identify changes in the human language](https://www.w3.org/WAI/WCAG21/Techniques/html/H58.html).

#### Using the language selector unstyled component

- **The unstyled language button utilises the [unstyled button class](button.md#reference-implementation) and is easy to implement or customise further.**

### Package

- **Package usage:** `@forward "ds-language-selector";`

## Reference implementations

### Direct link to the second language

~~~html
<nav aria-label="Language">
  <a lang="cy" hreflang="cy" href="/cy/dechrau">Cymraeg</a>
</nav>
~~~

### Expandable list of available languages

~~~html
<nav aria-label="Language">
  <details>
    <summary>Language: English</summary>
    <ul>
      <li><a href="/en/start" lang="en" hreflang="en" aria-current="page">English</a></li>
      <li><a href="/cy/dechrau" lang="cy" hreflang="cy">Cymraeg</a></li>
      <li><a href="/es/inicio" lang="es" hreflang="es">Español</a></li>
    </ul>
  </details>
</nav>
~~~

Use the same destinations and semantic markup for the plain-text visual variant. Keep an underline or another persistent non-colour link cue, a visible focus indicator and a usable target size. Link to the equivalent page where a translation exists.

## Design and governance extensions

- Specify equivalent cues, actions and state across modalities. Use structural semantics and test the supported input and output paths. [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

## Component semantics contract

Version 1.0 for web services. **Task:** Switch the service language. Source: PSDS-DOC-0031 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use language names in their own language with appropriate language metadata. Identify the current selection and use links when navigating to translations.

| Trigger | Expected experience | Verification |
|---|---|---|
| Select another language | Open the equivalent content where available and expose the new page language. | Exercise this scenario in the host service and compare the observed result. |
| Translation is unavailable | Explain what is available and give a clear route back or to language support. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0313](#psds-test-0313) — Screen reader announces text, label or supportive text.
- [PSDS-TEST-0314](#psds-test-0314) — Assistive technology can identify the languages used in the language selector.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0303"></a>`PSDS-TEST-0303` <a id="psds-req-0326"></a>`PSDS-REQ-0326` **Colour alone is not used to convey information.** When viewing the language selector, you do not have to rely on colour alone to understand information.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0304"></a>`PSDS-TEST-0304` <a id="psds-req-0327"></a>`PSDS-REQ-0327` **Language selector meets colour contrast requirements.** When you view the language selector on a page and use ANDI or colour contrast analyzer to look at the hex colours, contrast between the button background and text is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0305"></a>`PSDS-TEST-0305` <a id="psds-req-0328"></a>`PSDS-REQ-0328` **The purpose of the language selector is clear.** The button (toggle) or the link in the language dropdown for the language selector clearly indicates that the language of the page will change upon selection.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the language selector component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0306"></a>`PSDS-TEST-0306` <a id="psds-req-0329"></a>`PSDS-REQ-0329` **Using zoom does not obstruct the language selector.** When you zoom to 400%, you can see the language selector button and (if applicable) dropdown options. It does not overlap with other content and no scrolling is needed to see the dropdown has opened.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the language selector component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the language selector.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0307"></a>`PSDS-TEST-0307` <a id="psds-req-0330"></a>`PSDS-REQ-0330` **Content doesn’t change until the user takes an action to change it.** When using a screen reader to navigate to the language selector, if you don’t take a prompted action, the content stays the same.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

- <a id="psds-test-0308"></a>`PSDS-TEST-0308` <a id="psds-req-0331"></a>`PSDS-REQ-0331` **All features of the language selector are keyboard operable.** When using a keyboard, you are able to tab into the language selector, arrow down to select an option, and hit enter to select.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0309"></a>`PSDS-TEST-0309` <a id="psds-req-0332"></a>`PSDS-REQ-0332` **Language selector does not trap keyboard focus.** When you select elements in the language selector dropdown list with a keyboard, you can easily move in and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0310"></a>`PSDS-TEST-0310` <a id="psds-req-0333"></a>`PSDS-REQ-0333` **Focus indicators are clearly visible.** When you use a keyboard to tab into the language selector, the button and dropdown list have a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the language selector component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0311"></a>`PSDS-TEST-0311` <a id="psds-req-0334"></a>`PSDS-REQ-0334` **Screen reader announces elements to match visual order on screen.** When you use a screen reader to tab into the language selector, elements are announced in the same order that they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0312"></a>`PSDS-TEST-0312` <a id="psds-req-0335"></a>`PSDS-REQ-0335` **Screen reader announces label, role, and value for the language selector.** When using a screen reader with a language selector, you hear the label of the button, the role and the state. For example, the label is announced as “Languages”, the value is announced as “collapsed” or “expanded”. When tabbing into the language options the number of options in the list is verbalized. For example, “List, with eight items”.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0313"></a>`PSDS-TEST-0313` <a id="psds-req-0336"></a>`PSDS-REQ-0336` **Screen reader announces text, label or supportive text.** When interacting with the language selector with a screen reader, you hear the button label and link names for each language.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0314"></a>`PSDS-TEST-0314` <a id="psds-req-0337"></a>`PSDS-REQ-0337` **Assistive technology can identify the languages used in the language selector.** When using a screen reader to access the language selector, the screen reader is able to determine which language is being announced (example: Español, Arabic). The language is also declared in the code. For example “span lang=”ar” xml:lang=”ar””

  WCAG [3.1.2 Language of Parts](https://www.w3.org/TR/WCAG21/#language-of-parts)
