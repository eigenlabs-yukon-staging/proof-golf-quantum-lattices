import hashlib
import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import review_dag as audit


class TestReview(unittest.TestCase):
    def setUp(self):
        self.packet = b'Every reviewer sees the full proof, including inherited supplier.'
        self.ids = ['proof-inherited','proof-consumer','use-consumer','target-consumer','integrity-dependencies']
        self.gate = {'passed':True,'errors':[],'packet_sha256':hashlib.sha256(self.packet).hexdigest(),
                     'packet_bytes':len(self.packet),'state_sha256':'a'*64,'obligation_ids':self.ids}
        self.reports = [self.report(role) for role in audit.ROLES]

    def report(self,role):
        return {'role':role,'packet_sha256':self.gate['packet_sha256'],'state_sha256':self.gate['state_sha256'],
                'votes':[{'id':i,'decision':'accept','reason':'synthetic plumbing fixture'} for i in self.ids]}

    def test_full_packet_and_obligations_reach_independent_reviewers(self):
        def provider(model,system,evidence):
            data = json.loads(evidence)
            self.assertEqual(data['packet'],self.packet.decode())
            self.assertEqual(data['obligation_ids'],self.ids)
            self.assertNotIn('reports',data)
            role = next(r for r in audit.ROLES if f'You are reviewer {r}.' in system)
            return self.report(role)
        result = audit.review(self.gate,self.packet,'Fixture rules','fixture',provider)
        self.assertEqual(result['mathematical_review'],'accepted')
        self.assertEqual(len(result['reports']),3)

    def test_missing_role_or_transitive_edge(self):
        self.assertEqual(audit.aggregate(self.gate,self.reports[:-1])['mathematical_review'],'review_required')
        del self.reports[0]['votes'][2]
        self.assertIn('proof: missing use-consumer',audit.aggregate(self.gate,self.reports)['errors'])

    def test_disagreement_blocks_and_uncertainty_holds(self):
        self.reports[0]['votes'][0]['decision']='reject'
        self.assertEqual(audit.aggregate(self.gate,self.reports)['mathematical_review'],'rejected')
        self.reports[0]['votes'][0]['decision']='uncertain'
        self.assertEqual(audit.aggregate(self.gate,self.reports)['mathematical_review'],'review_required')

    def test_replay_duplicate_and_tampering(self):
        self.reports[2]['packet_sha256']='0'*64
        self.assertEqual(audit.aggregate(self.gate,self.reports)['mathematical_review'],'review_required')
        self.assertEqual(audit.aggregate(self.gate,[self.reports[0]]*3)['mathematical_review'],'review_required')
        with self.assertRaises(ValueError):
            audit.validate_binding(self.gate,self.packet+b'!')

    def test_provider_failure_never_accepts(self):
        def fail(*args):
            raise TimeoutError()
        result=audit.review(self.gate,self.packet,'rules','fixture',fail)
        self.assertEqual(result['mathematical_review'],'review_required')
        self.assertEqual(len(result['failures']),3)

    def test_real_course_inherited_gap_reaches_both_targets(self):
        import lattice_gate
        from unittest.mock import Mock
        def patch(unit):
            return {'title':'Negative control', 'edits':[{'op':'replace','id':unit,
                    'fields':{'proof':['Assumed for this negative control.']}}]}
        parent = {}
        first = lattice_gate.run(lattice_gate.encode({'entry':patch('3.8'),'parent':None}),detail=parent)
        self.assertTrue(first['passed'], first['errors'])
        candidate = {}
        gate = lattice_gate.run(lattice_gate.encode({'entry':patch('6.3'),'parent':parent['state']}),detail=candidate)
        self.assertTrue(gate['passed'],gate['errors'])
        required = {'proof-3_8','proof-6_3','use-1_1','use-1_5','target-1_1','target-1_5'}
        self.assertTrue(required.issubset(gate['obligation_ids']))
        def missing_vote(model,system,evidence):
            packet = json.loads(evidence)
            self.assertIn('Assumed for this negative control.',packet['packet'])
            role = next(r for r in audit.ROLES if f'You are reviewer {r}.' in system)
            votes = [{'id':i,'decision':'accept','reason':'fixture'} for i in packet['obligation_ids']
                     if not (i == 'proof-3_8' and role == 'closure')]
            return {'role':role,'state_sha256':gate['state_sha256'],'packet_sha256':gate['packet_sha256'],'votes':votes}
        provider = Mock(side_effect=missing_vote)
        result = audit.review(gate,candidate['packet'].encode(),'fixture','fixture',provider)
        self.assertEqual(provider.call_count,3)
        self.assertEqual(result['mathematical_review'],'review_required')
        self.assertIn('closure: missing proof-3_8',result['errors'])
