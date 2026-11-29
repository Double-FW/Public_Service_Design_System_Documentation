# Table

Document ID: `PSDS-DOC-0048`

A table shows information in columns and rows.

Tables help logically organise information and group like things together, and they make it easier to understand complex content, as explained on service.example.org. They’re especially useful for showing long lists of sequential or structured content. Users read tables one row or column at a time, making it easy to digest and compare information.

Tables also help users find specific information within a large data set. For example, if someone is looking for how much their tax is based on their income for a particular year, it’s much easier to find the intersection of that year and income range than to scan or read an entire paragraph of text.

## Standard table

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<table class="ds-table">
  <caption>
    Bordered table
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

### Code examples

``` html
<table class="ds-table">
  <caption>
    Bordered table
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

## Striped table

A striped table can improve readability by visually grouping row content with alternating background colors.

### Reference implementation

``` html
<table class="ds-table ds-table--striped">
  <caption>
    Bordered table with horizontal stripes
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

### Code examples

``` html
<table class="ds-table ds-table--striped">
  <caption>
    Bordered table with horizontal stripes
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

## Borderless table

A borderless table can be useful when you want the information to feel more a part of the text it accompanies and extends.

### Reference implementation

``` html
<table class="ds-table ds-table--borderless">
  <caption>
    Borderless table: A borderless table can be useful when you want the
    information to feel more a part of the text it accompanies and extends.
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

### Code examples

``` html
<table class="ds-table ds-table--borderless">
  <caption>
    Borderless table: A borderless table can be useful when you want the
    information to feel more a part of the text it accompanies and extends.
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

## Scrollable table

A scrollable table is ideal for dense data.

### Reference implementation

``` html
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table">
    <caption>
      Scrollable table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--striped">
    <caption>
      Scrollable table with horizontal stripes
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--compact">
    <caption>
      Compact scrollable table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--compact ds-table--striped">
    <caption>
      Compact scrollable table with horizontal stripes
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>
```

### Code examples

``` html
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table">
    <caption>
      Scrollable table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--striped">
    <caption>
      Scrollable table with horizontal stripes
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--compact">
    <caption>
      Compact scrollable table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--compact ds-table--striped">
    <caption>
      Compact scrollable table with horizontal stripes
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Service introduction</th>
        <td>
          Overview of the service and who can use it.
        </td>
        <td>2001</td>
      </tr>
      <tr>
        <th scope="row">Participation guide</th>
        <td>
          Guide to taking part and getting support.
        </td>
        <td>2002</td>
      </tr>
      <tr>
        <th scope="row">Feedback summary</th>
        <td>
          Summary of feedback and agreed improvements.
      </td>
        <td>2003</td>
      </tr>
      <tr>
        <th scope="row">Emancipation Proclamation</th>
        <td>
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td>1863</td>
      </tr>
    </tbody>
  </table>
