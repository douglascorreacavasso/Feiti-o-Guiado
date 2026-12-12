# -*- coding: utf-8 -*-
"""Técnicas dos livros esotéricos e de autoajuda que ESTÃO no disco (texto próprio de Claude, 15/11/2026).
Pastas: D:\\FACEBOOK\\FACEBOOK\\DOCUMENTOS\\ e D:\\Documentos livros\\Auto ajuda\\
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

DOC = r"D:\FACEBOOK\FACEBOOK\DOCUMENTOS"
AUTO = r"D:\Documentos livros\Auto ajuda"
F_BARDON = f"Franz Bardon, O Caminho do Adepto (disco: {DOC}\\05)"
F_KRAIG = f"Donald Michael Kraig, Modern Magick (disco: {DOC}\\22)"
F_REGARDIE = f"Israel Regardie, A Golden Dawn e A Árvore da Vida (disco: {DOC}\\20 e 13)"
F_LEVI = f"Éliphas Lévi, Dogma e Ritual da Alta Magia (disco: {DOC}\\07)"
F_AGRIPPA = f"Heinrich Cornelius Agrippa, Filosofia Oculta, livros 1 e 2 (disco: {DOC}\\02)"
F_CROWLEY = f"Aleister Crowley, Liber ABA / Magick (disco: {DOC}\\03) e Magick Without Tears (\\12)"
F_FORTUNE = f"Dion Fortune, Autodefesa Psíquica (disco: {DOC}\\19)"
F_FORTUNE_C = f"Dion Fortune, A Cabala Mística (disco: {DOC}\\15)"
F_ABRAMELIN = f"A Magia Sagrada de Abramelin, o Mago (disco: {DOC}\\11)"
F_GIMENES = f"Bruno Gimenes, Ritual de Limpeza Energética e As Lições do Poder da Oração (disco: {AUTO})"
F_NEVILLE = f"Neville Goddard, O Despertar da Imaginação, O Poder da Consciência, Sua Fé e Sua Fortuna (disco: {AUTO})"
F_OSHO = f"Osho, O que é Meditação? (disco: {AUTO})"
F_BYRNE = f"Rhonda Byrne, A Magia (disco: {AUTO})"
F_TOLLE = f"Eckhart Tolle, O Poder do Agora (disco: {AUTO})"
F_DUHIGG = f"Charles Duhigg, O Poder do Hábito (disco: {AUTO})"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    # ===================================================== BARDON
    dict(id="bar_espelho", tecnica="Espelho da alma branco e negro: introspecção (1º grau)", fonte=F_BARDON, nucleo="""
Franz Bardon começa o caminho do adepto com um exercício de honestidade: montar dois espelhos da alma. Um branco, com as suas qualidades. Um negro, com as suas sombras.

Hoje o espelho olha para «ALVO».

[pausa 4]

Imagine à sua esquerda um espelho de moldura escura. Nele aparecem os seus defeitos nessa área. Sem drama. Só olhe.

[pausa 15]

Escolha um só desses defeitos. O mais forte. Dê um nome a ele.

[pausa 8]

Agora imagine à sua direita um espelho de moldura clara. Nele aparecem as suas qualidades. Olhe com a mesma calma.

[pausa 15]

Escolha a qualidade que é o contrário do defeito que você nomeou.

«IMAGEM»

[pausa 10]

Repita: {«FRASE»}

[pausa 12]

O trabalho do adepto não é se odiar pelo espelho negro. É fazer o espelho branco crescer, um pouco por dia.

[pausa 6]""", intencoes=[
        I("Espelho da Alma: Conhecer a Si", "Conexão espiritual", "quem você é de verdade",
          "Eu me vejo inteiro, e me aceito para poder mudar.",
          "Veja os dois espelhos se aproximando até virarem um só, onde luz e sombra cabem juntas."),
        I("Espelho da Alma: O Trabalho", "Workflow", "o seu jeito de trabalhar",
          "Eu troco a pressa pelo cuidado, e a dispersão pelo foco.",
          "No espelho claro, veja-se trabalhando concentrado, uma coisa de cada vez."),
        I("Espelho da Alma: O Líder", "Gestão", "o seu jeito de liderar pessoas",
          "Eu lidero com o melhor de mim e vigio o pior.",
          "No espelho claro, veja-se escutando antes de responder."),
        I("Espelho da Alma: O Amor", "Amor-próprio", "o seu jeito de amar",
          "Eu amo sem me perder.",
          "No espelho claro, veja-se dizendo não com carinho e sim com verdade."),
    ]),
    dict(id="bar_elem", tecnica="Acumulação de um elemento no corpo pela respiração (2º e 3º graus)", fonte=F_BARDON, nucleo="""
Bardon ensina a respirar um elemento: puxar para dentro do corpo, pela respiração e pelos poros, a qualidade de um dos quatro elementos.

Hoje o elemento é «ALVO».

[pausa 4]

Imagine que você está no centro de um espaço sem fim, todo feito desse elemento.

«IMAGEM»

[pausa 10]

Ao inspirar, puxe o elemento para dentro, pelo nariz e por todos os poros da pele. Ao soltar o ar, ele fica. Ele não sai.

[pausa 6]

Inspire... e o corpo se enche um pouco mais.

[pausa 6]

Inspire... e mais um pouco.

[pausa 6]

Continue por algumas respirações. Sinta o corpo inteiro cheio do elemento, até a ponta dos dedos.

[pausa 20]

Agora diga, com o corpo cheio: {«FRASE»}

[pausa 10]

Para não ficar carregado demais, faça o caminho de volta. Ao soltar o ar, devolva o elemento ao espaço infinito. Uma respiração de cada vez, até o corpo ficar no seu estado normal.

[pausa 20]""", intencoes=[
        I("Respirar o Fogo: Coragem e Ação", "Workflow", "o fogo",
          "Eu tenho força para agir.",
          "Um mar de fogo vermelho, quente, que não queima você, só aquece."),
        I("Respirar a Água: Calma Profunda", "Sono e descanso", "a água",
          "Eu sou calmo como o fundo do mar.",
          "Um oceano azul e fresco, sem fim, e você flutuando nele."),
        I("Respirar o Ar: Leveza e Ideias", "Possibilidade", "o ar",
          "Minha mente é leve e cheia de ideias.",
          "Um céu azul-claro, sem chão, com uma brisa leve atravessando tudo."),
        I("Respirar a Terra: Firmeza e Sustento", "Prosperidade", "a terra",
          "Eu sou firme e minha vida tem chão.",
          "Uma terra escura, pesada, fértil, que se estende em todas as direções."),
    ]),
    dict(id="bar_agua", tecnica="Magnetizar a água com a força vital e a imaginação", fonte=F_BARDON, nucleo="""
Para este trabalho, se puder, tenha perto de você um copo de água. Se não tiver, imagine o copo.

Bardon ensina que a água pode receber e guardar a força vital e uma intenção.

[pausa 3]

Respire fundo algumas vezes e imagine que, a cada inspiração, você junta mais força vital no corpo. Uma luz branca, densa, que se acumula.

[pausa 15]

Agora estenda as mãos sobre o copo. Imagine que essa luz desce pelos braços e entra na água.

[pausa 8]

Enquanto ela entra, coloque na água a intenção: «ALVO».

«IMAGEM»

[pausa 10]

Diga para a água: {«FRASE»}

[pausa 10]

A água está carregada. Ao fim deste áudio, beba devagar, sentindo a intenção entrar no seu corpo junto com cada gole.

[pausa 6]""", intencoes=[
        I("Água Magnetizada: Saúde", "Limpeza energética", "a saúde do seu corpo",
          "Cada gole me limpa e me renova.",
          "Veja a água ficando levemente brilhante, como se tivesse uma pequena luz dentro."),
        I("Água Magnetizada: Sono Tranquilo", "Sono e descanso", "um sono tranquilo",
          "Esta água me leva ao sono tranquilo.",
          "Veja a água ficando de um azul muito escuro, quieta como um lago à noite."),
        I("Água Magnetizada: Dia de Sorte", "Abertura de caminhos", "um dia de encontros felizes",
          "Hoje os bons encontros me procuram.",
          "Veja pequenos brilhos dourados girando dentro da água."),
    ]),
    dict(id="bar_pensam", tecnica="Observar e controlar os pensamentos (1º grau)", fonte=F_BARDON, nucleo="""
O primeiro exercício mental de Bardon é observar os pensamentos como quem observa pessoas passando na rua. Depois, aprender a escolher qual pensamento fica.

Hoje o tema é «ALVO».

[pausa 4]

Durante alguns minutos, apenas observe. Que pensamentos aparecem? Não segure nenhum. Não expulse nenhum.

[pausa 25]

Agora escolha um só pensamento e segure ele. Os outros vão querer entrar. Volte com calma ao escolhido.

«IMAGEM»

[pausa 20]

Agora, faça o contrário: esvazie. Nenhum pensamento. Se um vier, deixe passar e volte ao vazio.

[pausa 20]

Você acabou de mostrar a si mesmo que a mente obedece. Termine com a frase: {«FRASE»}

[pausa 8]""", intencoes=[
        I("Mente Domada: Foco no Estudo", "Workflow", "o estudo de hoje",
          "Minha mente fica onde eu coloco.",
          "O pensamento escolhido é a página que você vai estudar. Veja ela clara, linha por linha."),
        I("Mente Domada: Fim da Ruminação", "Limpeza energética", "o pensamento que fica voltando",
          "Eu escolho o que penso.",
          "O pensamento escolhido é uma imagem de paz: uma praia vazia ao amanhecer."),
        I("Mente Domada: Silêncio para Dormir", "Sono e descanso", "o silêncio antes do sono",
          "Minha mente descansa quando eu deito.",
          "O pensamento escolhido é uma vela acesa num quarto escuro, a chama sem se mexer."),
    ]),
    dict(id="bar_espaco", tecnica="Impregnar o espaço do quarto com uma ideia (impregnação do ambiente)", fonte=F_BARDON, nucleo="""
Bardon ensina que um ambiente pode ser impregnado com uma ideia, como um perfume que fica no ar.

Hoje você vai impregnar o lugar onde está com «ALVO».

[pausa 4]

Respire fundo e acumule força vital no corpo, uma luz que se adensa a cada inspiração.

[pausa 15]

Agora, ao expirar, deixe essa luz sair por todos os poros e encher o quarto. Ela toca as paredes, o teto, o chão, os móveis.

[pausa 10]

Dentro dessa luz, coloque a ideia.

«IMAGEM»

[pausa 10]

Diga: {«FRASE»} E imagine que cada canto do quarto guarda essas palavras.

[pausa 12]

Toda vez que você entrar neste lugar, vai respirar essa ideia sem esforço.

