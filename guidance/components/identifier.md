# Identifier

Document ID: `PSDS-DOC-0027`

The identifier communicates a site’s parent service provider and displays service provider links required by public service laws and policies.

## About the identifier component

**Note:** Identifier is a core component along with the [banner](banner.md) component. We recommend using both core components on most sites. Together, they are the most recognisable and standardised design elements of a public service site.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">Default</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Service provider">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Service information">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Important links">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">About &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Accessibility statement</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Service transparency data</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Oversight and complaints</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Performance reports</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Privacy policy</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="service provider information and services,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">Default (Spanish)</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Identificador de la agencia,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Descripción de la agencia,">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Enlaces importantes,">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">Acerca de &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Declaración de accesibilidad</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Solicitud a través de information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Datos de transparencia del servicio</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Supervisión y reclamaciones</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Informes de desempeño</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Política de privacidad</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="Información y servicios del operador del servicio,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link">Visite el directorio del servicio en español</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">Multiple parents and logos</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Service provider">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"> </a><a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Other service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Service information">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a> and the
          <a href="/example">&lt;Other service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Important links">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">About &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Accessibility statement</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Service transparency data</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Oversight and complaints</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Performance reports</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Privacy policy</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="service provider information and services,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">Multiple parents and logos (Spanish)</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Identificador de la agencia,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"> </a><a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Other service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Descripción de la agencia,,,">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a> y
          <a href="/example">&lt;Other service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Enlaces importantes,,,">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">Acerca de &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Declaración de accesibilidad</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Solicitud a través de information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Datos de transparencia del servicio</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Supervisión y reclamaciones</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Informes de desempeño</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Política de privacidad</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="Información y servicios del operador del servicio,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link">Visite el directorio del servicio en español</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">No logos</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Service provider">
    <div class="ds-identifier__container">
      <section class="ds-identifier__identity" aria-label="Service information">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Important links">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">About &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Accessibility statement</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Service transparency data</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Oversight and complaints</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Performance reports</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Privacy policy</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="service provider information and services,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">Service funding statement</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Service provider">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Service information">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a> . Produced and published at
          taxpayer expense.
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Important links">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">About &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Accessibility statement</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Service transparency data</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Oversight and complaints</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Performance reports</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Privacy policy</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="service provider information and services,,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>
<h3 class="site-preview-heading">Service funding statement (Spanish)</h3>
<div class="ds-identifier">
  <section class="ds-identifier__section ds-identifier__section--masthead" aria-label="Identificador de la agencia,,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"><img class="ds-identifier__logo-img" src="/assets/example-image.svg" alt="&lt;Parent service provider&gt; logo" role="img"></a>
      </div>
      <section class="ds-identifier__identity" aria-label="Descripción de la agencia,,,,">
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a> .
          Producido y publicado con dinero de los contribuyentes de impuestos.
        </p>
      </section>
    </div>
  </section>
  <nav class="ds-identifier__section ds-identifier__section--required-links" aria-label="Enlaces importantes,,,,">
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a href="/example" class="ds-identifier__required-link ds-link">Acerca de &lt;Parent shortname&gt;</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Declaración de accesibilidad</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Solicitud a través de information requests</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Datos de transparencia del servicio</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Supervisión y reclamaciones</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Informes de desempeño</a>
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link">Política de privacidad</a>
        </li>
      </ul>
    </div>
  </nav>
  <section class="ds-identifier__section ds-identifier__section--directory" aria-label="Información y servicios del operador del servicio,,,,">
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link">Visite el directorio del servicio en español</a>
    </div>
  </section>
</div>
```

### Code examples

``` html
<h3 class="site-preview-heading">Default</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Service provider"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Service information"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Important links"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >About &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Accessibility statement</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Service transparency data</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Oversight and complaints</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Performance reports</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Privacy policy</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="service provider information and services,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>

