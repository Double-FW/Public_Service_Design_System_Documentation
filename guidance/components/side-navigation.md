# Side navigation

Document ID: `PSDS-DOC-0044`

Hierarchical, vertical navigation to place at the side of a page.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col-4 margin-bottom-4 tablet:margin-bottom-0">
    <nav aria-label="Side navigation,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>

  <div class="tablet:grid-col-4 margin-bottom-4 tablet:margin-bottom-0">
    <nav aria-label="Side navigation,,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
      <ul class="ds-sidenav__sublist">
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example" class="ds-current">Child link</a>
        </li>
      </ul>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>

  <div class="tablet:grid-col-4">
    <nav aria-label="Side navigation,,,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
      <ul class="ds-sidenav__sublist">
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
          <ul class="ds-sidenav__sublist">
            <li class="ds-sidenav__item">
              <a href="/example">Grandchild link</a>
            </li>
            <li class="ds-sidenav__item">
              <a href="/example" class="ds-current">Grandchild link</a>
            </li>
            <li class="ds-sidenav__item">
              <a href="/example">Grandchild link</a>
            </li>
          </ul>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
      </ul>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>
</div>
```

### Code examples

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col-4 margin-bottom-4 tablet:margin-bottom-0">
    <nav aria-label="Side navigation,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>

  <div class="tablet:grid-col-4 margin-bottom-4 tablet:margin-bottom-0">
    <nav aria-label="Side navigation,,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
      <ul class="ds-sidenav__sublist">
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example" class="ds-current">Child link</a>
        </li>
      </ul>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>

  <div class="tablet:grid-col-4">
    <nav aria-label="Side navigation,,,">
  <ul class="ds-sidenav">
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example" class="ds-current">Current page</a>
      <ul class="ds-sidenav__sublist">
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
          <ul class="ds-sidenav__sublist">
            <li class="ds-sidenav__item">
              <a href="/example">Grandchild link</a>
            </li>
            <li class="ds-sidenav__item">
              <a href="/example" class="ds-current"
                >Grandchild link</a
              >
            </li>
            <li class="ds-sidenav__item">
              <a href="/example">Grandchild link</a>
            </li>
          </ul>
        </li>
        <li class="ds-sidenav__item">
          <a href="/example">Child link</a>
        </li>
      </ul>
    </li>
    <li class="ds-sidenav__item">
      <a href="/example">Parent link</a>
    </li>
  </ul>
</nav>
  </div>
</div>
```

## Guidance

### When to use the side navigation component

- **To display a navigational hierarchy with one to three levels.**
- **To display the “sub-navigation” within a section of the website.**

### When to consider something else

- **Small site.** If the site has fewer than five pages, consider organising the page without a navigational hierarchy.
- **Existing navigation.** If your page already has a horizontal and vertical navigation bar, consider ways to simplify your navigation system.

### Usability guidance

- **Show the current page.** Indicate where a user is within the navigational hierarchy. Use the “active” state to show users which page they have navigated to.
- **Keep the navigation links short.** They can be shorter derivatives of page titles themselves.
- **Always test your navigation.** If the navigation hierarchy is too long, users may miss items at the bottom. If it’s too deep, users may miss items that require too many clicks. Usability test to find the right balance between breadth and depth.

### Accessibility guidance

Test the side navigation component in your own project.

The design system tested the side navigation component for accessibility. You should test your implementation, too.

[Use side navigation accessibility tests](#accessibility-tests)

- The width of the current menu item’s highlight border is set with the `$theme-sidenav-current-border-width` variable.

### Using the side navigation component

#### Side navigation settings

| Variable                                | Description                                                                                             |
|-----------------------------------------|---------------------------------------------------------------------------------------------------------|
| ` $theme-sidenav-current-border-width ` | Width of the current section indicator.                                                                 |
| ` $theme-sidenav-font-family `          | Font family of the side navigation.                                                                     |
| ` $theme-sidenav-reorder `              | Reorder Documentation template sidenav with CSS. Favour code example in Documentation template instead. |

#### Side navigation variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-sidenav";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Move between related service sections. Source: PSDS-DOC-0044 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a named navigation landmark, nested lists for hierarchy and an explicit current-page indication.

| Trigger | Expected experience | Verification |
|---|---|---|
| Find the current section | The active page and its place in the hierarchy are identifiable without colour. | Exercise this scenario in the host service and compare the observed result. |
| Follow a sibling link | The destination heading and current-page state agree with the selected link. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0437](#psds-test-0437) — Screen reader provides direct description of links.
- [PSDS-TEST-0438](#psds-test-0438) — Side navigation link titles and states of links are announced.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0429"></a>`PSDS-TEST-0429` <a id="psds-req-0450"></a>`PSDS-REQ-0450` **Side navigation appears in the same location and order on every page of the website.** When you navigate to different pages on the website, the side navigation is always in the same order and in the same place.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

- <a id="psds-test-0430"></a>`PSDS-TEST-0430` <a id="psds-req-0451"></a>`PSDS-REQ-0451` **Side navigation clearly indicates location on the website.** When viewing side navigation content, the links have distinct styling that give clear visual indication of where you are in the site. There are also other visual elements to further indicate where you are in relation to the navigation tree.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.8 Location](https://www.w3.org/TR/WCAG21/#location)

- <a id="psds-test-0431"></a>`PSDS-TEST-0431` <a id="psds-req-0452"></a>`PSDS-REQ-0452` **Side navigation link text and background meet colour contrast requirements.** When you use a colour contrast checker to view the side navigation, contrast between the text and background colours is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0432"></a>`PSDS-TEST-0432` <a id="psds-req-0453"></a>`PSDS-REQ-0453` **Colour is not the only method used to convey side navigation link states.** When viewing the side navigation links, you can read text to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the side navigation component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the side navigation.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0433"></a>`PSDS-TEST-0433` <a id="psds-req-0454"></a>`PSDS-REQ-0454` **Keyboard can access all links in the side navigation.** When you navigate through the side navigation with a keyboard, you can interact with every link inside it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0434"></a>`PSDS-TEST-0434` <a id="psds-req-0455"></a>`PSDS-REQ-0455` **Side navigation does not trap keyboard focus.** When you navigate through side navigation links with a keyboard, you can easily move into and out to get to other content.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0435"></a>`PSDS-TEST-0435` <a id="psds-req-0456"></a>`PSDS-REQ-0456` **Focus indicator is clearly visible in side navigation.** When you use a keyboard to navigate through the side navigation, there will be a visible outline or other clear indication where the focus is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the side navigation component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0436"></a>`PSDS-TEST-0436` <a id="psds-req-0457"></a>`PSDS-REQ-0457` **Screen reader announces side navigation region and items.** When using a screen reader to access the side navigation, you hear “side navigation” or “section navigation” and the list of items in the navigation.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0437"></a>`PSDS-TEST-0437` <a id="psds-req-0458"></a>`PSDS-REQ-0458` **Screen reader provides direct description of links.** When you navigate to the side navigation with a screen reader, link titles are read aloud, and match the text seen on screen.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0438"></a>`PSDS-TEST-0438` <a id="psds-req-0459"></a>`PSDS-REQ-0459` **Side navigation link titles and states of links are announced.** When using a screen reader and you tab through the side navigation, you hear link titles and if they have been visited or not. You will also be able to tell if a link is a parent or sub-menu link and how many links are present.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
