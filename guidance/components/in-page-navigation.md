# In-page navigation

Document ID: `PSDS-DOC-0028`

The in-page navigation allows navigation to specific sections on a lengthy content page

## About the in-page navigation component

In-page navigation helps users understand the contents of a page and navigate to the section they need to read. This component is most suited for lengthy pages. The component is displayed alongside the main content in a sticky container that remains fixed when the user scrolls. When a user clicks an item on the in-page navigation, the page smoothly scrolls to the target section.

The design system in-page navigation component generates its content automatically, based on the content of the `main` element of the page. It utilises the Intersection Observer API which provides a performant, future-proof way of assuring that the navigation highlights the current section visible in the viewport.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="An in-page navigation component in the three states: default, hover, and focus. In the active state, the nav link is underlined. In the focus state, the nav link is underlined and has a focus border surrounding it." class="width-tablet maxw-full">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              In-page navigation

          </a>
```

### Code examples

``` html
<div class="ds-in-page-nav-container">
  <aside
    class="ds-in-page-nav"
    data-title-text="On this page"
    data-title-heading-level="h4"
    data-scroll-offset="0"
    data-root-margin="0px 0px 0px 0px"
    data-threshold="1"
  ></aside>
  <main id="main-content" class="main-content ds-prose">
    <h1>Sample in-page navigation page</h1>
    <h2>Lorem ipsum dolor</h2>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h2>Consectetuer adipiscing elit</h2>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h3>Nullam sit amet enim</h3>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h3>Vivamus pharetra posuere sapien</h3>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h3>Suspendisse id velit</h3>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h3>Orci magna rhoncus neque</h3>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h2>Aliquam erat volutpat: velit vitae ligula volutpat</h2>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <h3>Vitae ligula</h3>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
    <p>
      Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Morbi commodo,
      ipsum sed pharetra gravida, orci magna rhoncus neque, id pulvinar odio
      lorem non turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula
      volutpat condimentum. Aliquam erat volutpat. Sed quis velit. Nulla
      facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor
      sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra
      gravida, orci magna rhoncus neque, id pulvinar odio lorem non turpis.
      Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien. Lorem ipsum dolor sit amet,
      consectetuer adipiscing elit. Morbi commodo, ipsum sed pharetra gravida,
      orci magna rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit
      amet enim. Suspendisse id velit vitae ligula volutpat condimentum. Aliquam
      erat volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus
      pharetra posuere sapien. Lorem ipsum dolor sit amet, consectetuer
      adipiscing elit. Morbi commodo, ipsum sed pharetra gravida, orci magna
      rhoncus neque, id pulvinar odio lorem non turpis. Nullam sit amet enim.
      Suspendisse id velit vitae ligula volutpat condimentum. Aliquam erat
      volutpat. Sed quis velit. Nulla facilisi. Nulla libero. Vivamus pharetra
      posuere sapien. Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
      Morbi commodo, ipsum sed pharetra gravida, orci magna rhoncus neque, id
      pulvinar odio lorem non turpis. Nullam sit amet enim. Suspendisse id velit
      vitae ligula volutpat condimentum. Aliquam erat volutpat. Sed quis velit.
      Nulla facilisi. Nulla libero. Vivamus pharetra posuere sapien. Lorem ipsum
      dolor sit amet, consectetuer adipiscing elit. Morbi commodo, ipsum sed
      pharetra gravida, orci magna rhoncus neque, id pulvinar odio lorem non
      turpis. Nullam sit amet enim. Suspendisse id velit vitae ligula volutpat
      condimentum. Aliquam erat volutpat. Sed quis velit. Nulla facilisi. Nulla
      libero. Vivamus pharetra posuere sapien.
    </p>
  </main>
