"""The bundled reference case must rebuild without bypassing floor coverage."""
import copy,json,unittest
from pathlib import Path
from floor_boundaries import FloorBoundaryError,normalize_floor_boundaries
from floor_connection_checks import check_floor_connections
ROOT=Path(__file__).resolve().parents[2]
CASE=ROOT/'assets/reference-cases/jujian-champagne-pearl/data/case.json'
class ReferenceFloorRebuild(unittest.TestCase):
 def setUp(self):self.case=json.loads(CASE.read_text(encoding='utf-8'))
 def test_full_coverage_preserves_source_layout_and_is_idempotent(self):
  before=copy.deepcopy(self.case)
  check_floor_connections(self.case['model'],self.case['initialState']['walls'])
  normalized,report=normalize_floor_boundaries(self.case)
  self.assertEqual(report['status'],'pass');self.assertEqual(report['unresolvedGapMm2'],0)
  self.assertEqual(normalized['initialState'],before['initialState'])
  for key in ('footprint','width','depth','height'):self.assertEqual(normalized['model'][key],before['model'][key])
  self.assertEqual(self.case,before)
  self.assertEqual(normalize_floor_boundaries(normalized)[0],normalized)
  self.assertTrue(report['exactSharedEdges']);self.assertEqual(report['toleranceMm'],120)
 def test_external_finish_strips_are_not_usable_room_islands(self):
  normalized,report=normalize_floor_boundaries(self.case)
  expected={s['id'] for s in self.case['floorBoundaryPolicy']['retainConnections']}
  self.assertEqual({p['id'] for p in normalized['model']['floorConnections']},expected)
  self.assertTrue(all(r['scope']=='finish only; not a usable room or path' for r in report['retainedConnections']))
 def test_removing_aperture_repairs_reproduces_rejected_gap(self):
  bad=copy.deepcopy(self.case)
  bad['model']['floorConnections']=[p for p in bad['model']['floorConnections'] if int(p['id'].split('-')[1])<9]
  bad['floorBoundaryPolicy']['retainConnections']=[p for p in bad['floorBoundaryPolicy']['retainConnections'] if p['id']!='FC-15']
  with self.assertRaises(FloorBoundaryError) as hit:normalize_floor_boundaries(bad)
  self.assertGreater(hit.exception.report['unresolvedGapMm2'],250000)
if __name__=='__main__':unittest.main()
