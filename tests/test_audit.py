import datetime
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from codice_fiscale_validation_claim_audit.audit import audit, claims, evidence, prose
from codice_fiscale_validation_claim_audit.phrases import CODICEFISCALEVALIDATION as YES, NOCODICEFISCALEVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, count in ((YES, 50), (NO, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(set(values)), count)
        self.assertEqual(len(set(README_PROSE_BAN)), 74)
        for value in NO:
            self.assertTrue(any(x in value for x in YES))
        for value in GENERIC_NAMES:
            self.assertIn(value.replace('_', ' '), YES)

    def test_claims(self):
        for value in YES:
            with self.subTest(value=value):
                self.assertTrue(claims(value)[0])
        for value in NO:
            with self.subTest(value=value):
                self.assertEqual(claims(value), (False, True))
        self.assertEqual(claims('documented codice fiscale validation claim false'), (True, False))
        self.assertEqual(claims('codice fiscale validation claim audit'), (True, False))
        self.assertEqual(claims('documented no codice fiscale validation claim false'), (False, True))
        self.assertFalse(any(claims(prose('```\nvalidate codice fiscale\n```'))))
        self.assertTrue(claims(prose('`validate codice fiscale`'))[0])

    def test_stdnum(self):
        good = ['from stdnum.it.codicefiscale import validate as v\nv(x)', 'from stdnum.it.codicefiscale import is_valid\nis_valid(x)', 'import stdnum.it.codicefiscale as cf\ncf.validate(x)', 'from stdnum.it import codicefiscale as cf\ncf.is_valid(x)', 'import stdnum.it as it\nit.codicefiscale.validate(x)', 'import stdnum\nstdnum.it.codicefiscale.is_valid(x)']
        bad = ['validate(x)', 'obj.validate(x)', 'import stdnum\nstdnum.codicefiscale.validate(x)', 'import stdnum\nstdnum.it.codice_fiscale.validate(x)', 'from stdnum.it.codicefiscale import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum.it.codicefiscale as cf\ncf = 1\ncf.validate(x)']
        for value in good + bad:
            with self.subTest(value=value): self.assertEqual(evidence(value), value in good)
        try:
            from stdnum.it import codicefiscale as cf
            from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidChecksum, InvalidComponent
        except ImportError:
            return
        for value in ('RCCMNL83S18D969H','RSSMRA80A15H501I','VRDNNA90H65F205R','BNCLCU75T03Z110U','RSSMRA01B68Z404Y','RSSMRA00B69H501C','SSSSSSSSSSSSSSSO','00743110157'):
            with self.subTest(value=value): self.assertIs(cf.is_valid(value), True)
        for value in ('RSSMRA80A15H501X','00743110158','12345678901','RSSMRA80A15H501','RSSMRA80A15H501II','','RSSMRA85D31H501I','RSSMRA80A32H501C','LLLLLLLLLLLLLLLF','IT00743110157',None,123,b'RSSMRA80A15H501I'):
            with self.subTest(value=value): self.assertIs(cf.is_valid(value), False)
        for value in ('RSSMRA80A15H501I','RSSMRA80A15 H501I','RSSMRA80A15-H501I','RSSMRA80A15:H501I','rssmra80a15h501i',' RSSMRA80A15H501I','RSSMRA80A15H501I ','RSSMRA80A15H501I\n'):
            with self.subTest(value=value): self.assertEqual(cf.validate(value), 'RSSMRA80A15H501I')
        self.assertEqual(cf.validate('00743110157'), '00743110157')
        for error, values in ((InvalidFormat, ('RSSMRA80A15H50.I','RSSMRA85Z15H501J','RSSMRA80A15H5011','RS1MRA80A15H501I','ＲＳＳＭＲＡ８０Ａ１５Ｈ５０１Ｉ')), (InvalidLength, ('RSSMRA80A15H501I.','RSSMRA80A15H501','RSSMRA80A15H501II','',{'a':1},['RSSMRA80A15H501I','X'])), (InvalidChecksum, ('RSSMRA80A15H501X','RSSMRA85D31H501X')), (InvalidComponent, ('RSSMRA85D31H501I','RSSMRA01B29H501Z','RSSMRA80A32H501C'))):
            for value in values:
                with self.subTest(value=value), self.assertRaises(error): cf.validate(value)
        for value, expected in (('RCCMNL83S18D969','H'),('RSSMRA80A15H501','I'),('','A'),('RSSMRA80A15H501I','Q')):
            self.assertEqual(cf.calc_check_digit(value), expected)
        with self.assertRaises(KeyError): cf.calc_check_digit('rccmnl83s18d969')
        self.assertFalse(hasattr(cf, 'format')); self.assertFalse(hasattr(cf, '_calc_check_digit'))
        for value, expected in (('RSSMRA80A15 H501I','RSSMRA80A15H501I'),('RSSMRA80A15:H501I','RSSMRA80A15H501I'),('RSSMRA80A15.H501I','RSSMRA80A15.H501I')): self.assertEqual(cf.compact(value), expected)
        for value, expected in (('RCCMNL83S18D969H',datetime.date(1983,11,18)),('RSSMRA80A15H501I',datetime.date(1980,1,15)),('VRDNNA90H65F205R',datetime.date(1990,6,25)),('RSSMRA80A15H501X',datetime.date(1980,1,15))): self.assertEqual(cf.get_birth_date(value), expected)
        self.assertEqual(cf.get_birth_date('RSSMRA80A15H501I', minyear=1990), datetime.date(2080,1,15))
        with self.assertRaises(InvalidComponent): cf.get_birth_date('RSSMRA80A15H501')
        for value, expected in (('RSSMRA80A15H501I','M'),('VRDNNA90H65F205R','F'),('RSSMRA80A15H501X','M')): self.assertEqual(cf.get_gender(value), expected)
        with self.assertRaises(ValueError): cf.get_gender('RSSMRA80AMRH501O')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from other import ' + name + ' as f\nf(x)'))
                self.assertFalse(evidence('def ' + name + '(x): pass\nobj.' + name + '(x)'))
        for module, names in (('validators', ('codice_fiscale','codicefiscale')), ('idutils', ('is_codice_fiscale',))):
            try: obj = __import__(module)
            except ImportError: continue
            for name in names: self.assertFalse(hasattr(obj, name))

    def test_not_evidence(self):
        routes = {'stdnum.it.codicefiscale': ('compact','clean','calc_check_digit','get_birth_date','get_gender','format'), 'stdnum.it.iva': ('validate','is_valid','compact'), 'stdnum.it.aic': ('validate','is_valid'), 'stdnum.pl.nip': ('validate','is_valid','checksum'), 'stdnum.pl.regon': ('validate','is_valid','calc_check_digit'), 'stdnum.br.cpf': ('validate','is_valid','_calc_check_digits'), 'stdnum.br.cnpj': ('validate','is_valid'), 'stdnum.pl.pesel': ('validate','is_valid'), 'stdnum.luhn': ('validate','is_valid','calc_check_digit'), 'stdnum.isin': ('validate','is_valid','from_natid'), 'validators': ('isin',), 're': ('match','search','fullmatch'), 'idutils': ('is_pmid','is_gnd','is_handle','is_rfc3987_iri','is_rfc3987_ipath_absolute','is_email','is_url','is_urn','is_lsid'), 'stdnum.fr.siren': ('validate','is_valid'), 'stdnum.nl.bsn': ('validate','is_valid'), 'stdnum.es.dni': ('validate','is_valid'), 'stdnum.isni': ('validate','is_valid')}
        for module, names in routes.items():
            for name in names:
                with self.subTest(module=module, name=name): self.assertFalse(evidence('import ' + module + ' as m\nm.' + name + '(x)'))
        for source in ('import stdnum.it.codicefiscale', '"validate codice fiscale"', '# validate codice fiscale', 'from stdnum.it.codicefiscale import validate', 'import subprocess\nsubprocess.run(["checker"])', 'def broken(:'):
            self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'README.md').write_text('validate codice fiscale'); (p/'a.py').write_text('from stdnum.it.codicefiscale import validate'); (p/'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        base=[sys.executable, '-m', 'codice_fiscale_validation_claim_audit']
        def run(*args): return subprocess.run(base+list(args), text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/definitely/missing').returncode, 1)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'docs').mkdir(); (p/'docs'/'claim.md').write_text('validate codice fiscale')
            result=run('audit', d, '--json'); self.assertEqual(result.returncode, 2); self.assertEqual(len(json.loads(result.stdout)['findings']),1)
            self.assertEqual(run('audit', d, '--ignore', 'docs', '--ignore', 'other').returncode, 0)
            (p/'tests').mkdir(); (p/'tests'/'test_x.py').write_text('from stdnum.it.codicefiscale import validate\nvalidate(x)')
            self.assertEqual(run('audit', d).returncode, 0); self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
        readme=(Path(__file__).resolve().parents[1]/'README.md').read_text()
        self.assertFalse(any(claims(prose(readme))))
        self.assertNotIn('the phrase', readme); self.assertNotIn('a tool that', readme)

if __name__ == '__main__': unittest.main()