</div>
```

## Guidance

### When to use the in-page navigation component

- **Long pages.** In-page navigation can offer a substantial improvement to user experience for pages that include three or more distinct content sections or content that exceeds three or more viewport heights.

### When to consider something else

- **Short pages.** For pages that require little or no scrolling, in-page navigation is not necessary.
- **Unstructured content.** Pages that lack heading-based hierarchical structures cannot use the in-page navigation component.
- **Infinite scrolling.** For pages that feature infinite scrolling, in-page navigation is neither a practical nor feasible feature.

### Usability guidance

- **Display the in-page navigation to the side of the main content.** Visually, place the in-page navigation component after the main content in the language’s natural reading order. For example, for a left-to-right language like English, this component goes to the right of the main content.

- **Make it stand out.** Site visitors should be able to quickly and easily distinguish in-page navigation from other landmarks on the page. Include borders and well-defined link active states to clearly convey the utility and purpose of the section. Define a consistent width for the in-page navigation component that is sufficiently wide and does not change based on text length.

- **Use language that matches section headings.** The text of the links displayed within the in-page navigation `aside` should match the heading text of the target sections. By default, the component scans the page for `h2` and `h3` elements within the `main` element, automatically creates the in-page navigation block, and dynamically inserts the text to match the section headings.

- **Don’t include the page `h1` in the navigation.** Each page should have a single `h1` to describe its contents. It would be redundant to include this heading level in the in-page navigation.

- **In-page navigation heading.** Inform users that they will scroll down on the same page by including in-page navigation under a descriptive title such as “On this page,” “In this article,” or “Table of contents.”

### Accessibility guidance

Test the in-page navigation component in your own project.

The design system tested the in-page navigation component for accessibility. You should test your implementation, too.

[Use in-page navigation accessibility tests](#accessibility-tests)

- **Allow keyboard navigation.** Users should be able to navigate between items by using the `Tab` key. They should also be able to activate a link when pressing `Enter` on their keyboard. Users should be able to activate hover and focus states with both a mouse and a keyboard.

- **Keyboard users should access the in-page navigation before the main content.** When a user tabs through a page that contains the in-page navigation component, they should find the in-page navigation *before* the `main` content. Since the in-page navigation appears after the main content in the reading order, this may seem like a tab-order error. However, tabbing through the entire page before getting to in-page navigation links is not logical, creates confusion, and diminishes the user experience.

- **Set focus state on section target for keyboard users.** When keyboard users follow an in-page anchor link set the focus state to the link target when the user presses the `Enter` key. When mouse users follow an in-page anchor link the focus should remain on the selected link.

### Using the in-page navigation component

Implementing the in-page navigation component requires a few additions and adjustments to your page’s markup.

- <a id="psds-req-0011"></a>`PSDS-REQ-0011` A wrapper `div` with the class `ds-in-page-nav-container` must surround the `main` element of your page.

- <a id="psds-req-0012"></a>`PSDS-REQ-0012` A new sibling `aside` with the class `ds-in-page-nav` must precede the `main` element.

  The following is an example of the minimum markup your page would need to implement the in-page navigation component:

  ``` html
  <div class="ds-in-page-nav-container">
    <aside class="ds-in-page-nav"></aside>
    <main id="main-content" class="main-content">
       [ Page content ]
    </main>
  </div>
  ```

- <a id="psds-req-0013"></a>`PSDS-REQ-0013` **Initialisation properties.** You can customise how the component builds during initialisation by adding any of the following properties to the `ds-in-page-nav` element. These properties must be set *before* the component is initialized.

- **Custom main content region selector.** The main content selector property (`data-main-content-selector`) allows you to define which element the component will look in to pull its list of headings. Set the property’s value to the `class` or `id` of your page’s main content region (for example, `data-main-content-selector=".main-content"` or `data-main-content-selector="#main-content"`). By default, the component will pull headings from the `<main>` element.

- **Custom heading selector.** The heading selector property (`data-heading-elements`) allows you to list which heading levels you would like the component to pull into the component link list. By default, the component will include `h2` and `h3` headings.

- **Root margin.** The root margin property (`data-root-margin`) is a string that allows you to define the observable area. This set of values grows or shrinks the observable area from each side of the root element’s bounding box before computing intersections. It can accept values similar to the CSS margin property, and can be percentages. By default, the in-page navigation component is set to `0px 0px 0px 0px`.

- **Threshold.** The threshold property (`data-threshold`) determines how much of the observable section must be present in the observed area before the nav’s item is set to current. The default is `1`, which means 100% of the observables must be in the observed section. You can set `data-threshold` to any integer between 0 and 1.

#### In-page navigation initialisation properties

| Property                     | Description                                                                                                                                                                                            | Default           |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| `data-heading-elements`      | The list of header levels that should be included in the link list.                                                                                                                                    | `h2 h3`           |
| `data-main-content-selector` | The element the component pulls headers from.                                                                                                                                                          | `<main>`          |
| `data-title-heading-level`   | The heading level of the navigation title header.                                                                                                                                                      | `h4`              |
| `data-title-text`            | The text of the navigation title header.                                                                                                                                                               | “On this page”    |
| `data-scroll-offset`         | Number of pixels scroll should offset from the top of the parent element.                                                                                                                              | 0                 |
| `data-root-margin`           | Observable margin around the observed root used for calculating the current active section. Use values similar to CSS margin.                                                                          | `0px 0px 0px 0px` |
| `data-threshold`             | Percentage of the scrolling section that must be in the observed area before the current section is triggered. Use a value between 0 and 1.                                                            | 1                 |
| `data-minimum-heading-count` | The minimum number of headings needed in the content region for the component to build on the page. If the content region does not meet this minimum heading count, the component will not initialize. | `2`               |

#### In-page navigation settings

| Variable                                      | Description                                                                                                                                                          |
|-----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-in-page-nav-background-color `       | Background colour of the in-page navigation block. `Default` uses body background colour set in `$theme-body-background-color`.                                      |
| ` $theme-in-page-nav-background-padding `     | Padding of the in-page navigation block.                                                                                                                             |
| ` $theme-in-page-nav-background-radius `      | The border radius of the in-page navigation block.                                                                                                                   |
| ` $theme-in-page-nav-bar-color `              | Colour of the bar representing the active state of a link in the in-page navigation. `Default` uses the default link settings calculated from your background color. |
| ` $theme-in-page-nav-bar-width `              | Width of the colored bar representing the active state of a link in the in-page navigation.                                                                          |
| ` $theme-in-page-nav-font-family `            | Font family of the in-page navigation.                                                                                                                               |
| ` $theme-in-page-nav-link-color `             | The colour of the link in the in-page navigation. `Default` uses the default link settings calculated from your background color.                                    |
| ` $theme-in-page-nav-main-content-max-width ` | Maximum width of the main element.                                                                                                                                   |
| ` $theme-in-page-nav-margin-left `            | Margin to the left of in-page navigation.                                                                                                                            |
| ` $theme-in-page-nav-margin-top `             | Margin above in-page navigation.                                                                                                                                     |
| ` $theme-in-page-nav-top `                    | Distance from top of page to top of navigation when the sticky position is engaged on scroll.                                                                        |

