"""Modo "suspeitos" do gitbombando e o alerta dos vídeos diários (Nei, 29/12/2026).

Regras: nunca mostrar nem falar dono ou endereço do suspeito; dizer o que foi LIDO no código ("manda colar um comando que baixa e
roda um programa"), "tem cara de golpe", "pode ter vírus"; nunca afirmar "tem vírus" nem "estrelas compradas".
"""
import html
import re

from . import cartao

ETAPAS = ["gancho", "golpe", "disfarce", "nomes", "sinais", "socorro", "comentario"]
DIAGRAMAS = {"golpe": ("COMO A ARMADILHA FUNCIONA", 3, 5), "sinais": ("3 SINAIS PARA DESCONFIAR", 3, 3), "socorro": ("SE VOCÊ JÁ COLOU", 3, 4)}
AFIRMA = re.compile(r"\b(tem|têm|com|é|são) (um )?v[íi]rus\b|estrelas? (foram )?compradas?|\bcriminos[oa]s?\b|github (derrubou|removeu)", re.I)
PODE = re.compile(r"\bpodem? (ter|trazer|instalar) (um )?v[íi]rus\b", re.I)

CSS = """
.rot{position:absolute;left:64px;top:150px;font:900 28px Inter;letter-spacing:5px;color:#ff8a80}
.tit{position:absolute;left:64px;right:64px;top:196px;font:400 %TAM%px/1.02 'Archivo Black';color:#fff;letter-spacing:-2px}
.tit b{color:#ff2a1f;font-weight:400}
.cx{position:absolute;left:64px;right:64px;top:%Y%px}
.ln{display:flex;align-items:center;gap:20px;height:92px;border-bottom:2px solid rgba(255,255,255,.08)}
.ln .n{flex:1;font:800 46px Inter;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ln .v{font:800 28px Inter;color:#4ade80;white-space:nowrap}
.ped{display:flex;gap:26px;justify-content:center;margin:30px 0 44px}
.ped span{width:210px;height:210px;border-radius:32px;border:6px dashed #ff2a1f;background:#1a0f10;color:#fff;font:400 130px/196px 'Archivo Black';text-align:center}
.tx{font:800 46px/1.28 Inter;color:#f1f1f1}
.tx b{color:#FACC15}
.nu{display:flex;gap:24px;margin:34px 0 40px}
.nu div{flex:1;border-radius:28px;background:#16161e;border:3px solid #272730;padding:24px 28px;font:800 28px Inter;color:#a8a8b3}
.nu b{display:block;font:400 84px/1.05 'Archivo Black';color:#ff2a1f}
.ok{border-radius:28px;border:4px solid #22c55e;background:#0d1a12;padding:26px 30px;font:800 30px Inter;color:#86efac}
.ok b{display:block;font:800 44px Inter;color:#fff;margin-top:6px;word-break:break-word}
"""


def _foto(rot, tit, corpo, saida, tam=92, y=330):
    css = CSS.replace("%TAM%", str(tam)).replace("%Y%", str(y))
    doc = f'<div class="rot">{rot}</div><div class="tit">{tit}</div><div class="cx">{corpo}</div>'
    return cartao.fotografar(cartao.BASE.replace("%CSS%", css).replace("%CORPO%", doc), saida)


def achar_nome(nome, d, n):
    """(existe?, projeto oficial no GitHub ou None): o nome citado tem de estar entre os copiados com prova"""
    c = next((c for c in d["copias"] if n(c["copia_de"]) == n(nome)), None)
    if c:
        return True, c["oficial"]["repo"].split("/")[0]
    return len(n(nome)) >= 4 and any(n(nome) in n(o) for o in d.get("outros") or []), None


def cartao_nomes(nomes, d, n, saida):
    ln = ""
    for nome in nomes[:8]:
        conta = achar_nome(nome, d, n)[1]
        ln += f'<div class="ln"><span class="n">{html.escape(nome)}</span><span class="v">✔ {"conta " + html.escape(conta) if conta else "só no site da empresa"}</span></div>'
    return _foto("NOMES QUE ELES COPIAM", "PROCURE O <b style=\"color:#22c55e\">OFICIAL</b>", ln, saida, 86, 330)


def cartao_disfarce(saida):
    return _foto("O QUE ESTAVA NO CÓDIGO", "O COMANDO VEM <b>PARTIDO</b>",
                 '<div class="ped"><span>i</span><span>e</span><span>x</span></div>'
                 '<div class="tx">Juntas, as três letras mandam o Windows <b>executar o que acabou de baixar</b>. Separadas, passam despercebidas.</div>',
                 saida, 84, 420)


def cartao_alerta(a, saida):
    d = a["conta_dias"]
    return _foto("⚠ ALERTA DO DIA", "NÃO INSTALE <b>A CÓPIA</b>",
                 f'<div class="tx">Tem uma cópia de <b>{html.escape(a["copia_de"])}</b> com cara de golpe.</div>'
                 f'<div class="nu"><div><b>{cartao.br(a["estrelas"])}</b>estrelas</div><div><b>{a["forks"]}</b>cópias feitas por outros</div><div><b>{d}</b>dias de conta</div></div>'
                 f'<div class="ok">✔ O VERDADEIRO<b>{html.escape(a["oficial"]["repo"])}</b></div>', saida, 78, 330)


# ------------------------------------------------------------------ portão
def checar_dono(ficha, provas):
    """nenhum campo da ficha cita a conta de um suspeito (nem dono/repo)"""
    t = str(ficha).lower()
    return [f"a ficha cita a conta de um suspeito ({x['nome'].split('/')[0]}): tire" for x in provas if re.search(r"\b" + re.escape(x["nome"].split("/")[0].lower()) + r"\b", t)]


