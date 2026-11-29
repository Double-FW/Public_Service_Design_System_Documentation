# Card

Document ID: `PSDS-DOC-0013`

Cards contain content and actions about a single subject.

## About the card component

A **card** is often a subset or summary of a larger idea. It acts as an entry point to more detailed information. This summary can contain a variety of content types, such as text, images and multimedia, or buttons and links.

An individual card is typically **a member of a collection** of similar cards, not a single card in isolation. A card is distinguished from others in its collection by its content, and cards are distinguished from the broader page context in form — usually with a border or a shadow.

Finally, a card is **modular**, which means you can vary the order of cards in a collection without destroying any individual card’s meaning.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default card</h3>
<ul class="ds-card-group">
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Card</h4>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Facilis earum
          tenetur quo cupiditate, eaque qui officia recusandae.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Card with Media</h4>
      </div>
      <div class="ds-card__media">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Facilis earum
          tenetur quo cupiditate, eaque qui officia recusandae.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4 ds-card--header-first">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Media with header first</h4>
      </div>
      <div class="ds-card__media ds-card__media--exdent">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempore
          possimus similique nemo odit doloremque laudantium?
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Inset media</h4>
      </div>
      <div class="ds-card__media ds-card__media--inset">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Etiam vitae sodales metus. Fusce id orci dignissim, efficitur risus
          eget, tempus odio. Donec lectus ante, auctor eget cursus sed,
          convallis quis magna. Orci varius natoque penatibus et magnis dis
          parturient montes, nascetur ridiculus mus. Mauris mattis tellus
          bibendum aliquet malesuada.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Exdent media</h4>
      </div>
      <div class="ds-card__media ds-card__media--exdent">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempore
          possimus similique nemo odit doloremque laudantium?
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
</ul>
<h3 class="site-preview-heading">Flag layout card</h3>
<ul class="ds-card-group">
  <li class="ds-card ds-card--flag flex-1">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Default flag</h4>
      </div>
      <div class="ds-card__media">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>Lorem ipsum dolor sit amet consectetur adipisicing elit.</p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card ds-card--flag flex-1 ds-card--media-right">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Flag media right inset</h4>
      </div>
      <div class="ds-card__media ds-card__media--inset">
        <div class="ds-card__img">
          <img src="/assets/example-image.svg" alt="A placeholder image">
        </div>
      </div>
      <div class="ds-card__body">
        <p>Lorem ipsum dolor sit amet consectetur adipisicing elit.</p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
</ul>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default card</h3>
<ul class="ds-card-group">
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Card</h4>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Facilis earum
          tenetur quo cupiditate, eaque qui officia recusandae.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Card with Media</h4>
      </div>
      <div class="ds-card__media">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Facilis earum
          tenetur quo cupiditate, eaque qui officia recusandae.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4 ds-card--header-first">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Media with header first</h4>
      </div>
      <div class="ds-card__media ds-card__media--exdent">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempore
          possimus similique nemo odit doloremque laudantium?
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Inset media</h4>
      </div>
      <div class="ds-card__media ds-card__media--inset">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Etiam vitae sodales metus. Fusce id orci dignissim, efficitur risus
          eget, tempus odio. Donec lectus ante, auctor eget cursus sed,
          convallis quis magna. Orci varius natoque penatibus et magnis dis
          parturient montes, nascetur ridiculus mus. Mauris mattis tellus
          bibendum aliquet malesuada.
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card tablet-lg:grid-col-6 widescreen:grid-col-4">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Exdent media</h4>
      </div>
      <div class="ds-card__media ds-card__media--exdent">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempore
          possimus similique nemo odit doloremque laudantium?
        </p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
</ul>

<h3 class="site-preview-heading">Flag layout card</h3>
<ul class="ds-card-group">
  <li class="ds-card ds-card--flag flex-1">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Default flag</h4>
      </div>
      <div class="ds-card__media">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>Lorem ipsum dolor sit amet consectetur adipisicing elit.</p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
  <li class="ds-card ds-card--flag flex-1 ds-card--media-right">
    <div class="ds-card__container">
      <div class="ds-card__header">
        <h4 class="ds-card__heading">Flag media right inset</h4>
      </div>
      <div class="ds-card__media ds-card__media--inset">
        <div class="ds-card__img">
          <img
            src="/assets/example-image.svg"
            alt="A placeholder image"
          />
        </div>
      </div>
      <div class="ds-card__body">
        <p>Lorem ipsum dolor sit amet consectetur adipisicing elit.</p>
      </div>
      <div class="ds-card__footer">
        <a href="#" class="ds-button">Visit Florida Keys</a>
      </div>
    </div>
  </li>
