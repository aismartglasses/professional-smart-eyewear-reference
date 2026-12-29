# Professional Smart Eyewear

Engineering references and buyer resources curated by **Vanda Zhao**.

**Vanda Zhao | Global Product Partnerships, AI Devices | CNCE**

For current ODM and joint development inquiries, contact [vanda.zhao@chino-e.com](mailto:vanda.zhao@chino-e.com).

**[Visit Vanda's personal website](https://aiglasses.technology/)** for commentary, public work and contact options.

## AI Wearable Engineering Toolkit (open-source code)

[![Toolkit CI](https://github.com/aismartglasses/professional-smart-eyewear-reference/actions/workflows/toolkit-ci.yml/badge.svg)](https://github.com/aismartglasses/professional-smart-eyewear-reference/actions/workflows/toolkit-ci.yml)

Version 0.1.0 introduces original, runnable, vendor-neutral Python engineering tools for AI smart eyewear and wearables: battery runtime estimates, BOM/yield/NRE estimates, latency percentiles, and SDK acceptance evidence gates. Python 3.10+; standard library only at runtime. No physical device or private SDK required.

```sh
git clone https://github.com/aismartglasses/professional-smart-eyewear-reference.git
cd professional-smart-eyewear-reference/toolkit
python -m wearable_toolkit battery examples/battery.json
python -m unittest discover -s tests -v
```

[Quick start and all commands](toolkit/README.md) · [Model assumptions](toolkit/MODELS.md) · [Apache-2.0 license](toolkit/LICENSE) · [Contribution guide](toolkit/CONTRIBUTING.md) · [Roadmap](toolkit/ROADMAP.md)

All shipped inputs are synthetic. Estimates and declared acceptance evidence are not hardware measurements or certifications. The scoped license applies only to the new toolkit and its supporting CI and issue/PR templates. The historical reference publications and templates below retain their existing rights.

## Choose a document

| Document | Edition | Download |
|---|---|---|
| Engineering Reference | 1.2 | [Engineering methods and 12 scoped findings](engineering-reference-v1-2-vanda.pdf) |
| Buyer Decision Guide | 1.4 | [Configuration, evidence and purchasing decisions](buyer-guide-v1-4-vanda.pdf) |
| Visual briefing | 1.4 | [LinkedIn carousel](linkedin-carousel-v1-4-vanda.pdf) |

These are Vanda distribution copies. Each retains the original technical pages and adds one final page linking to Vanda's website. The copies contain 30, 28 and 14 pages respectively; the original numbered publications contain 29, 27 and 13 pages. The technical editions have not changed.

## How to use these resources

Every performance claim needs a workload, a configuration and a measurement.

Read the conditions beside each finding. Hypothetical calculations are not measured product performance, a universal design limit or evidence of product certification. The three design images in the buyer materials are concepts, with their rights and image-treatment notes retained in the documents.

## Attribution and version history

**SmartXY** published the original Engineering Reference, Buyer Decision Guide and visual briefing. **Vanda Zhao** worked at SmartXY until October 2026 and curates this collection in a personal capacity. Her commentary reflects that prior involvement. The original publications predate her role at CNCE.

Engineering Reference 1.2 supersedes the technical conclusions in Engineering Certified Smart Eyewear 1.1. Buyer Decision Guide 1.4 is its separate buyer companion. Distribution copies prepared 12 September 2026. This preparation date does not assert an earlier external publication date.

## Original planning templates

These blank templates are original work by Vanda / VandaGeek. They contain no customer data, measured product results or market estimates.

- [Requirements Brief](templates/GH01_Requirements_Brief.md)
- [SDK Acceptance Record](templates/GH02_SDK_Acceptance_Record.md)
- [Market Data Card](templates/GH03_Market_Data_Card.md)
- [Battery Test Profile](templates/GH04_Battery_Test_Profile.md)

## Rights

Retain each document's attribution, qualifications and notices. Public availability does not add a blanket MIT or CC BY licence. See [RIGHTS.md](RIGHTS.md).

**[Continue reading or contact Vanda](https://aiglasses.technology/)**
