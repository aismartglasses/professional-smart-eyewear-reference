# Model assumptions and input contracts

All shipped example inputs are synthetic. Units are explicit, fractions use 0–1 rather than percentages. Numeric validation is not a physical feasibility check. Keep workload, firmware, ambient conditions, sample count and input provenance in your local evidence record.

## Battery

See [battery.json](examples/battery.json). Usable energy (Wh) = capacity (mAh) × nominal voltage (V) × usable fraction / 1000. Average power (mW) = sum of power × duty cycle, normalized by total duty (which must be within 1e-6 of 1). Runtime (h) = usable Wh × 1000 / average mW. The synthetic fixture gives 0.6545 Wh, 86.25 mW, approximately 7.59 h.

Use mutually exclusive whole-device states measured at the cell side; do not add overlapping duty cycles or apply conversion losses already included in cell-side measurements. Usable fraction includes assumed reserve and capacity derating. Aging, cutoff voltage, peak current, charging, thermals and nonlinear battery behavior are not modeled. Validate on hardware.

## BOM

See [bom.json](examples/bom.json). Material per attempt = sum(quantity × unit cost). Recurring cost per saleable unit = (material + assembly per attempt) / yield fraction + packaging per saleable unit. Total adds NRE / planned saleable units. This assumes failed attempts lose all material and assembly cost, with no salvage or rework. Packaging is incurred only after yield. Use one consistent currency; no currency conversion is performed. Overhead, logistics, tax, duties, warranty, testing, channel margin and financing are excluded. Synthetic fixture: USD 18 material, 27 recurring, 2 amortized NRE, 29 total.

## Latency

See [latency.json](examples/latency.json). Supply elapsed end-to-end times from one defined workflow and count failed/timed-out attempts separately. A nearest-rank percentile is the sorted value at 1-based index ceil(p × n). Within-budget fraction = completed observations at or below budget / (completed + failed attempts). The demo gate requires completed P95 within budget AND zero failed attempts. It is not a universal acceptance threshold. An all-failed or empty sample set is invalid; report such an experiment as failed outside the tool. Small samples do not reliably estimate population tail latency. Synthetic fixture: P50 150 ms, P95/P99 200 ms, zero failures.

## SDK evidence

See [sdk.json](examples/sdk.json). Required context: run_id, device, firmware, sdk_version, workload. Each check has id, required (boolean), status (pass, fail, blocked, not_tested), and evidence (a nonempty string for pass/fail). At least one required check is necessary. A required failure wins; otherwise a pending required check makes the gate incomplete; otherwise the gate passes. Optional non-passes remain visible. Use stable references to locally retained evidence. Do not publish sensitive logs. The tool trusts declared statuses, cannot authenticate evidence or establish check coverage, and does not exercise an SDK. Synthetic fixture: required pairing passes, reconnect is not tested, gate incomplete.

Maintain a clear distinction between planning estimates, caller-supplied observations, declared acceptance evidence and independently reproducible measured results.
