# Feitiço Guiado V2 — Navegação (tela → botão → destino)

Proposta do Claude, 16/11/2026. São 14 telas de 1440x900 na moldura do Windows (`../../_MOLDURA_WINDOWS/`), com uma camada própria em `feitico.css`.
O programa que existe hoje está em `D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\FEITICO_GUIADO`. Ele **não foi alterado**: só foi lido.

## Barra de abas (igual em todas as telas)

| Aba | Vai para |
|---|---|
| Início | tela_01_inicio.html |
| Biblioteca | tela_02_biblioteca.html |
| Montar | tela_03_montar.html (as telas 04 e 05 também acendem esta aba) |
| Praticar | tela_06_praticar.html (a tela 07 também acende esta aba) |
| Diário | tela_08_diario.html |
| Aprendizado | tela_09_aprendizado.html |
| Vozes | tela_10_vozes.html |
| Categorias | tela_11_categorias.html |
| Outra pessoa / casa | tela_12_outra_pessoa_casa.html |
| Configurações | tela_13_configuracoes.html |
| Instrução | tela_14_instrucao.html (F1 liga e desliga em qualquer tela) |

## Caminho principal

Início → Montar (03) → Revisar e gerar (04) → Áudio pronto (05) → Praticar (06) → O que sentiu (07) → Diário (08) → Aprendizado (09) → de volta ao Montar com a sugestão do grafo.

## Botões de cada tela

### 01 · Início
| Botão | Destino ou ação |
|---|---|
| Gerar (12 s) e praticar | gera com a voz do Windows e abre 06 |
| Ver o rastro no grafo | 09 |
| Outra sugestão | 02 (lista ordenada por "melhor sentido") |
| Continuar montando | 03 (com o rascunho salvo) |
| Regras do lote | 13 (seção Lote noturno) |
| Abrir o diário | 08 |
| Cartões "Montar", "Outra pessoa ou casa", "Biblioteca" | 03, 12, 02 |

### 02 · Biblioteca
| Botão | Destino ou ação |
|---|---|
| Categoria na lista da esquerda | filtra a lista (ação) |
| Organizar categorias | 11 |
| Gerar os 22 com voz Windows | 04 (lote; conferência roda para cada um) |
| Praticar | 06 |
| Ver / editar texto | 04 |
| Refazer com outra voz | 04 (com a voz em aberto) |
| Abrir em tijolos | 03 (o roteiro é quebrado em tijolos) |
| Para outra pessoa | 12 |
| Exportar MP3 | ação: escolhe a pasta e salva MP3 + .txt sem metadados do PC |
| Mudar categoria | ação: menu com as 17 categorias |
| Tirar da biblioteca | ação: move para `biblioteca\removidos`, "Desfazer" por 30 s |

### 03 · Montar (galeria de frases-tijolo)
| Botão | Destino ou ação |
|---|---|
| Tipo de tijolo (esquerda) | filtra a galeria (ação) |
| "+" em cada tijolo | põe o tijolo no fim do trilho (ação) |
| Como funciona | 14 |
| Sugerir pelo grafo | ação: monta o trilho pelo pulso do grafo (15% de exploração) |
| Salvar rascunho | ação: grava o rascunho (aparece no Início) |
| Revisar e gerar | 04 |

### 04 · Revisar e gerar
| Botão | Destino ou ação |
|---|---|
| Testar (voz) | 10 |
| Voltar a montar | 03 |
| Pôr no lote noturno | ação: entra na fila das 22:30 |
| Gerar agora | 05 (só acende sem «marca» vazia) |

### 05 · Áudio pronto (resultado)
| Botão | Destino ou ação |
|---|---|
| Praticar agora | 06 |
| Ver na biblioteca | 02 |
| Refazer com outra voz | 04 |
| Mandar para outra pessoa | 12 |
| Exportar MP3 + texto | ação: salva sem metadados do PC |

### 06 · Praticar
| Botão | Destino ou ação |
|---|---|
| Voltar ao corpo agora (Esc) | toca 40 s de aterramento e abre 07 já marcando o ponto |
| −15 s / pausa / +15 s | ação no player |
| Terminar e contar o que senti | 07 |
| Marcar agora (4 botões) | ação: marca o momento sem parar o áudio |
| Chaves (frase, círculo, tela apagada, desligar PC) | ação |

### 07 · O que sentiu (resultado da prática)
| Botão | Destino ou ação |
|---|---|
| Escala de nitidez, momento, emoções, corpo, incômodo | ação: preenche a ficha |
| Pular | 01 (grava só "ouviu até o fim", sem nota; o peso não muda) |
| Gravar no diário | 08 (e grava o episódio com nota no grafo) |
| Levar para o Montar | 03 (com o tijolo de plano sugerido) |

### 08 · Diário
| Botão | Destino ou ação |
|---|---|
| Filtros (dias, categoria, só com incômodo) | ação |
| Abrir ficha selecionada | 07 (só leitura da ficha antiga) |
| Praticar de novo | 06 |
| Ver no grafo | 09 |
| Exportar diário (.txt) | ação |

### 09 · Aprendizado (grafo)
| Botão | Destino ou ação |
|---|---|
| Clicar num nó | ação: mostra arestas e variáveis à direita |
| Montar com isso | 03 (trilho já com a resposta do pulso) |
| Simular 20 variações | ação: episódios com origem `simulacao_propria` |
| Ver episódios | 08 |

### 10 · Vozes
| Botão | Destino ou ação |
|---|---|
| Ouvir (cada voz) | ação |
| Ouvir A / Ouvir B / Prefiro A / Prefiro B | ação: voto vira episódio `douglas_feedback` |
| + Nova palavra | ação: linha nova no dicionário de pronúncia |
| Usar nesta montagem | 04 |

### 11 · Categorias
| Botão | Destino ou ação |
|---|---|
| Nova categoria | ação: abre o editor à direita vazio |
| Salvar / Ocultar | ação (ocultar não apaga) |
| Ver os 31 | 02 filtrada na categoria |
| Ver prévia da mescla | ação: mostra roteiros e arestas afetados antes de gravar a migração |

### 12 · Para outra pessoa / casa
| Botão | Destino ou ação |
|---|---|
| Modo, intenção, consentimento, cômodos | ação: preenche a prévia |
| Montar com isso | 03 |
| Revisar e gerar | 04 |

### 13 · Configurações
| Botão | Destino ou ação |
|---|---|
| Abrir (pastas) | ação: abre a pasta no Explorer |
| Validar (grafo) | ação: roda `validar_gep.py` só lendo |
| Vozes | 10 |
| Restaurar padrão / Salvar | ação |

### 14 · Instrução
| Botão | Destino ou ação |
|---|---|
| Sair da instrução | 03 |
| Balões | ação: toca um exemplo falado; não mudam dados |

## Conferência dos links

Todos os `href` das 14 telas apontam para arquivos que existem nesta pasta (conferido por script em 16/11). Os botões que não levam a outra tela fazem uma ação descrita acima; nenhum fica sem função.
