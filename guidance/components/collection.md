# Collection

Document ID: `PSDS-DOC-0016`

A collection displays a compact list of multiple related items like articles or events. The list links each item to its original source.

## About the collection component

The collection component offers users a way to view short descriptions of related content, providing a simple way to access the original source to learn more. It’s useful when you want to highlight information like articles, events, or documents that appear elsewhere on your website or from other sources.

Each item in the collection includes a headline that links to another page and (optionally) a small image, descriptive text, and metadata such as date, time, byline, and tags.

Items in a collection should be related. This could be by publication date (for instance, all the content was posted in the last week), by content type (all articles, events, or blog posts), or by subject (all items relate to the same topic or theme). Be selective about what content you show in each collection. Consider limiting the number of items in each collection to six or fewer.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading margin-top-0">Default</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Gears of public service President’s Award winners</a>
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">
          By Sondra Ainsworth and Constance Lu
        </li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag ds-tag--new">New</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">the service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Women-owned small business dashboard</a>
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Constance Lu</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Service improvement update</a>
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Eric L. Miller</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-17T12:00:00+01:00">17 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Quarterly update</li>
        <li class="ds-collection__meta-item ds-tag">CAP goal</li>
        <li class="ds-collection__meta-item ds-tag">APG</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">Success story</li>
      </ul>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading tablet:margin-top-0">Media thumbnail</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <img class="ds-collection__img" src="/assets/service-mark.svg" alt="Gears of public service Awards - President's Award">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Gears of public service President’s Award winners</a>
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">
          By Sondra Ainsworth and Constance Lu
        </li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag ds-tag--new">New</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">the service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <img class="ds-collection__img" src="/assets/example-image.svg" alt="Woman Owned Small Business public service Contracts">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Women-owned small business dashboard</a>
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Constance Lu</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <img class="ds-collection__img" src="/assets/example-image.svg" alt="Service improvement update">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Service improvement update</a>
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Eric L. Miller</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-17T12:00:00+01:00">17 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Quarterly update</li>
        <li class="ds-collection__meta-item ds-tag">CAP goal</li>
        <li class="ds-collection__meta-item ds-tag">APG</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">Success story</li>
      </ul>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading">Calendar display</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-30T12:00:00+01:00"><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">30</span></time>
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Gears of public service President’s Award winners</a>
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-30T12:00:00+01:00"><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">30</span></time>
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Women-owned small business dashboard</a>
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-17T12:00:00+01:00"><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">17</span></time>
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Service improvement update</a>
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading">Headings only</h3>
    <ul class="ds-collection ds-collection--condensed">
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">The eight principles of mobile-friendliness</a>
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg class="ds-icon position-relative bottom-neg-2px" aria-hidden="true" role="img">
            <use href="/assets/icons.svg#public"></use>
          </svg>
          service.example.org
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">The service-design-system maturity model</a>
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg class="ds-icon position-relative bottom-neg-2px" aria-hidden="true" role="img">
            <use href="/assets/icons.svg#public"></use>
          </svg>
          the design system
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="#">A news item that’s on our own site</a>
      </h4>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">The key role of product owners in federated data projects</a>
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg class="ds-icon position-relative bottom-neg-2px" aria-hidden="true" role="img">
            <use href="/assets/icons.svg#public"></use>
          </svg>
          the service team
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="/example">Progress on Cross-service provider Priority (CAP) goals and service provider Priority
          Goals (Apgs)</a>
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg class="ds-icon position-relative bottom-neg-2px" aria-hidden="true" role="img">
            <use href="/assets/icons.svg#public"></use>
          </svg>
          service.example.org
        </li>
      </ul>
    </div>
  </li>
</ul>
  </div>
