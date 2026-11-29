# Banner

Document ID: `PSDS-DOC-0009`

A banner helps people verify the identity of the service operator.

## Guidance

Use a short banner to help visitors verify that a site is operated or authorised by the identified service provider. Put it in a consistent position before the main header. Use the verified service domain and name approved by the service owner. Explain that HTTPS protects the connection to the displayed domain. Encourage visitors to check the address as well.

Keep the collapsed message short. Place further verification advice in the expandable panel. Provide equivalent content in each supported language and identify each language in markup so assistive technology can pronounce it correctly. Avoid flags as indicators of language or identity. Use a banner only where the owner can substantiate the claim.

## Reference implementations

### Expandable verification banner

~~~html
<section aria-label="Verify this service">
  <details>
    <summary>Official website of Example Service</summary>
    <p>Check that the address is service.example.org and the connection uses HTTPS.</p>
    <p>Only share information you need to use the service.</p>
  </details>
</section>
~~~

### Verification banner in Spanish

~~~html
<section lang="es" aria-label="Verificar este servicio">
  <details>
    <summary>Sitio web oficial del Servicio de Ejemplo</summary>
    <p>Compruebe que la dirección sea service.example.org y que la conexión utilice HTTPS.</p>
  </details>
</section>
~~~

### Host web component

Use the same content and disclosure semantics if the host renders a custom element. Render readable content if that element fails to initialise.

~~~html
<service-verification-banner>
  <section aria-label="Verify this service">
    <details>
      <summary>Official website of Example Service</summary>
      <p>Check the published service address and use a secure connection.</p>
    </details>
  </section>
</service-verification-banner>
~~~

## Component semantics contract

Version 1.0 for web services. **Task:** Verify who operates the service. Source: PSDS-DOC-0009 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use visible operator text. In the expandable variant, name the disclosure button and expose its expanded state.

| Trigger | Expected experience | Verification |
|---|---|---|
| Open the explanation | Retain focus on the button and expose the verification information immediately after it. | Exercise this scenario in the host service and compare the observed result. |
| Close the explanation | Return the button to collapsed state and remove hidden links from the tab order. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0047](#psds-test-0047) — Screen reader does not announce decorative icons.
- [PSDS-TEST-0048](#psds-test-0048) — Screen reader announces the lock icon inside the parentheses.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0035"></a>`PSDS-TEST-0035` <a id="psds-req-0065"></a>`PSDS-REQ-0065` **Colour is not the only method used to convey meaning in the banner.** When viewing the banner, you never have to rely on colour alone to understand meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0036"></a>`PSDS-TEST-0036` <a id="psds-req-0066"></a>`PSDS-REQ-0066` **Text meets colour contrast requirements.** When you open the banner and use ANDI or another colour contrast analyzer to look at the hex numbers, the contrast between the banner text and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0037"></a>`PSDS-TEST-0037` <a id="psds-req-0067"></a>`PSDS-REQ-0067` **Icons meet colour contrast requirements.** When you open the banner and use ANDI or another colour contrast analyzer to look at the hex numbers, contrast between the icons and the background is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0038"></a>`PSDS-TEST-0038` <a id="psds-req-0068"></a>`PSDS-REQ-0068` **Banner appears consistently.** The banner appears in the same location on every page of your public service website.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the banner component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0039"></a>`PSDS-TEST-0039` <a id="psds-req-0069"></a>`PSDS-REQ-0069` **Text remains visible when screen is magnified.** When you zoom in to 200%, all text remains visible and the button text retains functionality.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0040"></a>`PSDS-TEST-0040` <a id="psds-req-0070"></a>`PSDS-REQ-0070` **Banner content is visible and functional when screen is magnified.** When you zoom in to 400%, banner content adjusts to fit the width of the screen without losing functionality.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the banner component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the banner.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0041"></a>`PSDS-TEST-0041` <a id="psds-req-0071"></a>`PSDS-REQ-0071` **Banner can be accessed, opened, and closed with only a keyboard.** When you navigate your site with a keyboard, you can access the banner by using `tab` to move forward or `shift` + `tab` to move backwards. You can use the `enter` and `spacebar` keys to open and close the banner.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0042"></a>`PSDS-TEST-0042` <a id="psds-req-0072"></a>`PSDS-REQ-0072` **Banner does not trap keyboard focus.** When you navigate with a keyboard, you can easily move into and out of the banner, regardless of whether the banner is open or closed. When you navigate out of an open banner using your keyboard, it doesn’t automatically close.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0043"></a>`PSDS-TEST-0043` <a id="psds-req-0073"></a>`PSDS-REQ-0073` **The banner button is the first interactive object after the “skip navigation” link.** When you navigate your site with a keyboard and bypass the “skip navigation” link, the “Here’s how you know” banner button is the first focusable item on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0044"></a>`PSDS-TEST-0044` <a id="psds-req-0074"></a>`PSDS-REQ-0074` **Focus indicator is clearly visible on banner.** When you use a keyboard to tab into the banner, the “Here’s how you know” button has a visible outline or other clear indication of focus. On a mobile device, this focus indicator should surround the entire banner element.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the banner component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0045"></a>`PSDS-TEST-0045` <a id="psds-req-0075"></a>`PSDS-REQ-0075` **Screen reader announces button.** When you use a screen reader and access the banner, the screen reader uses the word “button” to announce the “Here’s how you know” button.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0046"></a>`PSDS-TEST-0046` <a id="psds-req-0076"></a>`PSDS-REQ-0076` **Screen reader announces collapsed and expanded states.** When you first access the “Here’s how you know” button while using a screen reader, the screen reader announces that it is “collapsed.” When activated, the screen reader announces “expanded.”

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0047"></a>`PSDS-TEST-0047` <a id="psds-req-0077"></a>`PSDS-REQ-0077` **Screen reader does not announce decorative icons.** When you open the banner with a screen reader, you don’t hear any information about the flag, blue public service building, or green circled lock icon. When you view the alt text for the flag, blue public service building, and green circled lock icon, you see that the alt tag has an empty value.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0048"></a>`PSDS-TEST-0048` <a id="psds-req-0078"></a>`PSDS-REQ-0078` **Screen reader announces the lock icon inside the parentheses.** When you open the banner with a screen reader, the screen reader uses the words “lock icon” to announce the lock icon inside the parentheses.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)