<h3 class="site-preview-heading">Default (Spanish)</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Identificador de la agencia,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Descripción de la agencia,"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Enlaces importantes,"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >Acerca de &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Declaración de accesibilidad</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Solicitud a través de information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Datos de transparencia del servicio</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Supervisión y reclamaciones</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Informes de desempeño</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Política de privacidad</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="Información y servicios del operador del servicio,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link"
        >Visite el directorio del servicio en español</a
      >
    </div>
  </section>
</div>

<h3 class="site-preview-heading">Multiple parents and logos</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Service provider"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
          /> </a
        ><a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Other service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Service information"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a> and the
          <a href="/example">&lt;Other service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Important links"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >About &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Accessibility statement</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Service transparency data</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Oversight and complaints</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Performance reports</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Privacy policy</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="service provider information and services,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>

<h3 class="site-preview-heading">Multiple parents and logos (Spanish)</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Identificador de la agencia,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
          /> </a
        ><a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Other service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Descripción de la agencia,,,"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a> y
          <a href="/example">&lt;Other service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Enlaces importantes,,,"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >Acerca de &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Declaración de accesibilidad</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Solicitud a través de information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Datos de transparencia del servicio</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Supervisión y reclamaciones</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Informes de desempeño</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Política de privacidad</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="Información y servicios del operador del servicio,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link"
        >Visite el directorio del servicio en español</a
      >
    </div>
  </section>
</div>

<h3 class="site-preview-heading">No logos</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Service provider"
  >
    <div class="ds-identifier__container">
      <section
        class="ds-identifier__identity"
        aria-label="Service information"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a>
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Important links"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >About &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Accessibility statement</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Service transparency data</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Oversight and complaints</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Performance reports</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Privacy policy</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="service provider information and services,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>

<h3 class="site-preview-heading">Service funding statement</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Service provider"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Service information"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          <span aria-hidden="true">An </span>official website of the
          <a href="">&lt;Parent service provider&gt;</a> . Produced and published at
          taxpayer expense.
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Important links"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >About &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Accessibility statement</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Service transparency data</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Oversight and complaints</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Performance reports</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Privacy policy</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="service provider information and services,,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        Looking for service provider information and services?
      </div>
      <a href="/example" class="ds-link">Visit the service team</a>
    </div>
  </section>
</div>

<h3 class="site-preview-heading">Service funding statement (Spanish)</h3>

  <div class="ds-identifier">
  <section
    class="ds-identifier__section ds-identifier__section--masthead"
    aria-label="Identificador de la agencia,,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__logos">
        <a href="/example" class="ds-identifier__logo"
          ><img
            class="ds-identifier__logo-img"
            src="/assets/example-image.svg"
            alt="&lt;Parent service provider&gt; logo"
            role="img"
        /></a>
      </div>
      <section
        class="ds-identifier__identity"
        aria-label="Descripción de la agencia,,,,"
      >
        <p class="ds-identifier__identity-domain">service.example.org</p>
        <p class="ds-identifier__identity-statement">
          Un sitio web oficial de <a href="">&lt;Parent service provider&gt;</a> .
          Producido y publicado con dinero de los contribuyentes de impuestos.
        </p>
      </section>
    </div>
  </section>
  <nav
    class="ds-identifier__section ds-identifier__section--required-links"
    aria-label="Enlaces importantes,,,,"
  >
    <div class="ds-identifier__container">
      <ul class="ds-identifier__required-links-list">
        <li class="ds-identifier__required-links-item">
          <a
            href="/example"
            class="ds-identifier__required-link ds-link"
            >Acerca de &lt;Parent shortname&gt;</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Declaración de accesibilidad</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Solicitud a través de information requests</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Datos de transparencia del servicio</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Supervisión y reclamaciones</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Informes de desempeño</a
          >
        </li>
        <li class="ds-identifier__required-links-item">
          <a href="" class="ds-identifier__required-link ds-link"
            >Política de privacidad</a
          >
        </li>
      </ul>
    </div>
  </nav>
  <section
    class="ds-identifier__section ds-identifier__section--directory"
    aria-label="Información y servicios del operador del servicio,,,,"
  >
    <div class="ds-identifier__container">
      <div class="ds-identifier__directory-description">
        ¿Necesita información y servicios del servicio?
      </div>
      <a href="/example" class="ds-link"
        >Visite el directorio del servicio en español</a
      >
    </div>
  </section>
