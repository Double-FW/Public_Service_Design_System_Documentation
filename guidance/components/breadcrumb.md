# Breadcrumb

Document ID: `PSDS-DOC-0010`

Breadcrumbs provide secondary navigation to help users understand where they are in a website.

## About the breadcrumb component

A breadcrumb bar shows the location of the current page in the site structure. It’s like a path from the current page back to the home page, showing each level of organisation in-between. Breadcrumbs allow a user to navigate “up” to a parent section instead of “Back” to the previous page. Use breadcrumbs to help users navigate and understand the organisation of your site.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default breadcrumb</h3>
<nav class="ds-breadcrumb" aria-label="Breadcrumbs,,">
  <ol class="ds-breadcrumb__list">
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Home</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>public service Contracting</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Contracting assistance programmes</span></a>
    </li>
    <li class="ds-breadcrumb__list-item ds-current" aria-current="page">
      <span>Economically disadvantaged women-owned small business public service
        contracting program</span>
    </li>
  </ol>
</nav>
<h3 class="site-preview-heading">Breadcrumb with Rdfa metadata</h3>
<nav class="ds-breadcrumb" aria-label="Breadcrumbs">
  <ol vocab="http://schema.org/" typeof="BreadcrumbList" class="ds-breadcrumb__list">
    <li property="itemListElement" typeof="ListItem" class="ds-breadcrumb__list-item">
      <a property="item" typeof="WebPage" href="/example" class="ds-breadcrumb__link"><span property="name">Home</span></a><meta property="position" content="1">
    </li>
    <li property="itemListElement" typeof="ListItem" class="ds-breadcrumb__list-item">
      <a property="item" typeof="WebPage" href="/example" class="ds-breadcrumb__link"><span property="name">public service Contracting</span></a><meta property="position" content="2">
    </li>
    <li property="itemListElement" typeof="ListItem" class="ds-breadcrumb__list-item">
      <a property="item" typeof="WebPage" href="/example" class="ds-breadcrumb__link"><span property="name">Contracting assistance programmes</span></a><meta property="position" content="3">
    </li>
    <li property="itemListElement" typeof="ListItem" class="ds-breadcrumb__list-item ds-current" aria-current="page">
      <span property="name">Women-owned small business public service contracting program</span><meta property="position" content="4">
    </li>
  </ol>
</nav>
<h3 class="site-preview-heading">Truncated breadcrumb</h3>
<nav class="ds-breadcrumb ds-breadcrumb--truncate" aria-label="Breadcrumbs,,,">
  <ol class="ds-breadcrumb__list">
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Home</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>public service Contracting</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Contracting assistance programmes</span></a>
    </li>
    <li class="ds-breadcrumb__list-item ds-current" aria-current="page">
      <span>Economically disadvantaged women-owned small business public service
        contracting program</span>
    </li>
  </ol>
</nav>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default breadcrumb</h3>
<nav class="ds-breadcrumb" aria-label="Breadcrumbs,,">
  <ol class="ds-breadcrumb__list">
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Home</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"
        ><span>public service Contracting</span></a
      >
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"
        ><span>Contracting assistance programmes</span></a
      >
    </li>
    <li class="ds-breadcrumb__list-item ds-current" aria-current="page">
      <span
        >Economically disadvantaged women-owned small business public service
        contracting program</span
      >
    </li>
  </ol>
</nav>

<h3 class="site-preview-heading">Breadcrumb with Rdfa metadata</h3>
<nav class="ds-breadcrumb" aria-label="Breadcrumbs">
  <ol
    vocab="http://schema.org/"
    typeof="BreadcrumbList"
    class="ds-breadcrumb__list"
  >
    <li
      property="itemListElement"
      typeof="ListItem"
      class="ds-breadcrumb__list-item"
    >
      <a
        property="item"
        typeof="WebPage"
        href="/example"
        class="ds-breadcrumb__link"
        ><span property="name">Home</span></a
      ><meta property="position" content="1" />
    </li>
    <li
      property="itemListElement"
      typeof="ListItem"
      class="ds-breadcrumb__list-item"
    >
      <a
        property="item"
        typeof="WebPage"
        href="/example"
        class="ds-breadcrumb__link"
        ><span property="name">public service Contracting</span></a
      ><meta property="position" content="2" />
    </li>
    <li
      property="itemListElement"
      typeof="ListItem"
      class="ds-breadcrumb__list-item"
    >
      <a
        property="item"
        typeof="WebPage"
        href="/example"
        class="ds-breadcrumb__link"
        ><span property="name">Contracting assistance programmes</span></a
      ><meta property="position" content="3" />
    </li>
    <li
      property="itemListElement"
      typeof="ListItem"
      class="ds-breadcrumb__list-item ds-current"
      aria-current="page"
    >
      <span property="name"
        >Women-owned small business public service contracting program</span
      ><meta property="position" content="4" />
    </li>
  </ol>