#### In-page navigation variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-in-page-navigation";`

## Design and governance extensions

- Specify equivalent cues, actions and state across modalities. Use structural semantics and test the supported input and output paths. [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

## Component semantics contract

Version 1.0 for web services. **Task:** Jump to a section of long guidance. Source: PSDS-DOC-0028 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a named navigation landmark with fragment links to uniquely identified sections. Match the link wording to each heading.

| Trigger | Expected experience | Verification |
|---|---|---|
| Activate a section link | The matching heading is visible and the reading position reaches the section. | Exercise this scenario in the host service and compare the observed result. |
| Continue navigating | Reading and keyboard navigation continue from the destination in logical order. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0280](#psds-test-0280) — Screen reader provides clear description of links.
- [PSDS-TEST-0281](#psds-test-0281) — Link text provides direct location description.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0268"></a>`PSDS-TEST-0268` <a id="psds-req-0291"></a>`PSDS-REQ-0291` **In-page navigation adjusts on mobile.** When you rotate between portrait mode and landscape mode on a mobile device, in-page navigation is not restricted to a single view.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0269"></a>`PSDS-TEST-0269` <a id="psds-req-0292"></a>`PSDS-REQ-0292` **Colour is not the only method used to convey in-page navigation link states.** When you view the in-page navigation links, you can read text to understand what page you are on. There may also be underlining missing to indicate you are on the current page.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0270"></a>`PSDS-TEST-0270` <a id="psds-req-0293"></a>`PSDS-REQ-0293` **In-page navigation text and background meet colour contrast requirements.** When you use a colour contrast checker to view the in-page navigation, contrast between the text and background colours is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0271"></a>`PSDS-TEST-0271` <a id="psds-req-0294"></a>`PSDS-REQ-0294` **Navigation links clearly indicate location on the website.** When you view the in-page navigation, there is distinct styling that gives clear visual indication of where you are on the page. When using a screen reader, you will hear “current” as the indicator for location.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.8 Location](https://www.w3.org/TR/WCAG21/#location)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the in-page navigation component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0272"></a>`PSDS-TEST-0272` <a id="psds-req-0295"></a>`PSDS-REQ-0295` **In-page navigation text and links are visible and functional when screen is magnified.** When you zoom in to 200%, in-page links are still readable and legible and properly sized.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the in-page navigation component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the in-page navigation.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0273"></a>`PSDS-TEST-0273` <a id="psds-req-0296"></a>`PSDS-REQ-0296` **Keyboard can access all in-page navigation links.** When you navigate through the in-page navigation with a keyboard, you can interact with every link inside it.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0274"></a>`PSDS-TEST-0274` <a id="psds-req-0297"></a>`PSDS-REQ-0297` **In-page navigation content does not trap keyboard focus.** When you tab through in-page navigation links with a keyboard, you can easily move into and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0275"></a>`PSDS-TEST-0275` <a id="psds-req-0298"></a>`PSDS-REQ-0298` **Focus follows logical content order.** When you tab through the in-page navigation with a keyboard, the focus on the links moves in logical order in relation to the other links there.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0276"></a>`PSDS-TEST-0276` <a id="psds-req-0299"></a>`PSDS-REQ-0299` **Focus indicator is clearly visible for in-page navigation.** When you use a keyboard to tab into the in-page navigation, there will be a visible outline or other clear indication of focus on links.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0277"></a>`PSDS-TEST-0277` <a id="psds-req-0300"></a>`PSDS-REQ-0300` **Heading order is the same as displayed on the page.** When you use the keyboard to access in-page navigation, headings are nested appropriately and match the header order as they appear on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the in-page navigation component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0278"></a>`PSDS-TEST-0278` <a id="psds-req-0301"></a>`PSDS-REQ-0301` **Screen reader announces in-page navigation region.** When using a screen reader to access the in-page navigation, you hear “complementary navigation region” or “complementary landmark”, identifying the navigation pane.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0279"></a>`PSDS-TEST-0279` <a id="psds-req-0302"></a>`PSDS-REQ-0302` **Screen reader announces links in logical order.** When you use a screen reader and reach in-page navigation links, they will be announced in the order that matches the order of content on the page.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0280"></a>`PSDS-TEST-0280` <a id="psds-req-0303"></a>`PSDS-REQ-0303` **Screen reader provides clear description of links.** When you navigate to the in-page navigation with a screen reader, link titles are read aloud and match the text seen on screen.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0281"></a>`PSDS-TEST-0281` <a id="psds-req-0304"></a>`PSDS-REQ-0304` **Link text provides direct location description.** You can read the text of any link in the in-page navigation to understand where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.9 Link Purpose (link only)](https://www.w3.org/TR/WCAG21/#link-purpose-link-only)
