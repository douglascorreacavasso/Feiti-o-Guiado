# Feiti-o-Guiado — laboratório R09

Candidato de **metadados bibliográficos**. O leitor nativo `catalogo.ler` abre o JSON e detecta formato básico; a candidata ignora tipos que não sejam referências bibliográficas e só sinaliza fonte ausente, ano inválido e referência ausente/repetida. Não verifica fatos externamente, não lê ou escreve corpo do texto, não altera catálogo e não gera conteúdo guiado, alegações mágicas, instruções terapêuticas ou persuasivas.

A prioridade é consultiva e opt-in, baseada no GEP local. IDs de ensaio são sintéticos; títulos, nomes de pessoas ou conteúdo não entram no grafo. Na bancada, o GEP chamado pela função nativa `grafo_feitico.abrir` usou o contrato GEP publicado no HEM, revisão `1b7cdadf24e6d06add81da387b05e60282840b3e`, módulo `PROGRAMA/app/_gep_contrato/gep.py`, em memória. A dependência instalada no Windows não foi inspecionada. Para executar localmente, disponibilize seu módulo oficial `gep` no ambiente Python e rode, em `PROGRAMA`, `python -m testes.bancada_revisao_r09`. O teste substitui só a fronteira de arquivos por JSON sintético em RAM, sem usar o catálogo do usuário.

18 preferências sintéticas de treino; 18 referências inéditas de reserva, com identificadores próprios, 54 episódios/9 arestas. A ordem determinística por campos fez 12/18; reordenação candidata 18/18; regra diretamente informada pelo mesmo contexto 18/18. Doze abstenções. Não mudou quais alertas existiam, só a ordem. O teste verificou opt-out, deduplicação, ignorar registros fora do escopo, ausência de escrita e grafo congelado na reserva. Sem promoção.

[Resultados por caso](experimento-tecnico-r09.json). Execução da bancada passou; não foram reexecutadas as suítes completas nem homologadas UI, Windows ou instalação. Main preservada.
