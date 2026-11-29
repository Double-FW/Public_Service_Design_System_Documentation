# Pagination

Document ID: `PSDS-DOC-0037`

Pagination is navigation for paginated content.

## About the pagination component

Paginated content is any content split into multiple pages determined only by a specific amount of content per page, not split by any meaningful attribute, like feature or subject or step. Search results and article collections are often paginated. Readers use the pagination component to move from page to page in paginated content, or directly to the first or last page of the paginated set.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<nav aria-label="Pagination" class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__previous-page" aria-label="Previous page"><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Previous</span></a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 1">1</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 9">9</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button ds-current" aria-label="Page 10" aria-current="page">10</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 11">11</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Last page, page 24">24</a>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__next-page" aria-label="Next page"><span class="ds-pagination__link-text">Next </span><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg></a>
    </li>
  </ul>
</nav>
<h3 class="site-preview-heading">unbounded</h3>
<nav aria-label="Pagination," class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__previous-page" aria-label="Previous page"><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Previous</span></a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 1">1</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 9">9</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button ds-current" aria-label="Page 10" aria-current="page">10</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 11">11</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Page 12">12</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__next-page" aria-label="Next page"><span class="ds-pagination__link-text">Next </span><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg></a>
    </li>
  </ul>
</nav>
<h3 class="site-preview-heading">Default (Spanish)</h3>
<nav aria-label="Paginación" class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__previous-page" aria-label="Anterior página"><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Anterior</span></a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 1">1</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 9">9</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button ds-current" aria-label="Página 10" aria-current="page">10</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 11">11</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Última página, página 24">24</a>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__next-page" aria-label="Siguiente página"><span class="ds-pagination__link-text">Siguiente </span><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg></a>
    </li>
  </ul>
</nav>
<h3 class="site-preview-heading">unbounded (Spanish)</h3>
<nav aria-label="Paginación," class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__previous-page" aria-label="Anterior página"><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Anterior</span></a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 1">1</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 9">9</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button ds-current" aria-label="Página 10" aria-current="page">10</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 11">11</a>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a href="/example" class="ds-pagination__button" aria-label="Página 12">12</a>
    </li>
    <li class="ds-pagination__item ds-pagination__overflow" aria-label="ellipsis indicating non-visible pages">
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a href="/example" class="ds-pagination__link ds-pagination__next-page" aria-label="Siguiente página"><span class="ds-pagination__link-text">Siguiente </span><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg></a>
    </li>
  </ul>
</nav>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>
<nav aria-label="Pagination" class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__previous-page"
        aria-label="Previous page"
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Previous</span></a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 1"
        >1</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 9"
        >9</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button ds-current"
        aria-label="Page 10"
        aria-current="page"
        >10</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 11"
        >11</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Last page, page 24"
        >24</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__next-page"
        aria-label="Next page"
        ><span class="ds-pagination__link-text">Next </span
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg
      ></a>
    </li>
  </ul>
</nav>

<h3 class="site-preview-heading">unbounded</h3>
<nav aria-label="Pagination," class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__previous-page"
        aria-label="Previous page"
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Previous</span></a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 1"
        >1</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 9"
        >9</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button ds-current"
        aria-label="Page 10"
        aria-current="page"
        >10</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 11"
        >11</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Page 12"
        >12</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__next-page"
        aria-label="Next page"
        ><span class="ds-pagination__link-text">Next </span
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg
      ></a>
    </li>
  </ul>
</nav>

<h3 class="site-preview-heading">Default (Spanish)</h3>

<nav aria-label="Paginación" class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__previous-page"
        aria-label="Anterior página"
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Anterior</span></a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 1"
        >1</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 9"
        >9</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button ds-current"
        aria-label="Página 10"
        aria-current="page"
        >10</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 11"
        >11</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Última página, página 24"
        >24</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__next-page"
        aria-label="Siguiente página"
        ><span class="ds-pagination__link-text">Siguiente </span
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg
      ></a>
    </li>
  </ul>
</nav>

<h3 class="site-preview-heading">unbounded (Spanish)</h3>
<nav aria-label="Paginación," class="ds-pagination">
  <ul class="ds-pagination__list">
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__previous-page"
        aria-label="Anterior página"
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_before"></use>
        </svg>
        <span class="ds-pagination__link-text">Anterior</span></a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 1"
        >1</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 9"
        >9</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button ds-current"
        aria-label="Página 10"
        aria-current="page"
        >10</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 11"
        >11</a
      >
    </li>
    <li class="ds-pagination__item ds-pagination__page-no">
      <a
        href="/example"
        class="ds-pagination__button"
        aria-label="Página 12"
        >12</a
      >
    </li>
    <li
      class="ds-pagination__item ds-pagination__overflow"
      aria-label="ellipsis indicating non-visible pages"
    >
      <span>…</span>
    </li>
    <li class="ds-pagination__item ds-pagination__arrow">
      <a
        href="/example"
        class="ds-pagination__link ds-pagination__next-page"
        aria-label="Siguiente página"
        ><span class="ds-pagination__link-text">Siguiente </span
        ><svg class="ds-icon" aria-hidden="true" role="img">
          <use href="/assets/icons.svg#navigate_next"></use></svg
      ></a>
    </li>
  </ul>
