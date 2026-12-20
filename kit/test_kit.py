"""Testes do kit: rode com  python3 -m unittest -v  dentro de kit/."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

import motor  # noqa: E402
import posicao  # noqa: E402
import repeticoes  # noqa: E402
import troca_motor  # noqa: E402


class Motor(unittest.TestCase):
    def test_conta_pares(self):
        pesos = motor.treinar("a ia para. a ia pensa. a ia para.")
        self.assertEqual(pesos["ia"], {"para": 2, "pensa": 1})

    def test_mesma_semente_mesma_saida(self):
        pesos = motor.treinar((AQUI / "textos/exemplo.txt").read_text(encoding="utf-8"))
        self.assertEqual(motor.gerar(pesos, "quem", 10), motor.gerar(pesos, "quem", 10))

    def test_gera_so_pares_vistos(self):
        pesos = motor.treinar((AQUI / "textos/exemplo.txt").read_text(encoding="utf-8"))
        ws = motor.gerar(pesos, "o controle", 15).split()
        for a, b in zip(ws, ws[1:]):
            self.assertIn(b, pesos[a])


class TrocaMotor(unittest.TestCase):
    def test_regra_e_local_concordam(self):
        for pedido, cat in [("quero cancelar meu plano", "cancelamento"),
                            ("a fatura veio com valor errado", "cobrança"),
                            ("o sistema travou com erro", "suporte")]:
            self.assertEqual(troca_motor.classificar(pedido, "regra")["categoria"], cat)
            self.assertEqual(troca_motor.classificar(pedido, "local")["categoria"], cat)

    def test_nuvem_desligada_cai_no_local(self):
        r = troca_motor.classificar("quero cancelar meu plano", "nuvem")
        self.assertEqual(r["motor"], "local")
        self.assertEqual(r["categoria"], "cancelamento")
        self.assertTrue(r["falharam"][0].startswith("nuvem:"))

    def test_desconhecido_vai_para_humano(self):
        self.assertEqual(troca_motor.classificar("bom dia", "regra")["categoria"], "humano")


class Posicao(unittest.TestCase):
    def test_consumidor_no_al2(self):
        a = posicao.avaliar("snnnnnnnn")
        self.assertEqual((a["papel"], a["degrau"], a["teto"]), ("consumidor", 2, 4))

    def test_tarefa_sozinha_e_al5(self):
        # quem tem tarefa rodando sozinha opera no AL5, mesmo sem ser dono de nada
        a = posicao.avaliar("ssssnnnnn")
        self.assertEqual((a["degrau"], a["teto"]), (5, 4))
        self.assertIn("sem as regras", a["alerta"])

    def test_al6_so_como_proximo_passo_do_al5_com_tudo_nas_maos(self):
        a = posicao.avaliar("sssssssss", "governo")
        self.assertEqual((a["papel"], a["degrau"], a["teto"], a["nas_suas_maos"]),
                         ("construtor", 5, 6, 100))
        self.assertEqual(a["alerta"], "")

    def test_al3_e_al4_separados(self):
        self.assertEqual(posicao.avaliar("ssnnnnnnn")["degrau"], 3)
        self.assertEqual(posicao.avaliar("snsnnnnnn")["degrau"], 4)

    def test_regras_suas_sem_motor_trocavel_param_no_al5(self):
        a = posicao.avaliar("ssssssnns")
        self.assertEqual((a["degrau"], a["teto"]), (5, 5))

    def test_com_alerta_o_proximo_passo_nao_manda_subir(self):
        for r in ("ssssssssn", "nnnsssssn", "nnnssnssn"):
            a = posicao.avaliar(r)
            self.assertTrue(a["alerta"], r)
            self.assertEqual(a["proximo"], posicao.PROXIMO_ALERTA, r)

    def test_rejeita_resposta_errada(self):
        with self.assertRaises(ValueError):
            posicao.avaliar("ssssssss")


class Repeticoes(unittest.TestCase):
    def test_contagem_travada(self):
        texto = "Alignment. Alignment. Alignment. We need control, not alignment. Controllable tools. China, China."
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(texto)
        saida = subprocess.run([sys.executable, str(AQUI / "repeticoes.py"), f.name],
                               capture_output=True, text=True, check=True).stdout
        d = json.loads(saida)
        vezes = {t["tema"]: t["vezes"] for t in d["temas"]}
        self.assertEqual((vezes["alinhamento"], vezes["controle"], vezes["China"]), (4, 2, 2))
        self.assertEqual(d["maior_sequencia"], {"frase": "alignment", "vezes_seguidas": 3})

    def test_numeros_publicados_batem(self):
        """Todos os números do guia, do VISAO.md e do roteiro saem deste arquivo; se mudar, o teste avisa."""
        d = json.loads((AQUI.parent / "fonte/repeticoes.json").read_text(encoding="utf-8"))
        vezes = {t["tema"]: t["vezes"] for t in d["temas"]}
        publicados = {"humanos / humanidade": 24, "controle": 22, "alinhamento": 17, "China": 17,
                      "regulação / regra": 11, "superinteligência": 10, "perder / perda": 9,
                      "corrida": 8, "segurança": 5, "risco / perigo": 5, "governo": 3}
        self.assertEqual({k: vezes[k] for k in publicados}, publicados)
        self.assertEqual(vezes["controle"] + vezes["alinhamento"], 39)
        self.assertEqual(d["palavras_no_video"], 4139)
        self.assertEqual(d["maior_sequencia"], {"frase": "alignment", "vezes_seguidas": 8})


if __name__ == "__main__":
    unittest.main()
