# Feitiço Guiado

Biblioteca de áudios guiados (rituais, meditações, visualizações) com categorias.
Escreve o texto, escolhe a categoria e a voz, e ele vira áudio na biblioteca.

Criado por Claude em 15/11/2026, a pedido do doug.

## Como abrir

Duplo clique em `INICIAR.bat`. Abre no navegador em http://127.0.0.1:8777

## Como funciona

- **Biblioteca:** categorias à esquerda, áudios com player, "Ver texto", "Refazer com outra voz", "Baixar", "Mudar categoria" e "Tirar da biblioteca". O áudio tirado vai para `biblioteca\removidos`; nada é apagado.
- **✦ Novo áudio guiado:** título, categoria (uma da lista ou uma nova), voz, fundo sonoro, velocidade, pausa entre parágrafos e o texto.
- Gera um áudio de cada vez (fila). Com as vozes do Windows leva segundos. Com as vozes neurais XTTS leva minutos e espera a placa de vídeo ficar livre.

## Marcas no texto

| Escreva | Acontece |
|---|---|
| linha em branco | nova fala, com a pausa escolhida |
| `...` | pausa curta |
| `[pausa 5]` | 5 segundos de pausa dentro da fala |
| `[pausa 20]` sozinho num parágrafo | 20 segundos de silêncio (respirar, visualizar) |
| `{palavra}` | falada mais lenta e grave (comando embutido) |

## Roteiros em arquivo (para gerar vários de uma vez)

