#!/usr/bin/env python3
"""Projetos suspeitos no GitHub (Nei, 29/12/2026: "quando acharmos suspeito, falamos; pode ter uma da semana").

  python3 coleta/suspeitos.py <pasta> [AAAA-MM-DD]   → <pasta>/pesquisa/top10.json (modo suspeitos)

Só a API do GitHub, em texto: nunca abre o site do suspeito, não resolve o endereço do comando e não baixa nada dele.
FILTRAR é fácil (poucos forks, em carrossel/area.py); ACUSAR exige prova lida no código do site (`kit`): um comando que baixa
e executa, com o nome do executor picado para não ser reconhecido, e conta nova.
O JSON da edição leva só o nome do projeto COPIADO e o oficial; dono e endereço do suspeito ficam em historico/suspeitos.jsonl
e pesquisa/suspeitos-prova.json, fora do git, e nunca vão a tela, fala, descrição ou Telegram.
"""
import base64
import concurrent.futures as cf
import datetime as dt
import json
import re
import subprocess
import sys
import time
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))
HIST = R / "historico/suspeitos.jsonl"
CONTA_MAX_DIAS = 60
MINIMO = 3            # menos que isso de novidade (ou de projetos conhecidos copiados): a edição da semana não sai
PARTIDO = r"['\"]i['\"]\s*\+\s*['\"]e['\"]\s*\+\s*['\"]x['\"]"          # o nome do comando (iex) picado em três
# régua da acusação: no código do site, um comando que baixa E executa com o nome do executor picado. Projeto honesto não esconde o
# comando; o que baixa e executa às claras (irm … | iex) existe em projeto sério e fica só filtrado, sem acusação.
BAIXA_E_RODA = re.compile(r"powershell[^\n]{0,120}?\b(irm|iwr|invoke-restmethod|invoke-webrequest|downloadstring)\b[^\n]{0,200}?\|\s*"
                          r"&\s*\(\s*" + PARTIDO, re.I)


def log(*a):
    print("[suspeitos]", *a, flush=True)


def gh(caminho):
    """JSON da API do GitHub; None quando não existe ou falhou (sem prova = não acusa)."""
    try:
        r = subprocess.run(["gh", "api", caminho], capture_output=True, text=True, timeout=20)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except (subprocess.TimeoutExpired, ValueError):
        return None


def norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


def prova_no_codigo(textos):
    """algum arquivo de código do site monta o comando que baixa e executa, com o executor picado?"""
    sem_coment = (re.sub(r"/\*.*?\*/|^\s*//[^\n]*", "", t, flags=re.S | re.M) for t in textos)   # exemplo em comentário não é prova
    return any(BAIXA_E_RODA.search(t) for t in sem_coment)


def kit(nome, dia):
    """prova do suspeito, ou None. Só lê texto pela API."""
    j = gh(f"repos/{nome}")
    dono = gh(f"users/{nome.split('/')[0]}")
    arv = gh(f"repos/{nome}/git/trees/HEAD?recursive=1")
    if not (j and dono and arv):
        return None
    arqs = [a["path"] for a in arv.get("tree", []) if a.get("type") == "blob"]
    alvo = [a for a in arqs if re.search(r"^(docs/.*|assets/.*|[^/]*)\.js$", a) and "vendor" not in a][:8]
    textos = [base64.b64decode((gh(f"repos/{nome}/contents/{a}") or {}).get("content") or "").decode("utf-8", "replace") for a in alvo]
    conta = dt.date.fromisoformat(dono["created_at"][:10])
    if not (prova_no_codigo(textos) and (dia - conta).days <= CONTA_MAX_DIAS):
        return None
    return {"nome": nome, "copia": j["name"], "estrelas": j["stargazers_count"], "forks": j["forks_count"], "criado": j["created_at"][:10],
            "conta": conta.isoformat(), "disfarce": True, "visto": dia.isoformat()}


def oficial(p):
    """o projeto verdadeiro: OUTRO dono, o mesmo nome (ou dono+nome, como google/adk-python), muito mais estrelas e com forks.
    Sem certeza → None; busca fora do ar → False (não grava, tenta na próxima)."""
    dono = p["nome"].split("/")[0].lower()
    r = gh(f"search/repositories?q={p['copia']}+in:name&sort=stars&order=desc&per_page=5")
    if r is None:
        return False
    alvo = norm(p["copia"])
    for it in r.get("items", []):
        org = it["full_name"].split("/")[0]
        # nome igual; ou a cópia juntou empresa + nome (google-adk = google/adk-python)
        resto = alvo[len(norm(org)):] if len(norm(org)) >= 4 and alvo.startswith(norm(org)) else ""
        mesmo = norm(it["name"]) == alvo or (len(resto) >= 3 and norm(it["name"]).startswith(resto))
        if org.lower() != dono and mesmo and it["stargazers_count"] >= 5 * max(400, p["estrelas"]) and it["forks_count"] >= 100:
            return {"nome": it["name"], "repo": it["full_name"], "estrelas": it["stargazers_count"], "forks": it["forks_count"]}
    return None


def historico():
    if not HIST.exists():
        return {}
    out = {}
    for l in HIST.read_text().splitlines():
        try:
            x = json.loads(l); out[x["nome"]] = {**out.get(x["nome"], {}), **x}
        except (ValueError, KeyError):
            continue
    return out


def guardar(provas):
    if provas:
        HIST.parent.mkdir(exist_ok=True)
        with open(HIST, "a") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in provas)