[pausa 6]""", intencoes=[
        I("Impregnar o Escritório: Concentração", "Workflow", "concentração e produtividade",
          "Aqui a mente trabalha clara e sem pressa.",
          "Veja o ar ficando limpo e levemente azul, como uma manhã fria e clara."),
        I("Impregnar a Casa: Paz", "Proteção", "paz e proteção",
          "Esta casa é paz e ninguém traz guerra para dentro dela.",
          "Veja uma luz verde e morna enchendo todos os cômodos, um por um."),
        I("Impregnar o Quarto: Descanso", "Sono e descanso", "descanso profundo",
          "Neste quarto o sono vem fácil.",
          "Veja o ar do quarto ficando azul-escuro, com pequenas estrelas paradas."),
    ]),

    # ===================================================== KRAIG
    dict(id="kra_cruz", tecnica="Cruz Cabalística (abertura dos rituais da Golden Dawn)", fonte=F_KRAIG, nucleo="""
A Cruz Cabalística é o primeiro ritual que Kraig ensina. Ela alinha você entre o alto e o baixo, a direita e a esquerda.

Fique de pé se puder, virado para o leste. Ou sentado, imaginando.

[pausa 4]

Imagine-se crescendo. Ficando enorme, maior que a casa, maior que a cidade, até a Terra ficar pequena sob os seus pés.

[pausa 8]

Acima da sua cabeça brilha uma esfera de luz branca. Toque a testa e vibre, por dentro, a palavra {Atá}. Que quer dizer: Teu é.

[pausa 5]

A luz desce pelo corpo até os pés. Toque o peito e vibre: {Malkut}. O Reino.

[pausa 5]

Toque o ombro direito. Uma luz nasce ali. Vibre: {Ve-Gueburá}. E o Poder.

[pausa 5]

Toque o ombro esquerdo. A luz atravessa o peito até lá. Vibre: {Ve-Guedulá}. E a Glória.

[pausa 5]

Junte as mãos no peito. Vibre: {Le-Olam}. Para sempre. {Amém}.

[pausa 8]

Você é agora uma cruz de luz. Desse centro, coloque a intenção: «ALVO».

