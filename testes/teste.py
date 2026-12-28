#!/usr/bin/env python3
"""Testes do montar.py e do exemplo. Rode: python3 testes/teste.py"""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
import montar  # noqa: E402

EXEMPLO = json.loads((RAIZ / "exemplo" / "familia.json").read_text(encoding="utf-8"))


def com(**troca):
    d = copy.deepcopy(EXEMPLO)
    for p in d["pessoas"]:
        if p["id"] in troca:
            p.update(troca[p["id"]])
    return d


class Conferir(unittest.TestCase):
    def test_exemplo_nao_tem_erro(self):
        erros, _ = montar.conferir(copy.deepcopy(EXEMPLO))
        self.assertEqual(erros, [])

    def test_lugar_que_nao_existe(self):
        d = com(damiana={"nasc": {"ano": 1872, "texto": "x", "lugar": "narnia"}})
        self.assertTrue(any("narnia" in e for e in montar.conferir(d)[0]))

    def test_provado_sem_documento(self):
        d = com(damiana={"ligacao_mae": {"nivel": "provado", "porque": "porque sim"}})
        self.assertTrue(any("sem nenhum documento" in e for e in montar.conferir(d)[0]))

    def test_nivel_inventado(self):
        d = com(damiana={"ligacao_mae": {"nivel": "quase", "porque": "x"}})
        self.assertTrue(any("nível" in e for e in montar.conferir(d)[0]))

    def test_ancestral_de_si_mesmo(self):
        d = com(luzia={"mae": "damiana", "ligacao_mae": {"nivel": "pista", "porque": "x", "falta": "y"}})
        self.assertTrue(any("si mesm" in e for e in montar.conferir(d)[0]))

    def test_mae_jovem_demais_e_so_aviso(self):
        d = com(damiana={"nasc": {"ano": 1856, "texto": "x", "lugar": "cachoeira"}})
        erros, avisos = montar.conferir(d)
        self.assertEqual(erros, [])
        self.assertTrue(any("anos no nascimento" in a for a in avisos))

    def test_nasceu_depois_da_morte_da_mae(self):
        d = com(firmino={"nasc": {"ano": 1945, "texto": "x", "lugar": "cachoeira"}})
        self.assertTrue(any("depois da morte" in a for a in montar.conferir(d)[1]))

    def test_id_repetido(self):
        d = copy.deepcopy(EXEMPLO)
        d["pessoas"].append(dict(d["pessoas"][0]))
        self.assertTrue(any("repetido" in e for e in montar.conferir(d)[0]))


class Vivos(unittest.TestCase):
    def test_sem_obito_e_recente_vira_vivo(self):
        d = com(antonio={"morte": None, "nasc": {"ano": 2000, "texto": "x", "lugar": "campinas"}})
        montar.proteger(d, False)
        self.assertTrue(next(p for p in d["pessoas"] if p["id"] == "antonio")["vivo"])

    def test_vivo_perde_tudo_menos_nome_e_parentesco(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, False)
        p = next(x for x in d["pessoas"] if x["id"] == "paulo")
        self.assertEqual(set(p) - {"id", "nome", "sexo", "vivo", "pai", "mae", "ligacao_pai", "ligacao_mae", "conjuges"}, set())

    def test_compartilhar_tira_o_nome(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, True)
        self.assertNotIn("Marina", json.dumps(d, ensure_ascii=False))

    def test_compartilhar_tira_documento_que_cita_vivo(self):
        d = copy.deepcopy(EXEMPLO)
        d["documentos"].append({"id": "x", "titulo": "Papel", "pessoas": ["marina"]})
        d["livro"].append({"titulo": "T", "texto": ["a"], "fontes": ["x"]})
        montar.proteger(d, True)
        self.assertNotIn("x", [y["id"] for y in d["documentos"]])
        self.assertEqual(d["livro"][-1]["fontes"], [])


class Montagem(unittest.TestCase):
    def test_pagina_sai_inteira(self):
        d = copy.deepcopy(EXEMPLO)
        montar.proteger(d, False)
        h = montar.montar(d)
        self.assertNotIn("__DADOS__", h)
        self.assertNotIn("__GEO__", h)
        self.assertIn("Montalume", h)
        self.assertGreater(len(h), 150000)

    def test_script_fecha_mesmo_com_tag_no_texto(self):
        d = copy.deepcopy(EXEMPLO)
        d["pessoas"][6]["resumo"] = "um </script><script>mau</script> texto"
        montar.proteger(d, False)
        h = montar.montar(d)
        self.assertNotIn("</script><script>mau", h)

    def test_linha_de_comando(self):
        with tempfile.TemporaryDirectory() as t:
            s = Path(t) / "a.html"
            subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "montar.py"),
                            str(RAIZ / "exemplo" / "familia.json"), str(s)], check=True, capture_output=True)
            self.assertGreater(s.stat().st_size, 150000)


class Textos(unittest.TestCase):
    def test_links_internos_existem(self):
        for f in [RAIZ / "SKILL.md", RAIZ / "README.md", *(RAIZ / "referencias").glob("*.md")]:
            for alvo in re.findall(r"\]\((?!https?:|#)([^)]+)\)", f.read_text(encoding="utf-8")):
                self.assertTrue((f.parent / alvo).exists(), f"{f.name} aponta para {alvo}, que não existe")

    def test_skill_tem_frontmatter(self):
        t = (RAIZ / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(t.startswith("---\nname: genealogia-peres-ramos\n"))
        self.assertIn("description:", t.split("---")[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
