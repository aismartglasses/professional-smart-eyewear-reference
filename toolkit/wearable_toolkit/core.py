# SPDX-License-Identifier: Apache-2.0
"""Explicit-unit engineering models, not device measurements."""
import math
import re


def obj(value, fields, label):
    if not isinstance(value, dict) or set(value) != set(fields.split()):
        raise ValueError(f'{label} must be an object with exactly these fields: {fields}')
    return value


def num(value, label, low=0, high=1e15):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f'{label} must be numeric')
    try:
        value = float(value)
    except OverflowError:
        raise ValueError(f'{label} out of range') from None
    if not math.isfinite(value) or not low <= value <= high:
        raise ValueError(f'{label} must be finite and between {low} and {high}')
    return value


def count(value, label, minimum=1):
    if type(value) is not int or not minimum <= value <= 10**9:
        raise ValueError(f'{label} must be an integer between {minimum} and 1000000000')
    return value


def string(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{label} must be a nonempty string')
    return value.strip()


def array(value, label):
    if not isinstance(value, list) or not value:
        raise ValueError(f'{label} must be a nonempty array')
    return value


def unique(value, seen):
    key = string(value, 'identifier')
    if key in seen:
        raise ValueError(f'duplicate identifier: {key}')
    seen.add(key)
    return key


def battery(data):
    """Time-weighted, mutually exclusive, cell-side power states."""
    obj(data, 'capacity_mah nominal_voltage_v usable_fraction states', 'battery')
    energy = num(data['capacity_mah'], 'capacity_mah', 1e-12) * num(data['nominal_voltage_v'], 'nominal_voltage_v', 1e-12) * num(data['usable_fraction'], 'usable_fraction', 1e-12, 1) / 1000
    seen, fractions, weighted = set(), [], []
    for row in array(data['states'], 'states'):
        obj(row, 'name power_mw duty_cycle', 'state')
        unique(row['name'], seen)
        duty = num(row['duty_cycle'], 'duty_cycle', 0, 1)
        fractions.append(duty)
        weighted.append(duty * num(row['power_mw'], 'power_mw'))
    total = math.fsum(fractions)
    if not math.isclose(total, 1, rel_tol=0, abs_tol=1e-6):
        raise ValueError('duty cycles must sum to 1 within 1e-6')
    average = math.fsum(weighted) / total
    if average < 1e-12:
        raise ValueError('average power must be at least 1e-12 mW')
    return dict(model='battery', evidence_type='planning_estimate', usable_energy_wh=energy, average_power_mw=average, estimated_runtime_h=energy * 1000 / average)


def bom(data):
    """Expected per-saleable-unit cost; no salvage or rework."""
    obj(data, 'currency components assembly_per_attempt packaging_per_saleable yield_fraction nre saleable_units', 'bom')
    currency = string(data['currency'], 'currency')
    if not re.fullmatch('[A-Z]{3}', currency):
        raise ValueError('currency must be a three-letter uppercase code')
    seen, costs = set(), []
    for row in array(data['components'], 'components'):
        obj(row, 'name quantity unit_cost', 'component')
        unique(row['name'], seen)
        costs.append(count(row['quantity'], 'quantity') * num(row['unit_cost'], 'unit_cost'))
    material = math.fsum(costs)
    recurring = (material + num(data['assembly_per_attempt'], 'assembly_per_attempt')) / num(data['yield_fraction'], 'yield_fraction', 1e-12, 1) + num(data['packaging_per_saleable'], 'packaging_per_saleable')
    nre = num(data['nre'], 'nre') / count(data['saleable_units'], 'saleable_units')
    return dict(model='bom', evidence_type='planning_estimate', currency=currency, material_per_attempt=material, recurring_per_saleable=recurring, nre_per_saleable=nre, total_per_saleable=recurring+nre)


def latency(data):
    """Nearest-rank percentiles over completed observations, failures separate."""
    obj(data, 'samples_ms budget_ms failed_attempts', 'latency')
    samples = sorted(num(v, 'sample_ms') for v in array(data['samples_ms'], 'samples_ms'))
    budget = num(data['budget_ms'], 'budget_ms')
    failed = count(data['failed_attempts'], 'failed_attempts', 0)
    n = len(samples)
    def pct(p):
        return samples[(p*n+99)//100-1]
    return dict(model='latency', evidence_type='caller_supplied_observations', completed_count=n, failed_count=failed, attempt_count=n+failed, p50_ms=pct(50), p95_ms=pct(95), p99_ms=pct(99), mean_ms=math.fsum(samples)/n, budget_ms=budget, attempts_within_budget_fraction=sum(v <= budget for v in samples)/(n+failed), gate='pass' if pct(95)<=budget and failed==0 else 'fail')


def sdk_gate(data):
    """Aggregate declared acceptance checks; does not execute or verify SDKs."""
    obj(data, 'context checks', 'sdk')
    ctx = obj(data['context'], 'run_id device firmware sdk_version workload', 'context')
    context = {k:string(v,k) for k,v in ctx.items()}
    seen, required_fail, required_open, required_pass, optional_open = set(), [], [], [], []
    for row in array(data['checks'], 'checks'):
        obj(row, 'id required status evidence', 'check')
        key = unique(row['id'], seen)
        if type(row['required']) is not bool:
            raise ValueError('required must be a boolean')
        status, evidence = row['status'], row['evidence']
        if status not in ('pass','fail','blocked','not_tested'):
            raise ValueError('invalid status')
        if not isinstance(evidence, str) or (status in ('pass','fail') and not evidence.strip()):
            raise ValueError('pass/fail requires a nonempty evidence string')
        if row['required']:
            (required_fail if status=='fail' else required_pass if status=='pass' else required_open).append(key)
        elif status != 'pass':
            optional_open.append(key)
    if not (required_fail or required_open or required_pass):
        raise ValueError('at least one required check is necessary')
    return dict(model='sdk', evidence_type='caller_declared_evidence', context=context, gate='fail' if required_fail else 'incomplete' if required_open else 'pass', required_failed=required_fail, required_pending=required_open, required_passed=required_pass, optional_not_passed=optional_open)
