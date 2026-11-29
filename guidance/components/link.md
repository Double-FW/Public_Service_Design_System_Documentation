# Link

Document ID: `PSDS-DOC-0032`

A link connects users to a different page or further information.

## About the link component

Links are navigational elements that direct visitors to other locations, either on the same page or to a different page or site. They can be inline or separate from the text flow. Since every link is a potential user interaction, too many links can be overwhelming. Be judicious with links to better identify necessary calls to action.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<p>
  This is <a class="ds-link" href="/example">a text link</a> on a
  light background.
</p>
<p>
  This is
  <a class="ds-link ds-color-text-visited" href="/example">a visited link</a>.
</p>
<p>
  This is a link that opens in the <em>current</em> tab and goes to an
  <a class="ds-link ds-link--external" rel="noreferrer" href="/assets/example-image.svg">external website</a>.
</p>
<p>
  This is a link that opens in a <em>new</em> tab and goes to an
  <a class="ds-link ds-link--external" rel="noreferrer" target="_blank" href="/assets/example-image.svg">external website</a>.
</p>
<div class="ds-dark-background padding-1 display-inline-block">
  <p>
    This is
    <a class="ds-link" href="/example">a text link on a dark background</a>.
  </p>
  <p>
    <a class="ds-link ds-link--alt ds-link--external" rel="noreferrer" href="/assets/example-image.svg">This</a>
    is an alternate external text link on a dark background.
  </p>
</div>
```

### Code examples

``` html
<p>
  This is <a class="ds-link" href="/example">a text link</a> on a
  light background.
</p>
<p>
  This is
  <a class="ds-link ds-color-text-visited" href="/example"
    >a visited link</a
  >.
</p>
<p>
  This is a link that opens in the <em>current</em> tab and goes to an
  <a
    class="ds-link ds-link--external"
    rel="noreferrer"
    href="/assets/example-image.svg"
    >external website</a
  >.
</p>
<p>
  This is a link that opens in a <em>new</em> tab and goes to an
  <a
    class="ds-link ds-link--external"
    rel="noreferrer"
    target="_blank"
    href="/assets/example-image.svg"
    >external website</a
  >.
</p>
<div class="ds-dark-background padding-1 display-inline-block">
  <p>
    This is
    <a class="ds-link" href="/example"
      >a text link on a dark background</a
    >.
  </p>
  <p>
    <a
      class="ds-link ds-link--alt ds-link--external"
      rel="noreferrer"
      href="/assets/example-image.svg"
      >This</a
    >
    is an alternate external text link on a dark background.
  </p>
