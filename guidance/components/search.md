# Search

Document ID: `PSDS-DOC-0042`

Search allows users to search for specific content if they know what search terms to use or can’t find desired content in the main navigation

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<section aria-label="Search component">
  <form class="ds-search" role="search">
    <label class="ds-sr-only" for="search-field">Search</label>
    <input class="ds-input" id="search-field" type="search" name="search">
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Search </span><img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Search">
    </button>
  </form>
</section>
<h3 class="site-preview-heading">Big variant</h3>
<section aria-label="Big search component">
  <form class="ds-search ds-search--big" role="search">
    <label class="ds-sr-only" for="search-field-en-big">Search</label>
    <input class="ds-input" id="search-field-en-big" type="search" name="search">
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Search </span><img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Search">
    </button>
  </form>
</section>
<h3 class="site-preview-heading">Small variant</h3>
<section aria-label="Small search component">
  <form class="ds-search ds-search--small" role="search">
    <label class="ds-sr-only" for="search-field-en-small">Search</label>
    <input class="ds-input" id="search-field-en-small" type="search" name="search">
    <button class="ds-button" type="submit">
      <img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Search">
    </button>
  </form>
</section>
<h3 class="site-preview-heading">Spanish default variant</h3>
<section aria-label="Default (Spanish) search component">
  <form class="ds-search" role="search">
    <label class="ds-sr-only" for="search-field-es">Buscar</label>
    <input class="ds-input" id="search-field-es" type="search" name="search">
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Buscar </span><img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Buscar">
    </button>
  </form>
</section>
<h3 class="site-preview-heading">Spanish big variant</h3>
<section aria-label="Big (Spanish) search component">
  <form class="ds-search ds-search--big" role="search">
    <label class="ds-sr-only" for="search-field-es-big">Buscar</label>
    <input class="ds-input" id="search-field-es-big" type="search" name="search">
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Buscar </span><img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Buscar">
    </button>
  </form>
</section>
<h3 class="site-preview-heading">Spanish small variant</h3>
<section aria-label="Small (Spanish) search component">
  <form class="ds-search ds-search--small" role="search">
    <label class="ds-sr-only" for="search-field-es-small">Buscar</label>
    <input class="ds-input" id="search-field-es-small" type="search" name="search">
    <button class="ds-button" type="submit">
      <img src="/assets/example-image.svg" class="ds-search__submit-icon" alt="Buscar">
    </button>
  </form>
</section>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<section aria-label="Search component">
  <form class="ds-search" role="search">
    <label class="ds-sr-only" for="search-field">Search</label>
    <input class="ds-input" id="search-field" type="search" name="search" />
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Search </span
      ><img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Search"
      />
    </button>
  </form>
</section>

<h3 class="site-preview-heading">Big variant</h3>
<section aria-label="Big search component">
  <form class="ds-search ds-search--big" role="search">
    <label class="ds-sr-only" for="search-field-en-big">Search</label>
    <input
      class="ds-input"
      id="search-field-en-big"
      type="search"
      name="search"
    />
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Search </span
      ><img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Search"
      />
    </button>
  </form>
</section>

<h3 class="site-preview-heading">Small variant</h3>
<section aria-label="Small search component">
  <form class="ds-search ds-search--small" role="search">
    <label class="ds-sr-only" for="search-field-en-small">Search</label>
    <input
      class="ds-input"
      id="search-field-en-small"
      type="search"
      name="search"
    />
    <button class="ds-button" type="submit">
      <img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Search"
      />
    </button>
  </form>
</section>

<h3 class="site-preview-heading">Spanish default variant</h3>
<section aria-label="Default (Spanish) search component">
  <form class="ds-search" role="search">
    <label class="ds-sr-only" for="search-field-es">Buscar</label>
    <input class="ds-input" id="search-field-es" type="search" name="search" />
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Buscar </span
      ><img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Buscar"
      />
    </button>
  </form>
</section>

<h3 class="site-preview-heading">Spanish big variant</h3>
<section aria-label="Big (Spanish) search component">
  <form class="ds-search ds-search--big" role="search">
    <label class="ds-sr-only" for="search-field-es-big">Buscar</label>
    <input
      class="ds-input"
      id="search-field-es-big"
      type="search"
      name="search"
    />
    <button class="ds-button" type="submit">
      <span class="ds-search__submit-text">Buscar </span
      ><img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Buscar"
      />
    </button>
  </form>
</section>

<h3 class="site-preview-heading">Spanish small variant</h3>
<section aria-label="Small (Spanish) search component">
  <form class="ds-search ds-search--small" role="search">
    <label class="ds-sr-only" for="search-field-es-small">Buscar</label>
    <input
      class="ds-input"
      id="search-field-es-small"
      type="search"
      name="search"
    />
    <button class="ds-button" type="submit">
      <img
        src="/assets/example-image.svg"
        class="ds-search__submit-icon"
        alt="Buscar"
      />
    </button>
  </form>