def provar(nomes, dia, com_oficial=True):
    """lê o código de TODOS de novo (o histórico guarda o oficial e onde já saiu, nunca vale como prova)"""
    ja = historico()
    with cf.ThreadPoolExecutor(12) as ex:
        provas = [x for x in ex.map(lambda n: kit(n, dia), nomes) if x]
    guardar(provas)                                      # fica guardado mesmo se a busca do oficial parar no meio
    todos = [{**ja.get(x["nome"], {}), **x} for x in provas]
    for x in todos if com_oficial else []:
        if "oficial" not in x:
            x["oficial"] = oficial(x); time.sleep(2.1)   # busca: 30 por minuto
            if x["oficial"] is not False:
                guardar([{"nome": x["nome"], "oficial": x["oficial"]}])
    return todos


def alerta(nomes, dia):
    """o suspeito do dia para o vídeo diário: tem prova, copia um projeto conhecido e esse nome não saiu em alerta nos últimos 56 dias"""
    provas = provar(nomes, dia)
    recentes = {norm(x["copia"]) for x in historico().values() if x.get("alerta") and (dia - dt.date.fromisoformat(x["alerta"])).days in range(1, 57)}
    cand = sorted((x for x in provas if x.get("oficial") and norm(x["copia"]) not in recentes), key=lambda x: -x["oficial"]["estrelas"])
    return cand[0] if cand else None


def publico(x, dia):
    """o que pode ir ao roteiro e à tela: nunca o dono nem o endereço do suspeito"""
    nome = x["oficial"]["nome"] if norm(x["oficial"]["nome"]) == norm(x["copia"]) else x["copia"]   # google-adk, não "adk-python"
    return {"copia_de": nome, "oficial": x["oficial"], "estrelas": x["estrelas"], "forks": x["forks"],
            "conta_dias": (dia - dt.date.fromisoformat(x["conta"])).days}


def juntar_alerta(ed, dia, nomes):
    """acrescenta o alerta ao top10.json que JÁ está gravado"""
    p = Path(ed) / "pesquisa"
    a = alerta(nomes, dia)
    if a:
        d = json.loads((p / "top10.json").read_text()); d["alerta"] = publico(a, dia)
        (p / "suspeitos-prova.json").write_text(json.dumps([a], ensure_ascii=False, indent=1))
        tmp = p / ".top10.novo"; tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1)); tmp.replace(p / "top10.json")
        log(f"alerta: cópia de {a['oficial']['repo']}")


def varrer(dia):
    """nomes com muita estrela e quase nenhum fork criados nos últimos 30 dias, em todos os assuntos da grade"""
    from carrossel import area as A
    from coleta.area_top import AGENTES
    tops = sorted({t for a in [*A.AREAS.values(), AGENTES] for t in a["topicos"]})
    desde, achados = (dia - dt.timedelta(days=30)).isoformat(), set()
    for t in tops:
        r = gh(f"search/repositories?q=topic:{t}+created:>={desde}+stars:>=300+fork:false&sort=stars&order=desc&per_page=100") or {}
        achados.update(it["full_name"] for it in r.get("items", []) if A.parece_falso(it))
        time.sleep(2.1)
    log(f"{len(tops)} assuntos · {len(achados)} com estrelas e quase sem forks")
    return achados


def semana(ed, dia):
    nomes = varrer(dia) | {n for n, x in historico().items() if (dia - dt.date.fromisoformat(x["visto"])).days <= 7}
    provas = provar(sorted(nomes), dia)
    novos = [x for x in provas if not x.get("video") or x["video"] == dia.isoformat()]
    log(f"{len(provas)} com prova no código · {len(novos)} que ainda não saíram em vídeo")
    if len(novos) < MINIMO:
        sys.exit(f"só {len(novos)} suspeitos novos com prova (mínimo {MINIMO}): sem edição esta semana")
    vistos, copias = set(), []
    for x in sorted((x for x in novos if x.get("oficial")), key=lambda x: -x["oficial"]["estrelas"]):
        if x["oficial"]["repo"] not in vistos:
            vistos.add(x["oficial"]["repo"]); copias.append(publico(x, dia))
    if len(copias) < MINIMO:
        sys.exit(f"só {len(copias)} projetos conhecidos copiados (mínimo {MINIMO}): sem edição esta semana")
    es = [x["estrelas"] for x in novos]
    out = {"modo": "suspeitos", "dia": dia.isoformat(), "coletado_em": dt.datetime.now().isoformat(timespec="seconds"), "fonte": "código público no GitHub",
           "total": len(novos), "com_comando": len(novos), "com_disfarce": sum(x["disfarce"] for x in novos), "sem_forks": sum(x["forks"] == 0 for x in novos),
           "estrelas_min": min(es), "estrelas_max": max(es), "contas_de": min(x["conta"] for x in novos), "contas_ate": max(x["conta"] for x in novos),
           "copias": copias[:12],
           "outros": sorted({x["copia"] for x in novos if not x.get("oficial")}), "top10": []}   # outros: programa pago ou sem projeto oficial achado
    p = ed / "pesquisa"; p.mkdir(parents=True, exist_ok=True)
    (p / "top10.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    (p / "suspeitos-prova.json").write_text(json.dumps(novos, ensure_ascii=False, indent=1))
    log("ok", p / "top10.json")


def marcar(ed, campo="video"):
    """depois de publicado: estes já saíram em vídeo e não contam como novidade"""
    p = Path(ed) / "pesquisa"; dia = json.loads((p / "top10.json").read_text())["dia"]
    guardar([{"nome": x["nome"], "visto": x["visto"], campo: dia} for x in json.loads((p / "suspeitos-prova.json").read_text())])


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--alerta":      # chamado por coleta/area_top.py: <pasta> <dia> <nomes…>
        juntar_alerta(Path(a[1]).resolve(), dt.date.fromisoformat(a[2]), a[3:]); sys.exit(0)
    semana(Path(a[0]).resolve(), dt.date.fromisoformat(a[1]) if len(a) > 1 else dt.date.today())
