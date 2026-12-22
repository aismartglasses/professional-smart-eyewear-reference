# SPDX-License-Identifier: Apache-2.0
import copy
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from wearable_toolkit import battery,bom,latency,sdk_gate
ROOT = Path(__file__).resolve().parents[1]


def example(name):
    return json.loads((ROOT/'examples'/f'{name}.json').read_text(encoding='utf-8'))


class ModelsTest(unittest.TestCase):
    def test_battery_formula(self):
        r=battery(example('battery'))
        self.assertAlmostEqual(r['usable_energy_wh'],.6545)
        self.assertAlmostEqual(r['average_power_mw'],86.25)
        self.assertAlmostEqual(r['estimated_runtime_h'],654.5/86.25)

    def test_battery_invalid_duty(self):
        d=example('battery');d['states'][0]['duty_cycle']=.4
        with self.assertRaises(ValueError): battery(d)

    def test_battery_zero_power(self):
        d=example('battery')
        for row in d['states']: row['power_mw']=0
        with self.assertRaises(ValueError): battery(d)

    def test_battery_nonfinite_and_bool(self):
        for v in (math.nan,math.inf,True,-1,10**400):
            with self.subTest(v=v):
                d=example('battery');d['capacity_mah']=v
                with self.assertRaises(ValueError): battery(d)

    def test_battery_duplicate(self):
        d=example('battery');d['states'][1]['name']='idle'
        with self.assertRaises(ValueError): battery(d)

    def test_bom_formula(self):
        r=bom(example('bom'))
        for k,v in [('material_per_attempt',18),('recurring_per_saleable',27),('nre_per_saleable',2),('total_per_saleable',29)]:
            self.assertAlmostEqual(r[k],v)

    def test_bom_zero_yield(self):
        d=example('bom');d['yield_fraction']=0
        with self.assertRaises(ValueError): bom(d)

    def test_bom_fractional_units(self):
        d=example('bom');d['saleable_units']=1.5
        with self.assertRaises(ValueError): bom(d)

    def test_bom_unknown_field(self):
        d=example('bom');d['yeld_fraction']=.7
        with self.assertRaises(ValueError): bom(d)

    def test_latency_nearest_rank(self):
        r=latency(dict(samples_ms=list(range(100,0,-1)),budget_ms=95,failed_attempts=0))
        self.assertEqual((r['p50_ms'],r['p95_ms'],r['p99_ms']),(50,95,99))
        self.assertAlmostEqual(r['attempts_within_budget_fraction'],.95)
        self.assertEqual(r['gate'],'pass')

    def test_latency_failures_visible(self):
        r=latency(dict(samples_ms=[1],budget_ms=2,failed_attempts=1))
        self.assertEqual(r['gate'],'fail');self.assertEqual(r['attempt_count'],2)
        self.assertAlmostEqual(r['attempts_within_budget_fraction'],.5)

    def test_latency_over_budget(self):
        self.assertEqual(latency(dict(samples_ms=[2,5],budget_ms=3,failed_attempts=0))['gate'],'fail')

    def test_latency_empty(self):
        with self.assertRaises(ValueError): latency(dict(samples_ms=[],budget_ms=2,failed_attempts=0))

    def test_sdk_incomplete(self):
        r=sdk_gate(example('sdk'));self.assertEqual(r['gate'],'incomplete');self.assertEqual(r['required_pending'],['reconnect'])

    def test_sdk_failure_priority(self):
        d=example('sdk');d['checks'][0]['status']='fail'
        self.assertEqual(sdk_gate(d)['gate'],'fail')

    def test_sdk_pass_optional_blocked(self):
        d=example('sdk');d['checks'][1].update(status='pass',evidence='synthetic')
        r=sdk_gate(d);self.assertEqual(r['gate'],'pass');self.assertEqual(r['optional_not_passed'],['export'])

    def test_sdk_missing_evidence(self):
        d=example('sdk');d['checks'][0]['evidence']=''
        with self.assertRaises(ValueError): sdk_gate(d)

    def test_sdk_no_required(self):
        d=example('sdk')
        for row in d['checks']: row['required']=False
        with self.assertRaises(ValueError): sdk_gate(d)

    def test_sdk_duplicate(self):
        d=example('sdk');d['checks'].append(copy.deepcopy(d['checks'][0]))
        with self.assertRaises(ValueError): sdk_gate(d)


class CliTest(unittest.TestCase):
    def run_cli(self,*args):
        return subprocess.run([sys.executable,'-m','wearable_toolkit',*args],cwd=ROOT,text=True,capture_output=True,check=False)

    def test_examples(self):
        for name in ('battery','bom','latency','sdk'):
            with self.subTest(name=name):
                r=self.run_cli(name,f'examples/{name}.json')
                self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(json.loads(r.stdout)['model'],name)

    def test_gate_exit(self):
        r=self.run_cli('sdk','examples/sdk.json','--require-pass')
        self.assertEqual(r.returncode,3,r.stderr);self.assertEqual(json.loads(r.stdout)['gate'],'incomplete')
        self.assertEqual(self.run_cli('latency','examples/latency.json','--require-pass').returncode,0)

    def test_invalid_json(self):
        for payload in ('{"x":1,"x":2}','{"x":NaN}','{broken'):
            with self.subTest(payload=payload), tempfile.TemporaryDirectory() as folder:
                p=Path(folder)/'invalid.json';p.write_text(payload,encoding='utf-8')
                r=self.run_cli('battery',str(p));self.assertEqual(r.returncode,2);self.assertEqual(r.stdout,'')

    def test_missing_input(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(self.run_cli('battery',str(Path(folder)/'missing.json')).returncode,2)


if __name__=='__main__': unittest.main()
