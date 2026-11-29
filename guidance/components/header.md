# Header

Document ID: `PSDS-DOC-0024`

A header helps users identify where they are and provides a quick, organised way to reach the main sections of a website.

## When to use a header component

- **Most websites require header navigation.** Most websites require some form of navigation to help users find the information they need. While a horizontal navigation bar is just one option for navigation design, it is one of the most visible and familiar ways of helping users navigate a site.

## Header usability

- **List all important website sections as links in the horizontal navigation.**
- **Dropdown menus help preview lower-level content.** For large websites, use dropdown menus to help users preview lower-level content. If lower-level sections are closely related and users will need to quickly jump between them, consider using a side navigation instead of — or in addition to — a dropdown.
- **Use short, clear link labels.** Don’t use jargon or unfamiliar terms.
- **Left-justify.** Left-justified link labels are more easily scannable.
- **Present links in priority order.** Higher-demand links should appear farther to the left, and lower-demand links should appear farther to the right.
- **Avoid org-structure navigation.** Don’t model your navigation after your service provider’s org structure. Instead, structure it according to the tasks and information your users most frequently need to access.
- **Highlight the current section.** Show users where they are within the site by highlighting the current section.
- **Always research your navigation.** Conduct research with your users, and base decisions about your site’s information architecture and navigation structure on your findings. Continue researching to confirm that updates meet your users’ needs.

## Header accessibility

Test the header component in your own project.

The design system tested the header component for accessibility. You should test your implementation, too.