«IMAGEM»

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Cruz Cabalística: Equilíbrio", "Conexão espiritual", "o equilíbrio entre força e bondade",
          "Eu sou centro e equilíbrio.",
          "Veja a cruz de luz girando devagar dentro do peito, como uma bússola encontrando o norte."),
        I("Cruz Cabalística: Antes de uma Decisão", "Gestão", "uma decisão importante",
          "Eu decido do meu centro, não do meu medo.",
          "Veja a decisão como uma pedra que você segura no centro da cruz, onde tudo fica claro."),
        I("Cruz Cabalística: Abrir o Dia", "Workflow", "o dia que começa",
          "Eu começo o dia inteiro e alinhado.",
          "Veja o sol nascendo no leste, bem à sua frente, alinhado com a cruz."),
    ]),
    dict(id="kra_rmbp", tecnica="Ritual Menor de Banimento do Pentagrama, forma guiada (RMBP)", fonte=F_KRAIG, nucleo="""
Este é o ritual de banimento mais conhecido da magia cerimonial. Kraig recomenda fazer todos os dias. Aqui ele vai guiado, de forma simples.

O que vamos banir: «ALVO».

[pausa 4]

Faça a Cruz Cabalística: toque a testa, {Atá}. O peito, {Malkut}. O ombro direito, {Ve-Gueburá}. O esquerdo, {Ve-Guedulá}. As mãos juntas, {Le-Olam, Amém}.

[pausa 6]

Vire para o leste. Desenhe no ar uma estrela de cinco pontas, de fogo azul, começando pela ponta de baixo à esquerda. Aponte para o centro dela e vibre: {Iod He Vau He}.

[pausa 6]

Vire para o sul. Desenhe outra estrela. Vibre: {Adonai}.

[pausa 6]

Vire para o oeste. Outra estrela. Vibre: {Eheie}.

[pausa 6]

Vire para o norte. A última. Vibre: {Agla}.

[pausa 6]

Volte ao leste. Abra os braços em cruz e diga:

À minha frente, Rafael. Atrás de mim, Gabriel. À minha direita, Miguel. À minha esquerda, Uriel.

[pausa 5]

À minha volta flamejam os pentagramas, e em mim brilha a estrela de seis raios.

[pausa 8]

«IMAGEM»

[pausa 8]

{«FRASE»}

[pausa 5]

Feche com a Cruz Cabalística mais uma vez. {Atá... Malkut... Ve-Gueburá... Ve-Guedulá... Le-Olam, Amém.}

[pausa 8]""", intencoes=[
        I("Pentagrama: Banimento Diário", "Banimento", "tudo o que não é seu",
          "O que não é meu volta para o lugar de onde veio.",
          "Dentro do círculo de pentagramas, sinta o ar ficar limpo, como depois da chuva."),
        I("Pentagrama: Limpar a Casa Nova", "Limpeza energética", "o que ficou na casa dos antigos moradores",
          "Esta casa é limpa e agora é minha.",
          "Veja os pentagramas crescendo até ficarem do tamanho das paredes da casa."),
        I("Pentagrama: Antes de Dormir", "Proteção", "medos e presenças da noite",
          "Esta noite eu durmo guardado.",
          "Veja os quatro arcanjos de pé, nos quatro cantos da cama."),
        I("Pentagrama: Fechar um Ciclo", "Banimento", "um ciclo que precisa terminar",
          "Este ciclo está encerrado.",
          "Veja uma porta antiga se fechando, e os pentagramas pregados nela como selos."),
    ]),
    dict(id="kra_rosa", tecnica="Ritual da Rosa-Cruz: véu de proteção e paz", fonte=F_KRAIG, nucleo="""
Kraig descreve o Ritual da Rosa-Cruz como um véu. Ele não expulsa: ele esconde e acalma. Bom para dias em que você precisa de paz e de não ser notado pelo que é ruim.

O pedido de hoje: «ALVO».

[pausa 4]

Imagine na sua mão um incenso aceso. Vá até o canto à sua frente e à direita. Desenhe no ar uma cruz com um círculo no centro, a rosa-cruz. No centro dela, vibre: {Ieheshua}.

[pausa 6]

Leve a linha de fumaça até o próximo canto. Mais uma rosa-cruz. {Ieheshua}.

[pausa 6]

Próximo canto. {Ieheshua}.

[pausa 6]

Último canto. {Ieheshua}.

[pausa 6]

Volte ao primeiro canto. Agora faça uma rosa-cruz acima da sua cabeça... e uma abaixo, nos seus pés.

[pausa 6]

Você está dentro de uma esfera de seis rosas-cruzes, ligadas por um fio de luz dourada.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Rosa-Cruz: Véu de Paz", "Proteção", "paz e discrição",
          "Eu passo em paz e o mal não me vê.",
          "Veja um véu dourado, fino como seda, descendo ao seu redor."),
        I("Rosa-Cruz: Ambiente de Trabalho Calmo", "Institucional", "um ambiente de trabalho calmo",
          "Neste lugar as brigas se desfazem.",
          "Veja a esfera de rosas-cruzes crescendo até cobrir o escritório inteiro."),
        I("Rosa-Cruz: Cura do Coração", "Amor-próprio", "um coração ferido",
          "Meu coração descansa e se cura.",
          "Veja uma rosa vermelha abrindo-se devagar no centro do seu peito."),
    ]),
    dict(id="kra_hex", tecnica="Ritual do Hexagrama: equilíbrio das forças planetárias", fonte=F_KRAIG, nucleo="""
Depois do pentagrama, que trabalha com os elementos, Kraig ensina o hexagrama, que trabalha com as forças dos planetas. É um ritual de equilíbrio e de comando.

A intenção de hoje: «ALVO».

[pausa 4]

Faça a Cruz Cabalística, devagar.

[pausa 10]

Agora imagine, à sua frente, uma estrela de seis pontas, feita de dois triângulos entrelaçados. Um aponta para cima, como fogo. Outro aponta para baixo, como água.

[pausa 8]

Vire-se e veja a mesma estrela em cada direção: à sua frente, à direita, atrás, à esquerda.

[pausa 10]

No centro de cada hexagrama, uma luz dourada pulsa. O que estava em excesso se acalma. O que estava em falta se completa.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Hexagrama: Dar Ordem ao Caos", "Gestão", "colocar ordem no que está bagunçado",
          "Cada coisa no seu lugar, cada força na sua medida.",
          "Veja papéis espalhados se organizando sozinhos em pilhas certas."),
        I("Hexagrama: Equilíbrio da Vida", "Conexão espiritual", "o equilíbrio entre trabalho, amor e descanso",
          "Minha vida está em equilíbrio.",
          "Veja os dois triângulos se encaixando perfeitamente, sem nenhuma ponta sobrando."),
        I("Hexagrama: A Instituição em Harmonia", "Institucional", "o funcionamento da empresa ou do grupo",
          "Cada setor cumpre a sua parte, e o todo funciona.",
          "Veja o organograma da empresa como uma estrela, com todas as pontas iluminadas."),
    ]),
    dict(id="kra_talisma", tecnica="Consagrar um talismã: carregar um objeto com a intenção", fonte=F_KRAIG, nucleo="""
Kraig dedica uma parte do Modern Magick aos talismãs: objetos carregados com uma única intenção.

Pegue um objeto pequeno. Uma pedra, um anel, uma moeda, um papel com um desenho. Se não tiver, imagine.

O objeto vai guardar «ALVO».

[pausa 4]

Segure o objeto com as duas mãos. Primeiro, limpe ele: imagine uma luz branca passando por ele e levando embora tudo o que estava ali antes.

[pausa 10]

Agora, carregue. Imagine a intenção como uma luz da cor certa.

«IMAGEM»

[pausa 8]

Essa luz sai das suas mãos e entra no objeto. Ele fica mais pesado. Mais quente.

[pausa 10]

Diga para ele: {«FRASE»}

[pausa 6]

Por fim, sele. Imagine uma cruz de luz sobre o objeto, fechando a luz lá dentro.

[pausa 6]

Leve o objeto com você. Não mostre para ninguém. Ele trabalha melhor em segredo.

[pausa 6]""", intencoes=[
        I("Talismã da Prosperidade", "Prosperidade", "a fartura",
          "Onde você estiver, o dinheiro chega.",
          "Uma luz dourada, como ouro derretido, densa e quente."),
        I("Talismã de Proteção", "Proteção", "a proteção",
          "Você me guarda de todo mal.",
          "Uma luz azul-escura, firme, como aço polido."),
        I("Talismã da Entrevista", "Abertura de caminhos", "uma entrevista ou reunião decisiva",
          "Você abre a boca certa para mim.",
          "Uma luz laranja, brilhante, como o sol do fim da tarde."),
    ]),
    dict(id="kra_tattva", tecnica="Viagem pelos tattvas: entrar por um símbolo de cor (visão astral)", fonte=F_KRAIG, nucleo="""
Os tattvas são cinco símbolos de cor usados pela Golden Dawn e por Kraig para viajar na imaginação. Cada um é uma porta.

A porta de hoje é «ALVO».

[pausa 4]

Imagine o símbolo grande à sua frente, em cores fortes, brilhando sobre um fundo escuro.

«IMAGEM»

[pausa 10]

Olhe para ele sem piscar, na imaginação, até ele ficar ainda mais vivo.

[pausa 10]

Agora o símbolo cresce até o tamanho de uma porta. Você passa por ela.

[pausa 8]

Do outro lado existe uma paisagem. Não invente. Deixe aparecer. Olhe para o chão, para o céu, para o horizonte.

[pausa 20]

Se alguém aparecer, pergunte: Você vem em nome da luz? Só converse com quem responder que sim.

[pausa 15]

Antes de voltar, diga: {«FRASE»}

[pausa 5]

Volte pela mesma porta. O símbolo fica pequeno de novo. Deixe ele se apagar.

[pausa 8]""", intencoes=[
        I("Tattva da Terra: O Quadrado Amarelo", "Prosperidade", "a porta da terra",
          "Eu trago comigo a firmeza da terra.",
          "Um quadrado amarelo, sólido, brilhando forte."),
        I("Tattva da Água: A Lua Prateada", "Rituais lunares", "a porta da água",
          "Eu trago comigo a sabedoria da água.",
          "Uma lua crescente prateada, deitada, como um barco."),
        I("Tattva do Fogo: O Triângulo Vermelho", "Workflow", "a porta do fogo",
          "Eu trago comigo o fogo da ação.",
          "Um triângulo vermelho, com a ponta para cima, ardendo."),
        I("Tattva do Ar: O Círculo Azul", "Possibilidade", "a porta do ar",
          "Eu trago comigo a liberdade do ar.",
          "Um círculo azul-claro, perfeito, flutuando."),
        I("Tattva do Espírito: O Ovo Negro", "Conexão espiritual", "a porta do espírito",
          "Eu trago comigo o silêncio do espírito.",
          "Um ovo negro e brilhante, com um leve tom violeta nas bordas."),
    ]),

    # ===================================================== REGARDIE
    dict(id="reg_circ", tecnica="Circulação do corpo de luz (continuação do Pilar do Meio)", fonte=F_REGARDIE, nucleo="""
Depois do Pilar do Meio, Regardie ensina a fazer a luz circular pelo corpo. Imagine que a luz já está acesa do alto da cabeça até os pés.

[pausa 4]

Primeiro circuito: a luz desce pelo lado esquerdo do corpo, da cabeça até o pé esquerdo... passa por baixo dos pés... e sobe pelo lado direito até a cabeça.

Acompanhe com a respiração. Desce ao soltar. Sobe ao puxar.

[pausa 15]

Segundo circuito: a luz desce pela frente do corpo, pelo rosto, peito, barriga, pernas... passa por baixo dos pés... e sobe pelas costas.

[pausa 15]

Terceiro circuito: a luz sobe dos pés numa espiral, girando ao redor do corpo como uma faixa, até o alto da cabeça.

[pausa 15]

E, por fim, um chafariz: a luz sobe pelo centro do corpo e jorra do alto da cabeça, caindo ao seu redor como água.

[pausa 15]

Dentro dessa luz que circula, coloque «ALVO».

«IMAGEM»

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Corpo de Luz: Vitalidade", "Limpeza energética", "a sua energia vital",
          "A luz circula em mim e tudo em mim se renova.",
          "Sinta cada célula sendo tocada pela luz, como plantas recebendo chuva."),
        I("Corpo de Luz: Aura Forte", "Proteção", "uma aura forte e brilhante",
          "Minha luz é forte e me envolve.",
          "Veja o chafariz de luz formando um ovo brilhante ao seu redor, sem frestas."),
        I("Corpo de Luz: Presença no Palco", "Gestão", "a presença diante de pessoas",
          "Quando eu falo, a minha luz chega primeiro.",
          "Veja-se diante de um grupo e a luz saindo de você antes das palavras."),
    ]),
    dict(id="reg_deus", tecnica="Assumir a forma de um deus egípcio (Golden Dawn): Hórus e Harpócrates", fonte=F_REGARDIE, nucleo="""
Na Golden Dawn, os magos assumem a forma de deuses egípcios para trabalhar com a força deles. Regardie descreve essas posturas.

Hoje você vai assumir a forma de «ALVO».

[pausa 4]

Imagine a figura bem à sua frente, enorme, colorida, viva.

«IMAGEM»

[pausa 12]

Agora a figura vira de costas para você... e você entra nela. A cabeça dela sobre a sua. Os braços dela nos seus braços.

[pausa 10]

Assuma a postura, de verdade ou na imaginação. Sinta o corpo ficando maior, mais antigo, mais calmo.

[pausa 12]

Fale como ela fala: {«FRASE»}

[pausa 15]

Fique na forma por mais algum tempo.

[pausa 15]

Agora saia da forma com respeito. Dê um passo para trás, na imaginação, e veja a figura de novo à sua frente. Agradeça.

[pausa 8]""", intencoes=[
        I("Forma de Hórus: O Que Avança", "Ataques", "Hórus, o deus com cabeça de falcão",
          "Eu avanço, e o que se opõe a mim recua.",
          "Um homem alto, de cabeça de falcão, com o pé esquerdo à frente e os braços estendidos, projetando força."),
        I("Forma de Harpócrates: O Silêncio", "Proteção", "Harpócrates, o menino do silêncio",
          "No meu silêncio ninguém me alcança.",
          "Um menino de pé sobre uma flor de lótus, com o dedo indicador sobre os lábios, envolto num ovo de luz azul."),
        I("Forma de Thoth: A Sabedoria", "Workflow", "Thoth, o deus da escrita, com cabeça de íbis",
          "Minhas palavras são precisas e meu registro é claro.",
          "Uma figura de cabeça de íbis segurando uma pena e uma tábua de escrever."),
    ]),
    dict(id="reg_vibra", tecnica="Vibração de nomes divinos (técnica da Golden Dawn)", fonte=F_REGARDIE, nucleo="""
Vibrar um nome é falar de um jeito que o som faz o corpo inteiro tremer. Regardie descreve isso como a base do trabalho vocal da Golden Dawn.

O nome de hoje guarda «ALVO».

[pausa 4]

Inspire fundo. Imagine que o ar desce até os pés e enche o corpo como um balão.

[pausa 6]

Agora, ao soltar, deixe sair o som, longo, grave, como um sino:

«IMAGEM»

[pausa 8]

Sinta onde ele vibra. No peito? Na cabeça? Nos ossos?

[pausa 6]

De novo. Inspire... e vibre.

[pausa 10]

Uma terceira vez. Agora imagine que o som sai de você e vai até os confins do universo.

[pausa 12]

No silêncio que fica, diga por dentro: {«FRASE»}

[pausa 15]""", intencoes=[
        I("Vibrar EHEIE: Eu Serei", "Possibilidade", "o nome Eheie, que quer dizer eu serei",
          "Eu serei. E o que eu serei já começou.",
          "{Eeee... hhheeee... iiiieeeee.}"),
        I("Vibrar IAO: A Luz", "Conexão espiritual", "o nome IAO, antigo nome da luz",
          "A luz vibra em mim.",
          "{Iiiiii... Aaaaaa... Ooooooo.}"),
        I("Vibrar AGLA: A Força", "Proteção", "o nome Agla, que quer dizer tu és poderoso para sempre",
          "Sou guardado por um poder que não acaba.",
          "{Aaaa... guuuu... laaaa.}"),
    ]),

    # ===================================================== LÉVI
    dict(id="lev_quatro", tecnica="Saber, Ousar, Querer, Calar: as quatro virtudes do mago", fonte=F_LEVI, nucleo="""
Éliphas Lévi resumiu a arte mágica em quatro verbos: saber, ousar, querer e calar. Hoje o trabalho é com um deles: «ALVO».

[pausa 5]

«IMAGEM»

[pausa 15]

Lévi dizia que esses quatro verbos são como os quatro cantos de uma pirâmide. Sem um deles, ela não fica de pé.

[pausa 8]

Leve esse verbo para o seu dia. Para uma situação concreta que você vai viver amanhã.

[pausa 12]

Repita: {«FRASE»}

[pausa 15]""", intencoes=[
        I("Saber: A Virtude da Mente", "Workflow", "saber",
          "Antes de agir, eu entendo.",
          "Imagine uma biblioteca enorme e silenciosa. Você pega o livro certo, abre na página certa, e entende. Saber é olhar antes de pular."),
        I("Ousar: A Virtude da Coragem", "Possibilidade", "ousar",
          "Eu ouso o que os outros só imaginam.",
          "Imagine-se na beira de um rio largo. Do outro lado está o que você quer. Você entra na água sem esperar a ponte."),
        I("Querer: A Virtude da Vontade", "Manifestação", "querer",
          "Minha vontade é firme como pedra.",
          "Imagine uma flecha já disparada, voando reta para o alvo, sem desviar com o vento."),
        I("Calar: A Virtude do Segredo", "Proteção", "calar",
          "O que é meu, eu guardo.",
          "Imagine uma semente enterrada no escuro. Ninguém vê. Ninguém comenta. E ela cresce."),
    ]),
    dict(id="lev_vontade", tecnica="Educação da vontade: pequenos atos difíceis feitos todo dia", fonte=F_LEVI, nucleo="""
Para Lévi, a vontade se educa como um músculo: com pequenos atos difíceis, repetidos todo dia, sem falhar.

Hoje você vai escolher um pequeno ato para «ALVO».

[pausa 4]

Pense em algo pequeno. Que leve um minuto. Que você possa fazer todos os dias. Algo um pouco chato.

[pausa 10]

«IMAGEM»

[pausa 8]

Agora faça um pacto consigo mesmo. Durante os próximos trinta dias, você vai fazer esse ato. Sem pular nenhum dia.

[pausa 6]

Não pela coisa em si. Mas para ensinar ao seu corpo que, quando você decide, acontece.

[pausa 8]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Vontade Educada: Acordar na Hora", "Workflow", "acordar na hora certa",
          "Quando eu decido, acontece.",
          "Veja-se levantando da cama assim que o despertador toca, sem negociar."),
        I("Vontade Educada: Guardar Dinheiro", "Prosperidade", "guardar um pouco de dinheiro",
          "Todo dia eu guardo um pouco, e o pouco vira muito.",
          "Veja-se colocando uma moeda num pote todos os dias, e o pote enchendo."),
        I("Vontade Educada: A Palavra Cumprida", "Gestão", "cumprir o que promete",
          "Minha palavra vale.",
          "Veja-se anotando uma promessa pequena e riscando a anotação no fim do dia, cumprida."),
    ]),
    dict(id="lev_luz", tecnica="A luz astral: imprimir uma imagem no grande agente mágico", fonte=F_LEVI, nucleo="""
Lévi falava de uma luz invisível que liga todas as coisas. Ele a chamava de luz astral, ou grande agente mágico. As imagens fortes e repetidas ficam gravadas nela, como num espelho.

Hoje você vai gravar nessa luz «ALVO».

[pausa 4]

Imagine ao seu redor um mar de luz prateada, fluida, viva. Ela vai até o horizonte e além.

[pausa 10]

No centro desse mar, forme a imagem. Com cuidado. Com detalhes. Com cor.

«IMAGEM»

[pausa 15]

Agora sopre essa imagem para dentro da luz. Ela se espalha como uma gota de tinta na água... e chega a todos os lugares.

[pausa 10]

{«FRASE»}

[pausa 15]

Repita esse trabalho por vários dias. A luz astral grava o que é repetido com vontade.

[pausa 6]""", intencoes=[
        I("Luz Astral: Ser Lembrado", "Abertura de caminhos", "ser lembrado pelas pessoas certas",
          "As pessoas certas se lembram de mim.",
          "Veja o seu rosto sorrindo, e esse rosto aparecendo na mente de quem pode te ajudar."),
        I("Luz Astral: A Marca da Empresa", "Institucional", "a imagem da sua empresa ou projeto",
          "Nosso nome é lembrado com respeito.",
          "Veja o símbolo da sua empresa brilhando e se multiplicando em muitos lugares."),
        I("Luz Astral: Encontrar Alguém", "Amarrar", "encontrar a pessoa que procura você também",
          "Quem procura por mim, me encontra.",
          "Veja dois pontos de luz, longe um do outro, que começam a se aproximar."),
    ]),

    # ===================================================== AGRIPPA (planetas)
    dict(id="agr_planeta", tecnica="Virtudes dos planetas e o dia planetário (Filosofia Oculta)", fonte=F_AGRIPPA, nucleo="""
Agrippa ensinava que cada planeta governa certas forças, cores, metais e dias da semana. Trabalhar com o planeta certo, no dia certo, dá força ao pedido.

O planeta de hoje rege «ALVO».

[pausa 5]

«IMAGEM»

[pausa 12]

Agora imagine um raio dessa luz descendo do céu até o alto da sua cabeça.

[pausa 6]

Ele desce pelo seu corpo e se acumula no peito.

[pausa 10]

Respire essa luz. A cada respiração, ela fica mais forte.

[pausa 15]

Diga para o planeta, com respeito: {«FRASE»}

[pausa 15]

Agradeça ao planeta. O raio sobe de volta para o céu, mas uma parte da luz fica com você.

[pausa 6]""", intencoes=[
        I("Sol: Brilho e Sucesso (domingo)", "Prosperidade", "o sucesso, o brilho e a fama boa",
          "Que o meu nome brilhe como o sol.",
          "Veja o Sol enorme e dourado no céu. Seu dia é domingo, seu metal é o ouro."),
        I("Sol: Saúde e Vitalidade (domingo)", "Limpeza energética", "a vitalidade e a saúde",
          "Que o calor do sol encha o meu corpo de vida.",
          "Veja um sol nascente, laranja-dourado, aquecendo o seu rosto."),
        I("Lua: Sonhos e Intuição (segunda-feira)", "Rituais lunares", "os sonhos, a intuição e as marés da vida",
          "Que a lua clareie os meus sonhos.",
          "Veja a Lua cheia e prateada sobre o mar. Seu dia é segunda-feira, seu metal é a prata."),
        I("Lua: Sono que Cura (segunda-feira)", "Sono e descanso", "o sono e o descanso",
          "Que a lua me embale até o sono.",
          "Veja uma lua minguante, branca e fina, sobre um lago parado."),
        I("Marte: Força e Defesa (terça-feira)", "Ataques", "a força, a defesa e a vitória nas disputas",
          "Que a força de Marte quebre o que se levanta contra mim.",
          "Veja Marte vermelho e brilhante. Seu dia é terça-feira, seu metal é o ferro."),
        I("Marte: Coragem para Agir (terça-feira)", "Workflow", "a coragem para agir",
          "Que eu aja sem tremer.",
          "Veja uma espada de ferro sendo forjada num fogo vermelho."),
        I("Mercúrio: Comunicação e Negócios (quarta-feira)", "Workflow", "a comunicação, o estudo e os negócios",
          "Que as minhas palavras sejam ágeis e os meus negócios fluam.",
          "Veja Mercúrio, pequeno e rápido, brilhando perto do Sol. Seu dia é quarta-feira, seu metal é o mercúrio."),
        I("Mercúrio: Bons Acordos (quarta-feira)", "Institucional", "os contratos e os acordos",
          "Que todo acordo que eu assine seja justo e bom.",
          "Veja um papel com um contrato e uma pena prateada assinando, rápido e firme."),
        I("Júpiter: Expansão e Fartura (quinta-feira)", "Prosperidade", "a expansão, a fartura e a generosidade",
          "Que a fartura de Júpiter se derrame sobre mim.",
          "Veja Júpiter grande e azul-real no céu. Seu dia é quinta-feira, seu metal é o estanho."),
        I("Júpiter: Autoridade Justa (quinta-feira)", "Gestão", "a autoridade, a liderança e a justiça",
          "Que eu governe com justiça e seja respeitado.",
          "Veja um trono azul e roxo, e uma coroa simples pousada sobre ele."),
        I("Vênus: Amor e Beleza (sexta-feira)", "Amor-próprio", "o amor, a beleza e o prazer",
          "Que Vênus me torne amável e me ensine a me amar.",
          "Veja Vênus, a estrela da tarde, verde-esmeralda. Seu dia é sexta-feira, seu metal é o cobre."),
        I("Vênus: Atrair Afeto (sexta-feira)", "Amarrar", "o afeto e a união",
          "Que o amor que é meu chegue e fique.",
          "Veja duas rosas cor-de-rosa se inclinando uma para a outra."),
        I("Saturno: Limites e Proteção (sábado)", "Banimento", "os limites, o fim e a proteção",
          "Que Saturno feche o que tem que fechar e me guarde.",
          "Veja Saturno com seus anéis, escuro e lento. Seu dia é sábado, seu metal é o chumbo."),
        I("Saturno: Amarrar o Mal (sábado)", "Amarrar", "prender e conter o mal",
          "Que todo mal contra mim fique preso e sem força.",
          "Veja os anéis de Saturno se fechando ao redor de uma sombra, prendendo-a no lugar."),
    ]),

    # ===================================================== CROWLEY
    dict(id="cro_resh", tecnica="Liber Resh: as quatro saudações diárias ao sol", fonte=F_CROWLEY, nucleo="""
Crowley pedia a seus alunos que saudassem o sol quatro vezes por dia: ao nascer, ao meio-dia, ao pôr do sol e à meia-noite. Uma forma de lembrar, várias vezes por dia, que existe algo maior que a correria.

Esta é a saudação de «ALVO».

[pausa 5]

Se puder, vire-se na direção do sol. Mesmo que não o veja.

[pausa 4]

«IMAGEM»

[pausa 12]

Levante as mãos ou só imagine, e saúde: Salve a ti, que és o sol. Que viajas pelo céu e não te cansas.

[pausa 8]

Respire essa luz.

[pausa 10]

{«FRASE»}

[pausa 12]""", intencoes=[
        I("Saudação ao Sol Nascente", "Workflow", "o nascer do sol, voltado para o leste",
          "Como o sol, eu começo de novo.",
          "Veja o sol saindo do horizonte, vermelho e depois dourado, empurrando a noite."),
        I("Saudação ao Sol do Meio-Dia", "Prosperidade", "o meio-dia, voltado para o sul",
          "Eu estou no auge da minha força.",
          "Veja o sol bem no alto, branco de tão forte, sem sombra nenhuma no chão."),
        I("Saudação ao Sol Poente", "Limpeza energética", "o pôr do sol, voltado para o oeste",
          "Eu deixo o dia ir e fico em paz.",
          "Veja o sol descendo laranja e rosa, levando com ele o cansaço."),
        I("Saudação ao Sol da Meia-Noite", "Sono e descanso", "a meia-noite, voltado para o norte",
          "Mesmo no escuro, a luz continua viva.",
          "Imagine o sol do outro lado da Terra, escondido, mas brilhando. Ele vai voltar."),
    ]),
    dict(id="cro_jugo", tecnica="Liber III vel Jugorum: vigiar um hábito pequeno para fortalecer a vontade", fonte=F_CROWLEY, nucleo="""
Crowley propõe um treino duro: escolher um pequeno hábito, uma palavra ou um gesto, e vigiar o dia inteiro para não fazer. A cada deslize, uma marca, para lembrar.

Hoje o treino é sobre «ALVO».

[pausa 4]

«IMAGEM»

[pausa 10]

Durante uma semana, você vai vigiar isso. Sem brigar consigo mesmo. Só notando.

[pausa 6]

Cada vez que perceber o deslize, aperte de leve o polegar contra o indicador. Esse é o sinal. Só isso.

[pausa 8]

Você vai notar que, no começo, percebe tarde. Depois, percebe na hora. Depois, percebe antes.

[pausa 10]

Isso é a vontade acordando.

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Vigiar a Palavra 'Não Consigo'", "Possibilidade", "dizer não consigo",
          "Eu presto atenção no que eu digo, porque o que eu digo me constrói.",
          "Veja-se no meio de uma conversa, quase falando não consigo, e trocando por vou tentar."),
        I("Vigiar a Reclamação", "Limpeza energética", "reclamar",
          "Cada reclamação que eu calo vira força guardada.",
          "Veja-se começando a reclamar, parando, e respirando fundo no lugar."),
        I("Vigiar o Celular", "Workflow", "pegar o celular sem motivo",
          "Eu decido quando olho.",
          "Veja a mão indo para o celular, parando no ar, e voltando para a mesa."),
    ]),
    dict(id="cro_vontade", tecnica="Buscar a Vontade Verdadeira: o que só você veio fazer", fonte=F_CROWLEY, nucleo="""
No centro do pensamento de Crowley está a ideia da Vontade Verdadeira: cada pessoa tem uma órbita própria, como uma estrela. Quando segue essa órbita, não bate em ninguém.

Hoje vamos procurar a sua órbita em relação a «ALVO».

[pausa 5]

Lembre de um momento em que você se sentiu exatamente no lugar certo. Sem esforço. O tempo passou sem você notar.

[pausa 15]

O que você estava fazendo? Que parte de você estava acordada?

[pausa 12]

Agora imagine-se como uma estrela no céu escuro, seguindo uma linha de luz. Essa linha é a sua órbita.

«IMAGEM»

[pausa 12]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("A Órbita da Estrela: Vocação", "Abertura de caminhos", "o seu trabalho no mundo",
          "Eu sigo a minha órbita e o caminho se abre.",
          "Veja a sua linha de luz passando entre outras estrelas, sem bater em nenhuma."),
        I("A Órbita da Estrela: Sem Comparação", "Amor-próprio", "a comparação com os outros",
          "Cada estrela tem a sua órbita. A minha é só minha.",
          "Veja outras estrelas em outras linhas, todas bonitas, nenhuma no seu caminho."),
        I("A Órbita da Estrela: Missão da Equipe", "Institucional", "a missão do grupo ou da empresa",
          "Juntos seguimos uma órbita maior.",
          "Veja várias estrelas formando uma constelação que se move junta."),
    ]),
    dict(id="cro_asana", tecnica="Liber E: postura firme e respiração ritmada (asana e pranayama)", fonte=F_CROWLEY, nucleo="""
No Liber E, Crowley começa pelo básico: ficar numa postura firme sem se mexer e respirar num ritmo constante. É a base de todo o resto.

Hoje esse treino serve para «ALVO».

[pausa 4]

Escolha uma postura. Sentado com a coluna reta, as mãos sobre os joelhos. A partir de agora, procure não se mexer.

[pausa 6]

Agora o ritmo: puxe o ar contando até quatro... segure contando até quatro... solte contando até quatro... fique sem ar contando até quatro.

[pausa 3]

Inspira, dois, três, quatro... segura, dois, três, quatro... solta, dois, três, quatro... vazio, dois, três, quatro.

[pausa 20]

Continue sozinho. O corpo parado. O ritmo constante.

[pausa 25]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Respiração Quadrada: Calma Antes da Prova", "Workflow", "a calma antes de uma prova ou entrega",
          "Eu sou firme e o meu ritmo não muda.",
          "Veja-se entrando na sala da prova com o mesmo ritmo calmo da respiração."),
        I("Respiração Quadrada: Raiva Domada", "Limpeza energética", "a raiva",
          "Eu respiro e a raiva perde o comando.",
          "Veja a raiva como um cavalo bravo que vai diminuindo o galope até parar."),
        I("Respiração Quadrada: Para Dormir", "Sono e descanso", "o sono",
          "O ritmo me leva para o sono.",
          "Veja um pêndulo lento, indo e voltando, cada vez mais devagar."),
    ]),

    # ===================================================== DION FORTUNE
    dict(id="for_selo", tecnica="Selar a aura: o ovo de luz fechado (Autodefesa Psíquica)", fonte=F_FORTUNE, nucleo="""
Dion Fortune ensina que a primeira defesa psíquica é ter a aura fechada, como um ovo sem rachaduras. Uma pessoa com a aura selada não absorve o que o ambiente joga nela.

Hoje vamos selar a aura para «ALVO».

[pausa 4]

Imagine ao seu redor uma forma de ovo, um pouco maior que o seu corpo. Ela vai de um palmo acima da cabeça até um palmo abaixo dos pés.

[pausa 8]

Percorra a superfície com a atenção. Procure rachaduras, buracos, partes mais finas.

[pausa 12]

Em cada falha que encontrar, passe a mão de luz e feche. Como quem alisa massa.

[pausa 12]

Agora pinte a superfície por fora com uma camada de luz.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]