</nav>
```

## Guidance

### When to use the pagination component

- **Search results.** Pagination is most commonly used with paginated search results. Our Pagination component is designed to work both with results that have a discrete number of results pages (bounded) and those with an uncalculated number of results pages (unbounded). See [Using the Pagination component](#using-the-pagination-component), below, for more on bounded and unbounded sets.

- **Multi-page collections of related items.** Splitting a large collection of related items into individual pages can improve browsability and scannability. Common examples of multi-page collections include articles related to a category or tag, content archives, and history or activity.

### When to consider something else

- **Meaningful page groupings.** If you have long content split meaningfully, or grouped by subject or theme, use conventional navigation like [Side navigation](side-navigation.md).

- **Steps in a sequence.** If you need to indicate progress in a series of steps that must be completed in succession, like an onboarding flow, consider using the [step indicator component](step-indicator.md).

- **Short collections.** If the length of the entire collection is less than 3-4 screen lengths long, consider showing all the items at once instead of paginating.

### Usability guidance

- **Show the size of the paginated set.** Users want to know the length of a paginated section. This is most commonly accomplished by always showing the last page as the last item in the pagination navigation. Users should also know if the set is unbounded and has no discrete length. For example, some large search results will not have a “last” page. the design system Pagination component will always show the last page of the set as a navigable link, or show an ellipsis at the end of the links if the set is unbounded.

- **Highlight the current page.** Pagination shows the current page the user is on in relation to the entire collection of pages.

- **Always include the first, previous, and next pages.** Users should always be able to navigate to each of these pages from any page in the set.

- **Show navigation items in a single line.** Pagination can be hard to understand — and individual items can be more difficult to select — when the items break over one line. Don’t split the navigation items over multiple lines. Avoid using Pagination in any context where it would be more than one line long.

- **Indicate any missing pages.** Don’t include out-of-sequence items directly adjacent to one another. Whenever there are pages missing — either between two elements, or at the end of an unbounded sequence — indicate the missing pages with an indicator like a non-selectable ellipsis.

- **Use as few navigation items as possible.** Showing more pages than necessary tends to add complexity and use more space without proportional increases to the component’s functionality. Focus on the essential actions and avoid adding more items to Pagination just to fill space.

- **Use generous touch targets.** Use touch targets that are big enough to select with any finger and have enough separation to avoid mistakes.

- **Optimise the number of entries per page.** Consider page load, performance, and the user’s scrolling preferences when determining how many items are displayed on each page. Some paginated content benefits from user control over the number of elements to show on each page.

### Accessibility guidance

Test the pagination component in your own project.

The design system tested the pagination component for accessibility. You should test your implementation, too.

[Use pagination accessibility tests](#accessibility-tests)

- **Use the `<nav>` element.** Use a wrapping `<nav>` element to identify Pagination as a navigation section to screen readers and other assistive technologies.

- **Use a unique, descriptive ARIA label for the \<nav\> element.** Provide a descriptive ARIA label for any Pagination component’s `<nav>` element that describes its purpose. For example, if the pagination component is used to navigate through a set of search results, an appropriate label could be `aria-label="search results page"`. If you use more than one Pagination component on a page, each will need a unique ARIA label.

- **Use an unordered list for the navigation items.** This allows screen readers to voice the number of elements in the Pagination component

- **Voice the current page.** Use `aria-current="page"` on the current page’s link item to properly voice the current page for screen readers.

- **Voice the word “page” before the page numbers in links.** Use `aria-label="page [#]"` on each page link to be explicit that the numbers are links to page numbers.

- **Voice “last page” on the last page’s link in a bounded set.** Use `aria-label="last page, page [#]"` to voice that the last element in the navigation is the last page in the paginated section. Don’t include this on the last navigation element in an unbounded set, since there is no last page in an unbounded set.

- **Use a link for the current page for robustness.** While it may sound counterintuitive to link to the current page in your Pagination component, it makes sense to include this as a link so screen readers voice the current page whether the user navigates by element or by tabbing.

- **Avoid large horizontal gaps between elements.** Users with limited vision or mobility may stop scanning and miss an element if there’s too much horizontal space between it and the previous element in the reading order.

### Using the pagination component

Unlike many the design system components, Pagination includes behaviours we cannot build into the HTML, CSS, and JavaScript we ship with the design system. Developers will need to build these behaviours into their Pagination templates. We’ve outlined these behaviours below, and included them in the Twig templates for Pagination in our source code.

- **Set the current page item.** Use the `ds-current` class to highlight the currently active page.
- **Pair with the Collection component.** To display related items like articles or events in a compact list, consider using Pagination with the [Collection component](collection.md), which offers short descriptions and then directs users to the original source.
- **Bounded and unbounded sets.** the design system Pagination component is designed to work with both paginated sets that have a discrete number of pages (most paginated content) and those that do not. **Bounded sets** have a discrete number of pages and each page is potentially equally relevant (such as a set of blog posts sorted chronologically). **Unbounded sets** (often returned as a search result) are large sets sorted by relevance, where deeper pages have less relevance. Unbounded sets show no last page.

#### Behaviours

Pagination is navigation for paginated content. Taken as a whole, we call this paginated content a **set**. Each item in the set is a **page** and the page the reader is on is the **current page**.

The Pagination component includes seven equal-sized, equally spaced **slots** arranged in a single horizontal line. Each slot can accept a **navigation item** (typically a link to a specific page) or an **overflow indicator** (we use an ellipsis) to indicate that there are pages we're not showing. In the behaviours below, we'll number the slots 1–7, from left to right.

##### General component properties

- The component features a maximum of seven slots.
- Each slot can contain a navigation item or an overflow indicator.
- The first slot is always the first page of the set.
- If there are fewer than seven pages in the set, show only that number of slots.
- The component should always show the first page and current page.
- Show the next page, previous page, and last page if those pages exist.
- Display the same number of slots for each page in the set.

##### Pagination behaviours

- Remove extra slots if there are fewer than 7 pages.

  *Example: A three-page set shows three items in three slots only. Slot one is current.*

- Always highlight the current page.

  *Example: A three-page set shows three items. Slot two is current and shows a distinct background color.*

- Hide the `Previous` link on the first page of the set and hide the `Next` link on the last page of the set.

  *Example: A three-page set shows three pages. Slot one is current. There is a 'next' link following the items. There is no previous link.* *Example: A three-page set shows three pages. Slot two is current. There is a 'previous' link preceding the items. There is a 'next' link following the items.* *Example: A three-page set shows three pages. Slot three is current. There is a 'previous' link preceding the items. There is no 'next' link.*

- Always show both the previous page and the next page adjacent to the current page.

  *Example: A eight-page set shows pages 1 to 5 in slots 1 to 5. Slot 4 is current. Slot 6 shows an overflow indicator. Slot 7 shows page 8.* *Incorrect example: A eight-page set shows page 1 in slot 1. Slot 2 is an overflow indicator. Slot 3 contains page 4 and is current. This is incorrect because we do not see page 3, the previous page in this instance.*

- Show an overflow indicator when there are pages missing.

  *Example: A eight-page set. Page 1 is the current page. Instance shows pages 1 to 5 in slots 1 to 5. Slot 6 is overflow. Slot 7 page 8.* *Example: A eight-page set. Page 5 is the current page. Instance shows page 1 in Slot 1. Slot 2 is overflow. Pages 4 to 8 appear in slots 3 to 7.* *Example: A eight-page set. Page 6 is the current page. Instance shows page 1 in Slot 1. Slot 2 is overflow. Pages 4 to 8 appear in slots 3 to 7.*

- **Bounded** sets can show overflow indicators in Slot 2 and Slot 6 only.

  *Example: A nine-page set. Page 5 is the current page. Instance shows page 1 in Slot 1. Slot 2 is overflow. Slots 3 to 5 contain Pages 4, 5, and 6. Slot 6 is overflow. Slot 7 is page 9.* *Incorrect example: A nine-page set. Page 7 is the current page. Instance shows page 1 in Slot 1. Slots 2 and 3 are overflow. Slots 4 to 7 contain Pages 6 to 9. Slot 7 is page 8. Incorrect because Slot 3 is overflow.*

- **Unbounded** sets always show an overflow indicator in Slot 7.

  *Example: A unbounded set. Page 1 is the current page. Slots 1 to 6 contain pages 1 to 6. Slot 7 is overflow.*

- **Unbounded** sets use Slot 4 as the current page for pages 4 and higher.

  *Example: A unbounded set. Page 4 is the current page. Slots 1 to 6 contain pages 1 to 6. Slot 7 is overflow.* *Example: A unbounded set. Page 5 is the current page. Slot 1 is page 1. Slot 2 is overflow. Slots 3 to 6 contain pages 4 to 7. Slot 4 is current. Slot 7 is overflow.* *Example: A unbounded set. Page 7 is the current page. Slot 1 is page 1. Slot 2 is overflow. Slots 3 to 6 contain pages 6 to 9. Slot 4 is current. Slot 7 is overflow.* *Incorrect example: A unbounded set. Page 7 is the current page. Slot 1 is page 1. Slot 2 is overflow. Slots 3 to 6 contain pages 5 to 8. Slot 5 is current. Slot 7 is overflow. Incorrect because Slot 5 is current.* *Incorrect example: A unbounded set. Page 7 is the current page. Slot 1 is page 1. Slot 2 is overflow. Slots 3 to 6 contain pages 4 to 7. Slot 6 is current. Slot 7 is overflow. Incorrect because Slot 6 is current.*

#### Pagination settings

| Variable                                   | Description                                               |
|--------------------------------------------|-----------------------------------------------------------|
| ` $theme-pagination-background-color `     | The background colour of the entire pagination component. |
| ` $theme-pagination-breakpoint `           | Breakpoint at which full pagination displays.             |
| ` $theme-pagination-button-border-radius ` | Default pagination button border radius.                  |
| ` $theme-pagination-button-border-width `  | Width of button border.                                   |
| ` $theme-pagination-font-family `          | Default font family for pagination.                       |

#### Pagination variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-pagination";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Move between pages of results. Source: PSDS-DOC-0037 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use named navigation with descriptive page links and identify the current page. Keep unavailable destinations out of the action sequence.

| Trigger | Expected experience | Verification |
|---|---|---|
| Choose the next page | Results and the current-page indication agree. The person can identify the new results context. | Exercise this scenario in the host service and compare the observed result. |
| Reach the last page | There is no operable next-page action and earlier pages remain available. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0360](#psds-test-0360) — Screen reader announces paginated links in logical order.
- [PSDS-TEST-0361](#psds-test-0361) — Screen reader announces role values.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0352"></a>`PSDS-TEST-0352` <a id="psds-req-0373"></a>`PSDS-REQ-0373` **Colour is not the only method used to convey pagination link states.** When navigating through the pagination links, you can read the numbers to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0353"></a>`PSDS-TEST-0353` <a id="psds-req-0374"></a>`PSDS-REQ-0374` **Numbers and background in in pagination links meet colour contrast requirements.** When you use a colour contrast checker to view the pagination, contrast between the number colour and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0354"></a>`PSDS-TEST-0354` <a id="psds-req-0375"></a>`PSDS-REQ-0375` **Pagination clearly indicates location on the website.** When viewing the paginated content, the numbers have distinct styling that give clear visual indication of where you are in the site and how to navigate back and forth.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.8 Location](https://www.w3.org/TR/WCAG21/#location)

- <a id="psds-test-0355"></a>`PSDS-TEST-0355` <a id="psds-req-0376"></a>`PSDS-REQ-0376` **When in use, pagination links appear in the same location on every page of the website.** When you navigate to different pages on the website, the pagination is always in the same place, when it is present.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the pagination component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0356"></a>`PSDS-TEST-0356` <a id="psds-req-0377"></a>`PSDS-REQ-0377` **Pagination content is visible and functional when screen is magnified.** When you zoom in to 200%, paginated content is legible and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the pagination component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the pagination.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0357"></a>`PSDS-TEST-0357` <a id="psds-req-0378"></a>`PSDS-REQ-0378` **A mouse is not required to perform actions in the paginated content.** When you navigate into the paginated links, you can use your keyboard to access the links.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0358"></a>`PSDS-TEST-0358` <a id="psds-req-0379"></a>`PSDS-REQ-0379` **Pagination does not trap keyboard focus.** When you navigate through pagination links with a keyboard, you can easily move into and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0359"></a>`PSDS-TEST-0359` <a id="psds-req-0380"></a>`PSDS-REQ-0380` **Focus indicator is clearly visible.** When you use a keyboard to navigate through the paginated content, there will be a visible outline or other clear indication around each number where the focus is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the pagination component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0360"></a>`PSDS-TEST-0360` <a id="psds-req-0381"></a>`PSDS-REQ-0381` **Screen reader announces paginated links in logical order.** When you use a screen reader and reach paginated links, they will be announced in the order they appear visually and will follow numerical order.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0361"></a>`PSDS-TEST-0361` <a id="psds-req-0382"></a>`PSDS-REQ-0382` **Screen reader announces role values.** When you use a screen reader and access a link in the pagination, you hear the value of the role. For example, “ten”, “current”.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