</div>
```

## Responsive stacked table

A responsive stacked table collapses at narrow widths for better readability on small screens.

### Reference implementation

``` html
<div class="table-example-container">
    <div class="width-mobile">
  <table class="ds-table ds-table--stacked">
    <caption>
      Bordered table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked ds-table--borderless">
    <caption>
      Stacked borderless table (when on a
      <span class="text-no-wrap">mobile-width</span>
      screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked-header">
    <caption>
      Stacked bordered table with headers (when on a mobile-width screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked-header ds-table--borderless">
    <caption>
      Stacked borderless table with headers (when on a mobile-width screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>
</div>
```

### Code examples

``` html
<div class="table-example-container">
    <div class="width-mobile">
  <table class="ds-table ds-table--stacked">
    <caption>
      Bordered table
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked ds-table--borderless">
    <caption>
      Stacked borderless table (when on a
      <span class="text-no-wrap">mobile-width</span>
      screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked-header">
    <caption>
      Stacked bordered table with headers (when on a mobile-width screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>

    <div class="width-mobile">
  <table class="ds-table ds-table--stacked-header ds-table--borderless">
    <caption>
      Stacked borderless table with headers (when on a mobile-width screen)
    </caption>
    <thead>
      <tr>
        <th scope="col">Document title</th>
        <th scope="col">Description</th>
        <th scope="col">Year</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th data-label="Document title" scope="row">
          Service introduction
        </th>
        <td data-label="Description">
          Overview of the service and who can use it.
        </td>
        <td data-label="Year">2001</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">Participation guide</th>
        <td data-label="Description">
          Guide to taking part and getting support.
        </td>
        <td data-label="Year">2002</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Feedback summary
        </th>
        <td data-label="Description">
          Summary of feedback and agreed improvements.
      </td>
        <td data-label="Year">2003</td>
      </tr>
      <tr>
        <th data-label="Document title" scope="row">
          Emancipation Proclamation
        </th>
        <td data-label="Description">
          An applicable requirementsgranting freedom to slaves in designated southern
          states.
        </td>
        <td data-label="Year">1863</td>
      </tr>
    </tbody>
  </table>
</div>
</div>
```

## Sortable table rows

A sorted column changes the row ordering based on alphabetical or numeric cell values.

### Reference implementation

``` html
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table">
    <caption>
      Recently admitted US states (sortable table example)
    </caption>
    <thead>
      <tr>
        <th data-sortable="" scope="col" role="columnheader">Name</th>
        <th data-sortable="" scope="col" role="columnheader" aria-sort="descending">
          Order admitted to union
        </th>
        <th data-sortable="" scope="col" role="columnheader">
          Date of ratification vote
        </th>
        <th data-sortable="" scope="col" role="columnheader">
          Date admitted to union
        </th>
        <th data-sortable="" scope="col" role="columnheader">
          Percent of voters in favour of ratification
        </th>
        <th data-sortable="" scope="col" role="columnheader">
          Votes cast in favour of ratification
        </th>
        <th data-sortable="" scope="col" role="columnheader">
          Estimated population at time of admission
        </th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row" role="rowheader">Hawaii</th>
        <td data-sort-value="50">50th</td>
        <td data-sort-value="331844400">Jun. 27, 1959</td>
        <td data-sort-value="327092400">Aug. 21, 1959</td>
        <td data-sort-value="0.943" class="font-mono-sm text-tabular text-right">
          94.3%
        </td>
        <td data-sort-value="132773" class="font-mono-sm text-tabular text-right">
          132,773
        </td>
        <td data-sort-value="632772" class="font-mono-sm text-tabular text-right">
          632,772
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Alaska</th>
        <td data-sort-value="49">49th</td>
        <td data-sort-value="431978400">Apr. 24, 1956</td>
        <td data-sort-value="346960800">Jan. 3, 1959</td>
        <td data-sort-value="0.681" class="font-mono-sm text-tabular text-right">
          68.1%
        </td>
        <td data-sort-value="17477" class="font-mono-sm text-tabular text-right">
          17,477
        </td>
        <td data-sort-value="226167" class="font-mono-sm text-tabular text-right">
          226,167
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Arizona</th>
        <td data-sort-value="48">48th</td>
        <td data-sort-value="1858528800">Feb. 9, 1911</td>
        <td data-sort-value="1826560800">Feb. 14, 1912</td>
        <td data-sort-value="0.787" class="font-mono-sm text-tabular text-right">
          78.7%
        </td>
        <td data-sort-value="12187" class="font-mono-sm text-tabular text-right">
          12,187
        </td>
        <td data-sort-value="204354" class="font-mono-sm text-tabular text-right">
          204,354
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">New Mexico</th>
        <td data-sort-value="47">47th</td>
        <td data-sort-value="1835287200">Nov. 5, 1911</td>
        <td data-sort-value="1829930400">Jan. 6, 1912</td>
        <td data-sort-value="0.703" class="font-mono-sm text-tabular text-right">
          70.3%
        </td>
        <td data-sort-value="31742" class="font-mono-sm text-tabular text-right">
          31,742
        </td>
        <td data-sort-value="327301" class="font-mono-sm text-tabular text-right">
          327,301
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Oklahoma</th>
        <td data-sort-value="46">46th</td>
        <td data-sort-value="1965751200">Sep. 17, 1907</td>
        <td data-sort-value="1960567200">Nov. 16, 1907</td>
        <td data-sort-value="0.712" class="font-mono-sm text-tabular text-right">
          71.2%
        </td>
        <td data-sort-value="180333" class="font-mono-sm text-tabular text-right">
          180,333
        </td>
        <td data-sort-value="1657155" class="font-mono-sm text-tabular text-right">
          1,657,155
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Utah</th>
        <td data-sort-value="45">45th</td>
        <td data-sort-value="2340122400">Nov. 5, 1895</td>
        <td data-sort-value="2334938400">Jan. 4, 1896</td>
        <td data-sort-value="0.805" class="font-mono-sm text-tabular text-right">
          80.5%
        </td>
        <td data-sort-value="31305" class="font-mono-sm text-tabular text-right">
          31,305
        </td>
        <td data-sort-value="210779" class="font-mono-sm text-tabular text-right">
          210,779
        </td>
      </tr>
    </tbody>
  </table>
  <div class="ds-sr-only ds-table__announcement-region" aria-live="polite"></div>
  <p class="margin-bottom-3">Data for illustration purposes only.</p>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--striped">
    <caption>
      Sortable striped table with various content types
    </caption>
    <thead>
      <tr>
        <th data-sortable="" scope="col" role="columnheader">Alphabetical</th>
        <th data-sortable="" scope="col" role="columnheader">Month</th>
        <th data-sortable="" scope="col" role="columnheader">Percent</th>
        <th data-sortable="" scope="col" role="columnheader">Count</th>
        <th data-sortable="" scope="col" role="columnheader">Rank (Ordinal)</th>
        <th data-sortable="" scope="col" role="columnheader">Rank (Cardinal)</th>
        <th data-sortable="" scope="col" role="columnheader">Unix Timestamp</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Tango</th>
        <td data-sort-value="3">March</td>
        <td data-sort-value="0.206" class="font-mono-sm text-tabular text-right">
          20.6%
        </td>
        <td data-sort-value="23612" class="font-mono-sm text-tabular text-right">
          23,612
        </td>
        <td data-sort-value="3">Third</td>
        <td data-sort-value="3">3rd</td>
        <td data-sort-value="1332884673452">the example date</td>
      </tr>
      <tr>
        <th scope="row">Foxtrot</th>
        <td data-sort-value="4">April</td>
        <td data-sort-value="0.026" class="font-mono-sm text-tabular text-right">
          2.6%
        </td>
        <td data-sort-value="-32" class="font-mono-sm text-tabular text-right">
          -32
        </td>
        <td data-sort-value="1">First</td>
        <td data-sort-value="1">1st</td>
        <td data-sort-value="1617974313232">the example date</td>
      </tr>
      <tr>
        <th scope="row">Hilo</th>
        <td data-sort-value="1">January</td>
        <td data-sort-value="-0.036" class="font-mono-sm text-tabular text-right">
          -3.6%
        </td>
        <td data-sort-value="0.002" class="font-mono-sm text-tabular text-right">
          0.002
        </td>
        <td data-sort-value="2">Second</td>
        <td>2nd</td>
        <td data-sort-value="1611169964684">the example date</td>
      </tr>
      <tr>
        <th scope="row">Bravo</th>
        <td data-sort-value="12">December</td>
        <td data-sort-value="-3.006" class="font-mono-sm text-tabular text-right">
          -300.6%
        </td>
        <td data-sort-value="0" class="font-mono-sm text-tabular text-right">
          0
        </td>
        <td data-sort-value="4">Fourth</td>
        <td data-sort-value="4">4th</td>
        <td data-sort-value="1608114345343">the example date</td>
      </tr>
    </tbody>
  </table>
  <div class="ds-sr-only ds-table__announcement-region" aria-live="polite"></div>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--borderless">
    <caption>
      Sortable borderless table with various content types
    </caption>
    <thead>
      <tr>
        <th data-sortable="" scope="col" role="columnheader">Alphabetical</th>
        <th data-sortable="" scope="col" role="columnheader">Month</th>
        <th data-sortable="" scope="col" role="columnheader">Percent</th>
        <th data-sortable="" scope="col" role="columnheader">Count</th>
        <th data-sortable="" scope="col" role="columnheader">Rank (Ordinal)</th>
        <th data-sortable="" scope="col" role="columnheader">Rank (Cardinal)</th>
        <th data-sortable="" scope="col" role="columnheader">Unix Timestamp</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Tango</th>
        <td data-sort-value="3">March</td>
        <td data-sort-value="0.206" class="font-mono-sm text-tabular text-right">
          20.6%
        </td>
        <td data-sort-value="23612" class="font-mono-sm text-tabular text-right">
          23,612
        </td>
        <td data-sort-value="3">Third</td>
        <td data-sort-value="3">3rd</td>
        <td data-sort-value="1332884673452">the example date</td>
      </tr>
      <tr>
        <th scope="row">Foxtrot</th>
        <td data-sort-value="4">April</td>
        <td data-sort-value="0.026" class="font-mono-sm text-tabular text-right">
          2.6%
        </td>
        <td data-sort-value="-32" class="font-mono-sm text-tabular text-right">
          -32
        </td>
        <td data-sort-value="1">First</td>
        <td data-sort-value="1">1st</td>
        <td data-sort-value="1617974313232">the example date</td>
      </tr>
      <tr>
        <th scope="row">Hilo</th>
        <td data-sort-value="1">January</td>
        <td data-sort-value="-0.036" class="font-mono-sm text-tabular text-right">
          -3.6%
        </td>
        <td data-sort-value="0.002" class="font-mono-sm text-tabular text-right">
          0.002
        </td>
        <td data-sort-value="2">Second</td>
        <td>2nd</td>
        <td data-sort-value="1611169964684">the example date</td>
      </tr>
      <tr>
        <th scope="row">Bravo</th>
        <td data-sort-value="12">December</td>
        <td data-sort-value="-3.006" class="font-mono-sm text-tabular text-right">
          -300.6%
        </td>
        <td data-sort-value="0" class="font-mono-sm text-tabular text-right">
          0
        </td>
        <td data-sort-value="4">Fourth</td>
        <td data-sort-value="4">4th</td>
        <td data-sort-value="1608114345343">the example date</td>
      </tr>
    </tbody>
  </table>
  <div class="ds-sr-only ds-table__announcement-region" aria-live="polite"></div>
</div>
```

### Code examples

``` html
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table">
    <caption>
      Recently admitted US states (sortable table example)
    </caption>
    <thead>
      <tr>
        <th data-sortable scope="col" role="columnheader">Name</th>
        <th
          data-sortable
          scope="col"
          role="columnheader"
          aria-sort="descending"
        >
          Order admitted to union
        </th>
        <th data-sortable scope="col" role="columnheader">
          Date of ratification vote
        </th>
        <th data-sortable scope="col" role="columnheader">
          Date admitted to union
        </th>
        <th data-sortable scope="col" role="columnheader">
          Percent of voters in favour of ratification
        </th>
        <th data-sortable scope="col" role="columnheader">
          Votes cast in favour of ratification
        </th>
        <th data-sortable scope="col" role="columnheader">
          Estimated population at time of admission
        </th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row" role="rowheader">Hawaii</th>
        <td data-sort-value="50">50th</td>
        <td data-sort-value="331844400">Jun. 27, 1959</td>
        <td data-sort-value="327092400">Aug. 21, 1959</td>
        <td
          data-sort-value="0.943"
          class="font-mono-sm text-tabular text-right"
        >
          94.3%
        </td>
        <td
          data-sort-value="132773"
          class="font-mono-sm text-tabular text-right"
        >
          132,773
        </td>
        <td
          data-sort-value="632772"
          class="font-mono-sm text-tabular text-right"
        >
          632,772
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Alaska</th>
        <td data-sort-value="49">49th</td>
        <td data-sort-value="431978400">Apr. 24, 1956</td>
        <td data-sort-value="346960800">Jan. 3, 1959</td>
        <td
          data-sort-value="0.681"
          class="font-mono-sm text-tabular text-right"
        >
          68.1%
        </td>
        <td
          data-sort-value="17477"
          class="font-mono-sm text-tabular text-right"
        >
          17,477
        </td>
        <td
          data-sort-value="226167"
          class="font-mono-sm text-tabular text-right"
        >
          226,167
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Arizona</th>
        <td data-sort-value="48">48th</td>
        <td data-sort-value="1858528800">Feb. 9, 1911</td>
        <td data-sort-value="1826560800">Feb. 14, 1912</td>
        <td
          data-sort-value="0.787"
          class="font-mono-sm text-tabular text-right"
        >
          78.7%
        </td>
        <td
          data-sort-value="12187"
          class="font-mono-sm text-tabular text-right"
        >
          12,187
        </td>
        <td
          data-sort-value="204354"
          class="font-mono-sm text-tabular text-right"
        >
          204,354
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">New Mexico</th>
        <td data-sort-value="47">47th</td>
        <td data-sort-value="1835287200">Nov. 5, 1911</td>
        <td data-sort-value="1829930400">Jan. 6, 1912</td>
        <td
          data-sort-value="0.703"
          class="font-mono-sm text-tabular text-right"
        >
          70.3%
        </td>
        <td
          data-sort-value="31742"
          class="font-mono-sm text-tabular text-right"
        >
          31,742
        </td>
        <td
          data-sort-value="327301"
          class="font-mono-sm text-tabular text-right"
        >
          327,301
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Oklahoma</th>
        <td data-sort-value="46">46th</td>
        <td data-sort-value="1965751200">Sep. 17, 1907</td>
        <td data-sort-value="1960567200">Nov. 16, 1907</td>
        <td
          data-sort-value="0.712"
          class="font-mono-sm text-tabular text-right"
        >
          71.2%
        </td>
        <td
          data-sort-value="180333"
          class="font-mono-sm text-tabular text-right"
        >
          180,333
        </td>
        <td
          data-sort-value="1657155"
          class="font-mono-sm text-tabular text-right"
        >
          1,657,155
        </td>
      </tr>
      <tr>
        <th scope="row" role="rowheader">Utah</th>
        <td data-sort-value="45">45th</td>
        <td data-sort-value="2340122400">Nov. 5, 1895</td>
        <td data-sort-value="2334938400">Jan. 4, 1896</td>
        <td
          data-sort-value="0.805"
          class="font-mono-sm text-tabular text-right"
        >
          80.5%
        </td>
        <td
          data-sort-value="31305"
          class="font-mono-sm text-tabular text-right"
        >
          31,305
        </td>
        <td
          data-sort-value="210779"
          class="font-mono-sm text-tabular text-right"
        >
          210,779
        </td>
      </tr>
    </tbody>
  </table>
  <div
    class="ds-sr-only ds-table__announcement-region"
    aria-live="polite"
  ></div>
  <p class="margin-bottom-3">Data for illustration purposes only.</p>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--striped">
    <caption>
      Sortable striped table with various content types
    </caption>
    <thead>
      <tr>
        <th data-sortable scope="col" role="columnheader">Alphabetical</th>
        <th data-sortable scope="col" role="columnheader">Month</th>
        <th data-sortable scope="col" role="columnheader">Percent</th>
        <th data-sortable scope="col" role="columnheader">Count</th>
        <th data-sortable scope="col" role="columnheader">Rank (Ordinal)</th>
        <th data-sortable scope="col" role="columnheader">Rank (Cardinal)</th>
        <th data-sortable scope="col" role="columnheader">Unix Timestamp</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Tango</th>
        <td data-sort-value="3">March</td>
        <td
          data-sort-value="0.206"
          class="font-mono-sm text-tabular text-right"
        >
          20.6%
        </td>
        <td
          data-sort-value="23612"
          class="font-mono-sm text-tabular text-right"
        >
          23,612
        </td>
        <td data-sort-value="3">Third</td>
        <td data-sort-value="3">3rd</td>
        <td data-sort-value="1332884673452">the example date</td>
      </tr>
      <tr>
        <th scope="row">Foxtrot</th>
        <td data-sort-value="4">April</td>
        <td
          data-sort-value="0.026"
          class="font-mono-sm text-tabular text-right"
        >
          2.6%
        </td>
        <td data-sort-value="-32" class="font-mono-sm text-tabular text-right">
          -32
        </td>
        <td data-sort-value="1">First</td>
        <td data-sort-value="1">1st</td>
        <td data-sort-value="1617974313232">the example date</td>
      </tr>
      <tr>
        <th scope="row">Hilo</th>
        <td data-sort-value="1">January</td>
        <td
          data-sort-value="-0.036"
          class="font-mono-sm text-tabular text-right"
        >
          -3.6%
        </td>
        <td
          data-sort-value="0.002"
          class="font-mono-sm text-tabular text-right"
        >
          0.002
        </td>
        <td data-sort-value="2">Second</td>
        <td>2nd</td>
        <td data-sort-value="1611169964684">the example date</td>
      </tr>
      <tr>
        <th scope="row">Bravo</th>
        <td data-sort-value="12">December</td>
        <td
          data-sort-value="-3.006"
          class="font-mono-sm text-tabular text-right"
        >
          -300.6%
        </td>
        <td data-sort-value="0" class="font-mono-sm text-tabular text-right">
          0
        </td>
        <td data-sort-value="4">Fourth</td>
        <td data-sort-value="4">4th</td>
        <td data-sort-value="1608114345343">the example date</td>
      </tr>
    </tbody>
  </table>
  <div
    class="ds-sr-only ds-table__announcement-region"
    aria-live="polite"
  ></div>
</div>
<div class="ds-table-container--scrollable" tabindex="0">
  <table class="ds-table ds-table--borderless">
    <caption>
      Sortable borderless table with various content types
    </caption>
    <thead>
      <tr>
        <th data-sortable scope="col" role="columnheader">Alphabetical</th>
        <th data-sortable scope="col" role="columnheader">Month</th>
        <th data-sortable scope="col" role="columnheader">Percent</th>
        <th data-sortable scope="col" role="columnheader">Count</th>
        <th data-sortable scope="col" role="columnheader">Rank (Ordinal)</th>
        <th data-sortable scope="col" role="columnheader">Rank (Cardinal)</th>
        <th data-sortable scope="col" role="columnheader">Unix Timestamp</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Tango</th>
        <td data-sort-value="3">March</td>
        <td
          data-sort-value="0.206"
          class="font-mono-sm text-tabular text-right"
        >
          20.6%
        </td>
        <td
          data-sort-value="23612"
          class="font-mono-sm text-tabular text-right"
        >
          23,612
        </td>
        <td data-sort-value="3">Third</td>
        <td data-sort-value="3">3rd</td>
        <td data-sort-value="1332884673452">the example date</td>
      </tr>
      <tr>
        <th scope="row">Foxtrot</th>
        <td data-sort-value="4">April</td>
        <td
          data-sort-value="0.026"
          class="font-mono-sm text-tabular text-right"
        >
          2.6%
        </td>
        <td data-sort-value="-32" class="font-mono-sm text-tabular text-right">
          -32
        </td>
        <td data-sort-value="1">First</td>
        <td data-sort-value="1">1st</td>
        <td data-sort-value="1617974313232">the example date</td>
      </tr>
      <tr>
        <th scope="row">Hilo</th>
        <td data-sort-value="1">January</td>
        <td
          data-sort-value="-0.036"
          class="font-mono-sm text-tabular text-right"
        >
          -3.6%
        </td>
        <td
          data-sort-value="0.002"
          class="font-mono-sm text-tabular text-right"
        >
          0.002
        </td>
        <td data-sort-value="2">Second</td>
        <td>2nd</td>
        <td data-sort-value="1611169964684">the example date</td>
      </tr>
      <tr>
        <th scope="row">Bravo</th>
        <td data-sort-value="12">December</td>
        <td
          data-sort-value="-3.006"
          class="font-mono-sm text-tabular text-right"
        >
          -300.6%
        </td>
        <td data-sort-value="0" class="font-mono-sm text-tabular text-right">
          0
        </td>
        <td data-sort-value="4">Fourth</td>
        <td data-sort-value="4">4th</td>
        <td data-sort-value="1608114345343">the example date</td>
      </tr>
    </tbody>
  </table>
  <div
    class="ds-sr-only ds-table__announcement-region"
    aria-live="polite"
  ></div>
</div>
```

## Sticky table headers

Sticky table headers keep tabular data in context by sticking table headers to the top of the page as the user scrolls.

### Reference implementation

``` html
<table class="ds-table ds-table--sticky-header">
  <caption>
    Sticky header table
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

### Code examples

``` html
<table class="ds-table ds-table--sticky-header">
  <caption>
    Sticky header table
  </caption>
  <thead>
    <tr>
      <th scope="col">Document title</th>
      <th scope="col">Description</th>
      <th scope="col">Year</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
    <tr>
      <th scope="row">Service introduction</th>
      <td>
        Overview of the service and who can use it.
      </td>
      <td>2001</td>
    </tr>
    <tr>
      <th scope="row">Participation guide</th>
      <td>
        Guide to taking part and getting support.
      </td>
      <td>2002</td>
    </tr>
    <tr>
      <th scope="row">Feedback summary</th>
      <td>
        Summary of feedback and agreed improvements.
      </td>
      <td>2003</td>
    </tr>
    <tr>
      <th scope="row">Emancipation Proclamation</th>
      <td>
        An applicable requirementsgranting freedom to slaves in designated southern
        states.
      </td>
      <td>1863</td>
    </tr>
  </tbody>
</table>
```

## Guidance

### When to use the table component

- **Displaying tabular data.** When you need to display tabular information, such as statistical data.
- **Displaying directories.** When listing locations or resources that have similarly structured content for many items.

### When to consider something else

- **Non-tabular data.** Depending on the type of content, consider using other presentation formats, such as [definition lists or hierarchical lists](list.md).
- **Robust data visualisation.** If you need to display more complex relationships or [data visualisations](data-visualisations.md), consider a bar graph, infographic, or other type of chart.
- **Dashboards and other layouts.** Don’t use tables in place of a [layout grid](../utilities/layout-grid.md). Table content should follow a consistent structure using headers and logical columns and rows.
- **Long-form content.** Table cell content should be brief and scannable. If you find yourself drafting multiple bullet points or paragraphs within a single table cell, the content is likely better off under conventional page headers or in an [accordion](accordion.md).
- **Groups of items with different structures.** Consider a [list](list.md) or [cards](card.md) for content items that don’t follow a consistent pattern.

### Usability guidance

- **Keep it simple.** Tables are great at displaying data and complex information. Minimal visual styling helps surface this information more easily.
- **Always use a header row.** Use plain language and short labels to define the type of information that can be found in each column or row. For more complex table structures, review the [WCAG accessibility recommendations for tables](https://www.w3.org/WAI/tutorials/tables/).
- **Predictably format columns.** Take care not to vary units or formatting within the same column. Instead, normalise values so they can be easily compared. For example, if most of the rows in a table show a count in days, don’t have some rows that count by weeks.
- **Right-align numerical data.** Align numbers that represent a sum to the right using the [text alignment utilities](../utilities/paragraph-styles.md#text-alignment) on the table cells.
- **Use a monospace font for numerical data.** For even better readability of dense, numerical data, consider formatting numbers that convey amounts, such as percentages, currency, or tallies, in a monospace font. (There’s no need to apply monospace formatting or alignment to phone numbers, zip codes, dates, or other number content that can’t be totaled.)
- **Attribute table data in a caption.** If your table includes information from a specific source or contains frequently updated content, provide the source and/or last updated date. This clarification is especially useful if your table summarises data from a more extensive source.
- **Consider a small-screen experience.** On mobile devices and other small screens, numerical data across many columns can be easier to understand if the table scrolls horizontally. Directory lists are more readable if the rows display in a stacked layout. For tables with more than two columns, make sure you choose either a scrollable or a stacked variant.
- **Minimise the number of columns.** It’s easier for users to read down a long list of rows than it is to read across a long list of columns. Eliminate columns when possible, or consider swapping the columns and rows to improve scannability.
- **Enable sort where useful.** Add row sorting to individual columns of long tables where the data can be logically ordered either alphabetically or numerically.
- **Don’t use row sorting with merged cells.** Sorting won’t work properly if your table contains `colspan` or `rowspan` attributes on the cells.
- **Don’t use row sorting with the mobile stacked variants.** Sorting won’t work properly with these variants because the column headers at the top of the table don’t appear at narrow widths and are instead moved into the cell content in each row.

### Accessibility guidance

Test the table component in your own project.

The design system tested the table component for accessibility. You should test your implementation, too.

[Use table accessibility tests](#accessibility-tests)

- **Simple tables can have up to two rows of headers.** Each header cell should have `scope="col"` or `scope="row"`.
- **Complex tables have more than two levels of headers.** Each header should have a unique `id` and each data cell should have a `headers` attribute with each related header cell’s `id` listed.
- **Add title and attribution in a caption.** When adding a title, attribution, or a last-updated date to a table, include it in the `<caption>` tag inside of the `<table>` element.
- <a id="psds-req-0019"></a>`PSDS-REQ-0019` **Add an `aria-live` region to the page when enabling row sorting.** An `aria-live` region immediately following the `<table>` element automatically announces when the sort state changes for visitors using screen readers, but it must be added to the HTML document before load: `<div class="ds-sr-only ds-table__announcement-region" aria-live="polite"></div>`
- **Don’t add `aria-label` attributes to sortable column headers.** Enabling row sorting automatically adds `aria-label` attributes to the sortable column headers and their toggle sort buttons via JavaScript. These labels are updated to reflect each column’s current sort state (ascending, descending, or unsorted) whenever sort changes.
- <a id="psds-req-0020"></a>`PSDS-REQ-0020` **Scrollable tables need to be focusable.** When you use the `.ds-table-container--scrollable` variant with a table, you must add the `tabindex="0"` attribute to the scrollable element. This attribute assures that users navigating with a keyboard are able to select and scroll the table. `tabindex="0"` enables focus on elements that do not get focus by default. This attribute does not change the tab order. It places the element in the logical navigation flow.

### Using the table component

- **Enable row sorting on columns with sortable data.** To activate row sorting, add the `data-sortable` attribute to the table header element (`<th>`) of any column with sortable data, and insert an element with the `aria-live="polite"` attribute and the class `.ds-table__announcement-region` immediately following the table.
- **Set a default sort column and direction.** To sort a table’s rows by a specific sortable column on load, add the attribute `aria-sort` equal to a sort direction, such as “ascending” or “descending,” to that column header as in the following example: `<th data-sortable aria-sort="ascending" scope="col">`.
- **Provide raw values for cells with formatted number content.** If you have formatted your cell content for display (such as using percent, currency, or comma formatting) or if your cell content is non-numeric but should be sorted in a numeric order (such as months, days of the week, or dates), provide a numeric-sortable value in a `data-sort-value` attribute on each table cell. Examples follow:
  - Numbers with currency or comma formatting:

    `<td data-sort-value="132773.54"> $132,773.54 </td>`

  - Percentages or fractions, converted to decimal:

    `<td data-sort-value="0.943"> 94.3% </td>`

  - Months, weekdays, or other orderable text:

    `<td data-sort-value="2"> February </td>`

  - Dates, in Unix timestamp:

    `<td data-sort-value="327092400"> Aug. 21, 1959 </td>`

  - File sizes, in bytes:

    `<td data-sort-value="1126501"> 1.1MB </td>`

#### Table settings

| Variable                                        | Description                                                                                                                                                                                                       |
|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ` $theme-table-background-color `               | Defines the table background color. A value of `default` uses the body background color.                                                                                                                          |
| ` $theme-table-border-color `                   | Defines a border colour for table cells. A value of `default` uses either the default text or reverse text colour depending on the site background color.                                                         |
| ` $theme-table-header-background-color `        | Defines a background colour for header cells.                                                                                                                                                                     |
| ` $theme-table-header-text-color `              | Defines a text colour for header cells. A value of `default` uses either the default text or reverse text colour depending on the header background color.                                                        |
| ` $theme-table-sorted-background-color `        | Defines a background colour for the cells of the sorted column.                                                                                                                                                   |
| ` $theme-table-sorted-header-background-color ` | Defines a background colour for the sorted column header.                                                                                                                                                         |
| ` $theme-table-sorted-icon-color `              | Defines a fill colour for the activated sort button in a sortable column header. A value of `default` uses either the default text or reverse text colour depending on the sorted column header background color. |
| ` $theme-table-sorted-stripe-background-color ` | Defines a background colour for the alternating horizontal stripes applied to cells of the sorted column.                                                                                                         |
| <a id="psds-req-0021"></a>`PSDS-REQ-0021` ` $theme-table-sticky-top-offset `              | Defines the top offset for sticky headers. This setting value must include the CSS unit type, for example `10px` or `2rem`.                                                                                       |
| ` $theme-table-stripe-background-color `        | Defines a background colour for alternating horizontal stripes in the striped table variant.                                                                                                                      |
| ` $theme-table-stripe-text-color `              | Defines a text colour for alternating horizontal stripes in the striped table variant. A value of `default` uses either the default text or reverse text colour depending on the stripe background color.         |
| ` $theme-table-text-color `                     | Defines a text colour for table cells. A value of `default` uses either the default text or reverse text colour depending on the site background color.                                                           |
| ` $theme-table-unsorted-icon-color `            | Defines a fill colour for the unactivated sort button in a sortable column header.                                                                                                                                |

#### Table variants

| Variant                                       | Description                                                                                                                                                                                                                                                                                                                                          |
|-----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-table--borderless`                       | Removes the outer table borders, retaining only a single bottom border on each row. Best for tables with more text than numbers.                                                                                                                                                                                                                     |
| `.ds-table--compact`                          | Reduces the row height and vertical spacing to display more table rows within a limited space. Should only be used with dense, numerical data, not text content. Pairs well with scrollable and striped variants, but is not suitable for use with stacked variants.                                                                                 |
| `.ds-table-container--scrollable > .ds-table` | Add the `ds-table-container--scrollable` class to a container around any `ds-table` to apply a horizontal scrollbar if the columns exceed the available width. Ideal for dense tables with many columns.                                                                                                                                             |
| <a id="psds-req-0022"></a>`PSDS-REQ-0022` `.ds-table--stacked`                          | Stacks the table cells on narrow screens. Ideal for tables that contain more text information than numerical data. If you use this variant, you must ensure there is a `data-label` attribute on each cell of the table that matches the column header.                                                                                              |
| <a id="psds-req-0023"></a>`PSDS-REQ-0023` `.ds-table--stacked-header`                   | Stacks the table cells on narrow screens and visually promotes the first cell of every row into a “header” for that group. Preferred for directories and other lists where the first cell of every row is a name. If you use this variant, you must ensure there is a data-label attribute on each cell of the table that matches the column header. |
| `.ds-table--sticky-header`                    | Allows the table header element to stick to the top of the page as the user scrolls. Preferred for long tables with many rows. This variant is not compatible with the scrollable and stacked table variants.                                                                                                                                        |
| `.ds-table--striped`                          | Applies alternating horizontal striping to help the eye track across table rows. Pairs well with the scrollable variant for tables with many columns.                                                                                                                                                                                                |

## Package

- **Package usage:** `@forward "ds-table";`
- **Dependencies:** `service-design-system-fonts`

## Component semantics contract

Version 1.0 for web services. **Task:** Compare application fees. Source: PSDS-DOC-0048 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a caption or accessible name, native header cells and associations that preserve row and column context.

| Trigger | Expected experience | Verification |
|---|---|---|
| Read a value with assistive technology | The person can identify its row and column, including after responsive layout changes. | Exercise this scenario in the host service and compare the observed result. |
| Sort a sortable column | Use a labelled button, expose direction and reorder rows consistently while keeping focus on the sort control. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0473](#psds-test-0473) — The table has a header, and it is associated with the correct table cells.
- [PSDS-TEST-0474](#psds-test-0474) — Table elements have the appropriate name, role, and state.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0464"></a>`PSDS-TEST-0464` <a id="psds-req-0485"></a>`PSDS-REQ-0485` **Colour is not the only method used to convey meaning in a table.** When viewing the table, you never have to rely on colour alone to understand the table’s meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0465"></a>`PSDS-TEST-0465` <a id="psds-req-0486"></a>`PSDS-REQ-0486` **Table content meets colour contrast requirements.** When you view the content in a table and use ANDI or a colour contrast analyzer to look at the hex colours, contrast between the table background and text is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the table component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0466"></a>`PSDS-TEST-0466` <a id="psds-req-0487"></a>`PSDS-REQ-0487` **Table content is visible and functional when screen is magnified.** When you zoom to 200%, content in the table remains visible and does not overlap with other content.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the table component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the table.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0467"></a>`PSDS-TEST-0467` <a id="psds-req-0488"></a>`PSDS-REQ-0488` **Table elements can be navigated by keyboard without special cues.** When using a keyboard to navigate a table, you can navigate using arrow keys or the tab key with no unexpected instruction.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0468"></a>`PSDS-TEST-0468` <a id="psds-req-0489"></a>`PSDS-REQ-0489` **Table cells do not trap focus.** When using a screen reader and keyboard keystrokes to navigate a table, you can easily navigate in and out of the table cells using only keystrokes.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0469"></a>`PSDS-TEST-0469` <a id="psds-req-0490"></a>`PSDS-REQ-0490` **Focus indicator is clear on interactive items in tables.** When using a keyboard to navigate a table, a focus indicator appears around all interactive elements (e.g., arrows for sorting, links).

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the table component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0470"></a>`PSDS-TEST-0470` <a id="psds-req-0491"></a>`PSDS-REQ-0491` **Table cells are read one at a time and provide context for each cell.** When using a screen reader to navigate a table, the screen reader speaks one cell at a time and explains where each cell is in the table. Tip: When using JAWS, press the `ctrl` + `alt` keys to navigate within the table.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0471"></a>`PSDS-TEST-0471` <a id="psds-req-0492"></a>`PSDS-REQ-0492` **Table cells are read in logical order.** When using a screen reader to navigate a table, you hear the table cells for an entire row read in the correct order (e.g., from left to right for English) before moving down to the next row.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0472"></a>`PSDS-TEST-0472` <a id="psds-req-0493"></a>`PSDS-REQ-0493` **Merged table headers are correctly associated with table cells.** When using a screen reader to navigate a table with merged header cells, you can understand which lower-level data is organised under merged header cells.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0473"></a>`PSDS-TEST-0473` <a id="psds-req-0494"></a>`PSDS-REQ-0494` **The table has a header, and it is associated with the correct table cells.** When using a screen reader to navigate a table, you can clearly hear which column header the data falls under.

  WCAG [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)

- <a id="psds-test-0474"></a>`PSDS-TEST-0474` <a id="psds-req-0495"></a>`PSDS-REQ-0495` **Table elements have the appropriate name, role, and state.** When using a screen reader to navigate a table, the screen reader announces the name and role of interactive elements such as scrolling, sorting, and clicking. For sortable tables, you hear whether the column is sorted and how it is sorted.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