</section>
```

## Guidance

### When to use the search component

- **Use site search.** There will always be users who would benefit from being able to search your site.

### When to consider something else

- **Very small sites.** On single-page or very small sites, you may be able to get away without a search bar.

### Usability guidance

- **Make the input at least 27 characters wide.** Allow the search component to be as wide as possible, but a minimum of 27 characters wide. This allows users to enter multiple search terms and still be able to see all of them. The more users can see their search terms, the easier it is to review, verify, and submit their search query. Romance languages are about 20% longer than English, so account for text swell on multilingual websites.
- **The magnifying glass icon is effective.** The magnifying glass has been shown to be almost universally recognised by users as an indicator of search, and doesn’t need to be visually paired with the word “Search” as long as it remains for screen readers.
- **Search terms should persist into search results.** When displaying the search results, preload the search bar content with the original search terms.
- **Use a full search box on the home page.** On a site’s home page the search function should appear as a search box instead of a link so users can locate it easily.
- **Don’t offer advanced search as the default.** The majority of people will do a simple search with one or two search terms. If advanced search is offered, it increases the likelihood of mistakes.
- **Use a label even if it’s visually hidden.** The form field should include a label for screen reader users.
- **The search button should be a submit button.** This reduces the number of keystrokes required to use the form.

### Accessibility guidance

Test the search component in your own project.

The design system tested the search component for accessibility. You should test your implementation, too.

[Use search accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Include the word “Search” in the button.** Always include the word “search” inside the `<button>` element for screen readers. You can visually hide this text using the CSS class `ds-sr-only` or Sass mixin `@include sr-only`.

### Using the search component

#### Search settings

| Variable                      | Description                    |
|-------------------------------|--------------------------------|
| ` $theme-search-font-family ` | Font family of the search.     |
| ` $theme-search-min-width `   | Min-width of the search input. |

#### Search variants

| Variant             | Description                                                                            |
|---------------------|----------------------------------------------------------------------------------------|
| `.ds-search--big`   | Search component with increased padding and font-size.                                 |
| `.ds-search--small` | A compact variation of the search. Uses a magnifying glass icon for the submit button. |

## Package

- **Package usage:** `@forward "ds-search";`
- **Dependencies:** `service-design-system-fonts`, `ds-button`, `ds-icon`, `ds-input`, `service-design-system-helpers`

## Component semantics contract

Version 1.0 for web services. **Task:** Find a service by keyword. Source: PSDS-DOC-0042 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a search landmark with a labelled query field and a named submit button.

| Trigger | Expected experience | Verification |
|---|---|---|
| Submit the query | The results identify the search term and provide a meaningful heading. Keyboard submission and button activation agree. | Exercise this scenario in the host service and compare the observed result. |
| Receive no results | Retain the query and offer a clear way to revise it or browse services. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0414](#psds-test-0414) — You hear the labels for “search” and “search button.”
- [PSDS-TEST-0415](#psds-test-0415) — You hear the roles “button” and “text edit.”

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0394"></a>`PSDS-TEST-0394` <a id="psds-req-0415"></a>`PSDS-REQ-0415` **Search component matches device orientation.** On mobile devices and tablets, the search component should work in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0395"></a>`PSDS-TEST-0395` <a id="psds-req-0416"></a>`PSDS-REQ-0416` **Colour is not the only method used to convey the search button’s meaning.** When using the search button, “search” text or a magnifying glass icon convey the button’s meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0396"></a>`PSDS-TEST-0396` <a id="psds-req-0417"></a>`PSDS-REQ-0417` **Search button background and text meet colour contrast requirements.** When you use ANDI colour contrast analyzer on the search button text, the contrast between background and lettering is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0397"></a>`PSDS-TEST-0397` <a id="psds-req-0418"></a>`PSDS-REQ-0418` **Search button background and icon meet colour contrast requirements.** When you use ANDI colour contrast analyzer on the search icon button, the contrast between the background and icon is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0398"></a>`PSDS-TEST-0398` <a id="psds-req-0419"></a>`PSDS-REQ-0419` **Search is not the only means for site navigation.** When you navigate the website, there are at least two methods to reach a webpage. You may choose to use search to navigate, along with using header navigation, site map or other navigation elements.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.5 Multiple ways](https://www.w3.org/TR/WCAG21/#multiple-ways)

- <a id="psds-test-0399"></a>`PSDS-TEST-0399` <a id="psds-req-0420"></a>`PSDS-REQ-0420` **The label “search” always has the same meaning and function.** You can hear “search” when tabbing over the search button with a screen reader; you use the word “search” as a voice command to activate search. You can see the word “search” or a magnifying glass icon when looking at the search button.

  WCAG [2.5.3 Label in name](https://www.w3.org/TR/WCAG21/#label-in-name)

- <a id="psds-test-0400"></a>`PSDS-TEST-0400` <a id="psds-req-0421"></a>`PSDS-REQ-0421` **The height and width of the search button touch target is at least 44 pixels.** Touch target size can be calculated by adding the height or width of the element and the spacing that separates it from adjacent targets. When you select “inspect element” to review the button’s size, you can see the button and its spacing is at least 44 pixels wide by 44 pixels tall.

  WCAG [2.5.5 Target size](https://www.w3.org/TR/WCAG21/#target-size)

- <a id="psds-test-0401"></a>`PSDS-TEST-0401` <a id="psds-req-0422"></a>`PSDS-REQ-0422` **The site search feature appears in the same location on every page of the website.** When you navigate to different pages on the website, the search feature is always in the same place.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

- <a id="psds-test-0402"></a>`PSDS-TEST-0402` <a id="psds-req-0423"></a>`PSDS-REQ-0423` **Magnifying glass icon is only used to indicate “search” in every instance on the site.** When you see or tab to the magnifying glass icon anywhere on the site, it will always and only be used to indicate search.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

- <a id="psds-test-0403"></a>`PSDS-TEST-0403` <a id="psds-req-0424"></a>`PSDS-REQ-0424` **Search offers visual and auditory instructions.** When you use the search component, you hear details about the purpose of the input with a screen reader or see them on the page. The instructions are specific to the search’s intent (e.g., “search this site”, “search this directory”).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

- <a id="psds-test-0404"></a>`PSDS-TEST-0404` <a id="psds-req-0425"></a>`PSDS-REQ-0425` **Search instructions are persistent.** When using the search feature, the instructions remain on screen and do not disappear from view.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the search component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0405"></a>`PSDS-TEST-0405` <a id="psds-req-0426"></a>`PSDS-REQ-0426` **Using zoom does not obstruct the text field or search button.** When you zoom to 200%, you can see the text field and button. They do not overlap with other content, and no scrolling is needed.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the search component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the search.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0406"></a>`PSDS-TEST-0406` <a id="psds-req-0427"></a>`PSDS-REQ-0427` **A mouse is not required to perform actions in the search component.** When you use a keyboard to tab into the search component, you can type, delete, select and deselect the search button, and perform the search.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0407"></a>`PSDS-TEST-0407` <a id="psds-req-0428"></a>`PSDS-REQ-0428` **Search input field and search button do not trap focus.** When you use a keyboard to tab from search into other interactive elements, you don’t get stuck in the search button or text input field.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0408"></a>`PSDS-TEST-0408` <a id="psds-req-0429"></a>`PSDS-REQ-0429` **Focus indicators are clearly visible.** When you use a keyboard to tab into the search input or button, the focused element has a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0409"></a>`PSDS-TEST-0409` <a id="psds-req-0430"></a>`PSDS-REQ-0430` **The focus indicator has proper size, perimeter and contrast.** When you use a keyboard to tab into the search component, the focus indicator is clearly visible with the proper size, perimeter, and contrast.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the search component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0410"></a>`PSDS-TEST-0410` <a id="psds-req-0431"></a>`PSDS-REQ-0431` **Page context does not change before search submission.** Unless notified beforehand, page content stays the same until you submit the search. If search results are opened within a new window, an advanced warning should be given alongside search instructions in the `aria-label` or button text.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

- <a id="psds-test-0411"></a>`PSDS-TEST-0411` <a id="psds-req-0432"></a>`PSDS-REQ-0432` **Screen reader announces elements to match visual order on screen.** When using a screen reader, the search field and button are announced in the same order that they appear on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0412"></a>`PSDS-TEST-0412` <a id="psds-req-0433"></a>`PSDS-REQ-0433` **Input search field announces purpose.** When you tab into the text input search field, you hear “search,” so you know it’s a search field you can type into.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0413"></a>`PSDS-TEST-0413` <a id="psds-req-0434"></a>`PSDS-REQ-0434` **Icon and button announce search upon initial interaction.** When tabbing onto the search icon and button with your screen reader, you hear the words “search button.”

  WCAG [1.3.6 Identify purpose](https://www.w3.org/TR/WCAG21/#identify-purpose)

- <a id="psds-test-0414"></a>`PSDS-TEST-0414` <a id="psds-req-0435"></a>`PSDS-REQ-0435` **You hear the labels for “search” and “search button.”** When you use a screen reader to search, the label for the text field says “search.” The button label is called “search button.”

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0415"></a>`PSDS-TEST-0415` <a id="psds-req-0436"></a>`PSDS-REQ-0436` **You hear the roles “button” and “text edit.”** When you use a screen reader to search and you tab to the search button, you hear the role “button.” When you tab to the text input field, you hear “text edit,” which indicates the role of the field.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
