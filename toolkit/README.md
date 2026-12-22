# AI Wearable Engineering Toolkit — v0.1.0

[![Toolkit CI](https://github.com/aismartglasses/professional-smart-eyewear-reference/actions/workflows/toolkit-ci.yml/badge.svg)](https://github.com/aismartglasses/professional-smart-eyewear-reference/actions/workflows/toolkit-ci.yml)

Vendor-neutral, offline-first engineering planning and acceptance-evidence tools for AI smart eyewear and wearables. Python 3.10+; no third-party runtime dependencies, hardware, private SDK, cloud API, credentials or paid subscription required.

## Quick start

```sh
git clone https://github.com/aismartglasses/professional-smart-eyewear-reference.git
cd professional-smart-eyewear-reference/toolkit
python -m wearable_toolkit battery examples/battery.json
python -m wearable_toolkit bom examples/bom.json
python -m wearable_toolkit latency examples/latency.json
python -m wearable_toolkit sdk examples/sdk.json
python -m unittest discover -s tests -v
```

For optional installation from source in a virtual environment, run `python -m pip install .` (requires setuptools at build time). The installed `wearable-toolkit` command accepts the same arguments. No PyPI release is claimed.

## Tools

| Command | Input | Output |
| --- | --- | --- |
| `battery` | Capacity in mAh, nominal V, usable fraction, mutually exclusive cell-side power states in mW and duty cycles | Usable Wh, weighted power, estimated runtime in h |
| `bom` | Currency, components and quantities, assembly per attempt, packaging per saleable unit, yield fraction, NRE, planned saleable units | Material, recurring and NRE-amortized cost per saleable unit |
| `latency` | Completed observations in ms, budget in ms, count of failed attempts | P50/P95/P99, mean, failure accounting, budget compliance, gate |
| `sdk` | Run/device/firmware/SDK/workload context, required and optional checks with status and evidence | Failed, pending and passed required IDs, optional non-passes, gate |

All four JSON fixtures in [examples](examples/) are **synthetic**: no hardware measurements, supplier quotes, customers, actual usage, or adoption claims. Copy and replace the fixtures with authorized local data. Read [model assumptions](MODELS.md) before using results. Unknown or missing fields, duplicate JSON keys, duplicate identifiers, and invalid numeric values are rejected.

### Automation and exit codes

Exit 0: report generated (not proof of a hardware pass). Exit 2: invalid input. For latency and SDK, `--require-pass` returns exit 3 for a non-pass gate while emitting the report. The synthetic SDK fixture intentionally has a pending required reconnect check. This command does not execute SDK tests or authenticate evidence.

```sh
python -m wearable_toolkit latency examples/latency.json --require-pass
python -m wearable_toolkit sdk examples/sdk.json --require-pass
# The second command intentionally exits 3 in the example.
```

### Python API

```python
import json
from wearable_toolkit import battery, bom, latency, sdk_gate
with open('examples/battery.json', encoding='utf-8') as source:
    report = battery(json.load(source))
print(report['estimated_runtime_h'])
```

Each function accepts the corresponding JSON-compatible dict and returns a dict. Keep reports and evidence provenance together in your own project.

## Evidence and limitations

Estimates and declared evidence do not establish measured hardware performance, product certification, electrical safety, purchasing quotes, or production yield guarantees. The latency gate is an explicit demonstration policy, not a universal SLA. Battery runtime is not a thermal or charging model. BOM excludes overhead, logistics, duties, tax, warranty and channel margin. Validate on the target configuration.

## Contribute

See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md), [ROADMAP](ROADMAP.md), and [CHANGELOG](CHANGELOG.md). Report reproducible bugs with synthetic/minimized fixtures. Never attach confidential supplier or customer data, credentials, proprietary firmware, or third-party documents.

## License

The new toolkit directory and its new CI, issue and PR templates are Apache-2.0: see [LICENSE](LICENSE) and [NOTICE](NOTICE). Historical SmartXY publications, images, marks and existing templates outside that scope retain their original rights: see [repository rights](../RIGHTS.md).

Maintainer: Vanda / VandaGeek · [AI Glasses Technology](https://aiglasses.technology/)
