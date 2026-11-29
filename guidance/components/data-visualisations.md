# Data visualisations

Document ID: `PSDS-DOC-0018`

Data visualisations help communicate patterns and relationships in a data set.

## General guidance

Usability and accessibility are complementary goals for data visualisations.

### Simplicity

- **Prefer common visualisation types.** Use data visualisations types that your target audience understands. When the level of the audience's data literacy is unknown, stick to well-used types (like line and bar charts) for explanatory visualisations.
- **Don't try to do too much.** Limit the 'big idea' expressed in a visualisation to a central theme. Use no more than two or three concepts to reduce the cognitive load placed on the audience.
- **Use colour with care.** Simplify colour selection and don't reuse colours for different variables or within a particular variable. If you are finding this difficult, it may indicate too many concepts are present for a single visualisation. When selecting colours, be sure to meet contrast requirements.

### Lossless representation

- **Avoid embedded information.** Avoid embedding information as part of an image. Provide a textual representation of axis values and labels, and provide the ability to get a tabular representation of the underlying data.
- **Reduce interaction.** Even simple interactions have a usability cost. Your audience shouldn't be required to interact with a visualisation to understand its message. Presuming the ability to use a mouse to hover over page elements eliminates portions of the audience from the full experience.

### Clarity of intent

- **Provide context-sensitive explanations.** Data visualisation authors should consider the audience's experience when providing the background for the information they're sharing. Provide explanations or summaries that make sense to the target audience not just the author.
- **Get to the point.** If the visualisation is intended to explain a specific point, don't leave the audience guessing as to the conclusion they're meant to draw.
- **Clearly state the author's intended message as text.** This avoids unintended ambiguity and helps the audience understand the visualisation's intention.

### Accessibility

- Solve for individual impacted groups, and be specific in your solutions.
- **Provide equivalent access.**
  - Semantic headings and descriptions that provide the author's stated intent support assistive technologies and deliver a clear message to across audiences.
  - Screen readers might have difficulty reading content within an SVG. Provide a screen-reader accessible data table of the information represented in your visualisation using the class `ds-sr-only`. When providing accessible equivalent, you can hide the visualisation using the attribute `aria-hidden="true"`. The information in both of the example charts on this page is made accessible to screen readers with a visually-hidden table. **Note:** This is not always a sufficient alternative for complex data sets.
- **Provide equivalent facilitation.**
  - Access to the underlying data provides an alternative affordance for consuming the same information, but a data table does not provide an equivalent narrative to a visualisation.
  - Increase accessibility by providing additional information that the visualisation communicates (like trends or a statistical summary) in plain text, using a screen reader–only class like `.ds-sr-only`.
- **Focus on manual testing.** Become familiar with testing tools and browser plugins. But only manual testing can check context and intent. The use of automated or mechanical checks can verify the presence of tags, not the proper content.
- **Choose an accessible charting tool.** There are many charting tools available, but not many adequately support accessibility. When using a 3rd-party tool, look for features such as:
  - Support for accessible patterns and colours
  - Sonification as a audio tool for visual impairment and analysis  \[perkinselearning.org\]
  - Announcement handling

## Line charts

Line charts are ideal for depicting trends in data over time using a continuous line.

### Guidance

In addition to the general guidance above, the following line chart guidance applies:

- Choose a scale that makes the pattern interpretable. Clearly label the range and explain any non-zero origin. Use a zero baseline when bar length encodes magnitude.
- If high contrast colour selection is not an option, the usage of discrete dash or datapoint styles distinguishes lines without relying upon color.

### Example line chart

#### Interest in two service topics over seven days

In this synthetic series, interest in Topic A exceeded interest in Topic B on every day. The index uses the maximum observed value as 100. A value of 50 is half that maximum.

|                       | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | Day 6 | Day 7 |
|-----------------------|---------|---------|---------|---------|---------|---------|---------|
| Topic A | 47      | 87      | 91      | 86      | 100     | 78      | 39      |
| Topic B    | 30      | 50      | 46      | 42      | 46      | 39      | 22      |

### What we did in our line chart example

- **There is a clear summary.** Users may not understand some narrative objectives from a graphic alone. The visualisation also explains what the chart intends to communicate in plain language.
- **The lines are visually distinct from each other.** One is a solid colour, and the other uses both a dash pattern and a colour contrast between the line and the indicators. The indicators can also be triangles, squares, or other simple shapes. Typically, multiple indicator shapes and textures are most useful when comparing more than three data sets.
- **The graphic is hidden from screen readers.** Because the data set is fairly simple, non-visual users will be able to read the same data in the form of data table that's hidden from visual users but accessible to screen readers. If the data were more complex, we might consider using a 3rd party charting tool with support for accessibility as described above.

## Bar charts

Bar charts are ideal for displaying categorical data.

### Guidance