Repita esse selo de manhã ao sair de casa e à noite antes de dormir.

[pausa 6]""", intencoes=[
        I("Selar a Aura: Lugares Pesados", "Proteção", "lugares cheios de gente e energias pesadas",
          "Eu passo pelo lugar e o lugar não passa por mim.",
          "Uma camada de luz azul-prateada, lisa como porcelana."),
        I("Selar a Aura: Pessoas que Sugam", "Ataques", "pessoas que sugam a sua energia",
          "Minha energia é minha e fica comigo.",
          "Uma camada de luz dourada e brilhante, onde nada consegue grudar."),
        I("Selar a Aura: Trabalho com Público", "Institucional", "atender muitas pessoas",
          "Eu atendo com o coração aberto e a aura fechada.",
          "Uma camada de luz branca e macia, que deixa sair o carinho mas não deixa entrar o peso."),
    ]),
    dict(id="for_atencao", tecnica="Retirar a atenção: não alimentar o ataque com medo (Autodefesa Psíquica)", fonte=F_FORTUNE, nucleo="""
Dion Fortune insistia num ponto: o medo é a porta por onde o ataque entra. Quanto mais atenção e medo você dá, mais força aquilo ganha. A defesa é tirar a atenção.

Hoje o trabalho é sobre «ALVO».