</ul>
```

## Guidance

### When to use the card component

- **Collections of related content.** Cards help present a collection of related groups of content, like articles or sections of a website.

### When to consider something else

- **Tabular data.** Don’t use a card as a substitute for a table row.
- **Simple calls to action.** Use a button instead.
- **Standalone content.** Consider an `aside` or another standalone element.
- **Sequential, continuous text.** Cards should be self-contained and modular. If the reader is meant to read from card to card, consider a list or simple body text and headings.

### Usability guidance

- **Make cards actionable.** Since cards are used as a summary of more detailed information, any individual card should link out to that information.
- **Don’t use the card component only for decoration.** Use the card component for cards, not for any type of content that’s designed to have a border around it.
- **Include non-redundant content.** Don’t repeat images or content common to all or most cards in a collection. Repeated information (like using the same image for each card in a collection) makes it more difficult to distinguish cards from one another.
- **Make sure images are properly sized.** Cards often change size depending on the device. Make sure you use an image that works well on any device at any size.
- **Use simple styling.** Avoid distracting skeumorphism. Don’t include any card styling that calls too much attention to the metaphor of a paper card, like folds, bent edges, or paper texture.

### Accessibility guidance

Test the card component in your own project.

The design system tested the card component for accessibility. You should test your implementation, too.

[Use card accessibility tests](#accessibility-tests)

- **Use unordered lists and list items.** Use a `ul` for a card group and an `li` for each card. This formatting allows screen readers to enumerate the items in the card group and allows shortcuts between list items.
- **Use the appropriate heading level for your page.** Update heading level based on the content of your page to make sure card headings are in the correct, logical outline order.
- **Use CSS to order the media element.** Logically, the media element should follow the header element. Don’t re-organize the markup to reverse their order.

### Using the card component

- **Control card size and layout with the design system utilities.** The card component works well with [layout grid utilities](../utilities/layout-grid.md). The `ds-card-group` block is functionally a wrap-able `grid-row`, and each individual `ds-card` is a `grid-col`. This means you can use a grid utility like `tablet:grid-col-4` to set a four-column size on a card at `tablet` width. You can also set custom grid gaps on a `ds-card-group` using `grid-gap` utilities.

  Since the Design System grid is based on flexbox, you can use [flex positioning utilities](../utilities/flex.md) on the card group. The default alignment is stretch (stretch aligns the top and bottom of each card in a row), but the `flex-align-start` utility can set the alignment to the top of the row.

- **Control image aspect ratio with the `add-aspect` utility.** Add [aspect ratio utility classes](../utilities/height-and-width.md#aspect-ratio) to `ds-card__img` or `ds-card__media` elements to control the aspect ratio on card images. Alternatively, control aspect ratio in your Sass files via the [`add-aspect` mixin](../utilities/height-and-width.md#utility-mixins).

- **Style cards with utilities.** Style the `ds-card__container` element with utilities to achieve custom effects, such as changing the border or background colour or adding a drop shadow.

#### Card settings

| Variable                          | Description                                            |
|-----------------------------------|--------------------------------------------------------|
| ` $theme-card-border-color `      | Stroke colour of card.                                 |
| ` $theme-card-border-radius `     | Border radius of card.                                 |
| ` $theme-card-border-width `      | Stroke thickness of card.                              |
| ` $theme-card-gap `               | Gap between cards in a card group.                     |
| ` $theme-card-flag-min-width `    | Width at which flag cards change to horizontal layout. |
| ` $theme-card-flag-image-width `  | Fixed image width in the card flag variant.            |
| ` $theme-card-font-family `       | Font family for card body.                             |
| ` $theme-card-header-typeset `    | Family, size, and line height of the heading.          |
| ` $theme-card-margin-bottom `     | Bottom margin for card.                                |
| ` $theme-card-padding-perimeter ` | Padding between card elements and card border.         |
| ` $theme-card-padding-y `         | Vertical padding between card elements.                |

#### Card variants

| Variant                    | Description                                                                                                                  |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `.ds-card--flag`           | Display in a horizontal (“flag”) orientation at a specified width (`$theme-card-flag-min-width`).                            |
| `.ds-card--header-first`   | Displays the header element before the media element.                                                                        |
| `.ds-card--media-right`    | In combination with `ds-card--flag`, sets the media element on the right. (Flag cards display media on the left by default.) |
| `.ds-card__media--inset`   | Indents the media element so it doesn’t extend to the edge of the card.                                                      |
| `.ds-card__body--exdent`   | Extends the body element out over the card border. Useful for light-bordered cards.                                          |
| `.ds-card__footer--exdent` | Extends the footer element out over the card border. Useful for light-bordered cards.                                        |
| `.ds-card__header--exdent` | Extends the header element out over the card border. Useful for light-bordered cards.                                        |
| `.ds-card__media--exdent`  | Extends the media element out over the card border. Useful for light-bordered cards.                                         |

## Package

- **Package usage:** `@forward "ds-card";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose a service from a set of cards. Source: PSDS-DOC-0013 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Give the card a descriptive heading and the destination a native link. Any secondary action has its own control.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read the card in sequence | The heading, summary and actions make sense together without relying on the card border. | Exercise this scenario in the host service and compare the observed result. |
| Activate a secondary action | Only its named action runs. Focus remains predictable and the main destination is still available. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0097](#psds-test-0097) — Card content is announced in the same order it appears on the page.
- [PSDS-TEST-0098](#psds-test-0098) — Screen reader announces roles and states of links.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0085"></a>`PSDS-TEST-0085` <a id="psds-req-0115"></a>`PSDS-REQ-0115` **Colour is not the only method used to convey meaning.** When you view the elements in a card, you can see and read text, and do not have to rely on colour alone for meaning.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0086"></a>`PSDS-TEST-0086` <a id="psds-req-0116"></a>`PSDS-REQ-0116` **Card content meets colour contrast requirements.** When you look at a card and use a colour contrast analyzer, contrast between the text and background colour is at least 4:5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0087"></a>`PSDS-TEST-0087` <a id="psds-req-0117"></a>`PSDS-REQ-0117` **Links provide direct location description.** You can read the text of any link in a card to understand where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0088"></a>`PSDS-TEST-0088` <a id="psds-req-0118"></a>`PSDS-REQ-0118` **Headings are clear and descriptive.** When you view a card, the heading is clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0089"></a>`PSDS-TEST-0089` <a id="psds-req-0119"></a>`PSDS-REQ-0119` **Touch target size for all clickable elements meets height and width requirements.** When you use the browser inspect tool, the size and spacing of the touch target are at least 24px wide and 24px tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the card component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0090"></a>`PSDS-TEST-0090` <a id="psds-req-0120"></a>`PSDS-REQ-0120` **Using zoom does not obstruct the card elements.** When you zoom in at 400%, you can see the card content and scroll up and down. It does not overlap with other page content and there is no loss of information.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the card component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the card.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0091"></a>`PSDS-TEST-0091` <a id="psds-req-0121"></a>`PSDS-REQ-0121` **Content is accessible through keyboard alone.** When you use only a keyboard, all links and buttons in the card are accessible.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0092"></a>`PSDS-TEST-0092` <a id="psds-req-0122"></a>`PSDS-REQ-0122` **Keyboard actions will not trap focus.** When you use a keyboard, you can tab into and out of each card, and you can easily move in and out of content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0093"></a>`PSDS-TEST-0093` <a id="psds-req-0123"></a>`PSDS-REQ-0123` **Focus follows a logical content order.** When you navigate through the card with a keyboard, the focus follows a logical order in relation to other card content.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0094"></a>`PSDS-TEST-0094` <a id="psds-req-0124"></a>`PSDS-REQ-0124` **Focus indicator is clearly visible around card interactive elements.** When you use a keyboard to tab into the card’s interactive elements, there is a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the card component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0095"></a>`PSDS-TEST-0095` <a id="psds-req-0125"></a>`PSDS-REQ-0125` **Screen reader announces groups of cards as an unordered list.** When you use a screen reader to navigate through a card component, you hear each card in a group announced as a list item.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0096"></a>`PSDS-TEST-0096` <a id="psds-req-0126"></a>`PSDS-REQ-0126` **Screen reader announces card content.** When you use a screen reader to navigate through a card component, you hear the hierarchy of headings and interactive elements as they are presented on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0097"></a>`PSDS-TEST-0097` <a id="psds-req-0127"></a>`PSDS-REQ-0127` **Card content is announced in the same order it appears on the page.** When you navigate through card content with a screen reader, the announced content matches the visual presentation.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0098"></a>`PSDS-TEST-0098` <a id="psds-req-0128"></a>`PSDS-REQ-0128` **Screen reader announces roles and states of links.** When you use a screen reader and tab through the card’s interactive elements, you hear each element’s role announced. If there are links, you will hear if the link has been visited or not.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