Ponha um `.md` em `roteiros\` com este cabeçalho:

```
titulo: Nome do áudio
categoria: Proteção
voz: xtts_ana
fundo: templo
velocidade: 112
pausa_entre: 3
---
texto guiado...
```

E rode:

```
D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\AutoHipnose\AutoHipnose\.venv\Scripts\python.exe -X utf8 motor.py --roteiros
```

Só gera os roteiros que ainda não viraram áudio. Arquivo que começa com `_` é ignorado.

**Vozes:** `masculina_hipnose`, `feminina`, `feminina_suave` (Windows, rápidas); `xtts_ana`, `xtts_tammy`, `xtts_damien`, `xtts_craig` (neurais, melhores e lentas); `neural_faber`, `neural_edresson` (Piper, experimentais).

**Fundos:** `nenhum`, `ruido_rosa`, `theta`, `delta`, `alfa_iso`, `tom_432`, `templo`.

## De onde vem cada peça

- Voz, reverb e sons de fundo: reaproveitados do HIPNO-LAB (`AutoHipnose\app`), sem alterar nada nele.
- `motor.py`: monta o áudio. `servidor.py`: a tela. `web\index.html`: a página.
- `biblioteca\biblioteca.json`: o catálogo (com cópia `.bak` a cada gravação). `biblioteca\audios\`: os MP3.

## Os 8 primeiros roteiros (15/11)

Escritos por Claude com técnicas dos livros que estão neste PC (texto próprio, não copiado):

| Roteiro | Técnica de base |
|---|---|
| A Esfera Dourada | Ritual de relaxamento — Donald Michael Kraig, *Modern Magick* |
| Círculo de Proteção ao Anoitecer | enraizamento + pilar de luz + círculo de fogo azul (tradição cerimonial) |
| Limpeza Energética com Sal e Alecrim | Bruno Gimenes, *Ritual de Limpeza Energética e Espiritual* |
| O Pilar do Meio | Ritual do Pilar do Meio — Golden Dawn / Israel Regardie / Kraig |
| A Cena do Desejo Realizado | Neville Goddard, *O Despertar da Imaginação* (estado de quase sono) |
| Corte de Laços | visualização de cordões e lâmina de luz violeta |
| Banho de Lua Cheia | ritual lunar de gratidão e soltura |
| Respiração pelos Poros | Franz Bardon, *O Caminho do Adepto* |

Foram gerados com as vozes do Windows para ficarem prontos na hora. Para a versão neural, use "Refazer com outra voz" e escolha uma XTTS.

## Os 308 roteiros novos (15/11 noite): 009 a 316

Escritos por Claude, texto próprio (nenhum trecho copiado dos livros). Todos com `voz: xtts_ana`, esperando a voz nova que outra conversa está escolhendo. **Ainda não viraram áudio** (só 2 de teste). Cada `.md` tem no cabeçalho as linhas `tecnica:` e `fonte:`.

Os roteiros saem de um gerador: `roteiros_fonte\gerar.py` junta uma entrada de relaxamento + o núcleo da técnica com a intenção + uma saída (ou saída de sono). As técnicas e intenções estão em `livros_base.py`, `esotericos.py` e `popular.py`. Para mudar um roteiro, mude ali e rode de novo (ele só apaga e regrava os arquivos da lista `gerados.txt`; os 8 primeiros não são tocados):

```
D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\AutoHipnose\AutoHipnose\.venv\Scripts\python.exe -X utf8 roteiros_fonte\gerar.py
```

Categorias novas (em `CATEGORIAS_PADRAO`, no `motor.py`): Workflow, Possibilidade, Institucional, Gestão, Ataques, Amarrar, Desamarrar. (Abertura de caminhos e Banimento já existiam.) "Ataques" são de defesa ativa no estilo da magia popular: devolver, congelar, azedar o plano, pregar a sombra, afastar. Nenhum pede mal à saúde de alguém.

### Os 3 livros-base: NÃO estão no disco

Busca em 15/11 por "Psiconauta", "Mindset", "Dweck", "Dispenza", "Sobrenatural" em D:, E:, Downloads, Documentos e Área de Trabalho. Só apareceu *O Poder Sobrenatural de uma Mente Transformada* (Bill Johnson), que é outro livro. As técnicas vieram de pesquisa na internet:

| Livro | Técnicas usadas (roteiros) | Onde confirmei |
|---|---|---|
| **Peter J. Carroll, *Liber Null & Psiconauta*** (Penumbra 2016; é o "Psiconauta" mais provável, magia do caos) | imobilidade total; não-pensamento (gnose inibitória); sigilo; gnose excitatória (fôlego/canto); banimento seguido de riso; troca de crença; invocação de arquétipo; sonho lúcido; nem-isto-nem-aquilo — **29 roteiros** | sumário do livro em archive.org (Liber MMM: controle da mente, sonho; Liber LUX: gnose, evocação, invocação); tetragrammaton.com (gnose, riso depois do banimento) |
| **Joe Dispenza, *Como se Tornar Sobrenatural*** | a respiração (subir a energia pela coluna); bênção dos centros de energia (cap. 4); ser ninguém/nenhum tempo; coerência do coração; filme mental + caleidoscópio; meditação caminhando (cap. 9); espaço-tempo/tempo-espaço (cap. 11); glândula pineal; quebrar o hábito de ser você — **29 roteiros** | sumário do livro (capítulos 4, 9, 11); meditação guiada baseada no livro no insight-timer |
| **Carol Dweck, *Mindset*** | o poder do "ainda"; os 4 passos da voz fixa; dar nome à persona fixa; fracasso como informação; elogiar o processo; inspiração no sucesso alheio; escolher o desafio; crescimento nas relações — **24 roteiros** | palestra TED "o poder do ainda" (ascd.org), transcrição em singjupost.com |

Se o doug tiver os 3 livros em outro lugar (ou se "O Psiconauta" for outro livro), dá para conferir as técnicas no texto e ajustar.

### Livros do disco usados

| Autor / livro | Arquivo | Roteiros |
|---|---|---|
| Franz Bardon, *O Caminho do Adepto* | `D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05 - ...` | 17 (espelho da alma, 4 elementos, água magnetizada, controle do pensamento, impregnar o ambiente) |
| Donald M. Kraig, *Modern Magick* | `...\DOCUMENTOS\22 - ...` | 21 (Cruz Cabalística, RMBP, Rosa-Cruz, Hexagrama, talismã, tattvas) |
| Israel Regardie, *Golden Dawn* / *A Árvore da Vida* | `...\DOCUMENTOS\20` e `13` | 9 (circulação do corpo de luz, formas de deuses, vibração de nomes) |
| Éliphas Lévi, *Dogma e Ritual da Alta Magia* | `...\DOCUMENTOS\07` | 10 (saber/ousar/querer/calar, educação da vontade, luz astral) |
| Agrippa, *Filosofia Oculta* | `...\DOCUMENTOS\02` | 14 (os 7 planetas e seus dias, 2 por planeta) |
| Aleister Crowley, *Liber ABA* / *Magick Without Tears* | `...\DOCUMENTOS\03` e `12` | 13 (Liber Resh, Liber Jugorum, Vontade Verdadeira, Liber E) |
| Dion Fortune, *Autodefesa Psíquica* / *A Cabala Mística* | `...\DOCUMENTOS\19` e `15` | 15 (selar a aura, retirar a atenção, devolver sem ódio, limpar a casa, pilar do meio da Árvore) |
| *A Magia Sagrada de Abramelin* | `...\DOCUMENTOS\11` | 9 (oratório interior, Anjo Guardião, domínio das forças baixas) |
| Bruno Gimenes (3 livros) | `D:\Documentos livros\Auto ajuda\` | 9 (banho de ervas e defumação, oração com sentimento, mudar o rumo) |
| Neville Goddard (3 livros) | `...\Auto ajuda\` | 15 (revisão, viver no fim, conversa imaginária, toque, dormir no estado) |
| Osho, *O que é Meditação?* | `...\Auto ajuda\` | 12 (Nadabrahma, testemunha, gibberish, Kundalini) |
| Rhonda Byrne, *A Magia* | `...\Auto ajuda\` | 12 (contar bênçãos, pedra mágica, cheque mágico, água mágica) |
| Eckhart Tolle, *O Poder do Agora* | `...\Auto ajuda\` | 3 (corpo interior) |
| Charles Duhigg, *O Poder do Hábito* | `...\Auto ajuda\` | 4 (gatilho, rotina, recompensa) |
| Magia popular / bruxaria tradicional | folclore, simpatias (sem livro único) | 63 (sete nós, pote de mel, amarrar a língua, desatar nós, queimar cordão, chave, espelho de retorno, congelamento, garrafa da bruxa, pote de vinagre, pregar a sombra, pó de ir embora, sete velas, encruzilhada, vassoura, 3 luas, patuá, guardas do portão) |

### De onde vem cada roteiro (lista completa)

| Nº | Roteiro | Categoria | Técnica | Fonte |
|---|---|---|---|---|
| 009 | Imobilidade: Foco para o Trabalho | Workflow | Imobilidade total (controle da mente, Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 010 | Imobilidade: Quebrar a Compulsão | Banimento | Imobilidade total (controle da mente, Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 011 | Imobilidade: Corpo de Pedra Antes de Dormir | Sono e descanso | Imobilidade total (controle da mente, Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 012 | O Vazio que Responde | Conexão espiritual | Não-pensamento: gnose inibitória (Liber MMM / Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 013 | Mente Vazia, Possibilidade Aberta | Possibilidade | Não-pensamento: gnose inibitória (Liber MMM / Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 014 | Silêncio Contra a Ansiedade | Limpeza energética | Não-pensamento: gnose inibitória (Liber MMM / Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 015 | Sigilo da Prosperidade | Prosperidade | Sigilo: frase de desejo vira símbolo, é carregado e esquecido (magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 016 | Sigilo dos Caminhos Abertos | Abertura de caminhos | Sigilo: frase de desejo vira símbolo, é carregado e esquecido (magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 017 | Sigilo do Projeto Pronto | Workflow | Sigilo: frase de desejo vira símbolo, é carregado e esquecido (magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 018 | Sigilo da Proteção | Proteção | Sigilo: frase de desejo vira símbolo, é carregado e esquecido (magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 019 | Fogo do Fôlego: Coragem | Possibilidade | Gnose excitatória: respiração acelerada e canto para disparar a intenção | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 020 | Fogo do Fôlego: Energia para a Tarefa | Workflow | Gnose excitatória: respiração acelerada e canto para disparar a intenção | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 021 | Fogo do Fôlego: Romper o Bloqueio | Abertura de caminhos | Gnose excitatória: respiração acelerada e canto para disparar a intenção | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 022 | Banimento do Caos com Riso | Banimento | Banimento seguido de riso (Carroll recomenda rir depois de banir) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 023 | Rir do Medo | Proteção | Banimento seguido de riso (Carroll recomenda rir depois de banir) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 024 | Banir o Peso do Dia | Limpeza energética | Banimento seguido de riso (Carroll recomenda rir depois de banir) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 025 | Vestir a Crença da Sorte | Possibilidade | Troca de crença: vestir um paradigma por um tempo (metamorfose, magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 026 | Vestir a Crença do Líder | Gestão | Troca de crença: vestir um paradigma por um tempo (metamorfose, magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 027 | Vestir a Crença do Merecimento | Amor-próprio | Troca de crença: vestir um paradigma por um tempo (metamorfose, magia do caos) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 028 | Invocação do Guerreiro Calmo | Proteção | Invocação: assumir a forma de um arquétipo (Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 029 | Invocação do Rei Justo | Gestão | Invocação: assumir a forma de um arquétipo (Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 030 | Invocação do Mensageiro | Workflow | Invocação: assumir a forma de um arquétipo (Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 031 | Invocação da Grande Mãe | Conexão espiritual | Invocação: assumir a forma de um arquétipo (Liber LUX) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 032 | Sonho Lúcido: O Sinal das Mãos | Sono e descanso | Sonho: preparar o sonho lúcido (Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 033 | Sonho que Traz Resposta | Sono e descanso | Sonho: preparar o sonho lúcido (Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 034 | Sonho de Voo | Sono e descanso | Sonho: preparar o sonho lúcido (Liber MMM) | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 035 | Nem Sim Nem Não: Decisão Difícil | Possibilidade | Nem-isto-nem-aquilo: segurar dois opostos até a mente se calar | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 036 | Nem Vitória Nem Derrota | Gestão | Nem-isto-nem-aquilo: segurar dois opostos até a mente se calar | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 037 | Nem Eu Nem o Outro: Fim da Briga | Desamarrar | Nem-isto-nem-aquilo: segurar dois opostos até a mente se calar | Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com) |
| 038 | Respiração da Coluna: Energia Livre | Conexão espiritual | A Respiração: contrair o corpo e subir a energia pela coluna até o alto da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 039 | Respiração da Coluna: Ânimo da Manhã | Workflow | A Respiração: contrair o corpo e subir a energia pela coluna até o alto da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 040 | Respiração da Coluna: Soltar a Raiva | Limpeza energética | A Respiração: contrair o corpo e subir a energia pela coluna até o alto da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 041 | Bênção dos Centros: Saúde e Inteireza | Conexão espiritual | Bênção dos Centros de Energia (cap. 4) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 042 | Bênção dos Centros: Antes de Dormir | Sono e descanso | Bênção dos Centros de Energia (cap. 4) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 043 | Bênção dos Centros: Amor por Mim | Amor-próprio | Bênção dos Centros de Energia (cap. 4) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 044 | Ser Ninguém: O Campo das Possibilidades | Possibilidade | Ser ninguém, nenhum corpo, nenhum lugar, nenhum tempo: o momento presente | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 045 | Ser Ninguém: Largar o Problema | Limpeza energética | Ser ninguém, nenhum corpo, nenhum lugar, nenhum tempo: o momento presente | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 046 | Ser Ninguém: Sono Sem Pensamento | Sono e descanso | Ser ninguém, nenhum corpo, nenhum lugar, nenhum tempo: o momento presente | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 047 | Coração Grato: Já Recebido | Manifestação | Coerência do coração: sentir a emoção elevada antes do fato | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 048 | Coração Grato: Prosperidade Sentida | Prosperidade | Coerência do coração: sentir a emoção elevada antes do fato | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 049 | Coração Grato: Amor que Chega | Amor-próprio | Coerência do coração: sentir a emoção elevada antes do fato | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 050 | Coração Grato: Equipe em Harmonia | Institucional | Coerência do coração: sentir a emoção elevada antes do fato | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 051 | Filme Mental: A Casa Nova | Manifestação | Filme mental (mind movie) e caleidoscópio | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 052 | Filme Mental: O Emprego Certo | Abertura de caminhos | Filme mental (mind movie) e caleidoscópio | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 053 | Filme Mental: O Negócio Crescendo | Prosperidade | Filme mental (mind movie) e caleidoscópio | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 054 | Filme Mental: A Reunião que Deu Certo | Gestão | Filme mental (mind movie) e caleidoscópio | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 055 | Caminhando como Quem Já Venceu | Possibilidade | Meditação caminhando: andar como o eu do futuro (cap. 9) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 056 | Caminhando para o Trabalho | Workflow | Meditação caminhando: andar como o eu do futuro (cap. 9) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 057 | Caminhando com Saúde | Amor-próprio | Meditação caminhando: andar como o eu do futuro (cap. 9) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 058 | Fora do Tempo: O Futuro Já Existe | Manifestação | Espaço-tempo e tempo-espaço: sair do tempo para entrar no campo (cap. 11) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 059 | Fora do Tempo: Cura do Passado | Desamarrar | Espaço-tempo e tempo-espaço: sair do tempo para entrar no campo (cap. 11) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 060 | Fora do Tempo: Sem Pressa | Sono e descanso | Espaço-tempo e tempo-espaço: sair do tempo para entrar no campo (cap. 11) | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 061 | Cristal da Pineal: Visão Interior | Conexão espiritual | Ativar a glândula pineal: luz no centro da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 062 | Cristal da Pineal: Intuição para Decidir | Possibilidade | Ativar a glândula pineal: luz no centro da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 063 | Cristal da Pineal: Lua e Visão | Rituais lunares | Ativar a glândula pineal: luz no centro da cabeça | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 064 | Quebrar o Hábito: Fim da Procrastinação | Workflow | Quebrar o hábito de ser você: reconhecer, admitir, declarar, entregar, observar | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 065 | Quebrar o Hábito: Fim da Vítima | Amor-próprio | Quebrar o hábito de ser você: reconhecer, admitir, declarar, entregar, observar | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 066 | Quebrar o Hábito: Fim da Preocupação | Limpeza energética | Quebrar o hábito de ser você: reconhecer, admitir, declarar, entregar, observar | Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer) |
| 067 | O Poder do Ainda: Aprender Algo Novo | Possibilidade | O poder do 'ainda' (not yet) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 068 | O Poder do Ainda: Dinheiro | Prosperidade | O poder do 'ainda' (not yet) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 069 | O Poder do Ainda: Equipe que Aprende | Institucional | O poder do 'ainda' (not yet) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 070 | Responder à Voz Fixa: O Desafio | Possibilidade | Os 4 passos: ouvir a voz da mentalidade fixa, reconhecer a escolha, responder, agir | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 071 | Responder à Voz Fixa: A Crítica | Amor-próprio | Os 4 passos: ouvir a voz da mentalidade fixa, reconhecer a escolha, responder, agir | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 072 | Responder à Voz Fixa: A Entrega | Workflow | Os 4 passos: ouvir a voz da mentalidade fixa, reconhecer a escolha, responder, agir | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 073 | Dar Nome ao Medo de Errar | Amor-próprio | Dar nome à persona da mentalidade fixa (edição atualizada de Mindset) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 074 | Dar Nome ao Chefe Interior | Gestão | Dar nome à persona da mentalidade fixa (edição atualizada de Mindset) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 075 | Dar Nome ao Comparador | Possibilidade | Dar nome à persona da mentalidade fixa (edição atualizada de Mindset) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 076 | O Erro que Ensina: Projeto que Falhou | Workflow | Fracasso como informação: o que esse erro me ensina | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 077 | O Erro que Ensina: Relação que Acabou | Desamarrar | Fracasso como informação: o que esse erro me ensina | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 078 | O Erro que Ensina: Falha da Equipe | Institucional | Fracasso como informação: o que esse erro me ensina | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 079 | Elogiar o Caminho: Líder que Forma | Gestão | Elogiar o processo, não o talento (esforço, estratégia, progresso) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 080 | Elogiar o Caminho: Comigo Mesmo | Amor-próprio | Elogiar o processo, não o talento (esforço, estratégia, progresso) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 081 | Elogiar o Caminho: Cultura da Empresa | Institucional | Elogiar o processo, não o talento (esforço, estratégia, progresso) | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 082 | O Sucesso do Outro é um Mapa | Abertura de caminhos | Achar inspiração no sucesso dos outros, não ameaça | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 083 | Sem Inveja, com Mapa: Dinheiro | Prosperidade | Achar inspiração no sucesso dos outros, não ameaça | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 084 | Sem Inveja, com Mapa: Colega | Institucional | Achar inspiração no sucesso dos outros, não ameaça | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 085 | Escolher o Difícil: Novo Cargo | Abertura de caminhos | Escolher o desafio: preferir a tarefa que faz crescer | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 086 | Escolher o Difícil: A Tarefa do Dia | Workflow | Escolher o desafio: preferir a tarefa que faz crescer | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 087 | Escolher o Difícil: Liderar a Mudança | Gestão | Escolher o desafio: preferir a tarefa que faz crescer | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 088 | Crescer a Dois | Amarrar | Mentalidade de crescimento nas relações: sem culpa, crescer juntos | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 089 | Crescer com a Família | Amor-próprio | Mentalidade de crescimento nas relações: sem culpa, crescer juntos | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 090 | Crescer com o Sócio | Gestão | Mentalidade de crescimento nas relações: sem culpa, crescer juntos | Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost) |
| 091 | Espelho da Alma: Conhecer a Si | Conexão espiritual | Espelho da alma branco e negro: introspecção (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 092 | Espelho da Alma: O Trabalho | Workflow | Espelho da alma branco e negro: introspecção (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 093 | Espelho da Alma: O Líder | Gestão | Espelho da alma branco e negro: introspecção (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 094 | Espelho da Alma: O Amor | Amor-próprio | Espelho da alma branco e negro: introspecção (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 095 | Respirar o Fogo: Coragem e Ação | Workflow | Acumulação de um elemento no corpo pela respiração (2º e 3º graus) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 096 | Respirar a Água: Calma Profunda | Sono e descanso | Acumulação de um elemento no corpo pela respiração (2º e 3º graus) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 097 | Respirar o Ar: Leveza e Ideias | Possibilidade | Acumulação de um elemento no corpo pela respiração (2º e 3º graus) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 098 | Respirar a Terra: Firmeza e Sustento | Prosperidade | Acumulação de um elemento no corpo pela respiração (2º e 3º graus) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 099 | Água Magnetizada: Saúde | Limpeza energética | Magnetizar a água com a força vital e a imaginação | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 100 | Água Magnetizada: Sono Tranquilo | Sono e descanso | Magnetizar a água com a força vital e a imaginação | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 101 | Água Magnetizada: Dia de Sorte | Abertura de caminhos | Magnetizar a água com a força vital e a imaginação | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 102 | Mente Domada: Foco no Estudo | Workflow | Observar e controlar os pensamentos (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 103 | Mente Domada: Fim da Ruminação | Limpeza energética | Observar e controlar os pensamentos (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 104 | Mente Domada: Silêncio para Dormir | Sono e descanso | Observar e controlar os pensamentos (1º grau) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 105 | Impregnar o Escritório: Concentração | Workflow | Impregnar o espaço do quarto com uma ideia (impregnação do ambiente) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 106 | Impregnar a Casa: Paz | Proteção | Impregnar o espaço do quarto com uma ideia (impregnação do ambiente) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 107 | Impregnar o Quarto: Descanso | Sono e descanso | Impregnar o espaço do quarto com uma ideia (impregnação do ambiente) | Franz Bardon, O Caminho do Adepto (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\05) |
| 108 | Cruz Cabalística: Equilíbrio | Conexão espiritual | Cruz Cabalística (abertura dos rituais da Golden Dawn) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 109 | Cruz Cabalística: Antes de uma Decisão | Gestão | Cruz Cabalística (abertura dos rituais da Golden Dawn) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 110 | Cruz Cabalística: Abrir o Dia | Workflow | Cruz Cabalística (abertura dos rituais da Golden Dawn) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 111 | Pentagrama: Banimento Diário | Banimento | Ritual Menor de Banimento do Pentagrama, forma guiada (RMBP) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 112 | Pentagrama: Limpar a Casa Nova | Limpeza energética | Ritual Menor de Banimento do Pentagrama, forma guiada (RMBP) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 113 | Pentagrama: Antes de Dormir | Proteção | Ritual Menor de Banimento do Pentagrama, forma guiada (RMBP) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 114 | Pentagrama: Fechar um Ciclo | Banimento | Ritual Menor de Banimento do Pentagrama, forma guiada (RMBP) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 115 | Rosa-Cruz: Véu de Paz | Proteção | Ritual da Rosa-Cruz: véu de proteção e paz | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 116 | Rosa-Cruz: Ambiente de Trabalho Calmo | Institucional | Ritual da Rosa-Cruz: véu de proteção e paz | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 117 | Rosa-Cruz: Cura do Coração | Amor-próprio | Ritual da Rosa-Cruz: véu de proteção e paz | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 118 | Hexagrama: Dar Ordem ao Caos | Gestão | Ritual do Hexagrama: equilíbrio das forças planetárias | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 119 | Hexagrama: Equilíbrio da Vida | Conexão espiritual | Ritual do Hexagrama: equilíbrio das forças planetárias | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 120 | Hexagrama: A Instituição em Harmonia | Institucional | Ritual do Hexagrama: equilíbrio das forças planetárias | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 121 | Talismã da Prosperidade | Prosperidade | Consagrar um talismã: carregar um objeto com a intenção | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 122 | Talismã de Proteção | Proteção | Consagrar um talismã: carregar um objeto com a intenção | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 123 | Talismã da Entrevista | Abertura de caminhos | Consagrar um talismã: carregar um objeto com a intenção | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 124 | Tattva da Terra: O Quadrado Amarelo | Prosperidade | Viagem pelos tattvas: entrar por um símbolo de cor (visão astral) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 125 | Tattva da Água: A Lua Prateada | Rituais lunares | Viagem pelos tattvas: entrar por um símbolo de cor (visão astral) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 126 | Tattva do Fogo: O Triângulo Vermelho | Workflow | Viagem pelos tattvas: entrar por um símbolo de cor (visão astral) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 127 | Tattva do Ar: O Círculo Azul | Possibilidade | Viagem pelos tattvas: entrar por um símbolo de cor (visão astral) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 128 | Tattva do Espírito: O Ovo Negro | Conexão espiritual | Viagem pelos tattvas: entrar por um símbolo de cor (visão astral) | Donald Michael Kraig, Modern Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\22) |
| 129 | Corpo de Luz: Vitalidade | Limpeza energética | Circulação do corpo de luz (continuação do Pilar do Meio) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 130 | Corpo de Luz: Aura Forte | Proteção | Circulação do corpo de luz (continuação do Pilar do Meio) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 131 | Corpo de Luz: Presença no Palco | Gestão | Circulação do corpo de luz (continuação do Pilar do Meio) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 132 | Forma de Hórus: O Que Avança | Ataques | Assumir a forma de um deus egípcio (Golden Dawn): Hórus e Harpócrates | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 133 | Forma de Harpócrates: O Silêncio | Proteção | Assumir a forma de um deus egípcio (Golden Dawn): Hórus e Harpócrates | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 134 | Forma de Thoth: A Sabedoria | Workflow | Assumir a forma de um deus egípcio (Golden Dawn): Hórus e Harpócrates | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 135 | Vibrar EHEIE: Eu Serei | Possibilidade | Vibração de nomes divinos (técnica da Golden Dawn) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 136 | Vibrar IAO: A Luz | Conexão espiritual | Vibração de nomes divinos (técnica da Golden Dawn) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 137 | Vibrar AGLA: A Força | Proteção | Vibração de nomes divinos (técnica da Golden Dawn) | Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\20 e 13) |
| 138 | Saber: A Virtude da Mente | Workflow | Saber, Ousar, Querer, Calar: as quatro virtudes do mago | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 139 | Ousar: A Virtude da Coragem | Possibilidade | Saber, Ousar, Querer, Calar: as quatro virtudes do mago | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 140 | Querer: A Virtude da Vontade | Manifestação | Saber, Ousar, Querer, Calar: as quatro virtudes do mago | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 141 | Calar: A Virtude do Segredo | Proteção | Saber, Ousar, Querer, Calar: as quatro virtudes do mago | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 142 | Vontade Educada: Acordar na Hora | Workflow | Educação da vontade: pequenos atos difíceis feitos todo dia | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 143 | Vontade Educada: Guardar Dinheiro | Prosperidade | Educação da vontade: pequenos atos difíceis feitos todo dia | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 144 | Vontade Educada: A Palavra Cumprida | Gestão | Educação da vontade: pequenos atos difíceis feitos todo dia | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 145 | Luz Astral: Ser Lembrado | Abertura de caminhos | A luz astral: imprimir uma imagem no grande agente mágico | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 146 | Luz Astral: A Marca da Empresa | Institucional | A luz astral: imprimir uma imagem no grande agente mágico | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 147 | Luz Astral: Encontrar Alguém | Amarrar | A luz astral: imprimir uma imagem no grande agente mágico | Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\07) |
| 148 | Sol: Brilho e Sucesso (domingo) | Prosperidade | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 149 | Sol: Saúde e Vitalidade (domingo) | Limpeza energética | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 150 | Lua: Sonhos e Intuição (segunda-feira) | Rituais lunares | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 151 | Lua: Sono que Cura (segunda-feira) | Sono e descanso | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 152 | Marte: Força e Defesa (terça-feira) | Ataques | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 153 | Marte: Coragem para Agir (terça-feira) | Workflow | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 154 | Mercúrio: Comunicação e Negócios (quarta-feira) | Workflow | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 155 | Mercúrio: Bons Acordos (quarta-feira) | Institucional | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 156 | Júpiter: Expansão e Fartura (quinta-feira) | Prosperidade | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 157 | Júpiter: Autoridade Justa (quinta-feira) | Gestão | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 158 | Vênus: Amor e Beleza (sexta-feira) | Amor-próprio | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 159 | Vênus: Atrair Afeto (sexta-feira) | Amarrar | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 160 | Saturno: Limites e Proteção (sábado) | Banimento | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 161 | Saturno: Amarrar o Mal (sábado) | Amarrar | Virtudes dos planetas e o dia planetário (Filosofia Oculta) | Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\02) |
| 162 | Saudação ao Sol Nascente | Workflow | Liber Resh: as quatro saudações diárias ao sol | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 163 | Saudação ao Sol do Meio-Dia | Prosperidade | Liber Resh: as quatro saudações diárias ao sol | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 164 | Saudação ao Sol Poente | Limpeza energética | Liber Resh: as quatro saudações diárias ao sol | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 165 | Saudação ao Sol da Meia-Noite | Sono e descanso | Liber Resh: as quatro saudações diárias ao sol | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 166 | Vigiar a Palavra 'Não Consigo' | Possibilidade | Liber III vel Jugorum: vigiar um hábito pequeno para fortalecer a vontade | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 167 | Vigiar a Reclamação | Limpeza energética | Liber III vel Jugorum: vigiar um hábito pequeno para fortalecer a vontade | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 168 | Vigiar o Celular | Workflow | Liber III vel Jugorum: vigiar um hábito pequeno para fortalecer a vontade | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 169 | A Órbita da Estrela: Vocação | Abertura de caminhos | Buscar a Vontade Verdadeira: o que só você veio fazer | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 170 | A Órbita da Estrela: Sem Comparação | Amor-próprio | Buscar a Vontade Verdadeira: o que só você veio fazer | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 171 | A Órbita da Estrela: Missão da Equipe | Institucional | Buscar a Vontade Verdadeira: o que só você veio fazer | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 172 | Respiração Quadrada: Calma Antes da Prova | Workflow | Liber E: postura firme e respiração ritmada (asana e pranayama) | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 173 | Respiração Quadrada: Raiva Domada | Limpeza energética | Liber E: postura firme e respiração ritmada (asana e pranayama) | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 174 | Respiração Quadrada: Para Dormir | Sono e descanso | Liber E: postura firme e respiração ritmada (asana e pranayama) | Aleister Crowley, Liber ABA / Magick (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\03) e Magick Without Tears (\12) |
| 175 | Selar a Aura: Lugares Pesados | Proteção | Selar a aura: o ovo de luz fechado (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 176 | Selar a Aura: Pessoas que Sugam | Ataques | Selar a aura: o ovo de luz fechado (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 177 | Selar a Aura: Trabalho com Público | Institucional | Selar a aura: o ovo de luz fechado (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 178 | Não Alimentar o Medo | Proteção | Retirar a atenção: não alimentar o ataque com medo (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 179 | Não Alimentar a Inveja | Ataques | Retirar a atenção: não alimentar o ataque com medo (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 180 | Não Alimentar a Fofoca | Institucional | Retirar a atenção: não alimentar o ataque com medo (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 181 | Espelho Sem Ódio: Mau-Olhado | Ataques | Devolver sem ódio: o reflexo que manda de volta (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 182 | Espelho Sem Ódio: Palavras Duras | Ataques | Devolver sem ódio: o reflexo que manda de volta (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 183 | Espelho Sem Ódio: Inveja no Trabalho | Institucional | Devolver sem ódio: o reflexo que manda de volta (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 184 | Limpar a Casa: Depois de uma Briga | Limpeza energética | Limpar e guardar a casa contra presenças e cargas (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 185 | Limpar a Casa: Presenças da Noite | Proteção | Limpar e guardar a casa contra presenças e cargas (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 186 | Limpar o Escritório | Institucional | Limpar e guardar a casa contra presenças e cargas (Autodefesa Psíquica) | Dion Fortune, Autodefesa Psíquica (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\19) |
| 187 | Árvore da Vida: Subir Até a Coroa | Conexão espiritual | Subir pelo pilar do meio da Árvore da Vida: de Malkut a Kether (A Cabala Mística) | Dion Fortune, A Cabala Mística (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\15) |
| 188 | Árvore da Vida: Beleza no Coração | Amor-próprio | Subir pelo pilar do meio da Árvore da Vida: de Malkut a Kether (A Cabala Mística) | Dion Fortune, A Cabala Mística (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\15) |
| 189 | Árvore da Vida: Sonho Fértil | Rituais lunares | Subir pelo pilar do meio da Árvore da Vida: de Malkut a Kether (A Cabala Mística) | Dion Fortune, A Cabala Mística (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\15) |
| 190 | Oratório Interior: Recolhimento | Conexão espiritual | Purificação e oratório interior (preparação de Abramelin) | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 191 | Oratório Interior: Perdão | Limpeza energética | Purificação e oratório interior (preparação de Abramelin) | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 192 | Oratório Interior: Pedido Sério | Manifestação | Purificação e oratório interior (preparação de Abramelin) | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 193 | O Anjo Guardião: Orientação | Conexão espiritual | Conhecimento e conversação do Santo Anjo Guardião | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 194 | O Anjo Guardião: Proteção na Estrada | Proteção | Conhecimento e conversação do Santo Anjo Guardião | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 195 | O Anjo Guardião: Sono Guardado | Sono e descanso | Conhecimento e conversação do Santo Anjo Guardião | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 196 | Comandar a Preguiça | Workflow | Domínio dos espíritos rebeldes: comandar as próprias forças baixas | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 197 | Comandar a Raiva | Banimento | Domínio dos espíritos rebeldes: comandar as próprias forças baixas | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 198 | Comandar o Vício | Banimento | Domínio dos espíritos rebeldes: comandar as próprias forças baixas | A Magia Sagrada de Abramelin, o Mago (disco: D:\FACEBOOK\FACEBOOK\DOCUMENTOS\11) |
| 199 | Banho de Arruda e Guiné | Limpeza energética | Banho de ervas e defumação, feitos na imaginação (Ritual de Limpeza Energética) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 200 | Banho de Alecrim e Manjericão: Ânimo | Abertura de caminhos | Banho de ervas e defumação, feitos na imaginação (Ritual de Limpeza Energética) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 201 | Banho de Rosas: Amor-Próprio | Amor-próprio | Banho de ervas e defumação, feitos na imaginação (Ritual de Limpeza Energética) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 202 | Oração pela Família | Proteção | Oração com sentimento: pedir já sentindo (As Lições do Poder da Oração) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 203 | Oração pelo Trabalho | Prosperidade | Oração com sentimento: pedir já sentindo (As Lições do Poder da Oração) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 204 | Oração pela Paz Interior | Conexão espiritual | Oração com sentimento: pedir já sentindo (As Lições do Poder da Oração) | Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: D:\Documentos livros\Auto ajuda) |
| 205 | Mudar o Rumo: Saúde | Amor-próprio | Mudar o rumo: assumir a responsabilidade e reprogramar a vida (7 Lições) | Bruno Gimenes, 7 Lições Para Mudar o Rumo da Sua Vida (disco: D:\Documentos livros\Auto ajuda) |
| 206 | Mudar o Rumo: Carreira | Abertura de caminhos | Mudar o rumo: assumir a responsabilidade e reprogramar a vida (7 Lições) | Bruno Gimenes, 7 Lições Para Mudar o Rumo da Sua Vida (disco: D:\Documentos livros\Auto ajuda) |
| 207 | Mudar o Rumo: Finanças | Prosperidade | Mudar o rumo: assumir a responsabilidade e reprogramar a vida (7 Lições) | Bruno Gimenes, 7 Lições Para Mudar o Rumo da Sua Vida (disco: D:\Documentos livros\Auto ajuda) |
| 208 | Revisão do Dia: A Discussão | Desamarrar | Revisão: reescrever o dia antes de dormir | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 209 | Revisão do Dia: O Erro no Trabalho | Workflow | Revisão: reescrever o dia antes de dormir | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 210 | Revisão do Dia: Para Dormir em Paz | Sono e descanso | Revisão: reescrever o dia antes de dormir | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 211 | Viver no Fim: A Promoção | Abertura de caminhos | Viver no fim: o sentimento do desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 212 | Viver no Fim: A Dívida Paga | Prosperidade | Viver no fim: o sentimento do desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 213 | Viver no Fim: O Amor Presente | Amarrar | Viver no fim: o sentimento do desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 214 | Conversa Imaginária: O Negócio Deu Certo | Prosperidade | Conversa imaginária: ouvir os amigos comentando o desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 215 | Conversa Imaginária: A Cura | Limpeza energética | Conversa imaginária: ouvir os amigos comentando o desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 216 | Conversa Imaginária: A Aprovação | Abertura de caminhos | Conversa imaginária: ouvir os amigos comentando o desejo realizado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 217 | O Toque: A Chave da Casa | Manifestação | O aperto de mão imaginado: sentir pelo tato o fato consumado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 218 | O Toque: O Aperto de Mão do Acordo | Institucional | O aperto de mão imaginado: sentir pelo tato o fato consumado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 219 | O Toque: A Mão Amada | Amarrar | O aperto de mão imaginado: sentir pelo tato o fato consumado | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 220 | Dormir no Desejo: Está Feito | Sono e descanso | Assumir o estado: dormir no sentimento do desejo (O Poder da Consciência) | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 221 | Dormir no Desejo: Sou Amado | Sono e descanso | Assumir o estado: dormir no sentimento do desejo (O Poder da Consciência) | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 222 | Dormir no Desejo: Tenho o Suficiente | Sono e descanso | Assumir o estado: dormir no sentimento do desejo (O Poder da Consciência) | Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: D:\Documentos livros\Auto ajuda) |
| 223 | Zumbido da Abelha: Paz | Limpeza energética | Nadabrahma: meditação do zumbido | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 224 | Zumbido da Abelha: Antes de Dormir | Sono e descanso | Nadabrahma: meditação do zumbido | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 225 | Zumbido da Abelha: Reiniciar a Mente | Workflow | Nadabrahma: meditação do zumbido | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 226 | A Testemunha: A Tristeza | Limpeza energética | Ser testemunha: observar sem se identificar | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 227 | A Testemunha: A Ansiedade | Proteção | Ser testemunha: observar sem se identificar | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 228 | A Testemunha: O Ciúme | Desamarrar | Ser testemunha: observar sem se identificar | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 229 | Gibberish: Jogar Fora a Raiva | Limpeza energética | Gibberish: falar sem sentido para esvaziar a mente, depois silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 230 | Gibberish: Limpar a Mente para Criar | Possibilidade | Gibberish: falar sem sentido para esvaziar a mente, depois silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 231 | Gibberish: Sair da Reunião | Gestão | Gibberish: falar sem sentido para esvaziar a mente, depois silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 232 | Sacudir o Estresse | Limpeza energética | Kundalini: sacudir o corpo e depois parar em silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 233 | Sacudir o Medo Antes de Agir | Possibilidade | Kundalini: sacudir o corpo e depois parar em silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 234 | Sacudir para Acordar | Workflow | Kundalini: sacudir o corpo e depois parar em silêncio | Osho, O que é Meditação? (disco: D:\Documentos livros\Auto ajuda) |
| 235 | Contar Bênçãos: O Corpo | Amor-próprio | Contar as bênçãos: lista de gratidão do dia (A Magia, prática 1) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 236 | Contar Bênçãos: O Trabalho | Institucional | Contar as bênçãos: lista de gratidão do dia (A Magia, prática 1) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 237 | Contar Bênçãos: O Dinheiro | Prosperidade | Contar as bênçãos: lista de gratidão do dia (A Magia, prática 1) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 238 | Pedra Mágica: O Melhor do Dia | Sono e descanso | A pedra mágica: um objeto para lembrar de agradecer (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 239 | Pedra Mágica: Para Atrair | Manifestação | A pedra mágica: um objeto para lembrar de agradecer (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 240 | Pedra Mágica: Pelas Pessoas | Amor-próprio | A pedra mágica: um objeto para lembrar de agradecer (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 241 | Cheque Mágico: O Valor que Falta | Prosperidade | O cheque mágico e o dinheiro mágico: agradecer pelo dinheiro antes dele chegar (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 242 | Cheque Mágico: O Sonho Grande | Manifestação | O cheque mágico e o dinheiro mágico: agradecer pelo dinheiro antes dele chegar (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 243 | Dinheiro Mágico: Pagar com Gratidão | Prosperidade | O cheque mágico e o dinheiro mágico: agradecer pelo dinheiro antes dele chegar (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 244 | Água Abençoada: Saúde | Limpeza energética | A água mágica: agradecer pela água e abençoá-la antes de beber (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 245 | Água Abençoada: Calma | Sono e descanso | A água mágica: agradecer pela água e abençoá-la antes de beber (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 246 | Água Abençoada: Alegria | Amor-próprio | A água mágica: agradecer pela água e abençoá-la antes de beber (A Magia) | Rhonda Byrne, A Magia (disco: D:\Documentos livros\Auto ajuda) |
| 247 | Corpo Interior: Sair da Preocupação | Limpeza energética | O corpo interior: sentir a vida dentro do corpo para sair da mente | Eckhart Tolle, O Poder do Agora (disco: D:\Documentos livros\Auto ajuda) |
| 248 | Corpo Interior: Presença no Trabalho | Workflow | O corpo interior: sentir a vida dentro do corpo para sair da mente | Eckhart Tolle, O Poder do Agora (disco: D:\Documentos livros\Auto ajuda) |
| 249 | Corpo Interior: Presença Divina | Conexão espiritual | O corpo interior: sentir a vida dentro do corpo para sair da mente | Eckhart Tolle, O Poder do Agora (disco: D:\Documentos livros\Auto ajuda) |
| 250 | Trocar o Hábito: A Pausa do Trabalho | Workflow | O ciclo do hábito: gatilho, rotina e recompensa (trocar a rotina) | Charles Duhigg, O Poder do Hábito (disco: D:\Documentos livros\Auto ajuda) |
| 251 | Trocar o Hábito: A Equipe | Gestão | O ciclo do hábito: gatilho, rotina e recompensa (trocar a rotina) | Charles Duhigg, O Poder do Hábito (disco: D:\Documentos livros\Auto ajuda) |
| 252 | Trocar o Hábito: Comer Ansioso | Amor-próprio | O ciclo do hábito: gatilho, rotina e recompensa (trocar a rotina) | Charles Duhigg, O Poder do Hábito (disco: D:\Documentos livros\Auto ajuda) |
| 253 | Trocar o Hábito: Rotina da Empresa | Institucional | O ciclo do hábito: gatilho, rotina e recompensa (trocar a rotina) | Charles Duhigg, O Poder do Hábito (disco: D:\Documentos livros\Auto ajuda) |
| 254 | Sete Nós: Amarrar a Sorte | Amarrar | Nós no cordão: amarrar com sete nós | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 255 | Sete Nós: Amarrar o Compromisso | Amarrar | Nós no cordão: amarrar com sete nós | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 256 | Sete Nós: Amarrar o Dinheiro em Casa | Prosperidade | Nós no cordão: amarrar com sete nós | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 257 | Sete Nós: Amarrar a Promessa | Gestão | Nós no cordão: amarrar com sete nós | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 258 | Adoçar o Chefe | Institucional | Pote de mel: adoçamento (simpatia de adoçar) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 259 | Adoçar a Relação do Casal | Amarrar | Pote de mel: adoçamento (simpatia de adoçar) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 260 | Adoçar o Cliente | Prosperidade | Pote de mel: adoçamento (simpatia de adoçar) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 261 | Adoçar a Família | Proteção | Pote de mel: adoçamento (simpatia de adoçar) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 262 | Amarrar a Língua da Fofoca | Ataques | Amarrar a língua: calar a fofoca e a calúnia | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 263 | Amarrar a Calúnia no Trabalho | Institucional | Amarrar a língua: calar a fofoca e a calúnia | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 264 | Amarrar a Língua Própria | Amarrar | Amarrar a língua: calar a fofoca e a calúnia | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 265 | Desatar os Nós da Vida | Desamarrar | Desatar os nós: soltar um por um o que está preso | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 266 | Desatar os Nós do Dinheiro | Prosperidade | Desatar os nós: soltar um por um o que está preso | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 267 | Desatar os Nós da Família | Desamarrar | Desatar os nós: soltar um por um o que está preso | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 268 | Desatar os Nós da Garganta | Amor-próprio | Desatar os nós: soltar um por um o que está preso | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 269 | Queimar a Amarração Amorosa | Desamarrar | Queimar o cordão: desfazer amarração feita contra você | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 270 | Queimar a Amarração do Trabalho | Desamarrar | Queimar o cordão: desfazer amarração feita contra você | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 271 | Queimar a Amarração Antiga | Banimento | Queimar o cordão: desfazer amarração feita contra você | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 272 | A Chave que Destranca o Caminho | Abertura de caminhos | A chave e a fechadura: destrancar o que foi trancado | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 273 | A Chave que Solta a Prisão | Desamarrar | A chave e a fechadura: destrancar o que foi trancado | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 274 | A Chave do Coração | Amor-próprio | A chave e a fechadura: destrancar o que foi trancado | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 275 | Espelho de Retorno: Feitiço | Ataques | Espelho de retorno: devolver ao remetente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 276 | Espelho de Retorno: Olho Gordo | Ataques | Espelho de retorno: devolver ao remetente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 277 | Espelho de Retorno: Praga Rogada | Ataques | Espelho de retorno: devolver ao remetente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 278 | Congelar o Perseguidor | Ataques | Congelamento: pôr no gelo quem te persegue (simpatia do congelador) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 279 | Congelar o Processo | Ataques | Congelamento: pôr no gelo quem te persegue (simpatia do congelador) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 280 | Congelar a Fofoca no Trabalho | Institucional | Congelamento: pôr no gelo quem te persegue (simpatia do congelador) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 281 | Garrafa da Bruxa: Casa Protegida | Ataques | Garrafa da bruxa: prender o mal num recipiente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 282 | Garrafa da Bruxa: Negócio Protegido | Proteção | Garrafa da bruxa: prender o mal num recipiente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 283 | Garrafa da Bruxa: Contra Inimigos | Ataques | Garrafa da bruxa: prender o mal num recipiente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 284 | Azedar a Armação | Ataques | Pote de vinagre: azedar o que vem contra você (oposto do adoçamento) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 285 | Azedar a Concorrência Desleal | Ataques | Pote de vinagre: azedar o que vem contra você (oposto do adoçamento) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 286 | Azedar a Intriga | Ataques | Pote de vinagre: azedar o que vem contra você (oposto do adoçamento) | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 287 | Pregar a Sombra do Passado | Banimento | Pregar a sombra: parar quem te segue | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 288 | Pregar a Sombra do Inimigo | Ataques | Pregar a sombra: parar quem te segue | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 289 | Pregar a Sombra da Doença | Limpeza energética | Pregar a sombra: parar quem te segue | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 290 | Pó de Ir Embora: Visita Indesejada | Ataques | Pó de ir embora: sal, pimenta e enxofre para afastar | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 291 | Pó de Ir Embora: Má Sorte | Banimento | Pó de ir embora: sal, pimenta e enxofre para afastar | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 292 | Pó de Ir Embora: Vizinho Barulhento | Ataques | Pó de ir embora: sal, pimenta e enxofre para afastar | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 293 | Sete Velas: Caminhos do Trabalho | Abertura de caminhos | Sete velas nos sete caminhos | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 294 | Sete Velas: Caminhos do Amor | Abertura de caminhos | Sete velas nos sete caminhos | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 295 | Sete Velas: Caminhos do Dinheiro | Prosperidade | Sete velas nos sete caminhos | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 296 | Encruzilhada: A Escolha Certa | Possibilidade | A encruzilhada: pedir licença e escolher a estrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 297 | Encruzilhada: Abrir o que Travou | Abertura de caminhos | A encruzilhada: pedir licença e escolher a estrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 298 | Encruzilhada: Pedido de Emprego | Abertura de caminhos | A encruzilhada: pedir licença e escolher a estrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 299 | Vassoura: Varrer a Energia Parada | Limpeza energética | Vassoura da bruxa: varrer de dentro para fora | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 300 | Vassoura: Varrer a Má Sorte | Banimento | Vassoura da bruxa: varrer de dentro para fora | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 301 | Vassoura: Varrer o Escritório | Workflow | Vassoura da bruxa: varrer de dentro para fora | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 302 | Lua Nova: Semear um Projeto | Rituais lunares | Lua nova: plantar a semente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 303 | Lua Nova: Semear um Hábito | Rituais lunares | Lua nova: plantar a semente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 304 | Lua Nova: Semear o Amor | Rituais lunares | Lua nova: plantar a semente | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 305 | Lua Minguante: Soltar a Mágoa | Rituais lunares | Lua minguante: deixar ir | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 306 | Lua Minguante: Soltar o Vício | Banimento | Lua minguante: deixar ir | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 307 | Lua Minguante: Soltar a Dívida | Prosperidade | Lua minguante: deixar ir | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 308 | Lua Crescente: Fazer o Dinheiro Crescer | Rituais lunares | Lua crescente: fazer crescer | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 309 | Lua Crescente: Fazer o Negócio Crescer | Prosperidade | Lua crescente: fazer crescer | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 310 | Lua Crescente: Fazer a Coragem Crescer | Possibilidade | Lua crescente: fazer crescer | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 311 | Patuá de Proteção Pessoal | Proteção | Patuá: saquinho de proteção para levar junto | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 312 | Patuá para Viagem | Proteção | Patuá: saquinho de proteção para levar junto | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 313 | Patuá para o Trabalho | Prosperidade | Patuá: saquinho de proteção para levar junto | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 314 | Guardas do Portão: A Casa | Proteção | Arruda e guiné no portão: guarda da entrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 315 | Guardas do Portão: A Empresa | Institucional | Arruda e guiné no portão: guarda da entrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
| 316 | Guardas do Portão: Contra Visitas Más | Ataques | Arruda e guiné no portão: guarda da entrada | Magia popular / bruxaria tradicional (folclore e simpatias; forma guiada escrita por Claude) |
