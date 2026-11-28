"""Offline support routing experiment. Never a production triage service."""
import re
import unittest

TEAMS = {'access': ('password', 'login', 'access', 'account'),
         'reliability': ('outage', 'unavailable', 'latency', 'timeout'),
         'billing': ('invoice', 'billing', 'payment')}

def route(text):
    words = set(re.findall(r'[a-z]+', text.lower()))
    matches = sorted(team for team, keys in TEAMS.items() if words.intersection(keys))
    urgent = bool(words.intersection({'outage', 'unavailable'}))
    return {'team': matches[0] if len(matches) == 1 else 'human-review',
            'priority': 'urgent' if urgent else 'normal',
            'review_required': len(matches) != 1 or urgent,
            'matched_teams': matches}

class Tests(unittest.TestCase):
    def test_access(self): self.assertEqual(route('LOGIN failure')['team'], 'access')
    def test_boundary(self): self.assertEqual(route('accessory broken')['team'], 'human-review')
    def test_billing(self): self.assertEqual(route('invoice missing')['team'], 'billing')
    def test_reliability(self): self.assertEqual(route('timeout observed')['team'], 'reliability')
    def test_unknown(self): self.assertTrue(route('printer')['review_required'])
    def test_empty(self): self.assertTrue(route('')['review_required'])
    def test_ambiguous(self): self.assertEqual(route('login timeout')['team'], 'human-review')
    def test_urgent_review(self): self.assertTrue(route('outage')['review_required'])
    def test_urgent_priority(self): self.assertEqual(route('outage')['priority'], 'urgent')
    def test_no_substring_urgent(self): self.assertEqual(route('outages')['priority'], 'normal')
    def test_deterministic(self): self.assertEqual(route('billing login'), route('login billing'))
    def test_no_text_echo(self): self.assertNotIn('secret', str(route('secret password')))

if __name__ == '__main__': unittest.main()
