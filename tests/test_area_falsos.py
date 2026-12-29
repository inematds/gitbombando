"""Filtro de repositório falso da coleta por área, sem rede."""
import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R))
from carrossel import area as A  # noqa: E402

AREA = {"chave": "t", "nome": "T", "curto": "t", "topicos": ["ai-agents"]}


def repo(nome, estrelas, forks, **extra):
    return {"full_name": nome, "stargazers_count": estrelas, "forks_count": forks, "description": "", "topics": [], **extra}


class Falsos(unittest.TestCase):
    def test_corte(self):
        for estrelas, forks, falso in ((489, 0, True), (1443, 1, True), (482, 1, True), (6232, 31, False),
                                       (1076, 6, False), (936, 132, False), (1000, 3, False)):
            self.assertEqual(A.parece_falso(repo("a/b", estrelas, forks)), falso, (estrelas, forks))

    def test_sem_numero_de_forks_fica(self):
        self.assertFalse(A.parece_falso({"stargazers_count": 500}))

    def test_busca_tira_falso_e_bloqueado(self):
        itens = [repo("Cuongb79/plandex", 484, 0), repo("corpdock-ai/corpdock", 936, 132), repo("Dono/Vetado", 900, 90)]
        with patch.object(A, "gh", return_value=json.dumps({"items": itens})), patch.object(A.time, "sleep"), \
                patch.object(A, "bloqueados", return_value={"dono/vetado"}):
            self.assertEqual(list(A.buscar(AREA, dt.date(2026, 12, 29), 120)), ["corpdock-ai/corpdock"])

    def test_faltou_projeto_amplia_o_periodo(self):
        falsos = {f"f{i}/x": repo(f"f{i}/x", 480, 0) for i in range(3)}
        pedidos = []

        def gh(caminho, *_):
            pedidos.append(caminho)
            bons = [repo(f"b{i}/x", 900, 90) for i in range(2 if len(pedidos) == 1 else 6)]
            for i, b in enumerate(bons):
                b.update(owner={"login": f"b{i}"}, name="x", created_at="2026-12-01T00:00:00Z")
            return json.dumps({"items": list(falsos.values()) + bons})
        with patch.object(A, "gh", side_effect=gh), patch.object(A.time, "sleep"), patch.object(A, "readme", return_value=""), \
                patch.object(A, "usados", return_value=set()), patch.dict("os.environ", {"GB_SEM_FILTRO_TEMA": "1"}):
            r = A.coletar(AREA, dt.date(2026, 12, 29), R, 5)
        self.assertEqual(len(pedidos), 2)
        self.assertIn("created:>=2026-08-31", pedidos[0])   # 120 dias
        self.assertIn("created:>=2025-12-29", pedidos[1])   # 365 dias
        self.assertTrue(all("per_page=100" in p for p in pedidos))
        self.assertEqual(len(r["itens"]), 5)
        self.assertTrue(all(it["nome"].startswith("b") for it in r["itens"]))

    def test_le_a_lista_de_bloqueados(self):
        with tempfile.TemporaryDirectory() as d, patch.object(A, "R", Path(d)):
            self.assertEqual(A.bloqueados(), set())
            (Path(d) / "auto").mkdir()
            (Path(d) / "auto/bloqueados.txt").write_text("# topo\nDono/Vetado  # motivo\n\n")
            self.assertEqual(A.bloqueados(), {"dono/vetado"})

    def test_filtro_de_tema_avalia_alem_dos_16(self):
        itens = [{"nome": f"r{i}/x", "descricao_en": "", "topicos": []} for i in range(45)]
        pedido = []

        def ia(_etapa, texto, _pasta):
            pedido.append(texto)
            return json.dumps({"fora": [f"r{i}/x" for i in range(20)], "motivo": {}})
        with patch.object(A, "executar_ia", side_effect=ia):
            r = A.no_tema(AREA, itens, minimo=5)
        self.assertIn('"r39/x"', pedido[0])
        self.assertNotIn('"r40/x"', pedido[0])
        self.assertEqual([it["nome"] for it in r[:5]], [f"r{i}/x" for i in range(20, 25)])


if __name__ == "__main__":
    unittest.main()