</nav>

<h3 class="site-preview-heading">Truncated breadcrumb</h3>
<nav
  class="ds-breadcrumb ds-breadcrumb--truncate"
  aria-label="Breadcrumbs,,,"
>
  <ol class="ds-breadcrumb__list">
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"><span>Home</span></a>
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"
        ><span>public service Contracting</span></a
      >
    </li>
    <li class="ds-breadcrumb__list-item">
      <a href="" class="ds-breadcrumb__link"
        ><span>Contracting assistance programmes</span></a
      >
    </li>
    <li class="ds-breadcrumb__list-item ds-current" aria-current="page">
      <span
        >Economically disadvantaged women-owned small business public service
        contracting program</span
      >
    </li>
  </ol>
</nav>
```

## Guidance

### When to use the breadcrumb component

- **When orientation matters.** Breadcrumbs show where the current page is located in the website hierarchy. Use a breadcrumb when it’s likely that a user will arrive at an interior page from search or from an outside link.
- **To facilitate navigation.** Breadcrumbs make it easier to understand complex sites. Use breadcrumbs to reinforce your site’s structure.

### When to consider something else

- **Simple sites.** If the website is not very deep and the context for the current page is clear from the main navigation.
- **Landing pages.** Omit breadcrumbs on the homepage of a site. Breadcrumbs could also be omitted from section landing pages. Breadcrumbs are most useful when the hierarchy is not immediately apparent from the main navigation.
- **Redundant side navigation.** When side navigation is used in combination with main navigation, it may be redundant to include breadcrumbs.
- **Step-by-step processes.** Use breadcrumbs for hierarchical relationships, not linear relationships (like individual steps in a multi-step process).

### Usability guidance

- **Consider alternatives to wrapping.** In general, rely on truncating the title of the current page over wrapping breadcrumb text. But usability comes first. Consider alternative approaches if the title of the current page is completely truncated. For example, a mobile-friendly breadcrumb may show only a page’s direct parent. Sites with very long breadcrumb trails might ultimately need to wrap breadcrumbs, or consider flattening the information architecture of the site.
- **Use complete page titles.** Use the same wording in breadcrumb text as in the page title.
- **Start with the word “Home”.** Rather than using a house icon, spell out the word “Home” as the first link in the breadcrumbs.
- **Consider size of tap targets on small widths.** Although breadcrumbs are frequently displayed using smaller text, make sure the text is not too small to select at small widths.
- **Optimise for search engines.** To be eligible for rich results display in search engine results, mark up your site’s breadcrumbs using JSON-LD (recommended) or RDFa.

### Accessibility guidance

Test the breadcrumb component in your own project.

The design system tested the breadcrumb component for accessibility. You should test your implementation, too.

[Use breadcrumb accessibility tests](#accessibility-tests)

- **Use the `nav` element.** This allows assistive technology to present the breadcrumbs in context as a navigational element on the page.
- **Treat separators as text when it comes to contrast.** Use separators that have AA contrast against their background.
- **Use ordered lists and list items.** Use an `ol` for breadcrumbs and an `li` for each item. This allows assistive technology to enumerate the items in the breadcrumbs and allows shortcuts between list items.
- **Use ARIA markup for additional context.** Use `aria-label="Breadcrumbs"` on the main element and `aria-current="page"` on the current page.
- **Hide separators from screen readers.** The separators between links in the breadcrumbs should not be read by screen readers.

### Using the breadcrumb component

#### Breadcrumb settings

| Variable                               | Description                                                                                                                                                                      |
|----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-breadcrumb-background-color ` | The background colour of the complete breadcrumb bar. `Default` uses body background colour set in `$theme-body-background-color`.                                               |
| ` $theme-breadcrumb-font-family `      | The family of the breadcrumb text.                                                                                                                                               |
| ` $theme-breadcrumb-font-size `        | The size of the breadcrumb text.                                                                                                                                                 |
| ` $theme-breadcrumb-link-color `       | The colour of breadcrumb link. Add the link colour and the system will generate the hover state. `Default` uses the default link settings calculated from your background color. |
| ` $theme-breadcrumb-min-width `        | The width at which the breadcrumb displays the full breadcrumb list.                                                                                                             |
| ` $theme-breadcrumb-padding-bottom `   | Padding below the breadcrumb.                                                                                                                                                    |
| ` $theme-breadcrumb-padding-top `      | Padding above the breadcrumb.                                                                                                                                                    |
| ` $theme-breadcrumb-padding-x `        | Padding to the right and left of the breadcrumb.                                                                                                                                 |
| ` $theme-breadcrumb-separator-color `  | Colour of the breadcrumb separator. This value needs AA contrast against the background.                                                                                         |

#### Breadcrumb variants

