# Using a design system

Document ID: `PSDS-DOC-0002`

The design system provides principles, guidance, and code to help you design and build accessible, mobile-friendly public service websites and digital services.

## Get started with a design system

### Developers

Identify the host design system and framework. Use the available implementation and tokens, then verify each component in the service.

### Designers

Create wireframes and prototypes using the host design assets. Check common states with users, including keyboard operation, error recovery and how information is presented.

### Service owners, content designers and frontline staff

Walk through the task from the first question to the response the person receives. For each pattern, ask what the service team still needs to decide and test. A form can collect a contact preference. The service owner decides which reminders are optional, the content designer explains the choice and frontline staff check that the same choice carries through an assisted application. [Make pausing safe](trauma-informed-and-cognitive-design.md#make-pausing-safe)

## Before adoption

Identify the navigation, forms, feedback and content structures the service needs. Confirm the accessibility and service requirements that apply. Compare their needs with component and pattern coverage before selecting or extending the system.

### Key concepts and tools

You don’t need to understand the following concepts and tools to install the design system, but you will need to know them to build with it:

- Design tokens: Design tokens are predefined units of colour, spacing, typography, opacity, and more that form the building blocks of the design system.
- [Components](../components/overview.md): Components are simple and consistent solutions to common user interface needs, like form fields, buttons, and icons. If tokens are the building blocks of the design system, components are the building blocks of a site or service.
- [Utilities](../utilities.md): Utilities are single-purpose classes mapped to the design system tokens. Utilities allow developers to prototype with design system utilities without writing Sass or CSS.
- Implementations: Implementations are how teams use the design system in their projects, including the content platform and technical framework the service already uses.

We’ve created these resources to help designers start prototyping and developers start building quickly and establish a shared language to promote effective collaboration through the process of customising and updating content. Consult the host system’s maintainers when the service needs changes or additions.

## Adopt the design system incrementally

The design system helps the service provider design and build better digital experiences. As a toolkit to design and build public service websites, the design system provides:

1.  **Principles:** the design system design principles inform decisions across channels and teams.
2.  **Guidance:** the design system user experience guidance provides best-practice advice for assuring components do what users expect them to do.
3.  **Code:** the design system code provides an accessible, mobile-friendly experience across public service sites. Teams can contribute new components back to the design system.

Together, these form a design system maturity model. Adopt the design system incrementally by starting to implement our [design principles](design-principles.md) in your project. Before adopting design system code, you can also begin to adopt our UX guidance (like this [guidance for a button](../components/button.md)). Then, start small and start to incorporate the design system design tokens into your site design.

The design system is flexible, and we expect you to adapt it as you adopt it. Use the design system maturity model to build a solution that best meets your service provider’s mission and user needs.

*A diagram showing the concentric circles of the design system maturity model, progressing from Principles on the outside, through Guidance, and finally to Code in the innermost circle.*

## Design and governance extensions

- Map obligations to the relevant technical tests, evidence and reporting duties. Confirm the applicable edition and local requirements. [EU Web Accessibility Directive and EN 301 549](https://github.com/Double-FW/EU-Web-Accessibility-Directive_EN301549)
- Map jurisdictions, service scope and evidence obligations. Verify applicability and current rules against primary sources. [Global accessibility regulatory requirements](https://github.com/Double-FW/Global_Accessiblity_Regulatory_Requirements)
- Identify the system role, applicable duties, oversight and evidence owners. Escalate rights-impacting or unresolved decisions to the service owner. [EU AI Act accessibility, disability rights and delivery](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery)

## Accessibility tests

These are suggested checks for the integrated design.

1. <a id="psds-test-0582"></a>`PSDS-TEST-0582` Integrate one component using the host tokens and test its normal, focus and error states in a real service page.
2. <a id="psds-test-0583"></a>`PSDS-TEST-0583` Verify that the adopted component continues to work when combined with other patterns and that any host adjustments are documented.