[pausa 4]

Pense nisso uma última vez, de longe. Como um ponto escuro num horizonte.

[pausa 8]

Agora perceba: existe um fio que liga você a esse ponto. É a sua atenção. É o seu medo. É por ele que a força passa.

[pausa 8]

Recolha esse fio. Devagar. Como quem enrola uma linha de pipa.

[pausa 12]

O ponto escuro fica sem alimento. Ele vai perdendo a forma.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 10]

Volte a atenção para algo bom e concreto. O cheiro do café, uma música, alguém que você ama.

[pausa 12]""", intencoes=[
        I("Não Alimentar o Medo", "Proteção", "um medo que parece vir de fora",
          "Eu não alimento o que me assusta.",
          "Veja o ponto escuro virar fumaça e o vento levar."),
        I("Não Alimentar a Inveja", "Ataques", "a inveja de alguém",
          "A inveja dos outros não acha onde se segurar em mim.",
          "Veja uma flecha escura que chega perto de você, não encontra alvo e cai no chão sem força."),
        I("Não Alimentar a Fofoca", "Institucional", "a fofoca no trabalho",
          "Fofoca não me alcança, e eu não a alimento.",
          "Veja palavras escuras voando pela sala e caindo murchas antes de chegarem até você."),
    ]),
    dict(id="for_retorno", tecnica="Devolver sem ódio: o reflexo que manda de volta (Autodefesa Psíquica)", fonte=F_FORTUNE, nucleo="""
Dion Fortune ensina que a melhor resposta a um ataque não é atacar de volta com ódio. É tornar-se como um espelho: o que vem, volta. Sem raiva. Sem desejar o mal. Só devolvendo o que não é seu.

Hoje o trabalho é devolver «ALVO».

[pausa 4]

Imagine a superfície da sua aura ficando lisa e brilhante como um espelho.

[pausa 8]

Agora veja o que foi enviado contra você chegando.

«IMAGEM»

[pausa 8]

Ele bate no espelho... e volta. Pelo mesmo caminho de onde veio.

[pausa 10]

Você não precisa ver quem mandou. Não precisa desejar nada. A volta é natural. Cada um recebe o que é seu.

[pausa 8]

Diga, sem raiva: {«FRASE»}

[pausa 15]""", intencoes=[
        I("Espelho Sem Ódio: Mau-Olhado", "Ataques", "o mau-olhado",
          "O que não é meu volta para quem mandou, e eu fico em paz.",
          "Um olhar escuro, como uma sombra em forma de olho, vindo na sua direção."),
        I("Espelho Sem Ódio: Palavras Duras", "Ataques", "palavras de raiva jogadas em você",
          "Essas palavras não ficam em mim.",
          "Palavras pesadas, como pedras escuras, voando na sua direção."),
        I("Espelho Sem Ódio: Inveja no Trabalho", "Institucional", "a inveja de um colega",
          "Eu trabalho em paz e o que vem contra mim retorna.",
          "Uma névoa esverdeada saindo de uma mesa vizinha e vindo até a sua."),
    ]),
    dict(id="for_casa", tecnica="Limpar e guardar a casa contra presenças e cargas (Autodefesa Psíquica)", fonte=F_FORTUNE, nucleo="""
Dion Fortune descreve casas que ficam carregadas por brigas, doenças ou pessoas que passaram. E ensina a limpá-las com luz, ar e vontade.

Hoje vamos limpar a casa de «ALVO».

[pausa 4]

Imagine-se na porta de entrada da sua casa.

[pausa 4]

Entre no primeiro cômodo. Abra as janelas, na imaginação. Deixe o ar entrar. Veja uma luz branca vindo de fora e varrendo o cômodo.

[pausa 10]

Vá para o próximo cômodo. Abra as janelas. Luz e ar.

[pausa 10]

Passe por todos os cômodos assim. Não esqueça dos cantos, dos armários, de baixo das camas.

[pausa 20]

«IMAGEM»

[pausa 8]

Por fim, volte à porta de entrada. Desenhe nela, com o dedo, uma cruz de luz. Ela fica guardando.

{«FRASE»}

[pausa 12]""", intencoes=[
        I("Limpar a Casa: Depois de uma Briga", "Limpeza energética", "o peso que ficou depois de uma briga",
          "Nesta casa as palavras duras se desfazem.",
          "Veja uma fumaça cinza saindo pelas janelas e se desfazendo no céu."),
        I("Limpar a Casa: Presenças da Noite", "Proteção", "presenças estranhas e sonhos ruins",
          "Esta casa é dos vivos e da luz.",
          "Veja a luz branca entrando no quarto e deixando tudo claro como de dia."),
        I("Limpar o Escritório", "Institucional", "o clima pesado no lugar de trabalho",
          "Aqui se trabalha em paz.",
          "Veja as mesas, as cadeiras e os corredores sendo varridos por um vento claro."),
    ]),
    dict(id="for_arvore", tecnica="Subir pelo pilar do meio da Árvore da Vida: de Malkut a Kether (A Cabala Mística)", fonte=F_FORTUNE_C, nucleo="""
Em A Cabala Mística, Dion Fortune explica a Árvore da Vida, um mapa de dez esferas que vão da Terra até a Luz. Hoje você sobe pelo pilar do meio, buscando «ALVO».

[pausa 4]

Comece em Malkut, o Reino. Uma esfera de quatro cores: amarelo, verde-oliva, castanho e preto. É a Terra, é o seu corpo.

[pausa 10]

Suba para Iesod, a Fundação. Uma esfera violeta, como a lua. O mundo dos sonhos e da imaginação.

[pausa 10]

Suba para Tiferet, a Beleza. Uma esfera dourada, como o sol. O centro do coração.

[pausa 12]

Suba, atravessando um espaço escuro, até Kether, a Coroa. Uma luz branca brilhante, acima de tudo.

[pausa 12]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 8]

Agora desça pelo mesmo caminho, devagar. Kether... Tiferet... Iesod... Malkut. Traga a luz para o chão.

[pausa 12]""", intencoes=[
        I("Árvore da Vida: Subir Até a Coroa", "Conexão espiritual", "a ligação com o divino",
          "Eu sou ligado da terra até a coroa.",
          "Em Kether, você não tem forma. Só luz."),
        I("Árvore da Vida: Beleza no Coração", "Amor-próprio", "a beleza do seu centro",
          "Meu centro é belo e dourado.",
          "Pare um pouco mais em Tiferet. Deixe o sol do coração brilhar."),
        I("Árvore da Vida: Sonho Fértil", "Rituais lunares", "a força da lua e dos sonhos",
          "Meus sonhos são férteis e verdadeiros.",
          "Pare um pouco mais em Iesod. Deixe a luz violeta da lua encher a imaginação."),
    ]),

    # ===================================================== ABRAMELIN
    dict(id="abr_oratorio", tecnica="Purificação e oratório interior (preparação de Abramelin)", fonte=F_ABRAMELIN, nucleo="""
O livro de Abramelin descreve uma preparação longa: meses de recolhimento, oração e limpeza, num oratório separado do mundo. Aqui vamos fazer uma versão curta, por dentro.

O propósito: «ALVO».

[pausa 4]

Imagine um quarto pequeno e limpo, com uma janela voltada para o leste. No chão, areia branca. No centro, um altar simples.

[pausa 10]

Antes de entrar, tire os sapatos. Lave as mãos e o rosto numa bacia de água fresca, na porta.

[pausa 10]

Entre. Ajoelhe-se ou sente diante do altar. Acenda, na imaginação, uma lamparina com óleo.

[pausa 8]

«IMAGEM»

[pausa 12]

Fale do fundo do coração, sem fórmula: {«FRASE»}

[pausa 15]

Este oratório agora existe dentro de você. Você pode voltar a ele sempre que quiser.

