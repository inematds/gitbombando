# Handoff — ciencia-ilustrada (kit + guia + portal + INEMA.VIDEOS + vídeo lives3) · 29/11/2026

## Pedido do Nei (citado)
"https://www.skool.com/ai-video-lab/classroom/711c93d5?md=ecaf07c8efcd4d6b9baf81a8efc97b49 faCA O PROJETO PUBLIQUE NO PORTAL  inema.videos  lives3 crie um kit"
(Aula "Science Explainer Video / Tutorial" do Skool ai-video-lab; material baixado em ~/projetos/output/skool-ecaf07c8/ — NÃO vai para repo/guia/vídeo/Telegram.)

## Feito
- Kit `~/projetos/ciencia-ilustrada` → público https://github.com/inematds/ciencia-ilustrada (autor inematds; push via SSH). Skill + ESTILO.md + componentes HyperFrames (mascote Pipo, câmera de escala com âncora) + ferramentas (voz local do Nei, música em código, conferência) + 59 testes (`bash testar.sh` OK) + PLAYBOOK.md. Demo `exemplos/agua/` "Quanta água existe na Terra?" 56,9 s 16:9, conferência 8/8, números USGS/NASA (1.385 km, 12.742 km, 96,5%, 273 km, <1%).
- Não pronto (declarado): 9:16 não implementado; vídeo só-legenda não renderizado inteiro; Codex não testado.
- Guia PT/EN/ES https://inematds.github.io/ciencia-ilustrada/guia/ (200 nas 3). Revisor independente: aprovado nota 8, sem defeitos (registrado em revisor-nota.py). 8 sugestões NÃO aplicadas (abrir pela dor; explicar LUFS/área segura/API; tabela de fontes rola em 390 px; Terra bege no quadro 3; ':' solto no h1; link archive da USGS).
- Portal: portal ace2ad0, inemabuscas 1d6f12c, PRO 747f37c (card, projectUpdatesData, translated-courses id 10276 EN/ES, feeds-i18n, enrichment projeto:ciencia-ilustrada-guia).
- Telegram INEMA.VIDEOS: tópico https://t.me/c/2307181433/5296 (capa + demo mp4), MENU msg 5314, INEMA.VIP 306 msg 35130.