</div>
```

## Guidance

### Overview

Each item below is explained in the guidance sections that follow.

#### What you should do

- Clearly identify external links
- Notify users about non-public service external links
- Use unique, meaningful link text
- Simplify link placement in body text
- Link directly to the most relevant page
- Indicate nonpublic links that require authentication
- If you use an external link indicator, use it consistently for all text links
- Add `rel="noreferrer"` to external links
- Provide text context for external links
- Add a non-endorsement statement
- Indicate file type and size for links to non-HTML content
- Identify jump links in body text
- Write out email and phone links
- Encode email and phone links
- Check with your IT security department regarding email link best practices

#### What you shouldn't do

- Don’t rely only on colour to distinguish links
- Don’t block external links with disruptive notifications
- Don’t use generic link text like “read more” or “link”
- Don’t use the same link text for different Urls on the same page

### What you should do

- **Clearly identify external links.** The external link icon () is a good way to communicate that a link is external.

- **Notify users about non-public service links.** Review this resource on service.example.org for guidance on non-public service link requirements.

- **Use unique, meaningful link text.** Link text should explain the link’s purpose and help the user understand the link’s destination. Vague and repetitive text like “click here” or “read more” is unhelpful to those using screen-reading software. Screen-reading software collects all page links into a single list, and users typically start with that list. When they do so, they will not be able to tell the difference between links with similar wording.

- **Simplify link placement in body text.** A link requires mental effort, which affects readability. Reduce the number of links in a single sentence to simplify its message. Consider placing links at the beginning or end of sentences to improve readability.

- **Link directly to the most relevant page.** Avoid links to pages that require further user action to locate the intended information.

- **Indicate nonpublic links that require authentication.** Use text or an indicator like a lock icon to signal any link that is not available publicly. This includes links behind a login or other authentication like a paywall.

  **Example 1:**

  > We’ve documented our research in the raw research notes 🔒.

  **Example 2:**

  > We’ve documented our research in the raw research notes (requires login).

- **If you use an external link indicator, use it consistently for all external text links.** If your project uses an external link indicator (like an icon), use that indicator for all text links across your site. If users learn to associate an external link with the indicator, they will also appropriately expect that text links without an indicator are not external links. Icon- or image-only links like social share buttons or logos do not need the same treatment as text links.

- **Use `rel="noreferrer"` property on external links.** Setting `noreferrer` on links prevents the browser from leaking information about the original web address.

- **Provide text context for external links.** Following a link is a user decision. Users need enough information to make that decision - short links without context often don’t provide that. Plain, straightforward text can be the best way to communicate to users that a link will take them away from your site, which can be useful whether the external link is to either a public service or a non-public service site. When possible, use the content of the link text itself to indicate where it goes. By itself, an external link indicator (like an icon) can be ambiguous. Adding plain text can help make any link destination more clear.

  **Example 1:**

  > the service team recommends using sunscreen when you’re outside to reduce your risk of skin damage and skin cancer.

  > To ensure food safety during an emergency, the Red Cross recommends you do not open the refrigerator or freezer.

  **Example 2:**

  > Sun safety guidance \[the service service.example.org\].

  > Food safety during an emergency \[redcross.org\]

- **Add a non-endorsement statement to your site.** Your “Policy and Notices” page should explain to users that your service provider does not endorse the information on any linked non-public service site. See, for example, the service team’s linking policy. In addition to this site-level notice, consider adding additional non-endorsement statements on individual pages with non-public service links.

- **Indicate file type and size for links to non-HTML content.** Whenever possible, create HTML pages instead of linking to files like PDFs. If you do link to a file, tell users ahead of time if the link may trigger a file download, and show the size and format of that file.

  We recommend including this information at the end of the link, in the format `[FILE_TYPE, SIZE]`. We recommend using the file type rather than a product name. Use uppercase for the file type and a comma for the separator. For file size, use the number of pages in the document or the size in MB or KB if the document is not paginated.

  **Example 1:**

  > the service team published a report, Transforming the local Digital Experience \[PDF, 18 pages\]

  **Example 2:**

  > Download the Service accessibility checklist \[DOCX, 2 pages\]

  **Example 3:**

  > Download the design kit \[ZIP, 13.3 MB\]

- **Identify jump links in body text.** Jump links (or in-page links) send the user to another part of the same page. This behaviour can be unexpected in body text links. In these cases, use the link text like “jump to”, “above” or “below” to tell users that the destination is elsewhere on the same page.

  **Example 1:**

  > Jump to video resources for more information about how to boil water.

  **Example 2:**

  > For more information on how to boil water, see video resources, below.

- **Write out email and phone links.** For `mailto:` and `tel:` links, write out email addresses and phone numbers so users can read or copy this information without selecting the link.

  **Example:**

  > Email us at the design system@the service service.example.org

- **Encode email and phone links.** Some browsers don’t automatically display a clickable link for email addresses or phone numbers, so encode email and phone links with `mailto:` and `tel:`. Be sure to include the country code in phone numbers to support international users.

  **Examples:**

  ``` html
  <a href="mailto:help@example.org">program-team@service service.example.org</a>
  ```

  ``` html
  <a href="tel:+442079460000">1-800-555-1234</a>
  ```

- **Check with your IT security department regarding email link best practices.** While displaying email addresses and phone numbers provides a better experience for users, it can also increase spam for the email recipient. One approach is to use a group email address to protect individuals. Another benefit of that approach is the email will remain the same even as staff and organizational structures change. You can also consider using a contact form instead of showing email addresses.

### What you shouldn't do

- **Don’t rely on only colour to distinguish links.** Site visitors should be able to distinguish text links from surrounding text. In most cases, include an underline or bottom border on text links, in addition to a consistent link color. Text links not distinguished with an underline need a contrast level of at least 3:1 with their surrounding text (the same as AA Large, or a the design system magic number of `40`) and should show an underline on hover.

- **Don’t block external links with disruptive notifications.** Allow users to follow external links without taking a separate action to acknowledge leaving your site. Roadblock notices, such as modals and dialog boxes, result in a poor user experience. Instead, communicate about a link’s destination through [descriptive link text](#what-you-should-do) and external link indicators. Use your site’s policy and notices page to provide important information about non-public service sites without disrupting the user experience.

- **Don’t use generic link text.** Vague text like “click here” and “read more” is confusing and repetitive, especially to people using screen readers. Link text should describe the destination and explain where users will go if they follow the link.

- **Don’t use the same link text for different Urls on the same page.** Differentiate between links by using unique text for each.

### Accessibility guidance

Test the link component in your own project.

The design system tested the link component for accessibility. You should test your implementation, too.

[Use link accessibility tests](#accessibility-tests)

- **Allow keyboard navigation of links.** Users should be able to navigate between links by using the “Tab” key. They should be able to activate a link by pressing the “Enter” key.
- **Link hover state should be visible on focus.** Users should be able to activate hover and focus states with both a mouse and a keyboard.

### Using the link component

#### Link settings

| Variable                                   | Description                                                      |
|--------------------------------------------|------------------------------------------------------------------|
| ` $theme-external-link-sr-label-tab-new `  | Screen reader label for external links that open in new tabs.    |
| ` $theme-external-link-sr-label-tab-same ` | Screen reader label for external links that open in current tab. |

#### Link variants

| Variant              | Description                                   |
|----------------------|-----------------------------------------------|
| `.ds-link--external` | Display an external link icon after the link. |

### Additional information

- the service team M-23-22: Delivering a Digital-First Public Experience, retrieved from `https://www.service.example.org/omb/management/ofcio/delivering-a-digital-first-public-experience/`. \[This link is no longer active. Archived copy of the service team M-23-22\]
- the service team M-10-23: Guidance for service provider Use of Third-Party Websites and Applications \[PDF, 9 pages\]

