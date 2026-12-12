# Para a conversa que retoma o Feitiço Guiado (15/11, depois das 19h)

O programa JÁ EXISTE e foi testado. Não crie outro: continue este.

- Pasta: `D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\FEITICO_GUIADO\`
- Leia o `LEIA-ME.md` (como abrir, marcas no texto, formato dos roteiros).
- Abrir: `INICIAR.bat` → http://127.0.0.1:8777 (a porta 8765 é do Super Trunfo).
- Testado como usuário em 15/11 17:2x: abrir o formulário, escrever, escolher voz, gerar, aparecer na biblioteca, tocar.

## O que já está pronto

- Tela com biblioteca por categoria, criar áudio novo (título, categoria nova ou existente, voz, fundo, velocidade, pausas), refazer com outra voz, baixar, mudar categoria, tirar da biblioteca (vai para `removidos`, não apaga).
- 8 roteiros-base em `roteiros\` (01 a 08), já gerados em áudio com as vozes do Windows. As técnicas vieram de livros do disco: Kraig (*Modern Magick*: relaxamento e Pilar do Meio), Gimenes (*Ritual de Limpeza Energética*), Neville Goddard (*O Despertar da Imaginação*), Bardon (*O Caminho do Adepto*: respiração pelos poros).

## O que FALTA (é com você)

1. **As 2 ou 3 descrições do doug e os 3 livros que ele indicou nesta conversa.** A sessão que criou o programa (outra conta) não conseguiu ler esta conversa. Escreva os roteiros com base no que o doug descreveu aqui, como arquivos `.md` em `roteiros\` (formato no LEIA-ME), e rode `motor.py --roteiros`. Faça versões a partir das descrições dele, no estilo meditação/ritual guiado, podendo ser mais esotérico, de bruxaria.
2. **Pesquisa nos 3 livros que ele passou:** use as técnicas deles nos roteiros novos e cite a fonte de cada técnica no LEIA-ME (tabela "de onde vem cada roteiro").
3. **Voz neural:** os 8 primeiros estão com a voz do Windows. Gere a versão XTTS (`voz: xtts_ana` ou `xtts_damien`) quando a placa de vídeo estiver livre. A trava pesada `FORJA\TRAVA_PROCESSO_PESADO.json` é respeitada pelo próprio worker do XTTS.
4. Outros livros de esoterismo no disco, se precisar: `D:\FACEBOOK\FACEBOOK\DOCUMENTOS\` (Agrippa, Crowley, Bardon, Lévi, Regardie, Dion Fortune, Kraig, Abramelin) e `D:\Documentos livros\Auto ajuda\`.