## Em andamento (não retomar por conta própria — o vigia cuida)
- Vídeo lives3: cadeia `~/projetos/explicavideos/textos/ciencia-ilustrada/roda.sh` (cópia do casaresiliente, X3_FILA=1; corrigido o `|| fim` que estava dentro do comentário), pasta B=`~/projetos/explicavideos/textos/ciencia-ilustrada-lives3`, saída `~/projetos/output/ciencia-ilustrada-20261129`.
- Tentativa 1: QA reprovou o 16x9 no apelo (nota 6: abertura com foto de banco de imagem, demo pequena). Acrescentei "CORREÇÃO PÓS-QA" no regras.md, `visual.recibo` → `visual.recibo.t1`, reroda visual+entrega na unit `ev-ciencia-ilustrada-2` (12:23).
- Fase 2 registrada no vigia: `continua.py --add $B` (nome ciencia-ilustrada-lives3, teto 30 h); bilhete `$B/CONTINUAR.md` (fila do x3 lives3, 2ª/3ª tentativa do QA, depois do link: guia #video PT/EN/ES, README, portal videoUpdatesData, resposta no tópico 5296). Resultado vai na msg 1594 do v3.

## Pendências / limites
- Servidor de teste do guia (porta 8791, PID 2774706) e pasta ~/teste-guia-ci ficaram: kill/rm negados pela permissão; perguntado ao Nei se pode parar/apagar. Linha em ~/projetos/wifi/LIMITES.md.
- Linha em ~/projetos/wifi/PRODUCOES-VIDEO.md (em produção).

## Próxima ação exata
Nada a fazer na sessão: esperar o vigia. Se o Nei pedir, aplicar as sugestões do revisor no guia (3 idiomas, revisor novo com a mesma persona "professora de ciências 42 anos") ou implementar o 9:16 no kit.


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 692e42db8c244d03e3c1f4aa3a23ed2ed451de36 · branch: main
- arquivos sujos fora de handoffs/: 74
- `edicoes/2026-11-25-top5-agentes/youtube-lives7.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-25-top5-area/youtube-lives3.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-26-carrossel-agentes/relatorio.json` · sha256:e19704833c7c · sujo
- `edicoes/2026-11-26-carrossel-area/relatorio.json` · sha256:5f9c614958ef · sujo
- `edicoes/2026-11-26-carrossel-top10/relatorio.json` · sha256:dfcd76de3399 · sujo
- `edicoes/2026-11-26-carrossel-top5/relatorio.json` · sha256:d44399182353 · sujo
- `edicoes/2026-11-26-top10-dia/aviso.txt` · sha256:6ece5d89d9a2 · sujo
- `edicoes/2026-11-26-top10-dia/ficha.yaml` · sha256:409b89a38c3c · sujo
- `edicoes/2026-11-26-top10-dia/pesquisa/top10.json` · sha256:f346c21be63c · sujo
- `edicoes/2026-11-26-top5-agentes/v3-resumo.txt` · sha256:a849726254f0 · sujo
- `edicoes/2026-11-26-top5-agentes/x3-lives7.txt` · sha256:c8057d00a663 · sujo
- `edicoes/2026-11-26-top5-agentes/youtube-lives7.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-26-top5-area/v3-resumo.txt` · sha256:f89e44fd3010 · sujo
- `edicoes/2026-11-26-top5-area/x3-lives3.txt` · sha256:e1acb20dba6f · sujo
- `edicoes/2026-11-26-top5-area/youtube-lives3.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-26-top5-semana/v3-resumo.txt` · sha256:78c68e5e5f9a · sujo
- `edicoes/2026-11-26-top5-semana/x3-lives8.txt` · sha256:ae1cb23b4340 · sujo
- `edicoes/2026-11-27-carrossel-agentes/relatorio.json` · sha256:f9cfb625cad3 · sujo
- `edicoes/2026-11-27-carrossel-area/aviso.txt` · sha256:9f14e8ccdbb9 · sujo
- `edicoes/2026-11-27-carrossel-area/dados.json` · sha256:9981f85cbf51 · sujo
- `edicoes/2026-11-27-carrossel-area/prints-trocar.json` · sha256:e9f44d10c9fd · sujo
- `edicoes/2026-11-27-carrossel-area/prints.json` · sha256:31b65366e8de · sujo
- `edicoes/2026-11-27-carrossel-area/relatorio.json` · sha256:89f2f8a5aa5e · sujo
- `edicoes/2026-11-27-carrossel-area/revisao.json` · sha256:970a85b58f4d · sujo
- `edicoes/2026-11-27-carrossel-area/slides.json` · sha256:89561df42de7 · sujo
- `edicoes/2026-11-27-carrossel-area/textos.json` · sha256:a66b49adfca2 · sujo
- `edicoes/2026-11-27-carrossel-top10/relatorio.json` · sha256:10bfbcb438e4 · sujo
- `edicoes/2026-11-27-carrossel-top5/relatorio.json` · sha256:0d8406fa4852 · sujo
- `edicoes/2026-11-27-top10-dia/v3-resumo.txt` · sha256:bac22c488f31 · sujo
- `edicoes/2026-11-27-top10-dia/x3-lives4.txt` · sha256:928c632e3bdc · sujo
- `edicoes/2026-11-27-top10-dia/youtube-lives4.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-27-top5-agentes/v3-resumo.txt` · sha256:5ce11d0bb9f8 · sujo
- `edicoes/2026-11-27-top5-agentes/x3-lives7.txt` · sha256:e9d6db1028f9 · sujo
- `edicoes/2026-11-27-top5-agentes/youtube-lives7.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-27-top5-area/v3-resumo.txt` · sha256:2ab554c386e3 · sujo
- `edicoes/2026-11-27-top5-area/x3-lives3.txt` · sha256:9a573e202140 · sujo
- `edicoes/2026-11-27-top5-semana/v3-resumo.txt` · sha256:5396473d6e81 · sujo
- `edicoes/2026-11-27-top5-semana/x3-lives8.txt` · sha256:394893943a28 · sujo
- `edicoes/2026-11-28-carrossel-agentes/prints-trocar.json` · sha256:da99a97eaaec · sujo
- `edicoes/2026-11-28-carrossel-agentes/relatorio.json` · sha256:d19bd28b0e46 · sujo
- `edicoes/2026-11-28-carrossel-area/relatorio.json` · sha256:e9a79dd54552 · sujo
- `edicoes/2026-11-28-carrossel-top10/relatorio.json` · sha256:f0c3b3f6f0c8 · sujo
- `edicoes/2026-11-28-carrossel-top5/relatorio.json` · sha256:8fcc0bdddf5d · sujo
- `edicoes/2026-11-28-top10-dia/v3-resumo.txt` · sha256:2fdaa8ea8d68 · sujo
- `edicoes/2026-11-28-top10-dia/x3-lives4.txt` · sha256:b721e1a2e236 · sujo
- `edicoes/2026-11-28-top10-dia/youtube-lives4.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-28-top5-agentes/v3-resumo.txt` · sha256:58cbd8e9868b · sujo
- `edicoes/2026-11-28-top5-agentes/x3-lives7.txt` · sha256:4d150ee29427 · sujo
- `edicoes/2026-11-28-top5-agentes/youtube-lives7.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-28-top5-area/v3-resumo.txt` · sha256:030ebc212620 · sujo
- `edicoes/2026-11-28-top5-area/x3-lives3.txt` · sha256:db60bacda7e3 · sujo
- `edicoes/2026-11-28-top5-area/youtube-lives3.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-28-top5-semana/v3-resumo.txt` · sha256:010a5ff05f4e · sujo
- `edicoes/2026-11-28-top5-semana/x3-lives8.txt` · sha256:8398117cab71 · sujo
- `edicoes/2026-11-29-carrossel-agentes/aviso.txt` · sha256:87461da8d20b · sujo
- `edicoes/2026-11-29-carrossel-agentes/dados.json` · sha256:4a80393ac83d · sujo
- `edicoes/2026-11-29-carrossel-agentes/textos.json` · sha256:41ae0b2d08e1 · sujo
- `edicoes/2026-11-29-carrossel-area/relatorio.json` · sha256:4481064aae2f · sujo
- `edicoes/2026-11-29-carrossel-top10/aviso.txt` · sha256:f6b83fe00cc0 · sujo
- `edicoes/2026-11-29-carrossel-top10/dados.json` · sha256:b7a754f1eee4 · sujo
- `edicoes/2026-11-29-carrossel-top10/textos.json` · sha256:128ce3121ce3 · sujo
- `edicoes/2026-11-29-carrossel-top5/relatorio.json` · sha256:ae6d76cb135b · sujo
- `edicoes/2026-11-29-top10-dia/v3-resumo.txt` · sha256:a460db2001e9 · sujo
- `edicoes/2026-11-29-top10-dia/x3-lives4.txt` · sha256:4d6a847d7825 · sujo
- `edicoes/2026-11-29-top10-semana/v3-resumo.txt` · sha256:402ffd5ad8ca · sujo
- `edicoes/2026-11-29-top10-semana/x3-lives4.txt` · sha256:73b2a5c85e54 · sujo
- `edicoes/2026-11-29-top5-agentes/v3-resumo.txt` · sha256:f89a3946bc1d · sujo
- `edicoes/2026-11-29-top5-agentes/x3-lives7.txt` · sha256:f862839d018b · sujo
- `edicoes/2026-11-29-top5-area/v3-resumo.txt` · sha256:1673c4b33681 · sujo
- `edicoes/2026-11-29-top5-area/x3-lives3.txt` · sha256:f40f3789a14b · sujo
- `edicoes/2026-11-29-top5-area/youtube-lives3.txt` · sha256:01ba4719c80b · sujo
- `edicoes/2026-11-29-top5-semana/v3-resumo.txt` · sha256:dc71718a4952 · sujo
- `edicoes/2026-11-29-top5-semana/x3-lives8.txt` · sha256:377a8c66d86c · sujo
- `historico/estrelas.jsonl` · sha256:62a67f067826 · sujo
<!-- handoff-estado:fim -->