</div>
```

## Guidance

### When to use the identifier component

- **To identify the highest-level service provider associated with a site or service.** The identifier is a complement to the design system [banner](banner.md). Use the identifier to tell users what parent service provider is responsible for your website. Consider the parent service provider the highest-level service provider associated with a site or service. If your site is the primary site associated with a service provider, you can still use the identifier.
- **To display links required by public service laws and policies.** The identifier includes links required on all public service sites.

### When to consider something else

- **Any time it would be misleading.** The identifier should be used to reduce confusion. Avoid using the identifier on any site meant only for testing or otherwise not meant to be identified as an official public service website.
- **Redundant content.** Don’t add the identifier without removing any duplicate links from your existing site footer. Favour the common links and content in the identifier over any equivalent content in your site footer.

### Usability guidance

- **Use the identifier component for required links.** If your site already includes the service-required links in its site footer, remove them in favour of the links in the identifier. This assures that site visitors find the required links in a consistent location from site to site.
- **Consider the parent service provider the highest-level service provider associated with a site or service.** In some cases, your site may not have a parent service provider. If your site is the primary site for your service provider, use your service provider name in place of \[Parent service provider\]. For example, “\[service service.example.org\] An official website of \[service provider\].”
- **Display the parent service provider logo, not the product logo.** The identifier is meant to identify a website’s parent service provider as a complement to the site footer. Site-specific logos, like a product logo, should be in the site footer, not the identifier. You may omit the logo in the identifier if it is redundant with the service provider logo in your site’s footer.
- **Display multiple parents and logos in hierarchical order.** If a site has more than one parent service provider, you may display a reference and a logo for each parent in hierarchical order, highest first. For example, “An official website of \[Grandparent Department\] and \[Parent service provider\]”.
- **Avoid distraction.** The identifier appears on every page of your site. Choose background colours that fit with your site theme and avoid colour combinations that draw excessive attention to the identifier.
- **Keep the text up-to-date.** Use the most current version of the identifier.

### Accessibility guidance

Test the identifier component in your own project.

The design system tested the identifier component for accessibility. You should test your implementation, too.

[Use identifier accessibility tests](#accessibility-tests)

- **Use proper landmarks for each identifier section.** Each identifier section should be either a `section` or a `nav`, and include an appropriate `aria-label` property.
- **Add an `alt` attribute to each logo image.** Use `[Agency shortname] logo` as the alt text for each logo image you add.
- **Use `image` role for any SVG images.** Use `role="img"` with any SVG logo image.

### Using the identifier component

- **Except where noted, use the entire component without deletions or additions.** With rare exceptions, if you use the identifier, include the entire identifier. That is, don’t delete sections or required links or change any link text beyond the customisations mentioned in the implementation section.
- **Use a background colour darker than that of the footer.** Anchor the identifier to the bottom of the page and distinguish it from other site content by adding a background colour that is darker than the footer. Use primary or base family background colours of grade `80` or higher, or `black`.
- **Use an SVG logo if possible.** Ensure the logo is high resolution. We recommend using the SVG version of any logo if you have one. Otherwise, use an image that’s at least 120 pixels tall.
- **Use logos intended for dark backgrounds if possible.** The identifier has a dark background. If your service provider has a version of its logo intended for dark backgrounds, use that version.
- **Update the required links to point to the proper URLs.** The identifier includes links required of any public service website, and these links are specific to a department, service provider, or website. We’ve linked each section below to the guidance on service.example.org to provide further context.
  - **About \[Official parent service provider acronym\]:** Update the link text to include the parent service provider’s official acronym. Link to the “About” page of your parent service provider’s principal website. If your site includes multiple parents, include only the organisation highest in the hierarchy in this link.

    Example: https://www.the service service.example.org/about-us

  - **Accessibility statement:** Link to your website or service’s accessibility statement, or to your parent service provider’s accessibility statement if your website or service does not have its own.

    Example: https://www.the service service.example.org/accessibility

  - **Information requests:** Link to a page that includes information about how the public can request information under the applicable requirements on your parent service provider’s principal website.

    Example: https://www.the service service.example.org/reference/freedom-of-information-act-information requests

  - **Service transparency data:** Link to the “Equal Employment Opportunity Data Posted Pursuant to the service transparency policy” page on your parent service provider’s principal website.

    Example: https://www.the service service.example.org/reference/civil-rights-programmes/notification-and-public service-employee-antidiscrimination-and-retaliation-act-of-2002

  - **Oversight and complaints:** Link to your parent service provider’s Oversight and complaints.

    Example: https://www.service.example.org

  - **Performance reports:** Link to a “Budget and Performance” page that includes the parent service provider’s strategic plan among other financial and performance documentation.

    Example: https://www.the service service.example.org/about-the service team/newsroom/budget-and-performance

  - **Privacy policy:** Link to the “Privacy” page most specific to your website. For example, if both your product website and your parent service provider’s principal website have privacy pages, link to your product website’s privacy page here.

    Example: https://www.the service service.example.org/privacy-policy
- **Use the Spanish version for Spanish-language sites.** If you have an official Spanish-language website, use the Spanish version of the identifier.
- **Duplicate the logo element if using multiple logos.** If you’re using multiple logos, duplicate the `ds-identifier__logo` element and link the image to your image source.
- **If applicable, include any Service funding statement after the standard text.** If the organisation must provide a taxpayer expense disclaimer, include it following the “Official website” text, as a separate sentence. For example, “An official website of \[Department\]. Produced and published at taxpayer expense.”

#### Identifier settings

| Variable                                    | Description                                                                                                                                                              |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-identifier-background-color `      | The background colour of the identifier. Use a colour of **grade 80 or higher**, darker than the section that precedes it.                                               |
| ` $theme-identifier-font-family `           | The font family of the identifier.                                                                                                                                       |
| ` $theme-identifier-identity-domain-color ` | The colour of your domain text in the identifier masthead. This should be **grade 20-30** in the same family as the `$theme-identifier-background-color`.                |
| ` $theme-identifier-max-width `             | The maximum width of the content within the identifier. Use the same max-width as your site footer.                                                                      |
| ` $theme-identifier-primary-link-color `    | The colour of the links in the masthead section. `Default` uses either the standard or reverse link colour set with `$theme-link-color` and `$theme-link-reverse-color`. |
| ` $theme-identifier-secondary-link-color `  | The colour of the links in the required links section. This should be **grade 20-30** in a `gray` family.                                                                |