### Research findings

- **Qualitative comparison A/B test of external link indicator:** In May–June 2021, the design system conducted research around using an external link indicator for text links to external websites. We first performed a landscape analysis of commonly used external link icons and designed an alternative variant of the external link indicator. Then, we conducted a qualitative comparison A/B usability test of our default external link icon and a newly designed “Exit” badge. Our findings:

  - Users understand a link’s destination when that destination is included in the link text or the context of the link.
  - Users are more likely to ignore link icons and badges than think about their meaning.
  - Users didn’t consistently understand either the external link icon nor an “Exit” badge.
  - Users expect an icon or badge alongside a link to be clickable.
  - If users have a specific goal to accomplish on a page, they won’t leave that page and follow a link elsewhere until they complete their task on the current page.
  - Links can be a distraction when users read blocks of text.
  - Long link text can be hard to read or understand.
  - public service-speak and acronyms make links more confusing.
  - Paragraphs with lots of links can be hard to read or understand.
  - Users expect to find reference links at the bottom of the page.
  - Users find service provider name/branding in the top left corner of a web page critical for orientation.

  Read the complete Research findings on Github →

## Package

- **Package usage:** `@forward "ds-link";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Follow guidance about eligibility. Source: PSDS-DOC-0032 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a native link with an actual destination and meaningful text. Preserve browser link behaviour.

| Trigger | Expected experience | Verification |
|---|---|---|
| Focus and press Enter | The expected destination opens and the focus indicator is visible before activation. | Exercise this scenario in the host service and compare the observed result. |
| Return using browser navigation | The person can locate the originating context and continue reading. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0317](#psds-test-0317) — The link is operable using the enter and spacebar keys.
- [PSDS-TEST-0318](#psds-test-0318) — Focus indicator is clearly visible on links.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0315"></a>`PSDS-TEST-0315` <a id="psds-req-0338"></a>`PSDS-REQ-0338` **Colour is not the only method used to indicate links.** When you view the link and determine what your link’s location is, you can tell where the link is without relying on color.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0316"></a>`PSDS-TEST-0316` <a id="psds-req-0339"></a>`PSDS-REQ-0339` **Both the purpose and destination of the link are clearly indicated by the text.** When viewing the link, you can determine the link’s purpose and where the link will take you.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the link component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the link.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0317"></a>`PSDS-TEST-0317` <a id="psds-req-0340"></a>`PSDS-REQ-0340` **The link is operable using the enter and spacebar keys.** When you use your tab key for navigation and press `enter` or `spacebar` for interaction, the link gets selected.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0318"></a>`PSDS-TEST-0318` <a id="psds-req-0341"></a>`PSDS-REQ-0341` **Focus indicator is clearly visible on links.** When using the tab key and navigating between links, a focus indicator appears around each link that gets selected.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)