[Use header accessibility tests](#accessibility-tests)

- **Add a skip navigation link before the header.** Include skip navigation links to allow those using screen readers to bypass long navigation lists. Make sure you include an `id` at the beginning of your main content and that it matches the skip navigation link. Find more information on skip navigation links at WebAIM.
- **Ensure your horizontal navigation is keyboard compatible.** Test to make sure users can use `Tab` to navigate and `Space` (or `Enter`) to open pages.
- **Include tab focus for all top-level navigation navigation items.** This feature will allow keyboard-reliant users to easily navigate interactive items.
- **Avoid using hover to expand dropdown lists.** Hover is difficult for some users and won't work on touch screens. Dropdowns should expand on click or with keyboard navigation.
- **Add context by labelling your nav element.** If your page has more than one `nav` element, use the `aria-label` attribute to help assistive technology users understand the purpose of the navigation.
- **Use list elements for your navigation links.** This helps screen reader users navigate header content.
- **Add alt text to your logo image.** If you’re using a logo that’s an image rather than text, make sure you include alternative text for screen readers.
- **Don't use an H1 for your logo.** If you’re using a logo that’s text, use an `em`, not an `h1`, unless it’s the homepage. Find more information here: http://csswizardry.com/2010/10/your-logo-is-an-image-not-a-h1/.

## Implementation

### Header settings

| Variable                          | Description                                                                             |
|-----------------------------------|-----------------------------------------------------------------------------------------|
| ` $theme-header-font-family `     | Font family of the header.                                                              |
| ` $theme-header-logo-text-width ` | Width of the logo text area at desktop width as a percentage of the total header width. |
| ` $theme-header-max-width `       | Maximum width of the header.                                                            |
| ` $theme-header-min-width `       | Breakpoint at which the non-mobile header is shown.                                     |

### Header variants

| Variant                | Description                 |
|------------------------|-----------------------------|
| `.ds-header--basic`    | Display a simple header.    |
| `.ds-header--megamenu` | Display a megamenu.         |
| `.ds-header--extended` | Display an extended header. |

**Note:** We recommend loading `service-design-system-init.js` when using banner, header, or modal components to assist in preventing flashes of unstyled content (FOUC) as well as cumulative layout shift (CLS). This small JavaScript file (less than 1 KB minified) helps the browser know if the design system JavaScript library is loading properly.

To add `service-design-system-init` to your site, simply copy `service-design-system-init.js` into your site assets from either the `service-design-system-core/src/js` package or the `dist/js` directory in the downloadable package. Then, reference the file in the `<head>` of your HTML files. Alternatively, you can inline its contents directly into a `<script>` tag in your HTML files.

## Basic header

Orient users to a simple site.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="Basic header">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              Basic header

          </a>
```

### Code examples

``` html
<div class="ds-overlay"></div>
<header class="ds-header ds-header--basic">
  <div class="ds-nav-container">
    <div class="ds-navbar">
      <div class="ds-logo">
        <em class="ds-logo__text"
          ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
        >
      </div>
      <button type="button" class="ds-menu-btn">Menu</button>
    </div>
    <nav aria-label="Primary navigation" class="ds-nav">
      <button type="button" class="ds-nav__close">
        <img src="/assets/example-image.svg" role="img" alt="Close" />
      </button>
      <ul class="ds-nav__primary ds-accordion">
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link ds-current"
            aria-expanded="false"
            aria-controls="basic-nav-section-one"
          >
            <span>&lt;Current section&gt;</span>
          </button>
          <ul id="basic-nav-section-one" class="ds-nav__submenu">
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
          </ul>
        </li>
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link"
            aria-expanded="false"
            aria-controls="basic-nav-section-two"
          >
            <span>&lt;Section&gt;</span>
          </button>
          <ul id="basic-nav-section-two" class="ds-nav__submenu">
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
          </ul>
        </li>
        <li class="ds-nav__primary-item">
          <a href="/example" class="ds-nav-link"
            ><span>&lt;Simple link&gt;</span></a
          >
        </li>
      </ul>
      <section aria-label="Search component">
        <form class="ds-search ds-search--small" role="search">
          <label class="ds-sr-only" for="search-field">Search</label>
          <input
            class="ds-input"
            id="search-field"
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
    </nav>
  </div>
</header>
```

### Guidance

#### About

- Use the basic header if you have few enough sections in your main navigation to fit comfortably next to your logo; this decision will depend on the length of your text and whether you include a search bar. You can customise the header (depending on your site structure) and use it with:
  - A text or image logo
  - With or without dropdown menus
  - With or without a search bar
  - With or without call-to-action buttons in place of the search bar

#### When to use the basic header

- **Limited sections.** The basic header is great if you have a modest number of sections in your main navigation.
- **Shallow hierarchy.** You may also use it if each main section listed in the horizontal navigation has six or fewer subsections that you’d like to include in a dropdown menu.

#### When to consider something else

- **Many sections or deep hierarchy.** Consider using the extended header if you have more sections in your horizontal navigation than will fit comfortably next to your logo or if you have complex sections that require the use of a megamenu.

### Package

- **Package usage:** `@forward "ds-header";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-helpers`, `ds-skipnav`, `ds-search`, `ds-button`, `ds-nav`, `ds-accordion`

## Basic header with megamenu

Orient users to a site with deeper hierarchical needs.

### Reference implementation

``` html
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="Basic header with megamenu">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              Basic header with megamenu

          </a>
```

### Code examples

``` html
<div class="ds-overlay"></div>
<header class="ds-header ds-header--basic ds-header--megamenu">
  <div class="ds-nav-container">
    <div class="ds-navbar">
      <div class="ds-logo">
        <em class="ds-logo__text"
          ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
        >
      </div>
      <button type="button" class="ds-menu-btn">Menu</button>
    </div>
    <nav aria-label="Primary navigation" class="ds-nav">
      <button type="button" class="ds-nav__close">
        <img src="/assets/example-image.svg" role="img" alt="Close" />
      </button>
      <ul class="ds-nav__primary ds-accordion">
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link ds-current"
            aria-expanded="false"
            aria-controls="basic-mega-nav-section-one"
          >
            <span>&lt;Current section&gt;</span>
          </button>
          <div
            id="basic-mega-nav-section-one"
            class="ds-nav__submenu ds-megamenu"
          >
            <div class="grid-row grid-gap-4">
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example"
                      >&lt;A very long navigation link that goes onto two
                      lines&gt;</a
                    >
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </li>
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link"
            aria-expanded="false"
            aria-controls="basic-mega-nav-section-two"
          >
            <span>&lt;Section&gt;</span>
          </button>
          <div
            id="basic-mega-nav-section-two"
            class="ds-nav__submenu ds-megamenu"
          >
            <div class="grid-row grid-gap-4">
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example"
                      >&lt;A very long navigation link that goes onto two
                      lines&gt;</a
                    >
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </li>
        <li class="ds-nav__primary-item">
          <a href="/example" class="ds-nav-link"
            >&lt;Simple link&gt;</a
          >
        </li>
      </ul>
      <section aria-label="Search component">
        <form class="ds-search ds-search--small" role="search">
          <label class="ds-sr-only" for="search-field">Search</label>
          <input
            class="ds-input"
            id="search-field"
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
    </nav>
  </div>
</header>
```

### Guidance

#### About

The basic header with a megamenu is similar in design to the basic header component. The megamenu allows for the inclusion of more links in dropdown menus. You can customise this header (depending on your site structure) and use it with:

- A text or image logo
- With or without a search bar
- With or without call-to-action buttons in place of the search bar

#### When to use the basic header with megamenu

- **Deep hierarchy.** Use the basic header with a megamenu if you’d like to include more than six links in any of your dropdown menus and if you have few enough main sections to allow your horizontal navigation to fit comfortably in the basic header.

#### When to consider something else

- **Not enough content to warrant a megamenu.** Consider using a basic dropdown, rather than a megamenu, unless you need to link to a large number of sub-pages.

### Package

- **Package usage:** `@forward "ds-header";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-helpers`, `ds-skipnav`, `ds-search`, `ds-button`, `ds-nav`, `ds-accordion`

## Extended header

Orient users to a site with lots of sections.

### Reference implementation

``` html
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="Extended header">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              Extended header

          </a>
```

### Code examples

``` html
<div class="ds-overlay"></div>
<header class="ds-header ds-header--extended">
  <div class="ds-navbar">
    <div class="ds-logo">
      <em class="ds-logo__text"
        ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
      >
    </div>
    <button type="button" class="ds-menu-btn">Menu</button>
  </div>
  <nav aria-label="Primary navigation" class="ds-nav">
    <div class="ds-nav__inner">
      <button type="button" class="ds-nav__close">
        <img src="/assets/example-image.svg" role="img" alt="Close" />
      </button>
      <ul class="ds-nav__primary ds-accordion">
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link ds-current"
            aria-expanded="false"
            aria-controls="extended-nav-section-one"
          >
            <span>&lt;Current section&gt;</span>
          </button>
          <ul id="extended-nav-section-one" class="ds-nav__submenu">
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
          </ul>
        </li>
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link"
            aria-expanded="false"
            aria-controls="extended-nav-section-two"
          >
            <span>&lt;Section&gt;</span>
          </button>
          <ul id="extended-nav-section-two" class="ds-nav__submenu">
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
            <li class="ds-nav__submenu-item">
              <a href="/example"
                ><span>&lt;Navigation link&gt;</span></a
              >
            </li>
          </ul>
        </li>
        <li class="ds-nav__primary-item">
          <a href="/example" class="ds-nav-link"
            ><span>&lt;Simple link&gt;</span></a
          >
        </li>
      </ul>
      <div class="ds-nav__secondary">
        <ul class="ds-nav__secondary-links"></ul>
        <section aria-label="Search component">
          <form class="ds-search ds-search--small" role="search">
            <label class="ds-sr-only" for="search-field">Search</label>
            <input
              class="ds-input"
              id="search-field"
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
      </div>
    </div>
  </nav>
</header>
```

### Guidance

#### About

An extended header allows for the inclusion of more sections in a horizontal navigation. You can customise the header (depending on your site structure) and use it:

- With a text or image logo
- With or without dropdown menus
- With or without the expandable search bar
- With or without call-to-action buttons in place of the secondary links featured in your horizontal navigation

#### When to use the extended header

- **Lots of sections.** Use the extended header if you have too many sections in your horizontal navigation to fit comfortably in the basic header format.
- **Secondary links or specific calls to action.** Use the extended header if you’d like to include secondary links or specific calls to action in addition to the main content navigation — for example `Log in` and `Sign up` links.

#### When to consider something else

- **Simple site needs.** Consider using the basic header if you have less information — the basic header takes up less space.

### Package

- **Package usage:** `@forward "ds-header";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-helpers`, `ds-skipnav`, `ds-search`, `ds-button`, `ds-nav`, `ds-accordion`

## Extended header with megamenu

Orient users to a site with lots of sections and deeper hierarchical needs.

### Reference implementation

``` html
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="Extended header with megamenu">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              Extended header with megamenu

          </a>
```

### Code examples

``` html
<div class="ds-overlay"></div>
<header class="ds-header ds-header--extended">
  <div class="ds-navbar">
    <div class="ds-logo">
      <em class="ds-logo__text"
        ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
      >
    </div>
    <button type="button" class="ds-menu-btn">Menu</button>
  </div>
  <nav aria-label="Primary navigation" class="ds-nav">
    <div class="ds-nav__inner">
      <button type="button" class="ds-nav__close">
        <img src="/assets/example-image.svg" role="img" alt="Close" />
      </button>
      <ul class="ds-nav__primary ds-accordion">
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link ds-current"
            aria-expanded="false"
            aria-controls="extended-mega-nav-section-one"
          >
            <span>&lt;Current section&gt;</span>
          </button>
          <div
            id="extended-mega-nav-section-one"
            class="ds-nav__submenu ds-megamenu"
          >
            <div class="grid-row grid-gap-4">
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example"
                      >&lt;A very long navigation link that goes onto two
                      lines&gt;</a
                    >
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </li>
        <li class="ds-nav__primary-item">
          <button
            type="button"
            class="ds-accordion__button ds-nav__link"
            aria-expanded="false"
            aria-controls="extended-mega-nav-section-two"
          >
            <span>&lt;Section&gt;</span>
          </button>
          <div
            id="extended-mega-nav-section-two"
            class="ds-nav__submenu ds-megamenu"
          >
            <div class="grid-row grid-gap-4">
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example"
                      >&lt;A very long navigation link that goes onto two
                      lines&gt;</a
                    >
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
              <div class="ds-col">
                <ul class="ds-nav__submenu-list">
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                  <li class="ds-nav__submenu-item">
                    <a href="/example">&lt;Navigation link&gt;</a>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </li>
        <li class="ds-nav__primary-item">
          <a href="/example" class="ds-nav-link"
            >&lt;Simple link&gt;</a
          >
        </li>
      </ul>
      <div class="ds-nav__secondary">
        <ul class="ds-nav__secondary-links"></ul>
        <section aria-label="Search component">
          <form class="ds-search ds-search--small" role="search">
            <label class="ds-sr-only" for="search-field">Search</label>
            <input
              class="ds-input"
              id="search-field"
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
      </div>
    </div>
  </nav>
</header>
```

### Guidance

#### About

Like an extended header, an extended header with a megamenu allows for the inclusion of more sections in your horizontal navigation; it also allows you to include more links in your dropdowns. You can customise the header (depending on your site structure) and use it:

- With a text or image logo
- With or without the expandable search bar
- With or without call-to-action buttons in place of the secondary links in the horizontal navigation

#### When to use the extended header with megamenu

- **Lots of sections.** Use an extended header with a mega menu if you have too many sections in your horizontal navigation to fit comfortably in the basic header format.
- **Secondary links or specific calls to action.** This type of header is also useful if you’d like to include secondary links or specific calls to action in addition to the main content navigation — for example `Log in` and `Sign up` links.
- **Deep hierarchy.** Use this type of header if you’d like to include more than six links in any of your dropdowns.

#### When to consider something else

- **Shallow hierarchy.** Consider using a basic dropdown, rather than a megamenu, unless you need to link to a very large number of sub-pages.

### Package

- **Package usage:** `@forward "ds-header";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-helpers`, `ds-skipnav`, `ds-search`, `ds-button`, `ds-nav`, `ds-accordion`

## Component semantics contract

Version 1.0 for web services. **Task:** Find the main service navigation. Source: PSDS-DOC-0024 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a page header and labelled navigation. Give the compact menu button an accessible name and expanded state.

| Trigger | Expected experience | Verification |
|---|---|---|
| Open the compact navigation | Make the links reachable in a predictable order and indicate the current page. | Exercise this scenario in the host service and compare the observed result. |
| Close the menu | Return focus to the opener if it was inside the menu and remove hidden controls from navigation. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0238](#psds-test-0238) — Screen reader announces current page.
- [PSDS-TEST-0239](#psds-test-0239) — Screen reader announces search field purpose.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0214"></a>`PSDS-TEST-0214` <a id="psds-req-0237"></a>`PSDS-REQ-0237` **Header content is consistent in mobile views.** When you view the page on a mobile device, the header is visible and works in both portrait and landscape settings.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0215"></a>`PSDS-TEST-0215` <a id="psds-req-0238"></a>`PSDS-REQ-0238` **Text in header meets colour contrast requirements.** When you use a colour contrast checker to view the header, contrast between the text colour and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0216"></a>`PSDS-TEST-0216` <a id="psds-req-0239"></a>`PSDS-REQ-0239` **Search icon in header meets colour contrast requirements.** When you use a colour contrast checker to view the search icon, contrast between the icon and adjacent colours is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0217"></a>`PSDS-TEST-0217` <a id="psds-req-0240"></a>`PSDS-REQ-0240` **Current page link has a distinct style.** When viewing the navigation link list, the current page has distinct styling that gives clear visual indication of where you are in the site.

  WCAG [2.4.8 Location](https://www.w3.org/TR/WCAG21/#location)

- <a id="psds-test-0218"></a>`PSDS-TEST-0218` <a id="psds-req-0241"></a>`PSDS-REQ-0241` **Header appears consistently.** The header appears in the same location on every page of your public service website.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

- <a id="psds-test-0219"></a>`PSDS-TEST-0219` <a id="psds-req-0242"></a>`PSDS-REQ-0242` **The touch target on all interactive elements meets height and width requirements.** The size and spacing of the touch target are at least 24px wide and 24px tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

- <a id="psds-test-0220"></a>`PSDS-TEST-0220` <a id="psds-req-0243"></a>`PSDS-REQ-0243` **Header is not the only way to navigate the site.** When navigating through the website, you understand there are other options for navigation, such as Search or an HTML site map.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.5 Multiple ways](https://www.w3.org/TR/WCAG21/#multiple-ways)

- <a id="psds-test-0221"></a>`PSDS-TEST-0221` <a id="psds-req-0244"></a>`PSDS-REQ-0244` **You can hover over header content.** When you move the pointer over an active header menu item, the header menu stays open.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

- <a id="psds-test-0222"></a>`PSDS-TEST-0222` <a id="psds-req-0245"></a>`PSDS-REQ-0245` **Header menu can be dismissed without moving the mouse or keyboard focus away.** When you press the escape key while the header menu is active, the menu closes.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

- <a id="psds-test-0223"></a>`PSDS-TEST-0223` <a id="psds-req-0246"></a>`PSDS-REQ-0246` **Header menus stay open until they are dismissed.** Header menus close only when you move focus away or press the escape key.

  WCAG [1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG21/#content-on-hover-or-focus)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the header component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0224"></a>`PSDS-TEST-0224` <a id="psds-req-0247"></a>`PSDS-REQ-0247` **Header links are visible and functional when screen is magnified.** When you zoom in to 200%, header links are legible and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0225"></a>`PSDS-TEST-0225` <a id="psds-req-0248"></a>`PSDS-REQ-0248` **Header remains visible and functional when screen is magnified.** When you zoom in to 400%, you can still see and use the header menu and navigation, and it doesn’t overlap with or get cut off by any other content.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the header component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the header.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0226"></a>`PSDS-TEST-0226` <a id="psds-req-0249"></a>`PSDS-REQ-0249` **Keyboard can access all elements in the header.** When you navigate through the header with a keyboard, you can interact with every element inside it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0227"></a>`PSDS-TEST-0227` <a id="psds-req-0250"></a>`PSDS-REQ-0250` **Header elements do not trap keyboard focus on desktop.** When you navigate with a keyboard in the desktop view, you can easily move into and out of the header.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0228"></a>`PSDS-TEST-0228` <a id="psds-req-0251"></a>`PSDS-REQ-0251` **Mobile menu navigation traps header focus.** When you access the header with a mobile device, you will need to take action to close the menu before proceeding to another action.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0229"></a>`PSDS-TEST-0229` <a id="psds-req-0252"></a>`PSDS-REQ-0252` **Keyboard can bypass header and navigation.** When you visit a page using the keyboard, you will find a “skip to main content” link at the top of the page, before the header navigation. The link allows you to navigate past the header and navigation into page content.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.1 Bypass blocks](https://www.w3.org/TR/WCAG21/#bypass-blocks)

- <a id="psds-test-0230"></a>`PSDS-TEST-0230` <a id="psds-req-0253"></a>`PSDS-REQ-0253` **Focus follows logical content order on desktop.** When you tab through the header with a keyboard, the focus stays in order of the content as intended.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0231"></a>`PSDS-TEST-0231` <a id="psds-req-0254"></a>`PSDS-REQ-0254` **Focus indicator is clearly visible.** When you use a keyboard to navigate through the header, there will be a visible outline or other clear indication where the focus is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0232"></a>`PSDS-TEST-0232` <a id="psds-req-0255"></a>`PSDS-REQ-0255` **Header is at least partially visible when focus moves across other interactive elements.** When you use a keyboard and tab across elements in a header, focus on interactive elements may overlay the header, but header will always appear partially visible in background.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.11 Focus Not Obscured (Minimum) (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)

- <a id="psds-test-0233"></a>`PSDS-TEST-0233` <a id="psds-req-0256"></a>`PSDS-REQ-0256` **Focus indicator is clearly visible and consistent.** When you use a keyboard to navigate through the header, the focus indicator has the same sizing, contrast and perimeter, regardless of the element selected.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the header component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0234"></a>`PSDS-TEST-0234` <a id="psds-req-0257"></a>`PSDS-REQ-0257` **Screen reader announces header as a navigation landmark.** When you use a screen reader and access the header, “navigation region” is announced.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0235"></a>`PSDS-TEST-0235` <a id="psds-req-0258"></a>`PSDS-REQ-0258` **Screen reader announces header elements in logical order.** When you use a screen reader and reach the header, elements will be announced in the order they appear visually.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0236"></a>`PSDS-TEST-0236` <a id="psds-req-0259"></a>`PSDS-REQ-0259` **Magnifying glass icon in the header is only used to indicate “search” in every instance on the site.** When you see or tab to the magnifying glass icon in any header, it will always and only be used to indicate search.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

- <a id="psds-test-0237"></a>`PSDS-TEST-0237` <a id="psds-req-0260"></a>`PSDS-REQ-0260` **Screen reader announces role values.** When you use a screen reader and access a button or text input option, you hear that the value of the role. For example: “button”, “text edit”.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0238"></a>`PSDS-TEST-0238` <a id="psds-req-0261"></a>`PSDS-REQ-0261` **Screen reader announces current page.** When landing on any page in the header navigation, the role of “current” is announced.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)

- <a id="psds-test-0239"></a>`PSDS-TEST-0239` <a id="psds-req-0262"></a>`PSDS-REQ-0262` **Screen reader announces search field purpose.** When you use a screen reader and access a search field in a header, you can hear that you are able to edit what is in the search field. Note: Messaging varies, depending on which screen reader you use.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)