[pausa 6]""", intencoes=[
        I("Oratório Interior: Recolhimento", "Conexão espiritual", "o recolhimento e a pureza de intenção",
          "Eu me preparo para receber a luz.",
          "A chama da lamparina fica alta e firme, sem tremer."),
        I("Oratório Interior: Perdão", "Limpeza energética", "o perdão a si mesmo",
          "Eu me limpo de todo erro e recomeço.",
          "A água da bacia na porta leva embora, junto com a sujeira, as culpas antigas."),
        I("Oratório Interior: Pedido Sério", "Manifestação", "um pedido sério e honesto",
          "Eu peço com o coração limpo, e o que é justo me será dado.",
          "Deixe o pedido escrito num pequeno papel sobre o altar, ao lado da chama."),
    ]),
    dict(id="abr_anjo", tecnica="Conhecimento e conversação do Santo Anjo Guardião", fonte=F_ABRAMELIN, nucleo="""
O objetivo maior do livro de Abramelin é o encontro com o Santo Anjo Guardião: a presença que te acompanha desde sempre e que conhece o seu caminho.

Hoje você vai chamar essa presença para «ALVO».

[pausa 4]

Imagine-se no oratório interior. A lamparina acesa. A janela voltada para o leste.

[pausa 8]

Sinta que a luz da janela começa a aumentar. Não é o sol. É outra luz.

[pausa 10]

Ela entra no quarto e para à sua frente. Você não precisa ver uma forma. Pode ser só calor, só presença.

«IMAGEM»

[pausa 15]

Pergunte o que você precisa saber. E espere. A resposta pode vir como palavra, imagem, sensação ou silêncio.

[pausa 25]

Agradeça: {«FRASE»}

[pausa 12]""", intencoes=[
        I("O Anjo Guardião: Orientação", "Conexão espiritual", "orientação sobre o seu caminho",
          "Obrigado por me guiar. Eu escuto.",
          "Uma luz branca com bordas douradas, morna como um abraço."),
        I("O Anjo Guardião: Proteção na Estrada", "Proteção", "proteção nas viagens e nas saídas",
          "Você vai comigo onde eu for.",
          "A luz toma a forma de asas que se fecham ao seu redor como um manto."),
        I("O Anjo Guardião: Sono Guardado", "Sono e descanso", "um sono guardado",
          "Enquanto eu durmo, você vigia.",
          "A luz fica ao lado da cama, quieta, como uma vela que nunca apaga."),
    ]),
    dict(id="abr_dominio", tecnica="Domínio dos espíritos rebeldes: comandar as próprias forças baixas", fonte=F_ABRAMELIN, nucleo="""
Depois do encontro com o Anjo, o livro de Abramelin manda o mago chamar os espíritos rebeldes e obrigá-los a obedecer. Muitos leem isso como dominar as próprias forças baixas: vícios, raivas, medos.

Hoje você vai comandar «ALVO».

[pausa 4]

Com o Anjo ao seu lado, imagine diante de você uma figura escura que representa essa força.

«IMAGEM»

[pausa 10]

Ela é forte. Mas você não está sozinho. Sinta a luz do Anjo nas suas costas.

[pausa 8]

Olhe a figura nos olhos e diga, com autoridade: {«FRASE»}

[pausa 8]

Veja a figura se ajoelhar. Ela não é destruída. Ela passa a servir. A força que antes te atrapalhava agora trabalha para você.

[pausa 15]""", intencoes=[
        I("Comandar a Preguiça", "Workflow", "a preguiça",
          "Você não manda em mim. Agora você me serve como descanso na hora certa.",
          "Uma figura pesada, arrastando correntes, deitada no caminho."),
        I("Comandar a Raiva", "Banimento", "a raiva descontrolada",
          "Você não manda em mim. Agora você me serve como coragem.",
          "Uma figura vermelha, de punhos fechados, soltando faíscas."),
        I("Comandar o Vício", "Banimento", "um vício",
          "Você não manda em mim. Eu sou o senhor desta casa.",
          "Uma figura magra, de olhos famintos, estendendo as mãos."),
    ]),

    # ===================================================== GIMENES
    dict(id="gim_banho", tecnica="Banho de ervas e defumação, feitos na imaginação (Ritual de Limpeza Energética)", fonte=F_GIMENES, nucleo="""
Bruno Gimenes ensina rituais de limpeza com ervas, água e fumaça. Aqui você vai fazer um na imaginação, que pode ser repetido de verdade depois.

A limpeza de hoje é para «ALVO».

[pausa 4]

Imagine uma bacia de água morna à sua frente. Nela boiam folhas verdes.

«IMAGEM»

[pausa 10]

Pegue a água com as mãos em concha e jogue do pescoço para baixo. Nunca na cabeça. A água escorre pelo corpo e leva o que está pesado.

[pausa 10]

Mais uma vez. E mais uma.

[pausa 10]

Agora imagine uma brasa num pote de barro, e sobre ela um punhado de ervas secas. A fumaça sobe, branca e cheirosa.

[pausa 8]

Passe a fumaça ao redor do corpo, de baixo para cima. Depois pelos cômodos da casa, de dentro para fora, até a porta da rua.

[pausa 15]

{«FRASE»}

[pausa 12]""", intencoes=[
        I("Banho de Arruda e Guiné", "Limpeza energética", "tirar a carga pesada",
          "Toda carga que não é minha desce com a água.",
          "Folhas de arruda e de guiné, verde-escuras, de cheiro forte."),
        I("Banho de Alecrim e Manjericão: Ânimo", "Abertura de caminhos", "renovar o ânimo e abrir caminhos",
          "Eu saio desse banho leve e com o caminho aberto.",
          "Ramos de alecrim e folhas de manjericão, perfumados e frescos."),
        I("Banho de Rosas: Amor-Próprio", "Amor-próprio", "o amor por si mesmo",
          "Eu me cuido como cuido de quem amo.",
          "Pétalas de rosas brancas e cor-de-rosa boiando na água."),
    ]),
    dict(id="gim_oracao", tecnica="Oração com sentimento: pedir já sentindo (As Lições do Poder da Oração)", fonte=F_GIMENES, nucleo="""
Para Bruno Gimenes, a oração tem força quando vem com sentimento verdadeiro, e não só com palavras decoradas.

Hoje a oração é por «ALVO».

[pausa 4]

Leve as mãos ao peito. Sinta o coração batendo.

[pausa 6]

Antes de pedir, agradeça. Por três coisas simples que você tem hoje. Uma de cada vez.

[pausa 15]

Agora sinta a presença daquilo que é sagrado para você. Deus, a luz, o universo, os seus mentores. Do jeito que você acredita.

[pausa 10]

Fale com essa presença como quem fala com alguém que te ama.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]

Termine em silêncio. A oração continua no silêncio.

[pausa 10]""", intencoes=[
        I("Oração pela Família", "Proteção", "a proteção da família",
          "Que a minha família seja guardada, unida e em paz.",
          "Veja a sua família reunida à mesa, com uma luz suave por cima de todos."),
        I("Oração pelo Trabalho", "Prosperidade", "o trabalho e o sustento",
          "Que o meu trabalho seja abençoado e o meu sustento nunca falte.",
          "Veja as suas mãos trabalhando e uma luz dourada saindo delas."),
        I("Oração pela Paz Interior", "Conexão espiritual", "a paz interior",
          "Que a paz more em mim, mesmo quando o mundo lá fora estiver agitado.",
          "Veja um lago calmo dentro do peito, refletindo o céu."),
    ]),
    dict(id="gim_rumo", tecnica="Mudar o rumo: assumir a responsabilidade e reprogramar a vida (7 Lições)", fonte=f"Bruno Gimenes, 7 Lições Para Mudar o Rumo da Sua Vida (disco: {AUTO})", nucleo="""
Uma das lições de Gimenes é que mudar o rumo começa por assumir a responsabilidade. Não a culpa. A responsabilidade: a capacidade de responder.

Hoje o rumo que muda é o de «ALVO».

[pausa 4]

Imagine-se no leme de um barco. Até agora, talvez você deixasse o vento escolher a direção.

[pausa 8]

Coloque as mãos no leme. Sinta a madeira.

[pausa 6]

Olhe para o horizonte e escolha um ponto.

«IMAGEM»

[pausa 10]

Gire o leme devagar. O barco começa a virar. Não é rápido. Barcos grandes viram devagar. Mas viram.