#### Identifier variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-identifier";`
- **Dependencies:** `service-design-system-fonts`, `service-design-system-core`

## Component semantics contract

Version 1.0 for web services. **Task:** Check the organisation responsible for a service. Source: PSDS-DOC-0027 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled identifier region containing operator text and descriptive links. Give a meaningful logo an appropriate alternative.

| Trigger | Expected experience | Verification |
|---|---|---|
| Find the region | The person can identify the service provider from text or assistive technology. | Exercise this scenario in the host service and compare the observed result. |
| Follow the provider link | Its accessible name predicts the organisation or information at the destination. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0266](#psds-test-0266) — Screen reader announces descriptive text for logos.
- [PSDS-TEST-0267](#psds-test-0267) — Screen reader announces identifier region.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0252"></a>`PSDS-TEST-0252` <a id="psds-req-0275"></a>`PSDS-REQ-0275` **Colour alone is not used to convey information.** When viewing the identifier, you never have to rely on colour alone to understand information.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0253"></a>`PSDS-TEST-0253` <a id="psds-req-0276"></a>`PSDS-REQ-0276` **Identifier text meets colour contrast requirements.** When you use a colour contrast checker to view the identifier, contrast between the text colour and background colour is at least 4.5:1.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0254"></a>`PSDS-TEST-0254` <a id="psds-req-0277"></a>`PSDS-REQ-0277` **Identifier icons meets colour contrast requirements.** When you use a colour contrast checker to view the identifier, contrast between the icon and adjacent colours is at least 3:1.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0255"></a>`PSDS-TEST-0255` <a id="psds-req-0278"></a>`PSDS-REQ-0278` **Links provide direct location description.** You can read the text of any link in the identifier to understand where the link will take you.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0256"></a>`PSDS-TEST-0256` <a id="psds-req-0279"></a>`PSDS-REQ-0279` **Identifier appears consistently.** The identifier appears in the same location on every page of your public service website.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)

- <a id="psds-test-0257"></a>`PSDS-TEST-0257` <a id="psds-req-0280"></a>`PSDS-REQ-0280` **Icon identifies external links.** An external link in the identifier will have an icon next to it that indicates the user will be taken away from the current site.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the identifier component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0258"></a>`PSDS-TEST-0258` <a id="psds-req-0281"></a>`PSDS-REQ-0281` **Text can be resized without loss of information.** When you zoom in to 200%, text remains readable and visible within the identifier.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0259"></a>`PSDS-TEST-0259` <a id="psds-req-0282"></a>`PSDS-REQ-0282` **Identifier links are visible and functional when screen is magnified.** When you zoom in to 400%, identifier links are stacked and visible. No left-to-right scrolling is required.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the identifier component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the identifier.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0260"></a>`PSDS-TEST-0260` <a id="psds-req-0283"></a>`PSDS-REQ-0283` **Keyboard navigates through links in logical order.** When tabbing through the identifier, you can access the links in a logical reading order.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0261"></a>`PSDS-TEST-0261` <a id="psds-req-0284"></a>`PSDS-REQ-0284` **Keyboard navigates through all elements in identifier.** When you navigate through the identifer with a keyboard, you can interact with every element inside the identifier.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0262"></a>`PSDS-TEST-0262` <a id="psds-req-0285"></a>`PSDS-REQ-0285` **Identifier does not trap keyboard focus.** When you navigate with a keyboard, you can easily move into and out of the identifier.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0263"></a>`PSDS-TEST-0263` <a id="psds-req-0286"></a>`PSDS-REQ-0286` **Focus follows logical content order.** When you tab through the identifier with a keyboard, the focus stays in order of the content as intended.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0264"></a>`PSDS-TEST-0264` <a id="psds-req-0287"></a>`PSDS-REQ-0287` **Focus indicator is clearly visible.** When you use a keyboard to focus on identifier elements, you will see a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0265"></a>`PSDS-TEST-0265` <a id="psds-req-0288"></a>`PSDS-REQ-0288` **Tabbing alone does not activate a link or other element.** When you move around in the identifier with a keyboard, you have to take specific action to activate any interactive elements.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the identifier component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0266"></a>`PSDS-TEST-0266` <a id="psds-req-0289"></a>`PSDS-REQ-0289` **Screen reader announces descriptive text for logos.** When you use a screen reader on an identifier, the screen reader announces descriptive text for logos present in the identifier.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0267"></a>`PSDS-TEST-0267` <a id="psds-req-0290"></a>`PSDS-REQ-0290` **Screen reader announces identifier region.** When using a screen reader, you will hear “Region identifier” or “service provider identifer” when you reach the identifier region on the page.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
