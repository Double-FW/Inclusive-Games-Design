import json, sys, unittest
from pathlib import Path
from urllib.parse import unquote
import re
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P))
import build_reference as b
import chunk_sources as c
import eval_retrieval as e
import eval_v2 as v
class DomainContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv=json.loads((P/'Source_Inventory.json').read_text())
        cls.chunks=e.load_chunks(P/'chunk_manifest.json')
        cls.paths={s['path'] for s in cls.inv['sources']}
        cls.name=cls.inv['source_repository'].split('/')[-1]
    def test_selection_excludes_operating_material_and_dependencies(self):
        self.assertFalse({'README.md','AGENTS.md'} & self.paths)
        self.assertFalse(set(self.inv['dependency_blobs']) & self.paths)
        self.assertEqual(b.candidates('HEAD'),self.paths|set(b.CONFIG['reviewed_exclusions']))
        if self.name.startswith('Inclusive_customer'):
            self.assertEqual(len(self.paths),8)
            self.assertIn('Shopping_Service_Handoff_Record.md',self.paths)
        elif self.name.startswith('Data_Ethics'):
            self.assertEqual(len(self.paths),3)
            self.assertIn('CUSTOMER RESEARCH FRAMEWORK.md',self.inv['dependency_blobs'])
        else:
            self.assertEqual(len(self.paths),7)
            self.assertIn('Double_FW_Games_Resource_Map.md',self.inv['dependency_blobs'])
    def test_domain_identifiers_and_qualifications(self):
        owners={}
        for chunk in self.chunks:
            for ident in chunk['owned_record_ids']:
                self.assertIn(ident,chunk['record_ids'])
                owners.setdefault(ident,[]).append(chunk)
        engine=v.FieldedLexical(self.chunks)
        if self.name.startswith('Inclusive_customer'):
            expected={f'C{i:02d}' for i in range(11)}
            self.assertEqual(set(owners),expected)
            for chunks in owners.values():
                self.assertEqual(len(chunks),1)
                self.assertEqual(chunks[0]['source_path'],'Inclusive_Customer_Lifecycle_Mapping_and_Flow.md')
                self.assertIn('**Customer outcome:**',chunks[0]['text'])
            first=next(chunk for chunk in self.chunks if chunk['canonical_record_id']=='C00')
            self.assertIn('To be confirmed',first['declared_metadata']['licence_status'])
            self.assertTrue(all('fictional' in chunk['authority'] or 'blank' in chunk['authority'] for chunk in self.chunks if chunk['source_path']=='Shopping_Journey_Examples.md'))
        elif self.name.startswith('Data_Ethics'):
            expected={f'ATD-{i:02d}' for i in range(1,17)}
            self.assertEqual(set(owners),expected)
            for chunks in owners.values():
                self.assertTrue(all(chunk['heading_path'][-1]=='12. Referral matrix for people and automated systems' for chunk in chunks))
                self.assertTrue(all('None means legal clearance' in chunk['text'] for chunk in chunks))
            illustrative=[chunk for chunk in self.chunks if 'ATD-EXAMPLE-001' in chunk['text']]
            self.assertTrue(illustrative)
            self.assertTrue(all('fictional' in chunk['authority'] for chunk in illustrative))
        else:
            expected={f'T{i:02d}' for i in range(1,14)}
            self.assertEqual(set(owners),expected)
            for chunks in owners.values():
                self.assertTrue(all(chunk['source_path']=='Accessible_Game_Technology_Selection_and_Agent_Routing_Guide.md' for chunk in chunks))
            self.assertTrue(all(chunk['canonical_record_id'] is None for chunk in owners['T02']))
            prompts=[chunk for chunk in self.chunks if 'Ready-to-use instruction' in chunk['heading_path'][-1]]
            self.assertTrue(prompts)
            self.assertTrue(all('not runtime authority' in chunk['authority'] for chunk in prompts))
        for ident,chunks in owners.items():
            self.assertIn(engine.retrieve(f'Find {ident}',1)[0],{ch['chunk_id'] for ch in chunks})
        self.assertTrue(all(chunk['approval_status']=='unknown' for chunk in self.chunks))
    def test_reject_duplicate_declarations(self):
        with self.assertRaises(ValueError):
            c.split_frontmatter(['---','status: draft','status: approved','---'])
    def test_package_and_root_navigation(self):
        for path in [P/'README.md',P/'RAG_Answer_Governance.md',P/'RAG_Ingestion_Specification.md',P/'RAG_Evaluation_Framework.md']:
            for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)',path.read_text()):
                if '://' not in link and not link.startswith('#'):
                    self.assertTrue((path.parent/unquote(link.split('#')[0])).exists(),(path,link))
        for root in ['README.md','AGENTS.md']:
            text=(P.parent/root).read_text()
            self.assertIn('RAG%20Server%20Documentation/README.md',text)
if __name__=='__main__':unittest.main()
