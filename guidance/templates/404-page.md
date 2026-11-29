# 404 page

Document ID: `PSDS-DOC-0075`

A 404 page informs users that a requested page doesn’t exist.

The examples in this guide are adapted from the [USWDS 404 page template](https://designsystem.digital.gov/templates/404-page/). The inline padlock SVG comes from the [USWDS Banner component](https://designsystem.digital.gov/components/banner/).

## About the 404 page template

A 404 page informs users that a requested page doesn’t exist. This kind of error can be frustrating or confusing. Straightforward plain language can help. Use a 404 page to explain the error and instruct the user what to do next.

This 404 page template has six sections. This general structure is also applicable to non-404 error pages as well:

1.  **Describe the error:** Heading
2.  **What caused the error:** Lead text
3.  **Possible ways to fix the error:** Regular text
4.  **Actions:** Buttons or links
5.  **Additional support channels, if available:** List
6.  **Error code:** Small text

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading">404 Page</h3>
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="404 page">
        </a>
<hr>
<h3 class="site-preview-heading">404 Page (Spanish)</h3>
<a class="media__link display-block" href="/example">
          <img src="/assets/example-image.svg" alt="404 page">
        </a>
<a class="ds-button site-button" href="/example">
            Demo

              404 Page

          </a>
<a class="ds-button site-button" href="/example">
            Demo

              404 Page (Spanish)

          </a>
```

### Code examples

``` html
<body>
  <a class="ds-skipnav" href="#main-content">Skip to main content</a>
  <section
    class="ds-banner"
    aria-label="Official website of the service provider"
  >
    <div class="ds-accordion">
      <header class="ds-banner__header">
        <div class="ds-banner__inner">
          <div class="grid-col-auto">
            <img
              aria-hidden="true"
              class="ds-banner__header-flag"
              src="/assets/service-mark.svg"
              alt=""
            />
          </div>
          <div class="grid-col-fill tablet:grid-col-auto" aria-hidden="true">
            <p class="ds-banner__header-text">
              An official website of the service provider
            </p>
            <p class="ds-banner__header-action">Here’s how you know</p>
          </div>
          <button
            type="button"
            class="ds-accordion__button ds-banner__button"
            aria-expanded="false"
            aria-controls="gov-banner-default"
          >
            <span class="ds-banner__button-text">Here’s how you know</span>
          </button>
        </div>
      </header>
      <div
        class="ds-banner__content ds-accordion__content"
        id="gov-banner-default"
      >
        <div class="grid-row grid-gap-lg">
          <div class="ds-banner__guidance tablet:grid-col-6">
            <img
              class="ds-banner__icon ds-media-block__img"
              src="/assets/example-image.svg"
              role="img"
              alt=""
              aria-hidden="true"
            />
            <div class="ds-media-block__body">
              <p>
                <strong>Official websites use service.example.org</strong><br />A
                <strong>service.example.org</strong> website belongs to an official public service
                organisation in the service area.
              </p>
            </div>
          </div>
          <div class="ds-banner__guidance tablet:grid-col-6">
            <img
              class="ds-banner__icon ds-media-block__img"
              src="/assets/example-image.svg"
              role="img"
              alt=""
              aria-hidden="true"
            />
            <div class="ds-media-block__body">
              <p>
                <strong>Secure service.example.org websites use HTTPS</strong><br />A
                <strong>lock</strong> (
                <span class="icon-lock"
                  ><svg
                    xmlns="http://www.w3.org/2000/svg"
                    width="52"
                    height="64"
                    viewBox="0 0 52 64"
                    class="ds-banner__lock-image"
                    role="img"
                    aria-labelledby="banner-lock-description"
                    focusable="false"
                  >
                    <title id="banner-lock-title">Lock</title>
                    <desc id="banner-lock-description">
                      Locked padlock icon
                    </desc>
                    <path
                      fill="#000000"
                      fill-rule="evenodd"
                      d="M26 0c10.493 0 19 8.507 19 19v9h3a4 4 0 0 1 4 4v28a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4V32a4 4 0 0 1 4-4h3v-9C7 8.507 15.507 0 26 0zm0 8c-5.979 0-10.843 4.77-10.996 10.712L15 19v9h22v-9c0-6.075-4.925-11-11-11z"
                    />
                  </svg> </span
                >) or <strong>https://</strong> means you’ve safely connected to
                the service.example.org website. Share sensitive information only on official,
                secure websites.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
  <div class="ds-overlay"></div>
  <header class="ds-header ds-header--basic">
    <div class="ds-nav-container">
      <div class="ds-navbar">
        <div class="ds-logo">
          <em class="ds-logo__text"
            ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
          >
        </div>
      </div>
    </div>
  </header>
  <div class="ds-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <main class="" id="main-content">
          <div class="ds-prose">
            <h1>Page not found</h1>
            <p class="ds-intro">
              We’re sorry, we can’t find the page you're looking for. The site
              administrator may have removed it, changed its location, or made
              it otherwise unavailable.
            </p>
            <p>
              If you typed the URL directly, check your spelling and
              capitalization. Our Urls look like this:
              <strong>&lt;service service.example.org/example-one&gt;</strong>.
            </p>
            <p>
              Visit our homepage for helpful tools and resources, or contact us
              and we’ll point you in the right direction.
            </p>
            <div class="margin-y-5">
              <ul class="ds-button-group">
                <li class="ds-button-group__item">
                  <a href="/example" class="ds-button"
                    >Visit homepage</a
                  >
                </li>
                <li class="ds-button-group__item">
                  <button class="ds-button ds-button--outline" type="button">
                    Contact Us
                  </button>
                </li>
              </ul>
            </div>
            <p>For immediate assistance:</p>
            <ul>
              <li>
                <a href="/example" class="ds-link"
                  >Start a live chat with us</a
                >
              </li>
              <li>
                Call
                <a href="/example" class="ds-link">020 7946 0000</a>
              </li>
            </ul>
            <p class="text-base"><strong>Error code:</strong> 404</p>
          </div>
        </main>
      </div>
    </div>
  </div>
  <footer class="ds-footer">
    <div class="grid-container ds-footer__return-to-top">
      <a href="#">Return to top</a>
    </div>
    <div class="ds-footer__primary-section">
      <nav class="ds-footer__nav" aria-label="Footer navigation">
        <ul class="grid-row grid-gap">
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
        </ul>
      </nav>
    </div>
    <div class="ds-footer__secondary-section">
      <div class="grid-container">
        <div class="grid-row grid-gap">
          <div
            class="ds-footer__logo grid-row mobile-lg:grid-col-6 mobile-lg:grid-gap-2"
          >
            <div class="mobile-lg:grid-col-auto">
              <img
                class="ds-footer__logo-img"
                src="/assets/service-mark.svg"
                alt=""
              />
            </div>
            <div class="mobile-lg:grid-col-auto">
              <p class="ds-footer__logo-heading">&lt;Name of service provider&gt;</p>
            </div>
          </div>
          <div class="ds-footer__contact-links mobile-lg:grid-col-6">
            <div class="ds-footer__social-links grid-row grid-gap-1">
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Social channel one"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Social channel two"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Youtube"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Photo channel"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="RSS"
                /></a>
              </div>
            </div>
            <p class="ds-footer__contact-heading">
              &lt;service provider Contact Centre&gt;
            </p>
            <address class="ds-footer__address">
              <div class="ds-footer__contact-info grid-row grid-gap">
                <div class="grid-col-auto">
                  <a href="tel:+442079460000">&lt;(800) 555-GOVT&gt;</a>
                </div>
                <div class="grid-col-auto">
                  <a href="mailto:help@example.org">&lt;help@example.org&gt;</a>
                </div>
              </div>
            </address>
          </div>
        </div>
      </div>
    </div>
  </footer>
  <div class="ds-identifier">
    <section
      class="ds-identifier__section ds-identifier__section--masthead"
      aria-label="service provider identifier"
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
          aria-label="service provider description"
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
              >Accessibility support</a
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
      aria-label="service provider information and services"
    >
      <div class="ds-identifier__container">
        <div class="ds-identifier__directory-description">
          Looking for service provider information and services?
        </div>
        <a href="/example" class="ds-link">Visit the service team</a>
      </div>
    </section>
  </div>
</body>

<body>
  <a class="ds-skipnav" href="#main-content">Skip to main content</a>
  <section
    class="ds-banner"
    aria-label="Un sitio oficial del operador del servicio"
  >
    <div class="ds-accordion">
      <header class="ds-banner__header">
        <div class="ds-banner__inner">
          <div class="grid-col-auto">
            <img
              aria-hidden="true"
              class="ds-banner__header-flag"
              src="/assets/service-mark.svg"
              alt=""
            />
          </div>
          <div class="grid-col-fill tablet:grid-col-auto" aria-hidden="true">
            <p class="ds-banner__header-text">
              Un sitio oficial del operador del servicio
            </p>
            <p class="ds-banner__header-action">
              Así es como usted puede verificarlo
            </p>
          </div>
          <button
            type="button"
            class="ds-accordion__button ds-banner__button"
            aria-expanded="false"
            aria-controls="gov-banner-lang-es"
          >
            <span class="ds-banner__button-text"
              >Así es como usted puede verificarlo</span
            >
          </button>
        </div>
      </header>
      <div
        class="ds-banner__content ds-accordion__content"
        id="gov-banner-lang-es"
      >
        <div class="grid-row grid-gap-lg">
          <div class="ds-banner__guidance tablet:grid-col-6">
            <img
              class="ds-banner__icon ds-media-block__img"
              src="/assets/example-image.svg"
              role="img"
              alt=""
              aria-hidden="true"
            />
            <div class="ds-media-block__body">
              <p>
                <strong>Los sitios web oficiales usa service.example.org</strong><br />Un
                sitio web <strong>service.example.org</strong> pertenece a una organización
                oficial del operador del servicio.
              </p>
            </div>
          </div>
          <div class="ds-banner__guidance tablet:grid-col-6">
            <img
              class="ds-banner__icon ds-media-block__img"
              src="/assets/example-image.svg"
              role="img"
              alt=""
              aria-hidden="true"
            />
            <div class="ds-media-block__body">
              <p>
                <strong>Los sitios web seguros service.example.org usan HTTPS</strong><br />Un
                <strong>candado</strong> (
                <span class="icon-lock"
                  ><svg
                    xmlns="http://www.w3.org/2000/svg"
                    width="52"
                    height="64"
                    viewBox="0 0 52 64"
                    class="ds-banner__lock-image"
                    role="img"
                    aria-labelledby="banner-lock-description"
                    focusable="false"
                  >
                    <title id="banner-lock-title">Lock</title>
                    <desc id="banner-lock-description">
                      Locked padlock icon
                    </desc>
                    <path
                      fill="#000000"
                      fill-rule="evenodd"
                      d="M26 0c10.493 0 19 8.507 19 19v9h3a4 4 0 0 1 4 4v28a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4V32a4 4 0 0 1 4-4h3v-9C7 8.507 15.507 0 26 0zm0 8c-5.979 0-10.843 4.77-10.996 10.712L15 19v9h22v-9c0-6.075-4.925-11-11-11z"
                    />
                  </svg> </span
                >) o <strong>https://</strong> significa que usted se conectó de
                forma segura a un sitio web service.example.org. Comparta información sensible
                sólo en sitios web oficiales y seguros.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
  <div class="ds-overlay"></div>
  <header class="ds-header ds-header--basic">
    <div class="ds-nav-container">
      <div class="ds-navbar">
        <div class="ds-logo">
          <em class="ds-logo__text"
            ><a href="/" title="<Project title>">&lt;Project title&gt;</a></em
          >
        </div>
      </div>
    </div>
  </header>
  <div class="ds-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <main class="" id="main-content">
          <div class="ds-prose">
            <h1>No se encontró esta página</h1>
            <p class="ds-intro">
              Lo sentimos, pero no pudimos encontrar la página que busca. Es
              posible que el administrador del sitio la haya eliminado, movido,
              o la haya hecho indisponible de otra manera.
            </p>
            <p>
              Si escribió el URL a mano, verifique su ortografía y el uso de
              mayúsculas. Nuestros Urls aparecen así:
              <strong>&lt;service service.example.org/example-one&gt;</strong>.
            </p>
            <p>
              Visite nuestra página principal para encontrar herramientas y
              recursos útiles o contáctenos y lo ayudaremos a encontrar lo que
              busca.
            </p>
            <div class="margin-y-5">
              <ul class="ds-button-group">
                <li class="ds-button-group__item">
                  <a href="/example" class="ds-button"
                    >Visite la página principal</a
                  >
                </li>
                <li class="ds-button-group__item">
                  <button class="ds-button ds-button--outline" type="button">
                    Contáctenos
                  </button>
                </li>
              </ul>
            </div>
            <p>Para ayuda inmediata:</p>
            <ul>
              <li>
                <a href="/example" class="ds-link"
                  >Chatee con nosotros</a
                >
              </li>
              <li>
                Llámenos al
                <a href="/example" class="ds-link">020 7946 0000</a>
              </li>
            </ul>
            <p class="text-base"><strong>Código de error:</strong> 404</p>
          </div>
        </main>
      </div>
    </div>
  </div>
  <footer class="ds-footer">
    <div class="grid-container ds-footer__return-to-top">
      <a href="#">Subir</a>
    </div>
    <div class="ds-footer__primary-section">
      <nav class="ds-footer__nav" aria-label="Footer navigation">
        <ul class="grid-row grid-gap">
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
          <li
            class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content"
          >
            <a class="ds-footer__primary-link" href="/example"
              >&lt;Primary link&gt;</a
            >
          </li>
        </ul>
      </nav>
    </div>
    <div class="ds-footer__secondary-section">
      <div class="grid-container">
        <div class="grid-row grid-gap">
          <div
            class="ds-footer__logo grid-row mobile-lg:grid-col-6 mobile-lg:grid-gap-2"
          >
            <div class="mobile-lg:grid-col-auto">
              <img
                class="ds-footer__logo-img"
                src="/assets/service-mark.svg"
                alt=""
              />
            </div>
            <div class="mobile-lg:grid-col-auto">
              <p class="ds-footer__logo-heading">&lt;Name of service provider&gt;</p>
            </div>
          </div>
          <div class="ds-footer__contact-links mobile-lg:grid-col-6">
            <div class="ds-footer__social-links grid-row grid-gap-1">
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Social channel one"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Social channel two"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Youtube"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="Photo channel"
                /></a>
              </div>
              <div class="grid-col-auto">
                <a class="ds-social-link" href="/example"
                  ><img
                    class="ds-social-link__icon"
                    src="/assets/example-image.svg"
                    alt="RSS"
                /></a>
              </div>
            </div>
            <p class="ds-footer__contact-heading">
              &lt;service provider Contact Centre&gt;
            </p>
            <address class="ds-footer__address">
              <div class="ds-footer__contact-info grid-row grid-gap">
                <div class="grid-col-auto">
                  <a href="tel:+442079460000">&lt;(800) 555-GOVT&gt;</a>
                </div>
                <div class="grid-col-auto">
                  <a href="mailto:help@example.org">&lt;help@example.org&gt;</a>
                </div>
              </div>
            </address>
          </div>
        </div>
      </div>
    </div>
  </footer>
  <div class="ds-identifier">
    <section
      class="ds-identifier__section ds-identifier__section--masthead"
      aria-label="l: Identificador de la agencia"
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
          aria-label="Descripción de la agencia"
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
      aria-label="Enlaces importantes"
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
              >Soporte de accesibilidad</a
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
      aria-label="Información y servicios del operador del servicio"
    >
      <div class="ds-identifier__container">
        <div class="ds-identifier__directory-description">
          ¿Necesita información y servicios del servicio?
        </div>
        <a href="/example" class="ds-link"
          >Visite the service team en Español</a
        >
      </div>
    </section>
  </div>
</body>
```

## Guidance

### When to use the 404 page template

- **Page doesn’t exist.** Users might navigate to a missing page for a number of reasons:

  - They followed an incorrect link
  - The page was removed from the website
  - They entered a typo into the URL

### When to consider something else

- **Other types of errors.** Don’t use this template for form validation errors, submission errors, or if a website has been taken down for maintenance.

- **Inline errors.** Use alerts or form input errors when displaying errors that occur from interactions on a page.

### Usability guidance

- **Use concise, non-technical language.** Don’t make the error code a prominent part of the page or get into too many details about what went wrong. Be concise and don’t add unnecessary content just to fill the space.

- **Avoid funny, cutesy, or whimsical error messages.** Users might not get the joke or appreciate levity when attempting to access critical information or services. public service website content should always be authoritative and trustworthy.

- **Be apologetic.** Show empathy, and don’t blame the user. Use messaging like “We’re sorry, that page can’t be found” instead of “Whoops, you made a mistake.”

- **Let users know what they can do next.** This might be advice such as correcting typos in the URL or reporting a problem if they think they’ve reached the 404 page in error. Also, give them a way out of the “dead end” error page by directing them to the homepage, a contact page, a search page, or a chatbot/live chat.

- **Use a consistent layout.** The error page should look like your website to avoid confusion. Include the main navigation so that users can navigate directly to another part of the site.

- **Don’t include multiple search boxes.** Only include a search option on the error page if there isn’t already a search box in the site’s header or anywhere else on the page.

### Accessibility guidance

- **Include a descriptive page title.** Give the 404 page a unique, descriptive `<title>`, like “Page not found.” The page title is often the first thing screen readers announce when a page loads, so a clear title helps users immediately understand that they’ve reached an error page. See [WCAG 2.4.2: Page Titled](https://www.w3.org/WAI/WCAG21/Understanding/page-titled.html) for more information.

### Using the 404 page template

- **Track usage.** Include the 404 error code in the page `<title>` to assist with analytics. Use the Digital Analytics Program’s vpv404 substring filter to identify 404 pages and their referrers and help you track down and correct problematic links.

### Components used in this template

- [Banner](../components/banner.md)
- [Header](../components/header.md)
- Grid
- [Button group](../components/button-group.md)
- [Medium footer](../components/footer.md)
- [Identifier](../components/identifier.md)

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0584"></a>`PSDS-TEST-0584` Request an unavailable page. The server returns 404 and the visible page title, heading and main message identify the problem.
2. <a id="psds-test-0585"></a>`PSDS-TEST-0585` Reach the recovery links with keyboard and screen reader. Confirm search, home or support can continue the task and focus remains visible.