</div>
```

### Code examples

``` html
<div class="grid-row grid-gap">
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading margin-top-0">Default</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Gears of public service President’s Award winners</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">
          By Sondra Ainsworth and Constance Lu
        </li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag ds-tag--new">New</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">the service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Women-owned small business dashboard</a
        >
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Constance Lu</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Service improvement update</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Eric L. Miller</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-17T12:00:00+01:00">17 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Quarterly update</li>
        <li class="ds-collection__meta-item ds-tag">CAP goal</li>
        <li class="ds-collection__meta-item ds-tag">APG</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">Success story</li>
      </ul>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading tablet:margin-top-0">Media thumbnail</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <img
      class="ds-collection__img"
      src="/assets/service-mark.svg"
      alt="Gears of public service Awards - President's Award"
    />
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Gears of public service President’s Award winners</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">
          By Sondra Ainsworth and Constance Lu
        </li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag ds-tag--new">New</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">the service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <img
      class="ds-collection__img"
      src="/assets/example-image.svg"
      alt="Woman Owned Small Business public service Contracts"
    />
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Women-owned small business dashboard</a
        >
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Constance Lu</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-30T12:00:00+01:00">30 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Service team</li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <img
      class="ds-collection__img"
      src="/assets/example-image.svg"
      alt="Service improvement update"
    />
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Service improvement update</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item">By Eric L. Miller</li>
        <li class="ds-collection__meta-item">
          <time datetime="2004-09-17T12:00:00+01:00">17 September 2004</time>
        </li>
      </ul>
      <ul class="ds-collection__meta" aria-label="Topics">
        <li class="ds-collection__meta-item ds-tag">Quarterly update</li>
        <li class="ds-collection__meta-item ds-tag">CAP goal</li>
        <li class="ds-collection__meta-item ds-tag">APG</li>
        <li class="ds-collection__meta-item ds-tag">PMA</li>
        <li class="ds-collection__meta-item ds-tag">Success story</li>
      </ul>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading">Calendar display</h3>
    <ul class="ds-collection">
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-30T12:00:00+01:00"
        ><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">30</span></time
      >
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Gears of public service President’s Award winners</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, the Administration announces the winners of the Gears of
        public service President’s Award. This program recognises the contributions
        of individuals and teams across the public service workforce who make a
        profound difference in the lives of the local people.
      </p>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-30T12:00:00+01:00"
        ><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">30</span></time
      >
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Women-owned small business dashboard</a
        >
      </h4>
      <p class="ds-collection__description">
        In honor of National Women’s Small Business Month, we’ve partnered with
        The service team shares its progress and findings.
      </p>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__calendar-date">
      <time datetime="2004-09-17T12:00:00+01:00"
        ><span class="ds-collection__calendar-date-month">SEP</span>
        <span class="ds-collection__calendar-date-day">17</span></time
      >
    </div>
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Service improvement update</a
        >
      </h4>
      <p class="ds-collection__description">
        Today, we published progress updates for both Cross-service provider Priority
        (CAP) Goals and service provider Priority Goals (Apgs) for the third quarter of
        FY2020. These updates highlight recent milestones and accomplishments as
        well as related initiatives that support progress towardss a more modern
        and effective public service.
      </p>
    </div>
  </li>
</ul>
  </div>
  <div class="tablet:grid-col-6">
    <h3 class="site-preview-heading">Headings only</h3>
    <ul class="ds-collection ds-collection--condensed">
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >The eight principles of mobile-friendliness</a
        >
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg
            class="ds-icon position-relative bottom-neg-2px"
            aria-hidden="true"
            role="img"
          >
            <use href="/assets/icons.svg#public"></use>
          </svg>
          service.example.org
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >The service-design-system maturity model</a
        >
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg
            class="ds-icon position-relative bottom-neg-2px"
            aria-hidden="true"
            role="img"
          >
            <use href="/assets/icons.svg#public"></use>
          </svg>
          the design system
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a class="ds-link" href="#">A news item that’s on our own site</a>
      </h4>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >The key role of product owners in federated data projects</a
        >
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg
            class="ds-icon position-relative bottom-neg-2px"
            aria-hidden="true"
            role="img"
          >
            <use href="/assets/icons.svg#public"></use>
          </svg>
          the service team
        </li>
      </ul>
    </div>
  </li>
  <li class="ds-collection__item">
    <div class="ds-collection__body">
      <h4 class="ds-collection__heading">
        <a
          class="ds-link"
          href="/example"
          >Progress on Cross-service provider Priority (CAP) goals and service provider Priority
          Goals (Apgs)</a
        >
      </h4>
      <ul class="ds-collection__meta" aria-label="More information">
        <li class="ds-collection__meta-item position-relative">
          <svg
            class="ds-icon position-relative bottom-neg-2px"
            aria-hidden="true"
            role="img"
          >
            <use href="/assets/icons.svg#public"></use>
          </svg>
          service.example.org
        </li>
      </ul>
    </div>
  </li>
