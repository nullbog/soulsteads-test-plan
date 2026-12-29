#!/usr/bin/env python3
"""Metadata-only regression checks using synthetic labels, no product/network actions."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
sys.dont_write_bytecode = True
from check_dispatch_readiness import assess

ROOT = Path(__file__).resolve().parents[1]


class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads((ROOT/'reference/dispatch-prerequisites.json').read_text())
        manifest = json.loads(subprocess.check_output([sys.executable, str(ROOT/'scripts/build_test_manifest.py')], text=True))
        cls.cases = {x['test_id']: x for x in manifest['tests']}

    def scope(self, device='desktop', lane='private-ssh'):
        return {'run_id':'synthetic-run', 'fixture_id':'synthetic-fixture', 'baseline':'source-exact',
                'builds':{'manager':'fixture-sha-a','messaging':'fixture-sha-b','workboard':'fixture-sha-c','agent-runtime':'fixture-sha-d'},
                'lane':lane, 'roles':{'owner':'fixture-owner','worker':'fixture-worker','reviewer':'fixture-reviewer'}, 'device':device}

    def receipt(self, scope, kind, name, status='pass'):
        return {'scope':copy.deepcopy(scope), 'kind':kind, 'name':name, 'status':status,
                'reviewed_by':'fixture-independent-reviewer', 'evidence':['synthetic-record-reference']}

    def approved(self, case, scope):
        return [self.receipt(scope,'preflight',case),self.receipt(scope,'human-gate',case,'approved')]

    def test_approved_but_missing_route_is_blocked(self):
        case='UI-ACCEPT-05';s=self.scope()
        result=assess(self.cases[case],self.contract,s,self.approved(case,s))
        self.assertFalse(result['dispatchable'])
        self.assertIn('matching passed fixture receipt missing: manager-private-route',result['blocked'])

    def test_matching_route_and_native_scope_dispatchable(self):
        case='UI-ACCEPT-05';s=self.scope()
        receipts=self.approved(case,s)+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertTrue(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])

    def test_unrelated_blocker_does_not_serialize_independent_case(self):
        case='UI-ACCEPT-09';s=self.scope(lane='local')
        receipts=[self.receipt(s,'preflight',case)]+[self.receipt(s,'fixture','unrelated-product','blocked')]
        if self.cases[case]['human_gate']:
            receipts.append(self.receipt(s,'human-gate',case,'approved'))
        self.assertTrue(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])

    def test_wrong_build_or_lane_receipt_does_not_qualify(self):
        case='UI-ACCEPT-05';s=self.scope()
        for field,value in [('builds',{'manager':'wrong-build'}),('lane','private-https'),('fixture_id','other-fixture'),('roles',{'owner':'other-owner'})]:
            wrong=copy.deepcopy(s);wrong[field]=value
            receipts=self.approved(case,s)+[self.receipt(wrong,'fixture','manager-private-route'),self.receipt(s,'fixture','registered-native-services')]
            self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'],field)

    def test_waived_or_missing_evidence_is_not_fixture_readiness(self):
        case='UI-ACCEPT-05';s=self.scope()
        for status in ['waived','blocked','fail']:
            receipts=self.approved(case,s)+[self.receipt(s,'fixture','manager-private-route',status),self.receipt(s,'fixture','registered-native-services')]
            self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])
        r=self.receipt(s,'fixture','manager-private-route');r['evidence']=[]
        self.assertFalse(assess(self.cases[case],self.contract,s,self.approved(case,s)+[r,self.receipt(s,'fixture','registered-native-services')])['dispatchable'])

    def test_emulation_cannot_qualify_combined_phone_lane(self):
        case='UI-ACCEPT-18';s=self.scope('emulated-phone')
        receipts=self.approved(case,s)+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])
        phone=self.scope('physical-phone')
        self.assertFalse(assess(self.cases[case],self.contract,phone,receipts)['dispatchable'])
        proper=self.approved(case,phone)+[self.receipt(phone,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertTrue(assess(self.cases[case],self.contract,phone,proper)['dispatchable'])

    def test_conflicting_scoped_receipts_and_missing_named_build_are_blocked(self):
        case='UI-ACCEPT-05';s=self.scope()
        correct=self.approved(case,s)+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertFalse(assess(self.cases[case],self.contract,s,correct+[self.receipt(s,'fixture','manager-private-route','fail')])['dispatchable'])
        s['builds']={'manager':'fixture-sha-a'}
        receipts=self.approved(case,s)+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])

    def test_human_gate_and_independent_roles_are_separate(self):
        case='UI-ACCEPT-18';s=self.scope('physical-phone')
        receipts=[self.receipt(s,'preflight',case)]+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])
        s['roles']['reviewer']=s['roles']['worker']
        receipts=self.approved(case,s)+[self.receipt(s,'fixture',key) for key in self.contract['cases'][case]['required_receipts']]
        self.assertFalse(assess(self.cases[case],self.contract,s,receipts)['dispatchable'])

    def test_local_goal_receipts_cannot_qualify_the_hosted_lane(self):
        case = 'HARN-GOAL-02'
        local = self.scope(lane='local')
        local.update(variant='local', model='fixture-local-model')
        local['builds'] = {name: f'synthetic-{name}' for name in self.contract['cases'][case]['required_build_keys']}
        local['roles'] = {'operator': 'fixture-operator', 'reviewer': 'fixture-reviewer'}
        requirements = self.contract['cases'][case]['required_receipts']
        local_receipts = self.approved(case, local) + [self.receipt(local, 'fixture', key) for key in requirements]
        self.assertTrue(assess(self.cases[case], self.contract, local, local_receipts)['dispatchable'])

        hosted = copy.deepcopy(local)
        hosted.update(lane='provider', variant='provider', model='fixture-hosted-model')
        hosted_receipts = self.approved(case, hosted) + [
            self.receipt(hosted, 'fixture', key) for key in requirements if key != 'approved-model-destination-and-budget'
        ]
        result = assess(self.cases[case], self.contract, hosted, local_receipts + hosted_receipts)
        self.assertFalse(result['dispatchable'])
        self.assertIn('matching passed fixture receipt missing: approved-model-destination-and-budget', result['blocked'])

    def test_reviewed_suite_restore_requires_the_selected_engine_and_restore_fixture(self):
        case = 'SUITE-RUN-09'
        scope = self.scope(lane='podman')
        scope['variant'] = 'podman'
        rule = self.contract['cases'][case]
        scope['builds'] = {name: f'synthetic-{name}' for name in [*rule['required_build_keys'], 'podman']}
        scope['roles'] = {name: f'fixture-{name}' for name in rule['required_roles']}
        receipts = self.approved(case, scope) + [
            self.receipt(scope, 'fixture', key) for key in rule['required_receipts'] if key != 'independent-restore-targets'
        ]
        result = assess(self.cases[case], self.contract, scope, receipts)
        self.assertFalse(result['dispatchable'])
        self.assertIn('matching passed fixture receipt missing: independent-restore-targets', result['blocked'])
        receipts.append(self.receipt(scope, 'fixture', 'independent-restore-targets'))
        self.assertTrue(assess(self.cases[case], self.contract, scope, receipts)['dispatchable'])

        mismatched = dict(scope, variant='docker')
        result = assess(self.cases[case], self.contract, mismatched, receipts)
        self.assertIn('variant must match the selected lane', result['blocked'])

    def test_new_package_private_and_session_cases_require_scoped_fixtures(self):
        for case, variant in [('CHAT-PACKAGE-01', 'local'), ('MSG-PRIVATE-01', 'ula'), ('CHAT-MENU-05', 'matrix')]:
            with self.subTest(case=case):
                rule = self.contract['cases'][case]
                scope = self.scope(lane='local')
                scope['variant'] = variant
                scope['builds'] = {name: f'fixture-{name}' for name in rule['required_build_keys']}
                scope['roles'] = {name: f'fixture-{name}' for name in rule['required_roles']}
                records = [self.receipt(scope, 'preflight', case)]
                if self.cases[case]['human_gate']:
                    records.append(self.receipt(scope, 'human-gate', case, 'approved'))
                records += [self.receipt(scope, 'fixture', key) for key in rule['required_receipts']]
                self.assertTrue(assess(self.cases[case], self.contract, scope, records)['dispatchable'])
                self.assertFalse(assess(self.cases[case], self.contract, scope, records[:-1])['dispatchable'])
                self.assertFalse(assess(self.cases[case], self.contract, dict(scope, variant='wrong'), records)['dispatchable'])
                if self.cases[case]['human_gate']:
                    without_approval = [record for record in records if record['kind'] != 'human-gate']
                    self.assertFalse(assess(self.cases[case], self.contract, scope, without_approval)['dispatchable'])

if __name__=='__main__':
    unittest.main()
