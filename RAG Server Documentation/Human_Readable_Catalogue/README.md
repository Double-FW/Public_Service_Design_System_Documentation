# Public service design system catalogue

Human-readable navigation generated from the [identifier register](../../guidance/identifier-register.json) and [test-to-requirement mapping](../../guidance/test-requirements.json). Source guidance remains authoritative; this is not a second source, an assessment or evidence of conformance. Use the exact checkout revision, select applicable variants and read the complete source procedure and conditions. Titles are registered descriptions; long prose titles are marked as excerpts.

Coverage: 102 document IDs, 588 requirement IDs and 657 test IDs; 558 tests have an explicit requirement relationship in the register (including decision-linked tests recorded separately from the mapping file) and 99 do not. The register also contains 1 named decision record(s), linked separately below. Requirements labelled “Expected outcome for this check” retain that classification; they are not additional normative requirements.

## Browse by context

- [Components: Accordion to Components](components-1.md) — 12 guides, 145 requirement IDs, 144 test IDs
- [Components: Data visualisations to Input mask](components-2.md) — 12 guides, 148 requirement IDs, 146 test IDs
- [Components: Input prefix/suffix to Search](components-3.md) — 12 guides, 127 requirement IDs, 123 test IDs
- [Components: Select to Validation](components-4.md) — 12 guides, 106 requirement IDs, 102 test IDs
- [Service patterns](patterns.md) — 20 guides, 3 requirement IDs, 46 test IDs
- [Principles and methods](principles.md) — 6 guides, 14 requirement IDs, 22 test IDs
- [Templates](templates.md) — 7 guides, 1 requirement IDs, 13 test IDs
- [Utilities](utilities.md) — 16 guides, 44 requirement IDs, 61 test IDs
- [Procurement](vendor-procurement.md) — 2 guides, 0 requirement IDs, 0 test IDs
- [Internal delivery](internal-delivery.md) — 1 guides, 0 requirement IDs, 0 test IDs
- [Repository routes](repository.md) — 2 guides, 0 requirement IDs, 0 test IDs

## Named decisions

- [psds-optional-draft-reminder](../../guidance/principles/trauma-informed-and-cognitive-design.md#make-pausing-safe) — How can someone decline a reminder and still return to a saved draft?. Decision record, not a requirement or check.

## Verification and maintenance

Record actual execution with the tested build, environment, supported variants, evidence and disposition. Use the [testing techniques](../../guidance/principles/testing-techniques.md), [component contract](../../guidance/templates/component-semantics-contract.md) and [agent instructions](../../AGENTS.md) to choose methods. No results are implied by inclusion in the catalogue.

Regenerate using python "RAG Server Documentation/build_human_catalogue.py"; use --check to detect drift, including changes to mappings or source anchors. This view is outside source selection and dataset export.