</ul>
  </div>
</div>
```

## Guidance

### When to use the collection component

- **To feature content with its metadata.** The collection component is a good option when displaying content that should be accompanied by limited metadata like tags, date/time, or source and attribution.
- **To group related content together.** The collection component can provide links to articles from a trusted source, popular guides and resources, or a collection of pages that cover different aspects of a single topic.
- **To collect items from multiple sources.** Use collections when you want to guide users to additional resources available elsewhere. Collections introduce themes that help users find what they’re looking for, including when it’s not on your site.

### When to consider something else

- **Providing an archive of articles or pages.** Consider limiting the number of items in each collection to six or fewer. If you need to allow users to search or browse a larger content catalogue, consider using a separate index or archive page.
- **When you want to display large images or other media.** Collections are meant to be compact. If you need something with large images or other media, consider using the card component. The [card](card.md) has a bigger footprint and provides more flexibility with large images and other media.

### Usability guidance

- **Use thumbnail images consistently.** If you use a thumbnail image on one item, use a similar kind of image (photo, illustration, etc.) on every item in the collection. Ensure icons or illustrations have clear meaning that add value or context to the content. Avoid repeating placeholder images.
- **Use a consistent width for images.** Display item images with a consistent width. This promotes consistent alignment and easy scannability.
- **Avoid ambiguous, generic article links like “read more.”** The heading for each item should link to the full content. Ensure each heading is clear, concise, and unique so users can quickly understand what the content is about. Don’t include additional links that take users to the same place.
- **Use a descriptive title.** The collection’s title should make the collection’s theme clear — for example, “Recent posts,” “How-to videos,” or “Resources about flu shots.”
- **Link to additional related content, if applicable.** Collections may not include every piece of content related to its theme. If there’s a location that collects more comprehensive results related to the theme, add a link to that location.
- **Provide a button or link to where more articles can be found.** Users may need access to an index or archive where they can find more articles than those listed in the component.
- **Provide a strong “information scent” for each article.** Use headings, teaser text, a thumbnail image, and meta information effectively to help users understand the value of each item and choose which ones to visit.
- **Indicate to the user if they’ll navigate to another website.** A common way to do this is to add the [external link class](link.md) to the heading if the link takes you away from the current site.
- **Don’t force in-page scrolling.** Display all collection items in a flexible container so it displays without forcing the user to scroll within a component container. You can help prevent this by limiting the number of items in the collection to six or fewer.

### Accessibility guidance

Test the collection component in your own project.

The design system tested the collection component for accessibility. You should test your implementation, too.

[Use collection accessibility tests](#accessibility-tests)

- **Use unordered lists and list items.** Use a `ul` for a collection and an `li` for each item. This allows screen readers to enumerate the items in the collection and allows shortcuts between list items.
- **Use the appropriate heading level for your page.** Update heading levels based on the content of your page to make sure collection headings are in the correct logical outline order..
- **Each link should have a unique name.** Those using assistive technology may collect all page links together. Unique names not only help these users distinguish between links, but help all users scan the page. Favour using link text itself to provide a unique name. Using a `title` attribute or `aria-label` to provide a unique name helps users of assistive technology, but doesn’t promote scannability in standard browsers.

### Using the collection component

- See the code samples on this page for examples of the content types available to a collection:

  - Heading
  - Description
  - Thumbnail image
  - Calendar date
  - Meta information

#### Collection settings

| Variable                             | Description                                   |
|--------------------------------------|-----------------------------------------------|
| ` $theme-collection-font-family `    | Font family for collection body.              |
| ` $theme-collection-header-typeset ` | Family, size, and line height of the heading. |

#### Collection variants

| Variant                     | Description                                                       |
|-----------------------------|-------------------------------------------------------------------|
| `.ds-collection--condensed` | A more condensed item presentation with less space between items. |

## Package

- **Package usage:** `@forward "ds-collection";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Find a relevant notice in a collection. Source: PSDS-DOC-0016 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a list of entries. Give each entry a meaningful linked title and keep dates and summaries with their item.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read by list item | The title, date and summary describe the same notice in a useful order. | Exercise this scenario in the host service and compare the observed result. |
| Follow a title link | The destination is the notice named by the link. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0127](#psds-test-0127) — Collection content is read in the same order that it appears on the page.
- [PSDS-TEST-0128](#psds-test-0128) — Screen reader provides direct description of links.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0116"></a>`PSDS-TEST-0116` <a id="psds-req-0146"></a>`PSDS-REQ-0146` **Headings are structured in a logical order.** When you interact with a collection using a screen reader, you hear headings move in a logical order. For example, headings move from `h2` to `h3`.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0117"></a>`PSDS-TEST-0117` <a id="psds-req-0147"></a>`PSDS-REQ-0147` **Collection works on mobile devices.** When you use a mobile device or tablet, collection content is visible in both portrait and landscape views with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0118"></a>`PSDS-TEST-0118` <a id="psds-req-0148"></a>`PSDS-REQ-0148` **Colour is not the only method used to convey meaning.** When you view collection content, links, tags and other text all help establish context.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0119"></a>`PSDS-TEST-0119` <a id="psds-req-0149"></a>`PSDS-REQ-0149` **Links, text and tags in the collection meet colour contrast requirements.** When you use a colour contrast checker to view a collection, contrast between links, text and tag colours against the background is at least 4.5:1.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0120"></a>`PSDS-TEST-0120` <a id="psds-req-0150"></a>`PSDS-REQ-0150` **All headings are clear and descriptive.** When you view the collection, the headings are clear and concise.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the collection component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the collection.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0121"></a>`PSDS-TEST-0121` <a id="psds-req-0151"></a>`PSDS-REQ-0151` **Collection content is accessible using only keyboard.** When you use a keyboard, you can navigate to links, buttons and content, and navigate away.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0122"></a>`PSDS-TEST-0122` <a id="psds-req-0152"></a>`PSDS-REQ-0152` **Collection content does not trap keyboard focus.** When you tab through collection content with a keyboard, you can easily move in and out of collection elements to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0123"></a>`PSDS-TEST-0123` <a id="psds-req-0153"></a>`PSDS-REQ-0153` **Focus follows logical content order.** When you tab through a collection with a keyboard, focus on links and other interactive elements stays in logical order in relation to the other content.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0124"></a>`PSDS-TEST-0124` <a id="psds-req-0154"></a>`PSDS-REQ-0154` **Focus indicator is clearly visible.** When you use a keyboard to focus on a collection, you will see a visible outline or other clear indication of focus for interactive elements.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the collection component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0125"></a>`PSDS-TEST-0125` <a id="psds-req-0155"></a>`PSDS-REQ-0155` **Icons or graphics provide a text alternative for screen readers when needed.** When you use a screen reader and navigate to a non-decorative icon or graphic, you hear an appropriate description of the icon. If the icon is purely decorative, you should not hear a description.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0126"></a>`PSDS-TEST-0126` <a id="psds-req-0156"></a>`PSDS-REQ-0156` **Screen reader announces collection region.** When using a screen reader to access a collection, you hear the hierarchy of headings, lists and links as they are presented on the page. You can also use shortcut keys in the screen reader to navigate the items in the collection.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0127"></a>`PSDS-TEST-0127` <a id="psds-req-0157"></a>`PSDS-REQ-0157` **Collection content is read in the same order that it appears on the page.** When you use a screen reader and navigate through a collection, you hear each piece of content in the same order in which it appears on the page (e.g., left to right and top to bottom for English pages).

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0128"></a>`PSDS-TEST-0128` <a id="psds-req-0158"></a>`PSDS-REQ-0158` **Screen reader provides direct description of links.** When you navigate to a link in a collection with a screen reader, you can understand where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)
