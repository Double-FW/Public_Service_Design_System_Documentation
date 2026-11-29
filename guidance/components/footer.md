# Footer

Document ID: `PSDS-DOC-0022`

A footer serves site visitors who arrive at the bottom of a page without finding what they want.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<h3 class="site-preview-heading" id="big-footer">Big footer</h3>
<footer class="ds-footer ds-footer--big">
  <div class="grid-container ds-footer__return-to-top">
    <a href="#">Return to top</a>
  </div>
  <div class="ds-footer__primary-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <div class="tablet:grid-col-8">
          <nav class="ds-footer__nav" aria-label="Footer navigation,,">
            <div class="grid-row grid-gap-4">
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section class="ds-footer__primary-content ds-footer__primary-content--collapsible">
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link that's a bit longer than most
                        of the others&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section class="ds-footer__primary-content ds-footer__primary-content--collapsible">
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link that's pretty long&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section class="ds-footer__primary-content ds-footer__primary-content--collapsible">
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section class="ds-footer__primary-content ds-footer__primary-content--collapsible">
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
            </div>
          </nav>
        </div>
        <div class="tablet:grid-col-4">
          <div class="ds-sign-up">
            <h3 class="ds-sign-up__heading">Sign up</h3>
            <form class="ds-form">
              <label class="ds-label" for="email" id="">Your email address</label>
              <input class="ds-input" id="email" name="email" type="email" autocomplete="email">
              <button class="ds-button" type="submit">Sign up</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="ds-footer__secondary-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <div class="ds-footer__logo grid-row mobile-lg:grid-col-6 mobile-lg:grid-gap-2">
          <div class="mobile-lg:grid-col-auto">
            <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="">
          </div>
          <div class="mobile-lg:grid-col-auto">
            <p class="ds-footer__logo-heading">&lt;Name of service provider&gt;</p>
          </div>
        </div>
        <div class="ds-footer__contact-links mobile-lg:grid-col-6">
          <div class="ds-footer__social-links grid-row grid-gap-1">
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Social channel one"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Social channel two"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Youtube"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Photo channel"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="RSS"></a>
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
<h3 class="site-preview-heading" id="medium-footer">Medium footer</h3>
<footer class="ds-footer">
  <div class="grid-container ds-footer__return-to-top">
    <a href="#">Return to top</a>
  </div>
  <div class="ds-footer__primary-section">
    <nav class="ds-footer__nav" aria-label="Footer navigation">
      <ul class="grid-row grid-gap">
        <li class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content">
          <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
        </li>
        <li class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content">
          <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
        </li>
        <li class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content">
          <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
        </li>
        <li class="mobile-lg:grid-col-4 desktop:grid-col-auto ds-footer__primary-content">
          <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
        </li>
      </ul>
    </nav>
  </div>
  <div class="ds-footer__secondary-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <div class="ds-footer__logo grid-row mobile-lg:grid-col-6 mobile-lg:grid-gap-2">
          <div class="mobile-lg:grid-col-auto">
            <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="">
          </div>
          <div class="mobile-lg:grid-col-auto">
            <p class="ds-footer__logo-heading">&lt;Name of service provider&gt;</p>
          </div>
        </div>
        <div class="ds-footer__contact-links mobile-lg:grid-col-6">
          <div class="ds-footer__social-links grid-row grid-gap-1">
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Social channel one"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Social channel two"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Youtube"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="Photo channel"></a>
            </div>
            <div class="grid-col-auto">
              <a class="ds-social-link" href="/example"><img class="ds-social-link__icon" src="/assets/example-image.svg" alt="RSS"></a>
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
<h3 class="site-preview-heading" id="slim-footer">Slim footer</h3>
<footer class="ds-footer ds-footer--slim">
  <div class="grid-container ds-footer__return-to-top">
    <a href="#">Return to top</a>
  </div>
  <div class="ds-footer__primary-section">
    <div class="ds-footer__primary-container grid-row">
      <div class="mobile-lg:grid-col-8">
        <nav class="ds-footer__nav" aria-label="Footer navigation,">
          <ul class="grid-row grid-gap">
            <li class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content">
              <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
            </li>
            <li class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content">
              <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
            </li>
            <li class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content">
              <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
            </li>
            <li class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content">
              <a class="ds-footer__primary-link" href="/example">&lt;Primary link&gt;</a>
            </li>
          </ul>
        </nav>
      </div>
      <div class="mobile-lg:grid-col-4">
        <address class="ds-footer__address">
          <div class="grid-row grid-gap">
            <div class="grid-col-auto mobile-lg:grid-col-12 desktop:grid-col-auto">
              <div class="ds-footer__contact-info">
                <a href="tel:+442079460000">&lt;(800) 555-GOVT&gt;</a>
              </div>
            </div>
            <div class="grid-col-auto mobile-lg:grid-col-12 desktop:grid-col-auto">
              <div class="ds-footer__contact-info">
                <a href="mailto:help@example.org">&lt;help@example.org&gt;</a>
              </div>
            </div>
          </div>
        </address>
      </div>
    </div>
  </div>
  <div class="ds-footer__secondary-section">
    <div class="grid-container">
      <div class="ds-footer__logo grid-row grid-gap-2">
        <div class="grid-col-auto">
          <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="">
        </div>
        <div class="grid-col-auto">
          <p class="ds-footer__logo-heading">&lt;service provider Contact Centre&gt;</p>
        </div>
      </div>
    </div>
  </div>
