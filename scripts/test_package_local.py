"""The archive takes the Skill version; the workbench build keeps its own number. No archive is written here."""
import json,tempfile,unittest
from pathlib import Path
from package_local import versions

def tree(root,skill='1.2.3',readme='1.2.3',workbench='0.9.0'):
 (root/'assets/h5').mkdir(parents=True)
 (root/'SKILL.md').write_text('---\nmetadata:\n  version: "%s"\n---\n'%skill,encoding='utf-8')
 for name in ('README.md','README.zh.md'):(root/name).write_text('Version '+readme,encoding='utf-8')
 (root/'assets/h5/version.json').write_text(json.dumps({'version':workbench}),encoding='utf-8')
 return root

class PackageVersionTests(unittest.TestCase):
 def test_skill_and_workbench_versions_may_differ(self):
  with tempfile.TemporaryDirectory() as tmp:
   skill,workbench=versions(tree(Path(tmp)));self.assertEqual((skill,workbench['version']),('1.2.3','0.9.0'))
 def test_a_readme_left_on_another_version_stops_packaging(self):
  with tempfile.TemporaryDirectory() as tmp:
   with self.assertRaises(SystemExit):versions(tree(Path(tmp),readme='1.2.2'))
 def test_this_repository_can_be_packaged(self):
  versions()
if __name__=='__main__':unittest.main()
