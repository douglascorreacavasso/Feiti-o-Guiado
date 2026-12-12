# Feitiço Guiado V2 — Pesquisa (16/11/2026)

Pesquisa do Claude para o redesenho das telas. Não havia desenho antigo em `E:\PROJETOS NERAEL` para o item 31, nem seção no dossiê da bancada. A base foi o programa que já existe (só lido) e a busca na internet abaixo. Quase todas as fontes de concorrentes são páginas de venda ou resenhas; os números delas foram tratados com cuidado.

## 1. Concorrentes e ferramentas

| Fonte | O que aprendi | Onde entrou |
|---|---|---|
| [Wondercraft: gerador de meditação](https://wondercraft.ai/tools/ai-meditation-generator) e [como criar faixas](https://wondercraft.ai/blog/how-to-create-meditation-tracks-with-wondercraft) | O fluxo é texto → voz sintética → música de fundo, tudo na nuvem. Não há biblioteca de técnicas nem aprendizado com quem ouve. | O Feitiço Guiado roda no PC e aprende com o diário. Isso é o que o diferencia. |
| [Tunepocket: criar meditação em 3 passos](https://www.tunepocket.com/create-guided-meditations/) | O jeito manual é escrever, gravar e mixar no Audacity, com a música abaixando sob a voz (ducking). | O fundo abaixa 6 dB quando a voz fala (telas 04 e 13). |
| [InnerGuide (App Store)](https://apps.apple.com/us/app/innerguide-daily-ai-meditation/id6450845575) | A sessão é montada em 4 passos, com trilha à escolha. | Os passos viraram tipos de tijolo (entrada, aprofundar, núcleo, saída). |
| [HypnoBox (App Store)](https://apps.apple.com/app/id1247478067) | Tem mais de 700 módulos para combinar, voz masculina ou feminina e gravação das próprias sugestões. As queixas dos usuários são assinatura e sincronização. | A galeria de tijolos tem a mesma ideia de peças combináveis. O programa não tem assinatura e tudo fica no disco. |
| [Mind Mastered (App Store)](https://apps.apple.com/app/id1538477550) | Faz faixas de hipnose personalizadas. | Confirma que existe procura por áudio personalizado. |
| [Insight Timer (BridgingApps)](https://search.bridgingapps.org/apps/225004d0-499c-495e-97f8-9cb0e23ede63) | É uma biblioteca enorme com cronômetro. Baixar para ouvir sem internet é pago. | Aqui tudo é local e sem internet. |
| [Calm: Sleep Stories](https://support.calm.com/hc/en-us/articles/115005140554-Sleep-Stories) e [resenha da Sleep Foundation](https://www.sleepfoundation.org/best-sleep-apps/calm-app-review) | As histórias duram de 20 a 40 min e o app tem registro de humor e de sono, que mostra padrões. | O diário (08) mostra tendências e o melhor horário. O registro aqui é por tijolo, não só por dia. |
| [Reveri: ciência (Spiegel, Stanford)](https://reveri.com/science) | É auto-hipnose interativa, com teste de hipnotizabilidade. O estudo observacional de 84 mil usuários ligou sessões mais longas e interativas a mais benefício. O próprio app diz que não é conselho médico. | Os botões "Marcar agora" durante a prática deixam a sessão interativa. O aviso "não substitui médico" está no Início. |

## 2. Dados do domínio (ciência)

| Fonte | O que aprendi | Onde entrou |
|---|---|---|
| [Farias et al. 2020, eventos adversos na meditação (PubMed)](https://pubmed.ncbi.nlm.nih.gov/32820538/) | Em 83 estudos, a prevalência somada de eventos adversos foi de 8,3%: ansiedade, depressão e alterações cognitivas. Eles aparecem também em quem nunca teve problema. | Botão fixo "Voltar ao corpo agora", pergunta "algo incomodou?" e falha no tijolo daquele momento (06, 07, 13). |
| [Garcia-Argibay et al. 2019, batidas binaurais (PubMed)](https://pubmed.ncbi.nlm.nih.gov/30073406/) | O efeito médio foi g = 0,45 em 22 estudos (memória, atenção, ansiedade e dor juntas). O efeito depende da frequência, do tempo e do momento da exposição. | O aviso "binaural pede fones" e a troca para pulso alfa na caixa de som (04, 06). A prova é moderada, então a tela não promete efeito. |
| [Meta-análise de imaginação guiada antes de cirurgia (PubMed)](https://pubmed.ncbi.nlm.nih.gov/32056813/) | A imaginação guiada reduziu a ansiedade em 8 ensaios. O efeito em crianças é grande e se apoia em poucos estudos. | Sustenta o formato visualização + diário. |
| [Treino de imaginação autoguiado reduz ansiedade (PsyPost, 2026)](https://www.psypost.org/self-guided-mental-imagery-training-shows-promise-in-reducing-anxiety/) | Um programa digital autoguiado reduziu a ansiedade contra lista de espera, com 48 estudantes e pouco tempo de acompanhamento. | É o mesmo uso: autoguiado, no próprio aparelho. |
| [VA Whole Health: Guided Imagery](https://www.va.gov/WHOLEHEALTH/CIH/Guided_Imagery.asp) | A imaginação guiada pode vir de profissional, de gravação ou da própria pessoa depois que aprende. | A tela 12 tem as variações "para ela ouvir" e "por ela". |
| [VVIQ: Know your VVIQ (David Marks)](https://davidfmarks.net/know-your-vviq/) e [Aphantasia Network](https://aphantasia.com/vviq) | A escala de nitidez vai de "nenhuma imagem" a "tão nítida quanto ver". É a medida mais usada, inclusive para afantasia. | É a escala de 1 a 5 da tela 07 (inspirada, não é o teste oficial). A tendência de nitidez fica no 08. |
| [Oettingen e o WOOP (Hidden Brain)](https://www.hiddenbrain.org/?p=306) e [Quartz](https://qz.com/681130/researchers-say-positive-thinking-actually-gets-in-the-way-of-achieving-your-goals) | Fantasia positiva sozinha tira energia. Desejo, resultado, obstáculo e plano se-então ajudam a agir. | Tijolo novo "Plano se-então" para Workflow, Prosperidade e Gestão (03, 04, 07). |
| [Padrões de Milton Erickson: marcação analógica](https://dougobrien.blogspot.com/2008/07/patterns-of-indirect-suggestion.html) | O comando embutido só existe se a voz marcar: pausa antes, tom mais baixo, volume diferente. Fonte de praticante, sem estudo controlado. | A marca `{ }` vira variáveis `enfase_comando` e `tom_comando`, que o grafo ajusta. |
| [Auphonic: guerra do volume](https://auphonic.com/blog/2019/06/12/the-new-loudness-target-war/) e [Transistor: volume de podcast](https://support.transistor.fm/en/article/how-loud-should-my-podcast-audio-be-1pgdv1) | Fala em estéreo: cerca de −16 LUFS integrados, com pico máximo de −1 dBTP. | Todos os áudios são normalizados assim. Hoje a voz do Windows e a neural saem em volumes diferentes (05, 13). |

## 3. Vozes e licenças

| Fonte | O que aprendi | Onde entrou |
|---|---|---|
| [XTTS v2: cartão do modelo (Hugging Face)](https://huggingface.co/coqui/XTTS-v2/raw/v2.0.0/README.md) e [licença CPML](https://huggingface.co/Borcherding/XTTS-v2_CarliG/blob/418d3f6406d97c9c4d1ff2767be43db54e380643/LICENSE.txt) | Os pesos do XTTS v2 são só para uso não comercial, e as saídas também. A Coqui fechou, então não há como comprar licença comercial. | Selo "só não comercial" nas vozes neurais. O áudio exportado sai marcado "não vender" (10, 12). |
| [Piper pt-BR edresson: cartão do modelo](https://huggingface.co/rhasspy/piper-voices/blob/main/pt/pt_BR/edresson/low/MODEL_CARD) | Qualidade baixa, 16 kHz, ajustada a partir de uma voz inglesa. | Marcada "experimental, som abafado" (10). |

## 4. O que o programa atual já tem (lido, sem alterar)

- 317 roteiros `.md` (8 base, 308 gerados e 1 teste) e 11 áudios na biblioteca: 8 base + 3 de teste, todos com a voz do Windows (Maria ou Daniel), de 5 a 7 minutos, gerados em 9 a 28 s.
- Gerador `roteiros_fonte\gerar.py`: entrada + núcleo da técnica com «ALVO», «FRASE» e «IMAGEM» + saída. Esse formato já é a "frase-tijolo" que a tela Montar mostra. Fundo e velocidade padrão vêm da categoria (`FUNDO_CAT`).
- 17 categorias em `CATEGORIAS_PADRAO`. Por número de roteiros: Workflow 31, Prosperidade 26, Limpeza 26, Sono 23, Proteção 23… Manifestação 9.
- O HIPNO-LAB já tem `grafo_aprendizado.py` no contrato GEP V1, com sensações, efeito bom/ruim e pulso. O Feitiço Guiado V2 reaproveita esse desenho em vez de inventar outro (regra unificar antes de criar).
