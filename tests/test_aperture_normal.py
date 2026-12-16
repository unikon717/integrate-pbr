"""Portable synthetic test of the production Python generator; no game assets."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def rows(mask):
    return (mask.astype(np.int64) @ (1 << np.arange(16))).tolist()


class ApertureNormalTest(unittest.TestCase):
    def test_both_policies_and_protected_uv(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            assets = []
            expected = {}
            for i, hole in enumerate(((5, 10, 4, 9), (3, 7, 7, 12))):
                x0, x1, y0, y1 = hole
                mask = np.zeros((16, 16), bool)
                mask[y0:y1, x0:x1] = True
                protected = np.zeros_like(mask)
                protected[:5] = True
                source = np.full((16, 16, 4), (100, 80, 60, 255), np.uint8)
                source[mask, 3] = 0
                path = root / f'panel{i}.png'
                Image.fromarray(source).save(path)
                for version in (1, 2):
                    key = f'fixture:block/panel{i}_v{version}'
                    proof = {'policy': f'enclosed_hole_rgb_v{version}',
                             'hole_rows': rows(mask), 'side_rows': rows(protected)}
                    evidence = {'surface_profile': 'trapdoor_hole_normal',
                                'category': 'hinged_panel', 'material': 'hinged_panel',
                                'processing': 'formal_specular', 'part': 'surface',
                                'evidence': ['synthetic fixture'], 'specular_style': 'trapdoor_hole_rgb_v1',
                                'supported_channels': ['n'], 'trapdoor_hole_normal': proof}
                    assets.append({'texture_key': key, 'owner_mod_id': 'fixture', 'owner_version': '1',
                                   'block_ids': ['fixture:panel'], 'item_ids': ['fixture:panel'],
                                   'model_refs': ['fixture:block/panel'], 'source_pack': 'synthetic',
                                   'png_path': str(path), 'requested_channels': ['n'],
                                   'layout_policy': 'template_applied_by_user',
                                   'tag_evidence': 'synthetic frozen semantic route proof',
                                   **{k:evidence[k] for k in ('surface_profile','category','material','processing','part')},
                                   'surface_evidence': evidence})
                    h = np.pad(mask.astype(np.int8), 1)
                    dx = h[1:-1, 2:] - h[1:-1, :-2]
                    dy = h[2:, 1:-1] - h[:-2, 1:-1]
                    length = np.hypot(dx, dy)
                    enabled = (length > 0) & ~mask & ~protected
                    normal = np.full((16, 16, 3), (128, 128, 255), np.uint8)
                    strength = .125 * version
                    normal[enabled,:2] = np.floor((1+np.stack((dx[enabled],dy[enabled]),1)*strength/length[enabled,None])*127.5+.5).astype(np.uint8)
                    expected[key] = (normal, proof['policy'], path, source.copy())
            job = {'schema':'intergratepbr_job_v2', 'job_id':'synthetic-aperture',
                   'mods':{}, 'output_dir':str(root/'output'), 'model_root':str(ROOT/'models'),
                   'sam2_source':str(root/'not-installed'), 'model_profile':'legacy_spbr_v1',
                   'generation_components': {'production_contract':'0.2.6-native16-planks-height-normal-v1',
                                             'trapdoor_aperture_policy':'enclosed_hole_rgb_v2'},
                   'assets':assets}
            job_path=root/'job.json'
            job_path.write_text(json.dumps(job))
            subprocess.run([sys.executable, str(ROOT/'pbr_surface_diagnostic.py'), '--generate-job', str(job_path)], check=True)
            result=json.loads((root/'output'/'result.json').read_text())
            self.assertEqual(set(result['trapdoor_hole_normal']),set(expected))
            self.assertEqual(len(list((root/'output').rglob('*.png'))),len(expected))
            for key,(normal,policy,path,source) in expected.items():
                self.assertEqual(result['trapdoor_hole_normal'][key],policy)
                with Image.open(root/'output'/'assets'/'fixture'/'textures'/(key.split(':')[1]+'_n.png')) as image:
                    self.assertEqual(image.mode,'RGB')
                    np.testing.assert_array_equal(np.asarray(image),normal)
                with Image.open(path) as image:
                    np.testing.assert_array_equal(np.asarray(image),source)


if __name__=='__main__':
    unittest.main()