[pausa 12]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Mudar o Rumo: Saúde", "Amor-próprio", "a sua saúde",
          "Eu assumo o leme do meu corpo.",
          "No horizonte, você se vê com energia, dormindo bem, comendo bem."),
        I("Mudar o Rumo: Carreira", "Abertura de caminhos", "a sua carreira",
          "Eu escolho a direção do meu trabalho.",
          "No horizonte, você se vê fazendo um trabalho que tem sentido."),
        I("Mudar o Rumo: Finanças", "Prosperidade", "o seu dinheiro",
          "Eu assumo o leme das minhas finanças.",
          "No horizonte, você se vê com as contas em dia e uma reserva guardada."),
    ]),

    # ===================================================== NEVILLE
    dict(id="nev_revisao", tecnica="Revisão: reescrever o dia antes de dormir", fonte=F_NEVILLE, nucleo="""
Neville Goddard ensinava a revisão: antes de dormir, você repassa um momento do dia que não foi como queria e o reescreve na imaginação, do jeito que gostaria que tivesse sido.

Hoje vamos revisar «ALVO».

[pausa 4]

Traga a cena como ela aconteceu. Rápido, sem se demorar.

[pausa 10]

Agora volte para o começo da cena. E rode de novo. Mas desta vez, do jeito certo.

«IMAGEM»

[pausa 15]

Rode a cena nova mais uma vez. Com mais detalhe. Sinta como teria sido.

[pausa 15]

E mais uma vez. Até que ela pareça mais real que a outra.

[pausa 15]

{«FRASE»}

[pausa 10]""", intencoes=[
        I("Revisão do Dia: A Discussão", "Desamarrar", "uma discussão que aconteceu hoje",
          "Esta é a versão que fica.",
          "Na cena nova, as palavras saem calmas, a outra pessoa ouve, e vocês terminam com um aceno."),
        I("Revisão do Dia: O Erro no Trabalho", "Workflow", "um erro que você cometeu no trabalho",
          "O dia de hoje terminou bem.",
          "Na cena nova, você percebe o erro antes, corrige, e segue tranquilo."),
        I("Revisão do Dia: Para Dormir em Paz", "Sono e descanso", "o momento mais difícil do dia",
          "Eu durmo com o dia em paz.",
          "Na cena nova, tudo corre bem, e você chega em casa leve."),
    ]),
    dict(id="nev_fim", tecnica="Viver no fim: o sentimento do desejo realizado", fonte=F_NEVILLE, nucleo="""
Neville dizia: não imagine o caminho até o desejo. Imagine o fim. Viva no fim. Pense a partir do desejo realizado, e não sobre ele.

Hoje o fim é «ALVO».

[pausa 4]

Pergunte a si mesmo: se isso já fosse real, como eu estaria me sentindo agora? O que eu estaria fazendo? Onde eu estaria?

[pausa 12]

Escolha uma cena pequena, que só aconteceria depois do desejo realizado.

«IMAGEM»

[pausa 12]

Entre na cena. Não olhe de fora. Olhe com os seus próprios olhos. Sinta com as mãos. Ouça os sons.

[pausa 15]

Repita a cena até ela ficar natural. Até parecer uma lembrança.

[pausa 15]

{«FRASE»}

[pausa 10]

Agora durma, ou siga o dia, como quem já tem. Sem ansiedade. Quem já tem não fica esperando.

[pausa 8]""", intencoes=[
        I("Viver no Fim: A Promoção", "Abertura de caminhos", "a promoção ou o novo cargo",
          "Já é meu. Obrigado.",
          "Alguém aperta a sua mão e diz: parabéns pelo cargo novo."),
        I("Viver no Fim: A Dívida Paga", "Prosperidade", "todas as dívidas pagas",
          "Estou livre. Não devo nada a ninguém.",
          "Você abre o aplicativo do banco e vê o saldo positivo, sem nenhuma conta atrasada."),
        I("Viver no Fim: O Amor Presente", "Amarrar", "a pessoa amada ao seu lado",
          "Nós estamos juntos, e é bom.",
          "Você sente a mão da pessoa amada segurando a sua enquanto andam."),
    ]),
    dict(id="nev_conversa", tecnica="Conversa imaginária: ouvir os amigos comentando o desejo realizado", fonte=F_NEVILLE, nucleo="""
Uma técnica de Neville: imaginar uma conversa com alguém que te conhece, em que essa pessoa comenta o seu desejo já realizado.

Hoje a conversa é sobre «ALVO».

[pausa 4]

Escolha um amigo, alguém da família, alguém em quem você confia.

[pausa 6]

Imagine essa pessoa à sua frente, num lugar comum. Uma cozinha, um café, um portão.

[pausa 8]

Agora ouça a voz dela. Com o jeito dela de falar.

«IMAGEM»

[pausa 12]

Responda, com naturalidade. Ria junto. Conte detalhes.

[pausa 15]

Ouça de novo. Deixe ela repetir, do jeito dela.

[pausa 10]

{«FRASE»}

[pausa 10]""", intencoes=[
        I("Conversa Imaginária: O Negócio Deu Certo", "Prosperidade", "o seu negócio dando certo",
          "Todo mundo já sabe: deu certo.",
          "Ela diz: eu sabia que ia dar certo! Me conta, como está o movimento?"),
        I("Conversa Imaginária: A Cura", "Limpeza energética", "a sua saúde recuperada",
          "Eu estou bem. Estou inteiro.",
          "Ela diz: nossa, como você está bem! Está com outra cara!"),
        I("Conversa Imaginária: A Aprovação", "Abertura de caminhos", "a aprovação que você espera",
          "Fui aprovado. Está feito.",
          "Ela diz: parabéns! Eu vi o seu nome na lista!"),
    ]),
    dict(id="nev_mao", tecnica="O aperto de mão imaginado: sentir pelo tato o fato consumado", fonte=F_NEVILLE, nucleo="""
Neville sugeria usar o tato: sentir na mão um aperto de mão, um objeto, uma chave, algo que só existiria depois do desejo realizado. O corpo acredita no que toca.

Hoje o toque é de «ALVO».

[pausa 4]

Deixe a mão direita solta, aberta, sobre a perna.

[pausa 4]

Agora imagine que algo chega até ela.

«IMAGEM»

[pausa 10]

Sinta o peso. A temperatura. A textura. A pressão nos dedos.

[pausa 12]

Feche a mão devagar sobre isso. Segure.

[pausa 8]

{«FRASE»}

[pausa 12]

Abra a mão. Sinta de novo. E feche outra vez.

[pausa 12]""", intencoes=[
        I("O Toque: A Chave da Casa", "Manifestação", "a chave da casa nova",
          "Esta chave é minha.",
          "Uma chave de metal, fria no começo, depois quente da sua mão."),
        I("O Toque: O Aperto de Mão do Acordo", "Institucional", "o fechamento de um acordo",
          "O acordo está fechado.",
          "A mão firme de alguém apertando a sua, fechando o negócio."),
        I("O Toque: A Mão Amada", "Amarrar", "a mão da pessoa amada",
          "Você está aqui comigo.",
          "Os dedos da pessoa amada entrelaçando nos seus."),
    ]),
    dict(id="nev_estado", tecnica="Assumir o estado: dormir no sentimento do desejo (O Poder da Consciência)", fonte=F_NEVILLE, nucleo="""
Neville ensinava que o último estado de espírito antes de dormir tem força especial. O que você sente ao adormecer, o sono grava.

Hoje você vai adormecer em «ALVO».

[pausa 4]

Deite. Deixe o corpo pesado. Quase dormindo.

[pausa 10]

Nesse estado entre o sono e a vigília, traga uma frase curta. Uma frase que só diria quem já tem.

{«FRASE»}

[pausa 8]

Repita devagar, como uma canção de ninar.

{«FRASE»}

[pausa 10]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]

Deixe a frase ficar cada vez mais lenta... mais baixa... até se misturar ao sono.

[pausa 15]""", intencoes=[
        I("Dormir no Desejo: Está Feito", "Sono e descanso", "a sensação de que está feito",
          "Está feito.",
          "Sinta o alívio de quem resolveu tudo e agora pode descansar."),
        I("Dormir no Desejo: Sou Amado", "Sono e descanso", "a sensação de ser amado",
          "Eu sou amado.",
          "Sinta um cobertor de carinho sobre você, como um abraço que não acaba."),
        I("Dormir no Desejo: Tenho o Suficiente", "Sono e descanso", "a sensação de ter o suficiente",
          "Eu tenho mais do que o suficiente.",
          "Sinta a tranquilidade de quem não precisa contar moedas."),
    ]),

    # ===================================================== OSHO
    dict(id="osh_nada", tecnica="Nadabrahma: meditação do zumbido", fonte=F_OSHO, nucleo="""
Osho ensinava uma meditação com zumbido, chamada Nadabrahma. Você fecha a boca e faz um som de abelha, longo e contínuo, até o corpo inteiro vibrar.

Hoje o zumbido é para «ALVO».

[pausa 4]

Feche a boca. Os lábios encostados. Os dentes um pouco afastados.

[pausa 3]

Comece o zumbido. {Hmmmmmmmm.} Baixo e longo. Respire quando precisar e continue.

[pausa 25]

Sinta a vibração no rosto... na cabeça... no peito.

[pausa 25]

Agora imagine que o zumbido é uma onda que se espalha pelo corpo inteiro, como água.

«IMAGEM»

[pausa 20]

Pare o som. Fique em silêncio. Sinta o corpo ainda vibrando.

[pausa 15]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Zumbido da Abelha: Paz", "Limpeza energética", "a paz no corpo",
          "Eu vibro em paz.",
          "Veja uma luz dourada se espalhando com a vibração, como mel quente."),
        I("Zumbido da Abelha: Antes de Dormir", "Sono e descanso", "o sono",
          "O silêncio me leva.",
          "Sinta a vibração ficando cada vez mais baixa, como um motor desligando."),
        I("Zumbido da Abelha: Reiniciar a Mente", "Workflow", "reiniciar a mente cansada",
          "Minha mente zera e recomeça.",
          "Veja o barulho dos pensamentos sendo engolido pela vibração."),
    ]),
    dict(id="osh_teste", tecnica="Ser testemunha: observar sem se identificar", fonte=F_OSHO, nucleo="""
Para Osho, meditar é ser testemunha. Você observa o corpo, os pensamentos, as emoções, e percebe que você é quem observa, não o que é observado.

Hoje você vai testemunhar «ALVO».

[pausa 4]

Comece pelo corpo. Observe as sensações. O peso. O calor. Um formigamento. Você não é o corpo. Você é quem percebe o corpo.

[pausa 15]

Agora os pensamentos. Eles vêm e vão como nuvens. Você não é as nuvens. Você é o céu.

[pausa 15]

Agora as emoções. Observe essa emoção.

«IMAGEM»

[pausa 15]

Ela está ali. Você está aqui. Há uma distância entre vocês. Nessa distância existe liberdade.

[pausa 15]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("A Testemunha: A Tristeza", "Limpeza energética", "a tristeza",
          "Eu sinto a tristeza, mas eu não sou a tristeza.",
          "A tristeza é uma nuvem cinza que passa devagar pelo céu."),
        I("A Testemunha: A Ansiedade", "Proteção", "a ansiedade",
          "Eu vejo a ansiedade passar. Eu fico.",
          "A ansiedade é um vento rápido que agita as folhas e vai embora."),
        I("A Testemunha: O Ciúme", "Desamarrar", "o ciúme",
          "Eu não sou o meu ciúme.",
          "O ciúme é uma chama verde que você olha de longe, sem pôr a mão."),
    ]),
    dict(id="osh_gibb", tecnica="Gibberish: falar sem sentido para esvaziar a mente, depois silêncio", fonte=F_OSHO, nucleo="""
Osho propunha uma meditação curiosa: falar sem sentido. Sons, sílabas, uma língua inventada. Para jogar fora todo o lixo da mente. Depois, silêncio total.

Hoje você vai esvaziar «ALVO».

[pausa 4]

Se estiver num lugar onde pode fazer barulho, comece agora: fale qualquer coisa sem sentido. Bá, lá, gu, tchi, fró. Rápido. Com emoção. Não pense.

Se não puder, faça isso por dentro, na mente.

[pausa 30]

Continue. Jogue fora tudo. A raiva, a preocupação, a conversa interna.

[pausa 30]

Agora pare. De uma vez.

[pausa 4]

Deixe o corpo cair para frente, ou deite. Silêncio total.

[pausa 20]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Gibberish: Jogar Fora a Raiva", "Limpeza energética", "a raiva acumulada",
          "Joguei fora. Estou leve.",
          "No silêncio, veja um saco pesado que você carregava largado no chão, atrás de você."),
        I("Gibberish: Limpar a Mente para Criar", "Possibilidade", "a mente para criar algo novo",
          "Minha mente está vazia e pronta.",
          "No silêncio, veja uma folha branca, limpa, esperando."),
        I("Gibberish: Sair da Reunião", "Gestão", "o barulho de um dia de reuniões",
          "As vozes do dia ficaram para trás.",
          "No silêncio, veja uma sala de reunião vazia, com as cadeiras arrumadas e a luz apagada."),
    ]),
    dict(id="osh_sacudir", tecnica="Kundalini: sacudir o corpo e depois parar em silêncio", fonte=F_OSHO, nucleo="""
Na meditação Kundalini, Osho propõe deixar o corpo tremer e sacudir, sem controle, por um tempo. Depois, dançar. Depois, parar. Aqui vamos fazer uma versão curta.

Hoje o corpo vai sacudir para soltar «ALVO».

[pausa 4]

Se puder, fique de pé. Deixe os joelhos soltos.

[pausa 3]

Comece a sacudir. As mãos. Os braços. Os ombros. Deixe o tremor descer para as pernas. Não controle. Deixe o corpo tremer sozinho.

[pausa 40]

Continue. Sinta a energia subindo dos pés.

[pausa 30]

Agora pare. Fique imóvel. De olhos fechados.

[pausa 15]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Sacudir o Estresse", "Limpeza energética", "o estresse preso no corpo",
          "O que estava preso saiu.",
          "Sinta o corpo formigando, como se pequenas faíscas estivessem saindo pela pele."),
        I("Sacudir o Medo Antes de Agir", "Possibilidade", "o medo antes de um passo grande",
          "O medo virou energia.",
          "Sinta o coração batendo forte, não de medo, mas de vida."),
        I("Sacudir para Acordar", "Workflow", "a moleza do começo do dia",
          "Estou acordado e pronto.",
          "Sinta o sangue correndo pelo corpo inteiro, quente e rápido."),
    ]),

    # ===================================================== BYRNE (A Magia)
    dict(id="byr_bencao", tecnica="Contar as bênçãos: lista de gratidão do dia (A Magia, prática 1)", fonte=F_BYRNE, nucleo="""
O livro A Magia, de Rhonda Byrne, começa com uma prática simples: contar as bênçãos. Listar coisas pelas quais você é grato, e dizer obrigado a cada uma, sentindo.

Hoje a lista é sobre «ALVO».

[pausa 4]

Pense na primeira coisa pela qual você é grato nessa área. Diga por dentro: obrigado. E sinta.

[pausa 10]

A segunda. Obrigado.

[pausa 10]

A terceira. Obrigado.

[pausa 10]

Continue sozinho. Até dez. Não pare antes de sentir o peito mais leve.

[pausa 40]

«IMAGEM»

[pausa 8]

{«FRASE»}

[pausa 12]""", intencoes=[
        I("Contar Bênçãos: O Corpo", "Amor-próprio", "o seu corpo",
          "Obrigado, corpo, por me carregar até aqui.",
          "Veja o seu corpo inteiro iluminado por uma luz suave de gratidão."),
        I("Contar Bênçãos: O Trabalho", "Institucional", "o seu trabalho e os seus colegas",
          "Obrigado pelo trabalho que tenho e pelas pessoas que trabalham comigo.",
          "Veja o rosto de cada colega, um de cada vez, e um sorriso em cada um."),
        I("Contar Bênçãos: O Dinheiro", "Prosperidade", "o dinheiro que já passou pela sua vida",
          "Obrigado por todo dinheiro que já chegou até mim.",
          "Veja todas as vezes que o dinheiro chegou na hora certa, uma depois da outra."),
    ]),
    dict(id="byr_pedra", tecnica="A pedra mágica: um objeto para lembrar de agradecer (A Magia)", fonte=F_BYRNE, nucleo="""
Outra prática do livro A Magia é escolher uma pedra pequena e deixá-la ao lado da cama. Antes de dormir, você segura a pedra e pensa na melhor coisa do dia. E agradece.

Hoje a pedra vai guardar «ALVO».

[pausa 4]

Segure a pedra na mão. Se não tiver, imagine uma. Lisa, fria, do tamanho de uma noz.

[pausa 6]

Sinta o peso dela.

[pausa 6]

Agora traga a melhor coisa que aconteceu hoje.

«IMAGEM»

[pausa 10]

Aperte a pedra levemente e diga: {«FRASE»}

[pausa 10]

A pedra guarda esse agradecimento. Amanhã, quando você a vir, vai lembrar.

[pausa 10]""", intencoes=[
        I("Pedra Mágica: O Melhor do Dia", "Sono e descanso", "a melhor coisa do dia",
          "Obrigado pelo melhor de hoje.",
          "Mesmo que tenha sido um dia difícil, procure uma coisa pequena: um café, uma conversa, um pôr do sol."),
        I("Pedra Mágica: Para Atrair", "Manifestação", "o que você quer que aconteça",
          "Obrigado, porque já está a caminho.",
          "Imagine o que você quer como se já tivesse acontecido hoje, e agradeça como se fosse a melhor coisa do dia."),
        I("Pedra Mágica: Pelas Pessoas", "Amor-próprio", "as pessoas que você ama",
          "Obrigado por cada pessoa que me ama.",
          "Veja o rosto de alguém que te ama, e sinta o carinho."),
    ]),
    dict(id="byr_cheque", tecnica="O cheque mágico e o dinheiro mágico: agradecer pelo dinheiro antes dele chegar (A Magia)", fonte=F_BYRNE, nucleo="""
No livro A Magia há práticas com dinheiro: escrever um cheque para si mesmo com o valor que deseja e agradecer como se já tivesse recebido. E agradecer por todo dinheiro que passa pelas suas mãos.

Hoje o trabalho é com «ALVO».

[pausa 4]

Imagine um cheque em branco à sua frente. Ou um papel. Uma caneta.

[pausa 6]

Escreva o seu nome. Escreva o valor.

«IMAGEM»

[pausa 10]

Segure o papel. Olhe para ele. E agradeça como se o dinheiro já estivesse na sua conta. Sinta o alívio. Sinta a alegria.

[pausa 15]

{«FRASE»}

[pausa 10]

Agora imagine que cada vez que você pagar uma conta, vai dizer obrigado pelo dinheiro que pôde pagar. O dinheiro gosta de ser agradecido.

[pausa 10]""", intencoes=[
        I("Cheque Mágico: O Valor que Falta", "Prosperidade", "o valor que você precisa agora",
          "Obrigado. O valor chegou.",
          "Escreva exatamente o valor que você precisa para ficar tranquilo."),
        I("Cheque Mágico: O Sonho Grande", "Manifestação", "um sonho grande",
          "Obrigado pelo sonho realizado.",
          "Escreva o valor do seu sonho maior. Não diminua."),
        I("Dinheiro Mágico: Pagar com Gratidão", "Prosperidade", "o jeito de pagar as contas",
          "Obrigado por poder pagar.",
          "Em vez de escrever um valor, veja-se pagando as contas do mês, uma por uma, dizendo obrigado."),
    ]),
    dict(id="byr_agua", tecnica="A água mágica: agradecer pela água e abençoá-la antes de beber (A Magia)", fonte=F_BYRNE, nucleo="""
Rhonda Byrne sugere abençoar a água antes de beber: segurar o copo, agradecer, e imaginar que a água recebe a sua intenção.

Hoje a água vai levar «ALVO».

[pausa 4]

Segure um copo de água. Ou imagine.

[pausa 4]

Olhe para a água. Pense em quantas pessoas e quantos caminhos foram precisos para ela chegar até você. A chuva, o rio, os canos, as mãos.

[pausa 10]

Agradeça.

[pausa 6]

Agora coloque a intenção na água.

«IMAGEM»

[pausa 8]

{«FRASE»}

[pausa 6]

Beba devagar, depois do áudio.

[pausa 6]""", intencoes=[
        I("Água Abençoada: Saúde", "Limpeza energética", "a saúde",
          "Esta água me cura.",
          "Veja a água brilhando com uma luz verde-clara."),
        I("Água Abençoada: Calma", "Sono e descanso", "a calma",
          "Esta água me acalma.",
          "Veja a água ficando azul e parada como um lago."),
        I("Água Abençoada: Alegria", "Amor-próprio", "a alegria",
          "Esta água me alegra.",
          "Veja a água cheia de pequenas bolhas douradas que sobem."),
    ]),

    # ===================================================== TOLLE e DUHIGG
    dict(id="tol_corpo", tecnica="O corpo interior: sentir a vida dentro do corpo para sair da mente", fonte=F_TOLLE, nucleo="""
Em O Poder do Agora, Eckhart Tolle ensina a sentir o corpo por dentro. Não pensar no corpo: sentir a vida que pulsa nele. É uma porta para o momento presente.

Hoje essa porta se abre para «ALVO».

[pausa 4]

Leve a atenção para as mãos. Não olhe. Sinta. Existe vida nelas? Um formigamento, um calor?

[pausa 12]

Agora os pés. Sinta a vida dentro deles.

[pausa 10]

Agora os braços, as pernas, a barriga, o peito. O corpo inteiro como um campo de energia viva.

[pausa 20]

Enquanto você sente o corpo por dentro, os pensamentos perdem a força. Você está aqui. Agora.

«IMAGEM»

[pausa 12]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Corpo Interior: Sair da Preocupação", "Limpeza energética", "sair da preocupação com o futuro",
          "Agora está tudo bem.",
          "O futuro é só um pensamento. O corpo vivo é agora."),
        I("Corpo Interior: Presença no Trabalho", "Workflow", "estar presente no que faz",
          "Eu estou inteiro no que faço.",
          "Veja-se trabalhando, sentindo as mãos vivas enquanto digita ou escreve."),
        I("Corpo Interior: Presença Divina", "Conexão espiritual", "o sagrado no agora",
          "A vida que pulsa em mim é sagrada.",
          "Sinta a vida no corpo como um rio que vem de uma fonte muito maior."),
    ]),
    dict(id="duh_habito", tecnica="O ciclo do hábito: gatilho, rotina e recompensa (trocar a rotina)", fonte=F_DUHIGG, nucleo="""
Charles Duhigg mostra que todo hábito tem três partes: um gatilho, uma rotina e uma recompensa. Para mudar, não se luta contra o gatilho. Troca-se a rotina, mantendo a recompensa.

Hoje vamos trabalhar com «ALVO».

[pausa 4]

Primeiro, o gatilho. Quando isso começa? Que hora, que lugar, que sentimento, que pessoa?

[pausa 12]

Agora a recompensa. O que você ganha com a rotina antiga? Alívio? Distração? Companhia?

[pausa 12]

Agora escolha uma rotina nova que dê a mesma recompensa.

«IMAGEM»

[pausa 12]

Ensaie na imaginação: o gatilho chega... você faz a rotina nova... a recompensa vem.

[pausa 15]

De novo. Gatilho. Rotina nova. Recompensa.

[pausa 15]

{«FRASE»}

[pausa 10]""", intencoes=[
        I("Trocar o Hábito: A Pausa do Trabalho", "Workflow", "a pausa que vira uma hora perdida",
          "Quando o cansaço vem, eu levanto, respiro e volto.",
          "Em vez de abrir a rede social, você levanta, bebe água e alonga os braços por dois minutos."),
        I("Trocar o Hábito: A Equipe", "Gestão", "um hábito ruim da equipe",
          "Nós trocamos a rotina e mantemos o que é bom.",
          "Em vez da reunião longa toda segunda, uma conversa de dez minutos, de pé."),
        I("Trocar o Hábito: Comer Ansioso", "Amor-próprio", "comer por ansiedade",
          "Quando a ansiedade vem, eu cuido de mim de outro jeito.",
          "Em vez de abrir a geladeira, você respira fundo cinco vezes e liga para alguém."),
        I("Trocar o Hábito: Rotina da Empresa", "Institucional", "um hábito que trava a empresa",
          "Nossa empresa aprende novos hábitos.",
          "Em vez de esperar o problema estourar, uma reunião rápida toda sexta para olhar o que pode dar errado."),
    ]),
]