| Variant                    | Description                                                                                                |
|----------------------------|------------------------------------------------------------------------------------------------------------|
| `.ds-breadcrumb--wrap`     | Wrap the breadcrumb bar instead of truncating. This is now the default behaviour; the class has no effect. |
| `.ds-breadcrumb--truncate` | Truncate the breadcrumb bar to a single line with ellipsis.                                                |

## Package

- **Package usage:** `@forward "ds-breadcrumb";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Return to the parent service section. Source: PSDS-DOC-0010 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a named navigation landmark containing an ordered list. Give ancestors descriptive links and identify the current page.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read the trail | The order runs from the broadest section to the current page. Decorative separators add no spoken content. | Exercise this scenario in the host service and compare the observed result. |
| Activate a parent link | The destination matches the named section and its heading confirms arrival. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0061](#psds-test-0061) — Screen reader announces breadcrumb link titles and state of each link.
- [PSDS-TEST-0062](#psds-test-0062) — Screen reader provides direct description of links.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0049"></a>`PSDS-TEST-0049` <a id="psds-req-0079"></a>`PSDS-REQ-0079` **Breadcrumb text and background meet colour contrast requirements.** When you use a colour contrast checker to view the breadcrumb navigation, contrast between the text and background colours is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0050"></a>`PSDS-TEST-0050` <a id="psds-req-0080"></a>`PSDS-REQ-0080` **Breadcrumb separators (arrows) meet colour contrast requirements.** When you use a colour contrast checker to view the breadcrumb navigation, contrast between the separators (arrows) and background colours is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0051"></a>`PSDS-TEST-0051` <a id="psds-req-0081"></a>`PSDS-REQ-0081` **Breadcrumb links appear in the same location and order on every page of the website.** When you navigate to different pages on the website, the breadcrumb links are always in the same order and in the same place.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

- <a id="psds-test-0052"></a>`PSDS-TEST-0052` <a id="psds-req-0082"></a>`PSDS-REQ-0082` **Breadcrumb links provide location within a set of pages.** When navigating through different pages, the breadcrumb provides clarity on your location on the site.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.8 Location](https://www.w3.org/TR/WCAG21/#location)

- <a id="psds-test-0053"></a>`PSDS-TEST-0053` <a id="psds-req-0083"></a>`PSDS-REQ-0083` **Colour is not the only method used to convey the breadcrumb link states.** When navigating through the breadcrumb links, you can read text to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the breadcrumb component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0054"></a>`PSDS-TEST-0054` <a id="psds-req-0084"></a>`PSDS-REQ-0084` **Breadcrumb text and links are visible and functional when screen is magnified.** When you zoom in to 200%, breadcrumb link text is still readable and legible and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0055"></a>`PSDS-TEST-0055` <a id="psds-req-0085"></a>`PSDS-REQ-0085` **Breadcrumb text and links can wrap when magnified more than 200%.** When you zoom in to 400%, longer breadcrumb link text may wrap, but is still readable and legible and properly sized.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the breadcrumb component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the breadcrumb.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0056"></a>`PSDS-TEST-0056` <a id="psds-req-0086"></a>`PSDS-REQ-0086` **Keyboard can access all links in the breadcrumb.** When you navigate through the breadcrumb navigation with a keyboard, you can interact with every link inside it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0057"></a>`PSDS-TEST-0057` <a id="psds-req-0087"></a>`PSDS-REQ-0087` **Focus follows logical content order.** When you tab through the breadcrumb with a keyboard, the focus on the links stays in logical order in relation to the other links in the breadcrumb.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0058"></a>`PSDS-TEST-0058` <a id="psds-req-0088"></a>`PSDS-REQ-0088` **Focus indicator is clearly visible in breadcrumb.** When you use a keyboard to tab into the breadcrumb, the links have a visible underline, bold style or other clear indication that links are interactive.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the breadcrumb component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0059"></a>`PSDS-TEST-0059` <a id="psds-req-0089"></a>`PSDS-REQ-0089` **Screen reader announces breadcrumb navigation region and items.** When using a screen reader to access the breadcrumb navigation, you hear “breadcrumb navigation” and the list of items in the navigation.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0060"></a>`PSDS-TEST-0060` <a id="psds-req-0090"></a>`PSDS-REQ-0090` **Screen reader announces breadcrumb navigation in hierarchical order.** When you use a screen reader and reach the breadcrumb navigation, items will be announced in the order that reflects order of the pages on the site.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0061"></a>`PSDS-TEST-0061` <a id="psds-req-0091"></a>`PSDS-REQ-0091` **Screen reader announces breadcrumb link titles and state of each link.** When using a screen reader and you tab through the breadcrumb links, you hear link title and if it has been visited or not. You will also hear “current” for the final breadcrumb item.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0062"></a>`PSDS-TEST-0062` <a id="psds-req-0092"></a>`PSDS-REQ-0092` **Screen reader provides direct description of links.** When you navigate to the breadcrumb with a screen reader, link titles are read aloud, and match the text seen on screen.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)
