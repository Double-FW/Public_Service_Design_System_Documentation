# Typography

Document ID: `PSDS-DOC-0053`

Public-service websites need clear headings, readable body text and controls with legible labels. Use Verdana by default or a service-tested brand family for headings, body text and interface labels, with the fallback and token settings in [Font size and family](../utilities/font-size-and-family.md#choose-the-family-and-fallback). Check readability with the intended audience, content and language.

## Typesetting with the design system

Typesetting controls the readability of a text with the size, style, and spacing of its type. It’s a function of microtypography (how text is styled within a text block) and macrotypography (how content elements are arranged on the page). The more readable a text is the more easily users can understand its content. Text with poor readability turns off readers and can make it challenging for them to stay focused.

The design system controls typesetting values with a token system. You can learn more about typesetting tokens in the Typesetting tokens section and the [Utilities](../utilities.md) section.

the service team also provides good guidance around typesetting.

### Font size

- **Use a comfortable reading size for body text.** For most text, including body copy, use at least an effective size of 16px (font-size 5). Smaller and larger text can be used sparingly for special purposes (like headings, captions, photo credits, footnotes, data tables, or specialised UI elements).
- **Font size tokens.** The following two points are basic guidelines for selecting font size tokens:
  - Use tokens between font-size 5 and font-size 8 for most running text.
  - Use tokens smaller than font-size 5 more sparingly — for shorter companion text like captions, footnotes, photo credits, or specialised UI elements.

### Text alignment

While right-aligned, centred, and justified text have their place, most websites benefit from a consistent use of left-aligned text. Justified text, common in print, does not yet display well enough in a web browser to be considered a best practice.

- **Set type flush left.** Type set flush left provides the eye a constant starting point for each line, making text easier to read.
- **Alignment tokens:** none.

### Measure (line length)

Controlling the length of lines of text (also known as *measure*) helps readers’ attention flow easily from one line to the next, making reading more natural and comfortable.

- **Most lines of text should be 45–90 characters.** The current standard range for readable line length is 45 (measure 1) to 90 characters per line (measure 5). A good target for long texts is 66 characters (measure 2).
- **Text with greater line height can have a longer measure.** Since one of the functions of measure is to help readers move from one line of text to another more naturally, the effects of a long measure can be lessened by increasing the space between lines. Thus, text with more space between lines can have somewhat longer line length.
- **Short passages can have measure outside the ideal range.** In contexts when users will be reading short passages of text (such as footnotes or alerts), you can safely set somewhat longer or shorter lines than usual.
- **Large text can have a shorter measure.** Since larger text takes up more screen real estate, it may make sense to assign it a relatively small measure.
- **Measure tokens.** The following three points are basic guidelines for selecting measure tokens:
  - Tokens between measure 2 and measure 5 are appropriate for most long-running text.
  - The measure 6 token can be appropriate for shorter blocks of text, like captions of fewer than three lines, or for text that isn’t meant for longform reading.
  - The measure 1 token can be appropriate for helper text (no longer than a paragraph or two) or for larger text (like a subheading or intro text).

### Line height

Line height controls the vertical rhythm and density of a block of text. It is written as a unitless multiplier of the text’s font size — for instance, a line height of 1.5 on 16px text results in a line height of 24px.

- **Longer texts require more line height.** Headings and other content elements no longer than a line or two can have a line height between 1 (line-height 1) and 1.35 (line-height 3). Longer texts should have a line height of at least 1.5 (line-height 4).
- **Longer lines usually require more line height.** Distinguishing between lines of text can be difficult when the eye has to travel from the end of one long line to the beginning of the next. Using more line height makes it easier for readers to distinguish individual lines. Though, somewhat counterintuitively, long lines of text can benefit from slightly less line height than usual, as too much line height can make each individual line appear too prominent.
- **Readable text has a medium density.** Strive for text that appears neither very dense nor loose. The reader typically shouldn’t notice the space between lines of text.
- **Line height tokens.** The following six points are basic guidelines for selecting line height tokens:
  - The line-height 1 token is a good option for most buttons and other short UI elements. (This option is often best for clear vertical alignment.)
  - The line-height 2 token is a good option for most headings and introductory text no longer than 1-2 sentences.
  - The line-height 3 token is a good option for short text (under a paragraph), captions, and long lines.
  - The line-height 4 token is a good option when your chunks of running text are a paragraph or two long, especially when using a short measure (like measure 1 or measure 2.
  - The line-height 5 token is a good option for most reading text, especially text meant for extended reading.
  - The line-height 6 token is a good option for shorter text (around 1-2 paragraphs) meant to be distinguished from other page text, like pullquotes.

### Whitespace

The space around your content elements affects the relationship between these elements. Use less whitespace to group elements and more whitespace to distinguish them from each other.

- **Don’t indent paragraphs, use whitespace before.** While most longform print design uses indented lines to distinguish paragraphs, it’s more conventional on the web to use unindented paragraphs separated by whitespace.
- **Use at least 1em of whitespace between paragraphs.** To properly separate paragraphs from one another, use the equivalent of one blank line of whitespace between them. Using more than 1.5em disturbs the flow of the text, and using less than 0.5em doesn’t provide enough separation.
- **Use at least 0.5em of whitespace between list items.** List items should also be separated by whitespace, but they need less space than paragraphs because the list item indicator also helps distinguish adjacent items.
- **Headings should be closer to the text they introduce than the text that preceeds them.** It’s important that headings are more visually connected to the text for which they’re the heading than the text of the previous section to reduce ambiguity and cognitive dissonance. Use at least 1.5 times the amount of whitespace above the heading as below it.
- **Text should have sufficient margin on the left and right**. Running text requires right and left margin proportional to the width of the viewport. Use at least 1 unit of margin between the text and the edge of the viewport at mobile widths and at least 2 units on a tablet. Desktop widths can require as much as 4-5 units of minimum horizontal margin between the body of the text and any adjacent elements.

### Font style

The style of a typeface affects its readability. In general, serif typefaces are more appropriate for long blocks of text and sans serif typefaces are more appropriate for Uis — but this norm is not a hard-and-fast rule. The conventions of the web are more forgiving of longer, sans serifed texts and serif Uis are not out of the question for sites of a certain tone.

- **Serif faces can be a good choice for long texts.** Serif typefaces tend to be designed for readability. While they are most useful for true extended longform reading like novels, nonfiction, and essays, any site that requires long stretches of continuous reading could benefit from using a serif body typeface.
- **Neutral faces can be a good choice for interfaces.** Uis are the practical expression of a site’s organisation and functionality. A straightforward and neutral typeface can help the user focus on using the interface as a tool.
- **Avoid long sections of italic or bold text.** Both italic and bold text can degrade readability. Both are best used for limited sections of contrast. Consider replacing long sections of bold or italic text with a callout box, a section header, or some other technique that avoids extended stretches of styled text.
- **Avoid long sections of uppercase text.** Uppercase text has a serious negative effect on readability. Unless mandated by law, consider other type treatments for any uppercase text longer than just a few words.

### Letterspacing

Letterspacing is the spacing between individual letterforms in a block of text. Typically, letterspacing is defined by the type designer and shouldn’t be modified. Certain situations, however, can call for letterspacing adjustments.

- **Very small text can use looser letterspacing.** At very small type sizes, extra letterspacing improves readability. Consider using letterspacing 1 when using font size micro or font size 1.
- **Very large text can use tighter letterspacing.** Tighter letterspacing can improve large headings. Headings of font-size 9+ could use letterspacing -1. Headings of font-size 12+ could use letterspacing -2. Headings of font-size 17+ could use letterspacing -3.
- **Text set in uppercase or small caps should use looser letterspacing.** Uppercase text and small caps can appear too tight with normal letterspacing. Consider using letterspacing 1 with uppercase buttons and letterspacing 2-3 with longer stretches of uppercase or small cap text (like acronyms or section intros).

## Design and governance extensions

- Check character distinction, script coverage, fallback metrics, line length and user overrides before setting tokens. Test with service content at the smallest and largest supported sizes. [Accessible typography for UX and brand systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems)

## Component semantics contract

Version 1.0 for web services. **Task:** Read service content at a comfortable size. Source: PSDS-DOC-0053 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use semantic headings and labels independently of their visual styling. Apply the service type settings and support user overrides.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read by heading or enlarge text | Heading structure remains meaningful. Labels and content remain visible at the enlarged size. | Exercise this scenario in the host service and compare the observed result. |
| Override spacing or font | Text reflows without clipping and the reading order and controls remain usable. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0513](#psds-test-0513) — Headings are present, appropriate, and follow logical order.
- [PSDS-TEST-0514](#psds-test-0514) — Text can be resized without loss of information.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0512"></a>`PSDS-TEST-0512` <a id="psds-req-0533"></a>`PSDS-REQ-0533` **Text meets colour contrast requirements.** When you view text on a page and use ANDI or a colour contrast analyzer to look at the hex colours, the font colour meets WCAG colour contrast of at least 4.5:1. Large text has a colour contrast ratio of at least 3:1.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0513"></a>`PSDS-TEST-0513` <a id="psds-req-0534"></a>`PSDS-REQ-0534` **Headings are present, appropriate, and follow logical order.** When you view text on a page, headings summarise the content under them and have unique styles. `h1`-`h6` levels are nested in a logical order (e.g., levels don’t get skipped).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the typography component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0514"></a>`PSDS-TEST-0514` <a id="psds-req-0535"></a>`PSDS-REQ-0535` **Text can be resized without loss of information.** When you zoom to 200%, the text format stays consistent, and words don’t get obscured.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
