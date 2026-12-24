import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import declaude as d  # noqa: E402

LOJA = RAIZ / "tarefas" / "loja"


def rodar(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        cod = d.main(list(args))
    return cod, out.getvalue(), err.getvalue()


def motor(corpo):
    """Motor de mentira: um programa Python que lê o pedido e responde."""
    return {"comando": [sys.executable, "-c", "import sys,os;p=sys.stdin.read();" + corpo], "remover_env": ["CHAVE_TESTE"]}


CERTO = json.dumps(json.loads((LOJA / "gabarito.json").read_text(encoding="utf-8")))
BOM = motor("print('REPROVADO: soma' if '360' in p and p.startswith('Você confere') else 'APROVADO' if p.startswith('Você confere') else %r)" % CERTO)
CARIMBO = motor("print('APROVADO' if p.startswith('Você confere') else %r)" % CERTO)
QUEBRADO = motor("sys.exit(3)")
RUIM = motor("print('{\"pedidos\": []}')")


class Missao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.pasta = Path(self.tmp.name) / "m"

    def tearDown(self):
        self.tmp.cleanup()

    def missao(self, motores, **kw):
        with contextlib.redirect_stdout(io.StringIO()):
            return d.missao(self.pasta, LOJA, motores, "pt", limite=20, **kw)

    def test_dois_motores_bons_provam_os_sete(self):
        r = self.missao({"a": BOM, "b": BOM})
        self.assertTrue(all(ok for ok, _ in r.values()), r)
        self.assertEqual(list(r), ["N%d" % i for i in range(1, 8)])

    def test_sem_aprovacao_nada_e_aplicado(self):
        self.missao({"a": BOM, "b": BOM})
        self.assertTrue((self.pasta / "proposta.json").exists())
        self.assertFalse((self.pasta / "resultado-final.json").exists())

    def test_com_aprovacao_aplica(self):
        self.missao({"a": BOM, "b": BOM}, aprovar=lambda: True)
        self.assertTrue((self.pasta / "resultado-final.json").exists())

    def test_segundo_quebrado_derruba_3_e_5(self):
        r = self.missao({"a": BOM, "b": QUEBRADO})
        self.assertFalse(r["N2"][0] or r["N3"][0] or r["N5"][0] or r["N6"][0])

    def test_resposta_errada_nao_passa(self):
        r = self.missao({"a": BOM, "b": RUIM})
        self.assertTrue(r["N2"][0])
        self.assertFalse(r["N3"][0])

    def test_revisor_que_aprova_tudo_reprova_no_n6(self):
        r = self.missao({"a": BOM, "b": CARIMBO})
        self.assertFalse(r["N6"][0])

    def test_derrubar_escolhe_quem_cai(self):
        r = self.missao({"a": BOM, "b": BOM}, derrubar="b")
        self.assertIn("b parou; a assumiu", r["N5"][1])

    def test_nenhum_certo(self):
        r = self.missao({"a": RUIM, "b": RUIM})
        self.assertFalse(r["N6"][0] or r["N7"][0])


class Pecas(unittest.TestCase):
    def test_chave_de_api_sai_do_ambiente(self):
        os.environ["CHAVE_TESTE"] = "x"
        try:
            saida, erro, _ = d.chamar(motor("print(os.environ.get('CHAVE_TESTE','ausente'))"), "", 20)
        finally:
            del os.environ["CHAVE_TESTE"]
        self.assertEqual((saida.strip(), erro), ("ausente", ""))

    def test_tempo_limite(self):
        _, erro, _ = d.chamar(motor("import time;time.sleep(5)"), "", 1)
        self.assertIn("passou de", erro)

    def test_json_dentro_de_cerca(self):
        self.assertEqual(d.extrair_json('Aqui {x}:\n```json\n{"a": 1}\n```'), {"a": 1})
        self.assertIsNone(d.extrair_json("nada"))

    def test_erro_plantado_muda_o_resultado(self):
        for p in ("loja", "shop", "tienda"):
            g = json.loads((RAIZ / "tarefas" / p / "gabarito.json").read_text(encoding="utf-8"))
            self.assertNotEqual(d.estragar(g), g)

    def test_gabaritos_fecham_a_conta(self):
        for p in ("loja", "shop", "tienda"):
            g = json.loads((RAIZ / "tarefas" / p / "gabarito.json").read_text(encoding="utf-8"))
            linha = (RAIZ / "tarefas" / p / "entrada.txt").read_text(encoding="utf-8").splitlines()[0]
            precos = {n.strip(): int(v) for n, v in re.findall(r"([^:,]+?) (\d+)", linha.split(":", 1)[1])}
            lista = next(v for v in g.values() if isinstance(v, list))
            soma = 0
            for ped in lista:
                itens = next(v for v in ped.values() if isinstance(v, dict))
                self.assertEqual(sum(precos[i] * q for i, q in itens.items()), ped["total"])
                soma += ped["total"]
            self.assertIn(soma, g.values())


class Comandos(unittest.TestCase):
    def test_nota_em_sequencia(self):
        self.assertEqual(d.avaliar([True, True, False, True, False, False, False]), (2, [3]))
        cod, out, _ = rodar("nota", "--respostas", "ssnsnnn")
        self.assertEqual(cod, 0)
        self.assertIn("2 de 7", out)
        self.assertIn("N3", out)

    def test_nota_invalida(self):
        self.assertEqual(rodar("nota", "--respostas", "ss")[0], 2)

    def test_simulado_nos_tres_idiomas(self):
        for lang, frase in (("pt", "SIMULADO"), ("en", "SIMULATED"), ("es", "SIMULADO")):
            with tempfile.TemporaryDirectory() as tmp:
                cod, out, _ = rodar("missao", "--simulado", "--lang", lang, "--saida", tmp + "/m")
                self.assertEqual(cod, 0, out)
                self.assertIn(frase, out)
                self.assertNotRegex(out, "Provado nesta|Proven in|Probado en")
                rel = json.loads(Path(tmp, "m", "relatorio.json").read_text(encoding="utf-8"))
                self.assertTrue(rel["simulado"])
                self.assertFalse(any(n["provado"] for n in rel["niveis"].values()))

    def test_nao_escreve_por_cima(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(rodar("missao", "--simulado", "--saida", tmp)[0], 2)

    def test_textos_completos_nos_tres_idiomas(self):
        for chave, v in d.T.items():
            self.assertEqual(set(v), {"pt", "en", "es"}, chave)
            campos = [set(re.findall(r"\{(\w+)\}", x)) for x in v.values()]
            self.assertTrue(campos[0] == campos[1] == campos[2], chave)
        for n in d.carregar_niveis():
            for campo in ("nome", "pergunta", "passo"):
                self.assertEqual(set(n[campo]), {"pt", "en", "es"})


if __name__ == "__main__":
    unittest.main()