</footer>
```

### Code examples

``` html
<h3 class="site-preview-heading" id="big-footer">Big footer</h3>

<footer class="ds-footer ds-footer--big">
  <div class="grid-container ds-footer__return-to-top">
    <a href="#">Return to top</a>
  </div>
  <div class="ds-footer__primary-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <div class="tablet:grid-col-8">
          <nav class="ds-footer__nav" aria-label="Footer navigation,,">
            <div class="grid-row grid-gap-4">
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section
                  class="ds-footer__primary-content ds-footer__primary-content--collapsible"
                >
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example"
                        >&lt;Secondary link that&#039;s a bit longer than most
                        of the others&gt;</a
                      >
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section
                  class="ds-footer__primary-content ds-footer__primary-content--collapsible"
                >
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example"
                        >&lt;Secondary link that&#039;s pretty long&gt;</a
                      >
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section
                  class="ds-footer__primary-content ds-footer__primary-content--collapsible"
                >
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="mobile-lg:grid-col-6 desktop:grid-col-3">
                <section
                  class="ds-footer__primary-content ds-footer__primary-content--collapsible"
                >
                  <h4 class="ds-footer__primary-link">&lt;Topic&gt;</h4>
                  <ul class="ds-list ds-list--unstyled">
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                    <li class="ds-footer__secondary-link">
                      <a href="/example">&lt;Secondary link&gt;</a>
                    </li>
                  </ul>
                </section>
              </div>
            </div>
          </nav>
        </div>
        <div class="tablet:grid-col-4">
          <div class="ds-sign-up">
            <h3 class="ds-sign-up__heading">Sign up</h3>
            <form class="ds-form">
              <label class="ds-label" for="email" id=""
                >Your email address</label
              >
              <input
                class="ds-input"
                id="email"
                name="email"
                type="email"
                autocomplete="email"
              />
              <button class="ds-button" type="submit">Sign up</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="ds-footer__secondary-section">
    <div class="grid-container">
      <div class="grid-row grid-gap">
        <div
          class="ds-footer__logo grid-row mobile-lg:grid-col-6 mobile-lg:grid-gap-2"
        >
          <div class="mobile-lg:grid-col-auto">
            <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="" />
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

<h3 class="site-preview-heading" id="medium-footer">Medium footer</h3>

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
            <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="" />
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

<h3 class="site-preview-heading" id="slim-footer">Slim footer</h3>