In addition to the general guidance above, the following bar chart guidance applies:

- When displaying multi-variant data:
  - It is important to use discrete, high contrast colours or textured fill. This accommodation differentiates variables for audiences with visual impairments like colour blindness or low vision.
  - The use of stacked bar charts for multi-variant data can be used if it is important to communicate the sum of the data set.

### Example bar chart

#### Visits to five service locations

This synthetic comparison ranks five sites. Site A received more than twice as many visits as Site B.

| Park                               | Visits (in millions) |
|------------------------------------|----------------------|
| Site A                              | 12.5                 |
| Site B                              | 5.87                 |
| Site C                              | 4.7                  |
| Site D                              | 4.5                  |
| Site E                              | 4.5                  |

### What we did in our bar chart example

- **There is a clear summary.** Users may not understand some narrative objectives from a graphic alone. The visualisation also explains what the chart intends to communicate in plain language.
- **Used a single colour for the bars.** The bars are the same colour because the data is categorically the same (visits) for each national park.
- **The graphic is hidden from screen readers.** Because the data set is fairly simple, non-visual users will be able to read the same data in the form of data table that's hidden from visual users but accessible to screen readers. If the data were more complex, we might consider using a 3rd party charting tool with support for accessibility as described above.

## Reference implementation

Use this structure for the line or bar view. Render the graphic and the visible table from the same data. A chart with selectable series or values needs equivalent keyboard operation and access to the same information.

~~~html
<figure aria-labelledby="visits-title">
  <figcaption id="visits-title">Visits to service locations</figcaption>
  <p>Site A received more than twice as many visits as Site B.</p>
  <svg aria-hidden="true" viewBox="0 0 200 80">
    <rect x="0" y="10" width="125" height="20" fill="#245075"></rect>
    <rect x="0" y="45" width="59" height="20" fill="#245075"></rect>
    <text x="133" y="25">A</text><text x="65" y="60">B</text>
  </svg>
  <table>
    <caption>Visits in millions</caption>
    <thead><tr><th scope="col">Site</th><th scope="col">Visits</th></tr></thead>
    <tbody>
      <tr><th scope="row">Site A</th><td>12.5</td></tr>
      <tr><th scope="row">Site B</th><td>5.87</td></tr>
    </tbody>
  </table>
</figure>
~~~

## Design and governance extensions

- Determine the visual insight, then provide equivalent summaries, values and interactions. Validate that all representations use the same data and filter state. [Accessible charts, graphs and maps](https://github.com/Double-FW/Accessible_Charts_Graphs_and_Maps)

### Line chart with an equivalent data table

~~~html
<figure aria-labelledby="requests-title">
  <figcaption id="requests-title">Requests received by period</figcaption>
  <p>Requests rose from 20 to 35, then fell to 30.</p>
  <svg aria-hidden="true" viewBox="0 0 220 110">
    <polyline points="40,60 110,30 180,40" fill="none"
              stroke="currentColor" stroke-width="3"></polyline>
    <text x="36" y="83">1</text><text x="106" y="83">2</text>
    <text x="176" y="83">3</text>
  </svg>
  <table>
    <caption>Request totals by period</caption>
    <thead><tr><th scope="col">Period</th><th scope="col">Requests</th></tr></thead>
    <tbody>
      <tr><th scope="row">1</th><td>20</td></tr>
      <tr><th scope="row">2</th><td>35</td></tr>
      <tr><th scope="row">3</th><td>30</td></tr>
    </tbody>
  </table>
</figure>
~~~

## Component semantics contract

Version 1.0 for web services. **Task:** Compare service waiting times. Source: PSDS-DOC-0018 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Name the chart and provide its takeaway and underlying values in accessible text or a table. Label series independently of colour.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read without the graphic | The same periods, units and comparisons are available in the alternative representation. | Exercise this scenario in the host service and compare the observed result. |
| Change a filter | Update the chart, summary and values together. The selected period and resulting comparison remain clear. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0147](#psds-test-0147) — Use greyscale and forced colours. Lines or groups remain distinguishable by labels, shape, pattern or line style.
- [PSDS-TEST-0148](#psds-test-0148) — Change a filter and compare chart, summary and table. All representations show the same selection and values.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0145"></a>`PSDS-TEST-0145` Use keyboard and touch alone to find the same values, trends and filters as a mouse user. No essential value requires hover.
2. <a id="psds-test-0146"></a>`PSDS-TEST-0146` With a screen reader, find the chart title, summary, series, units and data table. Header associations and reading order make the figures interpretable.
3. <a id="psds-test-0147"></a>`PSDS-TEST-0147` Use greyscale and forced colours. Lines or groups remain distinguishable by labels, shape, pattern or line style.
4. <a id="psds-test-0148"></a>`PSDS-TEST-0148` Change a filter and compare chart, summary and table. All representations show the same selection and values.
