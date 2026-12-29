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

    def test_release_needs_its_own_native_attempt_and_qualification_receipts(self):
        case = 'CHAT-PACKAGE-02'
        scope = self.scoped_fixture(case, 'first-release')
        receipts = self.scoped_receipts(case, scope)
        self.assertTrue(assess(self.cases[case], self.contract, scope, receipts)['dispatchable'])
        for key in ('native-run-and-attempt', 'github-release-record', 'qualification-only-run'):
            with self.subTest(receipt=key):
                other = copy.deepcopy(receipts)
                stale = next(record for record in other if record['name'] == key)
                stale['scope']['builds']['native-aggregate'] = 'different-attempt'
                result = assess(self.cases[case], self.contract, scope, other)
                self.assertFalse(result['dispatchable'])
                self.assertIn('matching passed fixture receipt missing: ' + key, result['blocked'])

    def test_release_tracks_workflow_revision_separately_from_sdk(self):
        case = 'CHAT-PACKAGE-02'
        scope = self.scoped_fixture(case, 'first-release')
        receipts = self.scoped_receipts(case, scope)
        self.assertNotEqual(scope['builds']['qualification-workflow'], scope['builds']['chat-connector'])
        self.assertTrue(assess(self.cases[case], self.contract, scope, receipts)['dispatchable'])
        qualification = next(r for r in receipts if r['name'] == 'qualification-only-run')
        qualification['scope']['builds']['qualification-workflow'] = 'old-workflow'
        result = assess(self.cases[case], self.contract, scope, receipts)
        self.assertIn('matching passed fixture receipt missing: qualification-only-run', result['blocked'])
        del scope['builds']['qualification-workflow']
        result = assess(self.cases[case], self.contract, scope, self.scoped_receipts(case, scope))
        self.assertIn('required product build identities missing', result['blocked'])

    def test_configuration_checks_keep_native_and_feature_variants_separate(self):
        for case, variants in [('ROUTER-SERVICE-01', ('linux', 'macos')),
                               ('MSG-CONFIG-01', ('default', 'reduced'))]:
            self.assertEqual(self.cases[case]['variants'], list(variants))
            for variant, other in [variants, variants[::-1]]:
                with self.subTest(case=case, variant=variant):
                    scope = self.scoped_fixture(case, variant)
                    receipts = self.scoped_receipts(case, scope)
                    self.assertTrue(assess(self.cases[case], self.contract, scope, receipts)['dispatchable'])
                    for record in receipts:
                        if record['kind'] == 'fixture':
                            record['scope']['variant'] = other
                            result = assess(self.cases[case], self.contract, scope, receipts)
                            self.assertIn('matching passed fixture receipt missing: ' + record['name'],
                                          result['blocked'])
                            record['scope']['variant'] = variant

    def test_native_notice_evidence_is_product_specific(self):
        case = 'NATIVE-NOTICES-01'
        for variant in ('forge', 'gateway', 'manager', 'messaging', 'router', 'workboard'):
            with self.subTest(variant=variant):
                scope = self.scoped_fixture(case, variant)
                receipts = self.scoped_receipts(case, scope)
                missing = assess(self.cases[case], self.contract, scope, receipts)
                self.assertIn('requested variant has no matching product build', missing['blocked'])
                scope['builds'][variant] = 'reviewed-build'
                receipts = self.scoped_receipts(case, scope)
                self.assertTrue(assess(self.cases[case], self.contract, scope, receipts)['dispatchable'])
                mac = next(record for record in receipts if record['name'] == 'native-mac-artifacts')
                mac['scope']['variant'] = 'different-product'
                result = assess(self.cases[case], self.contract, scope, receipts)
                self.assertIn('matching passed fixture receipt missing: native-mac-artifacts', result['blocked'])

    def scoped_fixture(self, case, variant, lane='local'):
        rule = self.contract['cases'][case]
        scope = self.scope(lane=lane)
        scope['variant'] = variant
        build_keys = [*rule['required_build_keys']]
        if rule.get('lane_build'):
            build_keys.append(lane)
        scope['builds'] = {key: f'fixture-{key}' for key in build_keys}
        scope['roles'] = {role: f'fixture-{role}' for role in rule['required_roles']}
        if 'variant_model' in rule:
            scope['model'] = rule['variant_model'][variant]
        return scope

    def scoped_receipts(self, case, scope):
        receipts = [self.receipt(scope, 'preflight', case)]
        if self.cases[case]['human_gate']:
            receipts.append(self.receipt(scope, 'human-gate', case, 'approved'))
        return receipts + [
            self.receipt(scope, 'fixture', key)
            for key in self.contract['cases'][case]['required_receipts']
        ]

    def test_scoped_chat_and_harness_cases_require_each_fixture(self):
        variants = {
            'CHAT-SLACK-01': ['linked-slash', 'message-shortcut'],
            'CHAT-MM-01': ['legacy', 'aliases'],
            'MSG-DISCORD-01': ['local'],
            'MSG-SLACK-01': ['qwen38'],
            'HARN-WORK-01': ['local'],
            'SUITE-WORK-01': ['docker', 'podman'],
            'HARN-EDIT-01': ['qwen38'],
            'HARN-ACP-QUEST-01': ['qwen38'],
            'MSG-QUEST-01': ['qwen38'],
            'SUITE-BG-01': ['docker', 'podman'],
            'HARN-DOCTOR-01': ['offline'],
            'HARN-DOCTOR-02': ['qwen38', 'qwen4', 'halogen-qwen3-8-flash-next'],
            'HARN-ROLE-01': ['synthetic'],
            'HARN-ROLE-02': ['synthetic'],
            'HARN-ACP-REMOVE-01': ['synthetic'],
            'HARN-TTY-QUEST-01': ['qwen38', 'qwen4', 'halogen-qwen3-8-flash-next'],
            'HARN-TTY-QUEST-02': ['synthetic'],
        }
        for case, selected_variants in variants.items():
            self.assertEqual(self.cases[case]['variants'], selected_variants)
            for variant in selected_variants:
                with self.subTest(case=case, variant=variant):
                    lane = variant if variant in ('docker', 'podman') else 'local'
                    scope = self.scoped_fixture(case, variant, lane)
                    records = self.scoped_receipts(case, scope)
                    self.assertTrue(assess(self.cases[case], self.contract, scope, records)['dispatchable'])
                    for index, record in enumerate(records):
                        incomplete = records[:index] + records[index + 1:]
                        self.assertFalse(
                            assess(self.cases[case], self.contract, scope, incomplete)['dispatchable'],
                            record['name'],
                        )

    def test_harness_route_and_terminal_require_the_exact_model_id(self):
        for case in ('HARN-DOCTOR-02', 'HARN-TTY-QUEST-01'):
            with self.subTest(case=case):
                variant = 'halogen-qwen3-8-flash-next'
                scope = self.scoped_fixture(case, variant)
                self.assertEqual(scope['model'], 'halogen-qwen3.8-flash-next')
                wrong = dict(scope, model=variant)
                result = assess(self.cases[case], self.contract, wrong, self.scoped_receipts(case, wrong))
                self.assertIn('variant requires its exact served model ID', result['blocked'])

    def test_suite_work_and_background_require_matching_engine_evidence(self):
        for case in ('SUITE-WORK-01', 'SUITE-BG-01'):
            with self.subTest(case=case):
                docker = self.scoped_fixture(case, 'docker', 'docker')
                podman = self.scoped_fixture(case, 'podman', 'podman')
                docker_results = self.scoped_receipts(case, docker)
                self.assertFalse(assess(self.cases[case], self.contract, podman, docker_results)['dispatchable'])
                wrong_variant = dict(docker, variant='podman')
                rejected = assess(self.cases[case], self.contract, wrong_variant,
                                  self.scoped_receipts(case, wrong_variant))
                self.assertIn('variant must match the selected lane', rejected['blocked'])
                missing_engine = copy.deepcopy(podman)
                del missing_engine['builds']['podman']
                rejected = assess(self.cases[case], self.contract, missing_engine,
                                  self.scoped_receipts(case, missing_engine))
                self.assertIn('missing build identity for selected engine', rejected['blocked'])

    def test_workspace_question_gate_requires_exact_model_and_distinct_decisions(self):
        case = 'MSG-QUEST-01'
        scope = self.scoped_fixture(case, 'qwen38')
        records = self.scoped_receipts(case, scope)
        unrelated = dict(scope, fixture_id='other-browser')
        records = [
            self.receipt(unrelated, 'fixture', record['name'])
            if record['name'] == 'independent-question-and-file-approval' else record
            for record in records
        ]
        result = assess(self.cases[case], self.contract, scope, records)
        self.assertIn('matching passed fixture receipt missing: independent-question-and-file-approval',
                      result['blocked'])
        wrong_model = dict(scope, model='some-other-model')
        result = assess(self.cases[case], self.contract, wrong_model,
                        self.scoped_receipts(case, wrong_model))
        self.assertIn('variant requires its exact served model ID', result['blocked'])

if __name__=='__main__':
    unittest.main()