<footer class="ds-footer ds-footer--slim">
  <div class="grid-container ds-footer__return-to-top">
    <a href="#">Return to top</a>
  </div>
  <div class="ds-footer__primary-section">
    <div class="ds-footer__primary-container grid-row">
      <div class="mobile-lg:grid-col-8">
        <nav class="ds-footer__nav" aria-label="Footer navigation,">
          <ul class="grid-row grid-gap">
            <li
              class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content"
            >
              <a class="ds-footer__primary-link" href="/example"
                >&lt;Primary link&gt;</a
              >
            </li>
            <li
              class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content"
            >
              <a class="ds-footer__primary-link" href="/example"
                >&lt;Primary link&gt;</a
              >
            </li>
            <li
              class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content"
            >
              <a class="ds-footer__primary-link" href="/example"
                >&lt;Primary link&gt;</a
              >
            </li>
            <li
              class="mobile-lg:grid-col-6 desktop:grid-col-auto ds-footer__primary-content"
            >
              <a class="ds-footer__primary-link" href="/example"
                >&lt;Primary link&gt;</a
              >
            </li>
          </ul>
        </nav>
      </div>
      <div class="mobile-lg:grid-col-4">
        <address class="ds-footer__address">
          <div class="grid-row grid-gap">
            <div
              class="grid-col-auto mobile-lg:grid-col-12 desktop:grid-col-auto"
            >
              <div class="ds-footer__contact-info">
                <a href="tel:+442079460000">&lt;(800) 555-GOVT&gt;</a>
              </div>
            </div>
            <div
              class="grid-col-auto mobile-lg:grid-col-12 desktop:grid-col-auto"
            >
              <div class="ds-footer__contact-info">
                <a href="mailto:help@example.org">&lt;help@example.org&gt;</a>
              </div>
            </div>
          </div>
        </address>
      </div>
    </div>
  </div>
  <div class="ds-footer__secondary-section">
    <div class="grid-container">
      <div class="ds-footer__logo grid-row grid-gap-2">
        <div class="grid-col-auto">
          <img class="ds-footer__logo-img" src="/assets/service-mark.svg" alt="" />
        </div>
        <div class="grid-col-auto">
          <p class="ds-footer__logo-heading">&lt;service provider Contact Centre&gt;</p>
        </div>
      </div>
    </div>
  </div>