def checar_texto(txt, onde):
    limpo = PODE.sub("", txt)
    er = [f"{onde}: '{m.group(0)}' afirma o que não foi provado (diga 'pode ter vírus', 'tem cara de golpe')" for m in [AFIRMA.search(limpo)] if m]
    if re.search(r"github\.io|github\.com/|https?://", txt, re.I):
        er.append(f"{onde}: endereço não pode aparecer")
    return er


def checar_partes(P, d, legenda, n):
    """erros da estrutura do modo suspeitos"""
    et = [x.get("etapa") for x in P]
    if et != ETAPAS:
        return [f"as partes têm de ser, nesta ordem: {', '.join(ETAPAS)} (veio {et})"]
    er = []
    for i, x in enumerate(P, 1):
        er += checar_texto(x.get("fala", ""), f"parte {i}")
        if len(x.get("fala", "")) > 400:
            er.append(f"parte {i}: fala com {len(x['fala'])} caracteres (máx. 400)")
        if x["etapa"] in DIAGRAMAS:
            _, a, b = DIAGRAMAS[x["etapa"]]
            nos = x.get("nos") or []
            if not a <= len(nos) <= b:
                er.append(f"parte {i} ({x['etapa']}): {len(nos)} nós (de {a} a {b})")
            pos, tokens = 0, [n(w) for w in legenda(x["fala"]).split()]
            for no in nos:
                w = n(no.get("de", ""))
                k = next((k for k in range(pos, len(tokens)) if w and tokens[k] == w), None)
                if k is None:
                    er.append(f"parte {i}: a deixa '{no.get('de')}' tem de ser UMA palavra da fala, na ordem dos nós")
                    break
                if tokens.index(w) != k:
                    er.append(f"parte {i}: a deixa '{no.get('de')}' aparece antes na fala; use outra palavra")
                pos = k + 1
                if not no.get("txt") or len(no["txt"]) > 30 or len(no.get("sub") or "") > 46 or not no.get("ic"):
                    er.append(f"parte {i}: nó '{no.get('txt')}' precisa de ic, txt (até 30 letras) e sub (até 46)")
    citados = P[3].get("copias") or []
    ruins = [c for c in citados if not achar_nome(c, d, n)[0]]
    if not 4 <= len(citados) <= 8 or ruins:
        er.append(f"parte 4: 'copias' tem de 4 a 8 nomes, todos de `copias` ou `outros` do top10.json (fora: {ruins})")
    return er


# ------------------------------------------------------------------ ficha do motor
def ficha_motor(f, d, data_br):
    M = {"marca": "INEMA · BOMBANDO NO GITHUB", "selo": "ALERTA · PROJETOS SUSPEITOS", "fonte": f"<b>código público no GitHub</b> · lido em {data_br}",
         "gancho": f["gancho"], "abertura": f["abertura"], "trocas": f.get("trocas") or {}, "cores": f.get("cores") or {},
         "cta": {**f["cta"], "de": f["cta"].get("de") or f["partes"][-1]["fala"].split()[0].strip(",.?!:;")},
         "club": f.get("club") or "aprenda pelo caminho certo", "partes": []}
    for x in f["partes"]:
        q, e = {"fala": x["fala"]}, x["etapa"]
        if e in DIAGRAMAS:
            q["diagrama"] = {"forma": "fluxo", "titulo": DIAGRAMAS[e][0], "nos": [{**no, **({"cor": "vd"} if e == "socorro" else {})} for no in x["nos"]]}
        if e == "golpe":
            q["painel"] = {"k": "PÁGINAS COM O MESMO TRUQUE", "borda": "red",
                           "contador": {"ate": d["total"], "unid": "PÁGINAS", "cor": "#ff2a1f", "desde_inicio": True}}
        elif e == "disfarce":
            q["tela"] = "prints/disfarce.png"
            q["painel"] = {"k": "COM O COMANDO DISFARÇADO", "borda": "red", "titulo": f"{d['com_disfarce']} de {d['total']}"}
        elif e == "nomes":
            q["tela"] = "prints/nomes.png"
            q["painel"] = {"k": "ESTRELAS NÃO SÃO GARANTIA", "borda": "am", "titulo": f"{cartao.br(d['estrelas_min'])} a {cartao.br(d['estrelas_max'])} ⭐"}
        elif e == "comentario":
            q["print"] = {"url": "https://inema.club", "selo": "inema.club"}
        M["partes"].append(q)
    M["ritmo"] = f.get("ritmo") or {"pausa_antes": {"parte": 3, "de": f["partes"][2]["fala"].split()[0].strip(",.:;!?")}}
    return M


def telegram(f, d, data_br, video, url):
    of = "\n".join(f"✔ **{c['copia_de']}**: https://github.com/{c['oficial']['repo']}" for c in d["copias"]) + "\n✔ Programa pago: só no site da empresa"
    return "\n".join([f"⚠️ **Projetos suspeitos no GitHub · {data_br}**", "", f["publicar"]["telegram"].strip(), "", f"[[img:{video}]]", "---",
                      "✅ **Os endereços oficiais dos projetos copiados**", of, *(["", f"▶️ No YouTube: {url}"] if url else []), "",
                      "Já colou um comando desses? Tire o computador da internet, passe o antivírus e troque as senhas em outro aparelho. 👇"]) + "\n"


def links_youtube(d):
    return "Endereços oficiais dos projetos copiados:\n" + "\n".join(f"{c['copia_de']}: https://github.com/{c['oficial']['repo']}" for c in d["copias"])