</footer>
```

## Guidance

### When to use the footer component

- **Big footer:** Use the big footer when you want to replicate your site’s navigation scheme in the footer and offer newsletter signups.
- **Medium footer:** Use the medium footer when you want to offer only a few footer links (for disclaimers, terms of service, etc.), social media icons, and contact information.
- **Slim footer:** Use the slim footer when you only want to offer a few footer links and nothing else.

### When to consider something else

- **Medium and slim footers:** Use the big footer when your footer has more than five links.

### Usability guidance

- **Curate your footer.** Footer links should point to popular content that might answer a visitor’s remaining questions. Links to disclaimers and legal content sometimes need to be in the footer, but try to minimise “disclaimer bloat” wherever possible.
- **The footer doesn’t need to mirror the header.** Link grouping in the footer does not have to mirror link grouping in top level header navigation (especially if the navigation offers many more links than the footer can).
- **Include newsletter signup.** Include the newsletter signup if one of your website’s goals is getting visitors to sign up for a newsletter.
- **Avoid stale social media accounts.** Link only to social media your service provider updates frequently or uses to communicate with customers.
- **Limit contact information to email and phone.** Important contact information should be limited to general email or phone numbers, which should be clickable links to dial from a mobile phone. Physical addresses should live on contact pages users can navigate to from the accordion links.

### Accessibility guidance

Test the footer component in your own project.

The design system tested the footer component for accessibility. You should test your implementation, too.

[Use footer accessibility tests](#accessibility-tests)

- **Use tab focus.** Code the navigation so that pressing the tab key moves focus from link to link in the navigation, even when the navigation has collapsed into an accordion.
- **Use accessible accordions.** On small screens: when collapsed into an accordion, the navigation should also meet the accessibility requirements outlined in the “Accordion” section.

### Using the footer component

#### Footer settings

| Variable                      | Description                        |
|-------------------------------|------------------------------------|
| ` $theme-footer-font-family ` | Font family of the footer.         |
| ` $theme-footer-max-width `   | Maximum width of footer container. |

#### Footer variants

| Variant            | Description                                                 |
|--------------------|-------------------------------------------------------------|
| `.ds-footer--big`  | A multi-column footer that expands and collapses on mobile. |
| `.ds-footer--slim` | A compact version of the footer.                            |

## Package

- **Package usage:** `@forward "ds-footer";`
- **Dependencies:** `service-design-system-fonts`, `ds-layout-grid`, `ds-input`, `ds-form`, `ds-label`, `ds-list`, `ds-button`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Find help at the end of the page. Source: PSDS-DOC-0022 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use the page footer landmark with named link groups. In a collapsible footer, use labelled disclosure buttons.

| Trigger | Expected experience | Verification |
|---|---|---|
| Navigate to the footer | Contact and support links have meaningful names in reading order. | Exercise this scenario in the host service and compare the observed result. |
| Expand a collapsed group | Expose the group links in place, update expanded state and keep focus on the opener. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0209](#psds-test-0209) — Screen reader focus follows logical content order.
- [PSDS-TEST-0210](#psds-test-0210) — In the big footer variant, the screen reader announces the button role.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0196"></a>`PSDS-TEST-0196` <a id="psds-req-0222"></a>`PSDS-REQ-0222` **In the big footer variant, the email input field announces its purpose.** When you navigate to the email address input field in the big footer variant, you hear that the input expects the user’s email address. Additionally, the input field has the `autocomplete="email"` attribute.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0197"></a>`PSDS-TEST-0197` <a id="psds-req-0223"></a>`PSDS-REQ-0223` **Footer font meets colour contrast requirements.** When you use a colour contrast checker to view the footer, contrast between the font colour and background colour is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0198"></a>`PSDS-TEST-0198` <a id="psds-req-0224"></a>`PSDS-REQ-0224` **Footer icons meet colour contrast requirements.** When you use a colour contrast checker to view the footer, contrast between the icons and adjacent colours is at least 3:1.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0199"></a>`PSDS-TEST-0199` <a id="psds-req-0225"></a>`PSDS-REQ-0225` **Links provide direct location description.** You can read the text of any link in the footer to understand where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)

- <a id="psds-test-0200"></a>`PSDS-TEST-0200` <a id="psds-req-0226"></a>`PSDS-REQ-0226` **Form field instructions are visible in the big footer variant.** When viewing a form field in the big footer, instructions for entering text are visible.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the footer component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0201"></a>`PSDS-TEST-0201` <a id="psds-req-0227"></a>`PSDS-REQ-0227` **Footer remains visible and functional when screen is magnified.** When you zoom in to 200%, you can still see footer text and it doesn’t overlap with or get cut off by any other content.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0202"></a>`PSDS-TEST-0202` <a id="psds-req-0228"></a>`PSDS-REQ-0228` **Footer elements are visible and functional when screen is magnified.** When you zoom in to 400%, footer links and elements are stacked and visible. No left-to-right scrolling is required.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the footer component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the footer.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0203"></a>`PSDS-TEST-0203` <a id="psds-req-0229"></a>`PSDS-REQ-0229` **Keyboard navigates through all elements in the footer.** When you navigate through the footer with a keyboard, you can interact with every element inside the footer.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0204"></a>`PSDS-TEST-0204` <a id="psds-req-0230"></a>`PSDS-REQ-0230` **Footer does not trap keyboard focus.** When you navigate with a keyboard, you can easily move into and out of the footer.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0205"></a>`PSDS-TEST-0205` <a id="psds-req-0231"></a>`PSDS-REQ-0231` **Focus indicator is clearly visible.** When you use a keyboard to focus on footer elements, there will be a visible outline or other clear indication of focus.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the footer component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0206"></a>`PSDS-TEST-0206` <a id="psds-req-0232"></a>`PSDS-REQ-0232` **Screen reader announces image alt text.** When you navigate through the footer using a screen reader, you hear descriptions for the logos and other meaningful images.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0207"></a>`PSDS-TEST-0207` <a id="psds-req-0233"></a>`PSDS-REQ-0233` **Screen reader announces footer navigation and region.** When using a screen reader to navigate the footer, you hear “footer navigation” when focusing on the link list and “footer” when focusing on the outer region of the component.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0208"></a>`PSDS-TEST-0208` <a id="psds-req-0234"></a>`PSDS-REQ-0234` **In the big footer variant, screen reader announces cue to enter email.** When using a screen reader to access the sign up form field in the big footer, you hear a prompt to enter your email address.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0209"></a>`PSDS-TEST-0209` <a id="psds-req-0235"></a>`PSDS-REQ-0235` **Screen reader focus follows logical content order.** When you navigate through the footer with a screen reader, you hear the content announced in the same order that it appears on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0210"></a>`PSDS-TEST-0210` <a id="psds-req-0236"></a>`PSDS-REQ-0236` **In the big footer variant, the screen reader announces the button role.** When using a screen reader in the footer to access a sign up form, the button label announces as “button”.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
