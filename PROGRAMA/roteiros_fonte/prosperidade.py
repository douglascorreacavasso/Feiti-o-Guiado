# -*- coding: utf-8 -*-
"""Rituais e processos de PROSPERIDADE, feitos como visualização guiada (texto próprio de Claude, 06/12/2026, pedido do doug:
"pelo menos uns 50 tipos de rituais e processos de prosperidade"). Cada técnica vem da tradição popular, da simbologia clássica,
das correspondências planetárias, do feng shui ou de práticas simples de organização do dinheiro; a forma guiada é de Claude.
Nada aqui promete dinheiro: são práticas de atenção, intenção e hábito. Nenhuma pede para fazer mal a ninguém.
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

F_POP = "Simpatia popular brasileira (tradição oral); forma guiada escrita por Claude"
F_ERVA = "Tradição popular das ervas e dos banhos; forma guiada escrita por Claude"
F_FOLC = "Folclore e simbologia tradicional (símbolos de sorte e fartura); forma guiada escrita por Claude"
F_PLAN = "Correspondências planetárias da magia tradicional (dias da semana); forma guiada escrita por Claude"
F_LUA = "Calendário lunar da tradição popular; forma guiada escrita por Claude"
F_FENG = "Feng shui tradicional (mapa bagua); forma guiada escrita por Claude"
F_CRIS = "Tradição popular dos cristais; forma guiada escrita por Claude"
F_ANO = "Tradições de virada de ano (Brasil, Itália, Espanha); forma guiada escrita por Claude"
F_ORIEN = "Tradição oriental dos mantras e da respiração; forma guiada escrita por Claude"
F_HAB = "Práticas simples de organização financeira e de hábito; forma guiada escrita por Claude"
F_MENTE = "Práticas de reescrita de crenças e de visualização; forma guiada escrita por Claude"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    # ===================================================== SIMPATIAS E ERVAS
    dict(id="pros_canela", tecnica="Canela e moeda na carteira (simpatia da carteira cheia)", fonte=F_POP, nucleo="""
A simpatia mais simples da prosperidade popular é a da carteira: uma moeda, um pau de canela e um desejo.

Hoje o desejo é «ALVO».

[pausa 4]

Imagine a sua carteira aberta, à sua frente. Veja os compartimentos, um por um.

[pausa 6]

Numa das divisões, coloque uma moeda brilhante. Na outra, um pedacinho de canela, com aquele cheiro quente e doce.

«IMAGEM»

[pausa 8]

Respire o cheiro da canela. Ele é o cheiro de uma casa onde sempre tem o que comer.

[pausa 6]

Feche a carteira devagar e segure ela com as duas mãos junto ao peito.

Repita três vezes: {«FRASE»}

[pausa 10]

Imagine a carteira guardada num lugar seguro, com uma luz dourada pequena em volta. Ela vai com você aonde for.

[pausa 12]""", intencoes=[
        I("Canela e Moeda: A Carteira que Não Esvazia", "Prosperidade", "uma carteira que nunca fica vazia",
          "A minha carteira é cheia e o meu dinheiro volta para mim.",
          "Veja a moeda brilhando e o cheiro de canela subindo da carteira."),
    ]),
    dict(id="pros_louro", tecnica="Folha de louro: o desejo escrito e guardado", fonte=F_POP, nucleo="""
Na tradição popular, a folha de louro é a folha da vitória. Escreve-se nela um desejo curto e ela é guardada com carinho.

O desejo de hoje é «ALVO».

[pausa 4]

Imagine uma folha de louro grande, verde-escura, lisa, na palma da sua mão. Sinta o cheiro dela.

[pausa 6]

Com uma caneta dourada imaginária, escreva nela uma frase curta.

«IMAGEM»

[pausa 8]

Veja as letras se acendendo uma a uma, e depois se apagando, como se a folha tivesse bebido a frase.

[pausa 8]

Guarde a folha numa gaveta, entre as suas coisas de trabalho. Ela fica lá, quieta, como uma semente guardada.

Fale três vezes: {«FRASE»}

[pausa 12]""", intencoes=[
        I("Folha de Louro: A Vitória no Trabalho", "Prosperidade", "o êxito nos seus negócios e no seu trabalho",
          "Eu venço com honestidade e o meu trabalho dá fruto.",
          "Escreva na folha uma palavra só: sucesso."),
    ]),
    dict(id="pros_arroz", tecnica="Despensa farta: o pote de arroz e a mesa cheia", fonte=F_POP, nucleo="""
Em muitas casas, a despensa cheia é o primeiro sinal de prosperidade: arroz, feijão, sal e açúcar nunca faltando.

Hoje vamos cuidar de «ALVO».

[pausa 4]

Imagine a porta da despensa se abrindo. As prateleiras estão limpas e arrumadas.

[pausa 6]

Veja um pote grande de arroz branco e, ao lado, outro de feijão. Mais atrás, o sal, o açúcar e o café.

«IMAGEM»

[pausa 8]

Coloque a mão dentro do pote de arroz. Os grãos escorrem pelos dedos como uma chuva fina e fresca.

[pausa 8]

Agradeça por cada coisa que já está ali. Quem agradece o que tem prepara o lugar do que vem.

Repita três vezes: {«FRASE»}

[pausa 10]

Feche a porta da despensa com calma. A casa está segura.

[pausa 10]""", intencoes=[
        I("Despensa Farta: A Mesa Nunca Vazia", "Prosperidade", "uma casa em que nunca falta comida nem o essencial",
          "Na minha casa nunca falta o essencial e sobra para repartir.",
          "Veja a mesa posta, com pratos cheios e gente sentada em volta."),
    ]),
    dict(id="pros_banho", tecnica="Banho de ervas da abundância (visualização do banho)", fonte=F_ERVA, nucleo="""
Na tradição das ervas, certos banhos são feitos para abrir o dia e os caminhos: manjericão, canela, alecrim, cravo e uma rosa amarela.

Este é um banho feito só na imaginação, para «ALVO».

[pausa 4]

Imagine uma bacia grande com água morna. Sobre a água, folhas verdes de manjericão, um pau de canela, três cravos e as pétalas de uma rosa amarela.

[pausa 8]

O cheiro sobe devagar. Doce, quente, cheiroso.

«IMAGEM»

[pausa 8]

Agora imagine essa água derramando suavemente da sua cabeça para os pés. Ela leva embora o cansaço e a sensação de falta.

[pausa 8]

Onde a água passa, a pele fica leve. Onde a água termina, no chão, ela vira terra fértil.

Repita três vezes: {«FRASE»}

[pausa 12]

Seque o corpo com uma toalha branca e sinta o calor do bem-estar. Você está limpo, aberto e pronto.

[pausa 10]""", intencoes=[
        I("Banho de Ervas: Abrir o Dia da Fartura", "Prosperidade", "um dia de portas abertas e fartura",
          "Eu me banho de abundância e o meu caminho se abre.",
          "Veja a rosa amarela flutuando e a água brilhando como mel."),
    ]),
    dict(id="pros_cravo", tecnica="Cravo-da-índia e erva-doce: o saquinho do ganho", fonte=F_ERVA, nucleo="""
Um saquinho de pano com cravo, canela e uma pitada de erva-doce é uma antiga lembrança de ganho e de bom humor.

Hoje o saquinho é para «ALVO».

[pausa 4]

Imagine um quadradinho de pano amarelo, macio. Coloque nele, uma por uma, as pequenas especiarias.

«IMAGEM»

[pausa 8]

Feche o saquinho com um fio dourado, dando três voltas e um laço.

[pausa 6]

Aproxime-o do rosto e respire o cheiro. É um cheiro que acorda a vontade de trabalhar e a vontade de viver bem.

Diga três vezes: {«FRASE»}

[pausa 10]

Coloque o saquinho no bolso do casaco ou na bolsa. Sempre que sentir o cheiro, lembre-se do seu propósito.

[pausa 10]""", intencoes=[
        I("Saquinho de Especiarias: O Cheiro do Ganho", "Prosperidade", "a energia de quem trabalha e ganha bem",
          "O que eu faço rende, e eu recebo com alegria.",
          "Veja o pano amarelo brilhando como uma pequena moeda."),
    ]),
    dict(id="pros_planta", tecnica="Regar a planta da casa: cuidar para crescer", fonte=F_POP, nucleo="""
Quem cuida de uma planta aprende a esperar. A prosperidade também cresce assim: com água, luz e tempo.

Hoje vamos regar «ALVO».

[pausa 4]

Imagine uma planta de folhas redondas e verdes, num vaso perto da janela. Ela recebe a luz da manhã.

[pausa 6]

Pegue um regador pequeno. Sinta o peso da água.

«IMAGEM»

[pausa 8]

Despeje a água devagar na terra. Veja a terra escurecendo e as raízes bebendo.

[pausa 8]

Cada gota é um dia de trabalho honesto. Cada folha nova é uma recompensa que ainda vai chegar.

Repita três vezes: {«FRASE»}

[pausa 10]

Afaste-se e olhe a planta de longe. Ela já está crescendo, mesmo que você não veja.

[pausa 10]""", intencoes=[
        I("Regar a Planta: Paciência com o Dinheiro", "Prosperidade", "o crescimento calmo das suas finanças",
          "Eu cuido do que planto e o que planto cresce.",
          "Veja uma folha nova se abrindo, verde-clara, na ponta do galho."),
    ]),
    dict(id="pros_sol_girassol", tecnica="Girassol: seguir o sol (flor da fartura dourada)", fonte=F_FOLC, nucleo="""
O girassol vira o rosto na direção do sol o dia inteiro. Por isso ele é, na tradição, a flor de quem busca a luz, a fartura e o ouro.

Hoje o girassol é para «ALVO».

[pausa 4]

Imagine um campo de girassóis grandes, com pétalas amarelas como o ouro novo, e o miolo escuro cheio de sementes.

[pausa 8]

Escolha um deles e veja-o girar devagar, seguindo o sol. As pétalas se abrem, uma sobre a outra, em círculos que parecem não ter fim.

«IMAGEM»

[pausa 10]

Cada semente do miolo é uma possibilidade. São centenas, em espiral, e todas voltadas para a luz.

[pausa 8]

Respire a cor dourada. Ela entra pelo peito e chega às mãos.

Repita três vezes: {«FRASE»}

[pausa 12]

Veja o campo inteiro brilhando e você no meio, de rosto erguido para o sol.

[pausa 10]""", intencoes=[
        I("Girassol Dourado: A Fartura que Segue a Luz", "Prosperidade", "a fartura que vem de seguir a sua luz",
          "Eu sigo a luz e a luz me enche de ouro.",
          "Veja as pétalas amareladas e o miolo cheio de sementes em espiral, sem fim."),
    ]),

    # ===================================================== MOEDAS, NOTAS, PORTA E CASA
    dict(id="pros_moeda_porta", tecnica="Moeda na soleira: abrir a porta ao que chega", fonte=F_POP, nucleo="""
A porta é por onde a vida entra. Em muitas casas se deixa uma moeda sob o capacho ou na soleira, para dizer: aqui as coisas boas são bem-vindas.

Hoje a porta é de «ALVO».

[pausa 4]

Imagine a porta da sua casa. Veja a cor dela, a maçaneta, o capacho.

[pausa 6]

Abaixe-se e coloque uma moeda dourada sob o capacho, com o lado da cara para cima.

«IMAGEM»

[pausa 8]

Levante-se, abra a porta e deixe a luz de fora entrar.

[pausa 6]

Diga em voz baixa: {«FRASE»}

[pausa 8]

Feche a porta e dê um passo atrás. A casa está com a porta aberta para o bem e fechada para a falta.

[pausa 10]""", intencoes=[
        I("Moeda na Soleira: A Porta que Chama a Fartura", "Prosperidade", "uma porta aberta para a fartura",
          "Por esta porta só entra o que me faz bem e me faz crescer.",
          "Veja a moeda brilhando sob o capacho e uma luz dourada na fresta da porta."),
    ]),
    dict(id="pros_vassoura", tecnica="Varrer para dentro: limpar a falta, chamar a fartura", fonte=F_POP, nucleo="""
Na sabedoria das casas, varre-se para a porta o que não serve mais e, no fim, passa-se o pano com água e um pouco de sal e erva.

Hoje o sentido é «ALVO».

[pausa 4]

Imagine uma vassoura simples, de palha, na sua mão. Comece no fundo da casa e vá em direção à porta da rua.

[pausa 6]

A cada movimento, saem a poeira, as preocupações velhas, os restos de dias difíceis.

«IMAGEM»

[pausa 10]

Chegue à porta e empurre tudo para fora. O ar que entra é claro e fresco.

[pausa 6]

Agora passe um pano úmido pelo chão, do canto da porta para o centro da casa. É o gesto de chamar para dentro só o que vale.

Repita três vezes: {«FRASE»}

[pausa 12]

Veja a casa brilhando. O chão limpo reflete a luz do dia como um espelho.

[pausa 10]""", intencoes=[
        I("Varrer a Falta: Casa Limpa, Caminho Aberto", "Prosperidade", "uma casa limpa de falta e aberta ao bem",
          "Saiu o que pesava; entra o que sustenta.",
          "Veja a poeira saindo em uma nuvem e o chão ficando brilhante."),
    ]),
    dict(id="pros_nota", tecnica="A nota guardada: a nota de abundância dobrada", fonte=F_POP, nucleo="""
Uma nota, dobrada com cuidado e guardada, vira um lembrete de que o dinheiro é um amigo e merece morar num lugar bonito.

Hoje a nota é dedicada a «ALVO».

[pausa 4]

Imagine uma nota limpa e lisa na sua mão. Alise-a sobre a mesa.

[pausa 6]

Escreva no canto dela, com lápis imaginário, uma palavra do seu desejo.

«IMAGEM»

[pausa 8]

Dobre a nota em três partes, dos lados para o meio, como quem fecha uma carta.

[pausa 6]

Segure-a entre as palmas das mãos. Sinta um pouco de calor.

Fale três vezes: {«FRASE»}

[pausa 10]

Guarde a nota numa carteira ou num livro. Ela não será gasta. Ela é a semente de todas as outras.

[pausa 10]""", intencoes=[
        I("A Nota Guardada: A Primeira Semente", "Prosperidade", "a primeira nota da sua reserva",
          "Esta nota é a semente de todas as outras que vêm.",
          "Veja a nota dobrada brilhando de leve, como um tesouro pequeno."),
    ]),
    dict(id="pros_primeira_moeda", tecnica="A primeira moeda do dia: a gratidão da manhã", fonte=F_POP, nucleo="""
Um pequeno hábito vira um grande ritual: logo cedo, tocar uma moeda e agradecer. Não é superstição, é treinar a atenção para o que já chega.

Hoje o agradecimento é por «ALVO».

[pausa 4]

Imagine que, ao acordar, há sobre a mesa de cabeceira uma moeda brilhante. Pegue-a.

[pausa 6]

Sinta o peso, a temperatura, as bordas.

«IMAGEM»

[pausa 8]

Pense numa coisa pela qual você é grato hoje e que tem a ver com o seu sustento. Pode ser pequena: o café, o emprego, o teto sobre a cabeça.

[pausa 8]

Beije a moeda de leve, como quem agradece, e diga: {«FRASE»}

[pausa 8]

Guarde a moeda no bolso. Ela vai com você durante todo o dia, como um lembrete de que a vida é generosa.

[pausa 10]""", intencoes=[
        I("A Primeira Moeda do Dia: Gratidão Cedo", "Prosperidade", "começar o dia agradecendo o que já sustenta você",
          "Eu começo o dia agradecido e o dia me responde com generosidade.",
          "Veja a moeda reluzindo na luz da manhã."),
    ]),
    dict(id="pros_treze", tecnica="Treze moedas: o círculo dourado (simpatia de treze)", fonte=F_POP, nucleo="""
O número treze, que muita gente teme, foi também considerado número de renovação: doze meses e mais um, o que vem de sobra.

Hoje o círculo de moedas é para «ALVO».

[pausa 4]

Imagine treze moedas douradas sobre uma toalha branca. Conte uma a uma: um, dois, três... até treze.

[pausa 8]

Forme com elas um círculo, uma moeda ao lado da outra, sem deixar espaço.

«IMAGEM»

[pausa 10]

No centro do círculo, imagine uma pequena chama dourada, firme e calma.

[pausa 8]

O círculo está completo e o dinheiro, quando está em círculo, sempre volta.

Repita três vezes: {«FRASE»}

[pausa 12]

Recolha as moedas com as duas mãos e guarde todas numa caixinha. O círculo está dentro de você.

[pausa 10]""", intencoes=[
        I("Treze Moedas: O Círculo que Volta", "Prosperidade", "o dinheiro que sai e volta em círculo",
          "O que sai de mim volta multiplicado e inteiro.",
          "Veja as treze moedas em círculo, brilhando como um sol pequeno."),
    ]),
    dict(id="pros_cofrinho", tecnica="O potinho de abundância (o cofrinho da gratidão)", fonte=F_HAB, nucleo="""
Um pote de vidro onde se coloca uma moeda por dia, com gratidão, vira um espelho do tempo: em pouco tempo ele mostra tudo o que já cresceu.

Hoje o potinho é para «ALVO».

[pausa 4]

Imagine um pote de vidro transparente, com a tampa aberta, sobre uma mesa clara.

[pausa 6]

Pegue uma moeda e deixe-a cair lá dentro. Ouça o tilintar.

«IMAGEM»

[pausa 8]

Agora imagine esse pote um mês depois, depois dois, depois seis. O fundo se cobre, depois metade, depois o pote inteiro.

[pausa 10]

Não foi sorte. Foi constância. Cada dia teve a sua moeda.

Repita três vezes: {«FRASE»}

[pausa 12]

Feche a tampa. O pote guarda mais do que dinheiro: guarda a decisão de continuar.

[pausa 10]""", intencoes=[
        I("O Potinho da Abundância: Uma Moeda por Dia", "Prosperidade", "uma reserva que cresce todos os dias",
          "Pouco a pouco, dia após dia, eu construo a minha fartura.",
          "Veja o pote enchendo, moeda por moeda, até brilhar por inteiro."),
    ]),
    dict(id="pros_arvore", tecnica="A árvore das moedas (árvore da abundância)", fonte=F_FOLC, nucleo="""
Em muitas culturas existe a árvore que dá frutos de ouro: uma imagem de que a riqueza nasce de raízes fundas e de bons cuidados.

Hoje a árvore é para «ALVO».

[pausa 4]

Imagine uma árvore grande, de tronco forte e copa larga, numa colina ao sol.

[pausa 8]

Suas raízes descem fundo. Veja-as se espalhando na terra, firmes, buscando água.

«IMAGEM»

[pausa 10]

Dos galhos pendem pequenas moedas douradas, como frutos. Elas balançam com o vento e tilintam suavemente.

[pausa 8]

Debaixo da copa, a sombra é fresca. Você se senta ali e descansa. A árvore trabalha por você enquanto você respira.

Repita três vezes: {«FRASE»}

[pausa 12]

Estenda a mão e colha um fruto, só um. Agradeça a árvore e guarde a moeda no bolso.

[pausa 10]""", intencoes=[
        I("A Árvore das Moedas: Raízes Fundas, Frutos de Ouro", "Prosperidade", "uma fonte de renda que cresce de raízes fundas",
          "Minhas raízes são fortes e os meus frutos são abundantes.",
          "Veja as moedas penduradas nos galhos como frutos maduros."),
    ]),
    dict(id="pros_carteira", tecnica="Arrumar a carteira: um lugar bonito para o dinheiro", fonte=F_HAB, nucleo="""
Quem trata o dinheiro com respeito costuma ter mais clareza sobre ele. Uma carteira limpa e organizada é o começo.

Hoje a arrumação é para «ALVO».

[pausa 4]

Imagine a sua carteira aberta sobre a mesa. Tire tudo de dentro, uma coisa de cada vez.

[pausa 6]

Notas amassadas, papéis velhos, recibos vencidos. Alise o que fica. Descarte o que não serve.

«IMAGEM»

[pausa 10]

Coloque as notas em ordem, da maior para a menor, todas com o rosto para o mesmo lado.

[pausa 8]

Quando o dinheiro é tratado com cuidado, ele sente que pode ficar.

Fale três vezes: {«FRASE»}

[pausa 12]

Feche a carteira. Ela está leve, limpa, bonita. E você respira aliviado.

[pausa 10]""", intencoes=[
        I("Carteira Arrumada: Respeito pelo Dinheiro", "Prosperidade", "uma relação mais cuidadosa com o dinheiro que você tem",
          "Eu cuido do meu dinheiro e ele cuida de mim.",
          "Veja as notas alisadas e alinhadas, como uma pequena biblioteca."),
    ]),
    dict(id="pros_ferradura", tecnica="Ferradura sobre a porta: a sorte que não vai embora", fonte=F_FOLC, nucleo="""
A ferradura, em muitos lugares, é pendurada sobre a porta com as pontas para cima, como um copo que guarda a sorte para que não escorra.

Hoje a ferradura é para «ALVO».

[pausa 4]

Imagine uma ferradura de ferro escuro, com marcas de uso, presa sobre o batente da porta.

[pausa 6]

Suas pontas estão voltadas para o alto, como uma taça.

«IMAGEM»

[pausa 8]

Veja uma luz dourada caindo do céu, enchendo a taça de ferro até a borda.

[pausa 8]

Quando você passar por baixo dela, a luz toca o seu ombro e fica com você.

Repita três vezes: {«FRASE»}

[pausa 10]

Atravesse a porta e sinta que a sorte vai junto, apoiada nos seus ombros, como um amigo.

[pausa 10]""", intencoes=[
        I("Ferradura na Porta: A Sorte que Fica", "Prosperidade", "uma sorte que fica e não escorre",
          "A boa sorte mora aqui e não se vai.",
          "Veja a luz enchendo a ferradura como se fosse uma xícara de ouro."),
    ]),
    dict(id="pros_trevo", tecnica="Trevo de quatro folhas: a sorte rara (simbologia)", fonte=F_FOLC, nucleo="""
O trevo de quatro folhas é raro e, por isso, virou símbolo da sorte. Cada folha, diz a tradição, guarda uma bênção: fé, esperança, amor e fartura.

Hoje o trevo é para «ALVO».

[pausa 4]

Imagine um campo verde, de grama curta e molhada de orvalho. Ande devagar pelo campo, olhando para o chão.

[pausa 8]

Entre os trevos comuns, um deles brilha de leve. Abaixe-se e veja: quatro folhas, perfeitamente simétricas.

«IMAGEM»

[pausa 10]

Toque cada folha com a ponta do dedo e diga o nome da bênção: fé... esperança... amor... fartura.

[pausa 8]

Não o arranque. Apenas agradeça e deixe que ele brilhe no lugar onde está. Quem encontrou a sorte já carrega ela.

Repita três vezes: {«FRASE»}

[pausa 10]""", intencoes=[
        I("Trevo de Quatro Folhas: A Sorte que Achou Você", "Prosperidade", "um golpe de sorte bem-vindo e justo",
          "A sorte me encontra porque eu estou aberto a ela.",
          "Veja as quatro folhas verdes com gotas de orvalho brilhando."),
    ]),
    dict(id="pros_arco", tecnica="O pote de ouro no fim do arco-íris (folclore irlandês)", fonte=F_FOLC, nucleo="""
Dizem os contos que, no fim do arco-íris, há um pote cheio de ouro. É uma imagem sobre caminhar em direção a uma promessa de cores.

Hoje o arco-íris é para «ALVO».

[pausa 4]

Imagine uma chuva fina, daquelas de verão, e depois o sol voltando entre as nuvens. No céu, um arco-íris enorme se abre.

[pausa 8]

Comece a caminhar em direção a ele, por um campo molhado e cheiroso.

«IMAGEM»

[pausa 10]

A cada passo, as cores ficam mais próximas. Vermelho, laranja, amarelo, verde, azul, anil, violeta.

[pausa 8]

No fim do arco, entre as pedras e a grama, um pote de barro brilhando de ouro. Não é para fugir com ele; é para lembrar que o caminho já era parte do tesouro.

Repita três vezes: {«FRASE»}

[pausa 12]

Pegue uma moeda e deixe o resto. Você sabe que pode voltar quando quiser.

[pausa 10]""", intencoes=[
        I("Fim do Arco-Íris: Caminhar para o Ouro", "Prosperidade", "caminhar com alegria em direção ao que você busca",
          "Cada passo que eu dou já faz parte do meu tesouro.",
          "Veja o pote de barro cheio de moedas entre as cores do arco."),
    ]),
    dict(id="pros_cornucopia", tecnica="A cornucópia: o chifre da abundância (mitologia clássica)", fonte=F_FOLC, nucleo="""
Na mitologia clássica, a cornucópia é o chifre que nunca se esvazia: frutas, grãos e flores derramando sem fim. É a imagem mais antiga da fartura.

Hoje a cornucópia é para «ALVO».

[pausa 4]

Imagine uma grande cesta em forma de chifre, trançada de palha dourada, apoiada numa mesa de madeira.

[pausa 8]

Da boca da cesta escorrem, devagar, uvas roxas, maçãs, espigas de trigo e flores do campo.

«IMAGEM»

[pausa 10]

Por mais que se retire de lá, mais coisas aparecem. Não se acaba, porque o que se partilha volta multiplicado.

[pausa 8]

Pegue uma fruta e dê para alguém. Veja esse alguém sorrir e a cesta se encher outra vez.

Repita três vezes: {«FRASE»}

[pausa 12]

Respire fundo. Sinta que dentro de você existe uma cornucópia também.

[pausa 10]""", intencoes=[
        I("A Cornucópia: A Fartura que se Reparte", "Prosperidade", "a fartura que cresce quando é repartida",
          "O que eu reparto volta a mim, e a minha mesa nunca se esvazia.",
          "Veja as frutas e as espigas escorrendo da boca da cesta, sem parar."),
    ]),

    # ===================================================== LUA, DIAS E CALENDÁRIO
    dict(id="pros_lua_nova", tecnica="Lua nova: semear o pedido de dinheiro", fonte=F_LUA, nucleo="""
A lua nova é o começo do ciclo: o céu escuro, a semente na terra. Na tradição popular, é o tempo de pedir e de plantar.

Hoje a semente é para «ALVO».

[pausa 4]

Imagine o céu sem lua, cheio de estrelas pequenas. Sob ele, um canteiro de terra fofa, preparado para receber.

[pausa 8]

Na palma da sua mão, uma semente dourada. Ela é pequena, mas guarda uma planta inteira.

«IMAGEM»

[pausa 10]

Abra um buraquinho na terra e coloque a semente. Cubra com carinho.

[pausa 8]

Pingue três gotas de água. Uma por vez. Uma para o desejo, uma para o trabalho, uma para a paciência.

Repita três vezes: {«FRASE»}

[pausa 12]

Deixe o canteiro descansar. A lua vai crescer e a semente também.

[pausa 10]""", intencoes=[
        I("Lua Nova: Semear o Dinheiro", "Prosperidade", "uma nova semente de renda",
          "Hoje eu planto a semente que vou colher.",
          "Veja a semente dourada brilhando de leve sob a terra escura."),
    ]),
    dict(id="pros_lua_cheia", tecnica="Lua cheia: colher e agradecer", fonte=F_LUA, nucleo="""
A lua cheia é o ponto do ciclo em que tudo aparece. Na tradição, é dia de ver o que já amadureceu e de agradecer.

Hoje a colheita é «ALVO».

[pausa 4]

Imagine uma lua cheia redonda e branca, iluminando um campo. Quase dá para ler um livro à luz dela.

[pausa 8]

Ande pelo campo e olhe o que cresceu. Algumas plantas já deram fruto. Outras ainda estão crescendo.

«IMAGEM»

[pausa 10]

Colha o que está maduro. Não force o que ainda não está.

[pausa 8]

Olhe para a lua e diga, em voz baixa, o que você já recebeu neste mês. Tudo conta: o pagamento, o favor, a ajuda, o almoço de graça.

Repita três vezes: {«FRASE»}

[pausa 12]

A lua sorri, redonda, enquanto você volta para casa com o cesto cheio.

[pausa 10]""", intencoes=[
        I("Lua Cheia: Colher e Agradecer o Ganho", "Prosperidade", "reconhecer e agradecer tudo o que já amadureceu",
          "Eu colho o que plantei e agradeço o que recebi.",
          "Veja o cesto cheio sob a luz branca da lua."),
    ]),
    dict(id="pros_mercurio", tecnica="Mercúrio, quarta-feira: comércio, trato e comunicação", fonte=F_PLAN, nucleo="""
Na tradição das correspondências planetárias, a quarta-feira é de Mercúrio: o mensageiro, o comércio, os contratos e a palavra bem dita.

Hoje o foco é «ALVO».

[pausa 4]

Imagine um mensageiro jovem de sandálias aladas, correndo por uma rua de mercado.

[pausa 8]

Em volta, barracas cheias de cores, vozes combinando preço, mãos apertando mãos.

«IMAGEM»

[pausa 10]

Ele para na sua frente e entrega um envelope amarelo. Dentro está uma proposta justa, clara, escrita com letra firme.

[pausa 8]

Leia a proposta devagar. Veja que ela é boa para os dois lados.

Repita três vezes: {«FRASE»}

[pausa 12]

O mensageiro se despede com um sorriso e sai correndo. A conversa certa está a caminho.

[pausa 10]""", intencoes=[
        I("Mercúrio: Comércio e Negócios (quarta-feira)", "Prosperidade", "bons negócios, tratos justos e comunicação clara",
          "Minhas palavras são claras e os meus tratos são justos e lucrativos.",
          "Veja o envelope amarelo com o selo dourado nas suas mãos."),
    ]),
    dict(id="pros_saturno", tecnica="Saturno, sábado: disciplina, poupança e alicerce", fonte=F_PLAN, nucleo="""
Na tradição, o sábado é de Saturno: o planeta da estrutura, do tempo, do limite que protege. É um dia bom para pensar em poupar e em construir.

Hoje o alicerce é para «ALVO».

[pausa 4]

Imagine um terreno aberto e uma pilha de pedras grandes e lisas.

[pausa 8]

Pegue a primeira pedra e coloque-a no chão, firme, no ponto onde a casa vai começar.

«IMAGEM»

[pausa 10]

Depois a segunda, a terceira, uma ao lado da outra. Nenhuma é bonita sozinha, mas todas juntas formam uma fundação que aguenta o peso do tempo.

[pausa 8]

Saturno não corre. Ele chega sempre. É a paciência que se transforma em segurança.

Repita três vezes: {«FRASE»}

[pausa 12]

Olhe a fundação pronta e sinta o peso agradável de uma base sólida sob os pés.

[pausa 10]""", intencoes=[
        I("Saturno: Alicerce e Poupança (sábado)", "Prosperidade", "um alicerce firme e uma poupança constante",
          "Eu construo devagar e o que construo permanece.",
          "Veja as pedras assentadas e a primeira parede se erguendo."),
    ]),

    # ===================================================== CRISTAIS, CORES, FENG SHUI
    dict(id="pros_citrino", tecnica="Citrino e pirita: o cristal do ouro (tradição dos cristais)", fonte=F_CRIS, nucleo="""
Na tradição dos cristais, o citrino, amarelo como o mel, e a pirita, dourada como o metal, são as pedras do sol e do dinheiro.

Hoje as pedras são para «ALVO».

[pausa 4]

Imagine um citrino na palma da sua mão. É transparente, amarelo, com um brilho quente por dentro, como um pedaço de sol congelado.

[pausa 8]

Na outra mão, uma pirita: dourada, de arestas retas, brilhante como pequenos espelhos.

«IMAGEM»

[pausa 10]

Una as duas mãos e sinta as pedras se tocando. Uma luz quente sobe pelos seus braços.

[pausa 8]

Essa luz é a sua própria vontade de crescer. As pedras só a lembram.

Repita três vezes: {«FRASE»}

[pausa 12]

Coloque as pedras num lugar onde o sol da manhã bata nelas e deixe-as carregarem ali.

[pausa 10]""", intencoes=[
        I("Citrino e Pirita: As Pedras do Sol e do Ouro", "Prosperidade", "a vontade de crescer e de ganhar com firmeza",
          "A luz do sol vive em mim e o ouro nasce do meu esforço.",
          "Veja o citrino amarelo e a pirita dourada brilhando juntos na sua mão."),
        I("Aventurina Verde: A Sorte nos Negócios", "Prosperidade", "sorte, oportunidade e boas decisões nos negócios",
          "As oportunidades vêm até mim e eu sei reconhecê-las.",
          "Em vez do citrino, veja uma aventurina verde, translúcida, como uma folha de vidro."),
    ]),
    dict(id="pros_dourado", tecnica="Respiração dourada: respirar a cor do ouro", fonte=F_ORIEN, nucleo="""
Em várias tradições, a respiração é feita com cores: o ar entra colorido e o corpo se enche de uma qualidade. Hoje o ar é de ouro.

A qualidade do ar de hoje é «ALVO».

[pausa 4]

Sente-se com a coluna reta, sem esforço. Feche os olhos.

[pausa 6]

Imagine que o ar à sua volta é um pó dourado muito fino, como uma neblina brilhante.

«IMAGEM»

[pausa 8]

Inspire pelo nariz, em quatro tempos, e veja o dourado entrando: um, dois, três, quatro.

Segure por dois tempos.

Solte em seis, soltando o que pesa em forma de fumaça cinzenta: um, dois, três, quatro, cinco, seis.

[pausa 10]

Mais três vezes, no seu ritmo. A cada inspiração, o peito brilha mais.

[pausa 12]

Repita três vezes: {«FRASE»}

[pausa 12]

O corpo todo está dourado por dentro. Fique aí, respirando.

[pausa 12]""", intencoes=[
        I("Respiração Dourada: Encher o Corpo de Ouro", "Prosperidade", "sentir o corpo cheio de valor e de abundância",
          "Eu respiro ouro e eu sou valioso.",
          "Veja o ar dourado como poeira de sol dentro do seu peito."),
    ]),
    dict(id="pros_bagua", tecnica="O canto da riqueza (mapa bagua do feng shui)", fonte=F_FENG, nucleo="""
No feng shui, cada casa tem o seu mapa de oito cantos. Um deles, no fundo à esquerda de quem entra pela porta, é o canto da riqueza.

Hoje o canto é para «ALVO».

[pausa 4]

Imagine a sua casa vista de cima, como um desenho. Entre pela porta e olhe para o fundo, à esquerda.

[pausa 8]

Naquele canto, veja um pequeno altar de madeira. Sobre ele, uma planta verde, uma tigela com moedas e uma vela dourada.

«IMAGEM»

[pausa 10]

Acenda a vela. A luz toca as folhas e as moedas.

[pausa 8]

Esse canto agora é um lugar de atenção: sempre limpo, sempre vivo, sempre cheio de luz.

Repita três vezes: {«FRASE»}

[pausa 12]

Respire e veja o canto brilhando, tranquilo. Sempre que passar por ele, vai lembrar do que quer.

[pausa 10]""", intencoes=[
        I("Canto da Riqueza: O Altar do Fundo à Esquerda", "Prosperidade", "um canto da casa que lembra e cuida da prosperidade",
          "Este canto guarda a minha fartura e a minha fartura cresce.",
          "Veja a planta verde, a tigela de moedas e a vela dourada."),
    ]),
    dict(id="pros_fonte", tecnica="Fonte de água corrente: o dinheiro que flui (feng shui)", fonte=F_FENG, nucleo="""
No feng shui, água que corre é dinheiro que circula. Uma fonte pequena, sempre em movimento, lembra que a riqueza que fica parada apodrece.

Hoje a fonte é para «ALVO».

[pausa 4]

Imagine uma pequena fonte de pedra no seu jardim ou na sala, com a água descendo em fios claros de um nível para outro.

[pausa 8]

Ouça o som da água caindo: um som constante, fresco, tranquilo.

«IMAGEM»

[pausa 10]

A água sai da fonte, passa por você, entra de novo. Nada se perde. Tudo circula.

[pausa 8]

Pense no dinheiro desse jeito: uma água que entra, que serve e que sai para voltar de outro lado.

Repita três vezes: {«FRASE»}

[pausa 12]

Fique com o som da água por alguns instantes. Respire junto com ela.

[pausa 10]""", intencoes=[
        I("Fonte Corrente: O Dinheiro que Circula", "Prosperidade", "um dinheiro que circula sem parar e sem acumular peso",
          "Meu dinheiro flui como a água: entra, serve e volta.",
          "Veja a água caindo em fios brilhantes sobre a pedra."),
    ]),
    dict(id="pros_rio", tecnica="O rio dourado: o fluxo de renda (visualização)", fonte=F_MENTE, nucleo="""
Uma boa imagem para o fluxo de renda é a de um rio: ele não se esgota, porque tem muitas nascentes pequenas.

Hoje o rio é para «ALVO».

[pausa 4]

Imagine-se na margem de um rio largo e calmo, de água cor de mel.

[pausa 8]

Olhe rio acima e veja pequenas nascentes se juntando: uma é o seu trabalho, outra são os seus talentos, outra é a ajuda que chega de gente boa.

«IMAGEM»

[pausa 10]

Cada filete se junta ao rio principal. Ele fica mais largo, mais fundo, mais manso.

[pausa 8]

Entre na água até a altura dos joelhos e sinta a corrente tocando você, sem derrubar. É um fluxo seguro.

Repita três vezes: {«FRASE»}

[pausa 12]

Fique ali, sentindo a água dourada passar. Ela passa e continua passando.

[pausa 10]""", intencoes=[
        I("Rio Dourado: Muitas Nascentes, Um Fluxo", "Prosperidade", "várias fontes de renda se juntando num fluxo constante",
          "Muitas pequenas fontes alimentam o meu rio e ele nunca seca.",
          "Veja a água cor de mel descendo larga e tranquila."),
    ]),

    # ===================================================== VIRADA DO ANO E ALIMENTOS
    dict(id="pros_lentilha", tecnica="Lentilha da virada: o prato do ano que entra", fonte=F_ANO, nucleo="""
Na tradição brasileira e italiana, a lentilha na virada do ano é um prato de fartura: cada grão, uma moeda que promete voltar.

Hoje o prato é para «ALVO».

[pausa 4]

Imagine uma panela de lentilhas fumegantes. O vapor traz o cheiro de louro e de alho.

[pausa 8]

Sirva o prato com uma concha. Cada lentilha brilha, escura e redonda, como uma moedinha de bronze.

«IMAGEM»

[pausa 10]

Antes de comer, segure o prato junto ao peito e agradeça pelo ano que passou, pelo que ele ensinou, pelo pouco ou muito que trouxe.

[pausa 8]

Pense no ano que vem e peça, em silêncio, o que deseja.

Repita três vezes: {«FRASE»}

[pausa 12]

Coma devagar, saboreando cada colherada como quem engole uma promessa.

[pausa 10]""", intencoes=[
        I("Lentilha da Virada: Um Prato de Moedas", "Prosperidade", "um ano novo com mesa farta",
          "Cada grão que eu como é uma promessa de fartura para o ano que começa.",
          "Veja o prato fumegante e as lentilhas brilhando como moedas."),
    ]),
    dict(id="pros_roma", tecnica="Sete sementes de romã: a fartura guardada na carteira", fonte=F_ANO, nucleo="""
A romã é uma fruta antiga, cheia de sementes vermelhas, símbolo de fartura em muitas culturas. Na virada, há quem guarde sete sementes na carteira.

Hoje as sementes são para «ALVO».

[pausa 4]

Imagine uma romã inteira, vermelha, na sua mão. Abra-a ao meio e veja os grãos brilhando, como rubis.

[pausa 8]

Conte sete sementes e coloque-as sobre um guardanapo branco.

«IMAGEM»

[pausa 10]

Cada uma é um mês de fartura, e a sétima é a que guarda a sorte do ano inteiro.

[pausa 8]

Envolva as sementes no guardanapo e guarde junto ao peito.

Repita três vezes: {«FRASE»}

[pausa 12]

Imagine a carteira perfumada e cheia, e você andando com a cabeça erguida.

[pausa 10]""", intencoes=[
        I("Sete Sementes de Romã: A Fartura na Carteira", "Prosperidade", "um ano de fartura guardada",
          "As minhas sementes são abundantes e dão frutos em todos os meses.",
          "Veja os grãos vermelhos brilhando sobre o guardanapo branco."),
    ]),
    dict(id="pros_uvas", tecnica="Doze uvas: doze meses de fartura (virada espanhola)", fonte=F_ANO, nucleo="""
Na Espanha e em outros países, na virada do ano, comem-se doze uvas, uma a cada badalada, com um desejo para cada mês.

Hoje os desejos são para «ALVO».

[pausa 4]

Imagine um cacho de uvas verdes numa tigela branca. Conte doze.

[pausa 6]

Cada uva representa um mês: janeiro, fevereiro, março... até dezembro.

«IMAGEM»

[pausa 10]

Pegue a primeira. Diga o que quer para janeiro. Leve à boca e saboreie.

[pausa 8]

Faça isso por cada mês, devagar. Cada desejo é pequeno e possível: pagar uma conta, guardar um valor, fechar um negócio.

Repita três vezes: {«FRASE»}

[pausa 12]

A tigela fica vazia, e você, cheio de planos doces e claros para o ano inteiro.

[pausa 10]""", intencoes=[
        I("Doze Uvas: Um Desejo para Cada Mês", "Prosperidade", "doze pequenos passos de prosperidade, um por mês",
          "Mês após mês, o meu ano se enche de fartura.",
          "Veja as uvas verdes brilhando como pequenas luzes."),
    ]),

    # ===================================================== MANTRA, DAR E RECEBER
    dict(id="pros_shreem", tecnica="Mantra Shreem: o som da beleza e da abundância (tradição indiana)", fonte=F_ORIEN, nucleo="""
Na tradição indiana, a sílaba Shreem, dita como "chrim", é um som associado à beleza, à graça e à fartura. Ela é repetida com calma, como quem canta baixinho.

Hoje o som é para «ALVO».

[pausa 4]

Sente-se com a coluna reta e as mãos sobre as coxas. Feche os olhos.

[pausa 6]

Respire fundo duas vezes.

[pausa 8]

Agora, na expiração, diga baixinho: Shreem... Prolongue o som, deixando a boca vibrar.

«IMAGEM»

[pausa 10]

Mais uma vez. Shreem... Sinta o som no peito, como uma luz amarela acendendo.

[pausa 10]

Mais uma. Shreem... O som se espalha pelos braços, pelas mãos, pelas pernas.

[pausa 10]

Repita três vezes: {«FRASE»}

[pausa 12]

Fique em silêncio e sinta o eco do som na pele.

[pausa 12]""", intencoes=[
        I("Mantra Shreem: O Som da Abundância", "Prosperidade", "sentir graça, beleza e abundância no corpo",
          "A graça e a abundância cantam dentro de mim.",
          "Veja uma luz dourada acendendo no centro do peito a cada Shreem."),
    ]),
    dict(id="pros_lotus", tecnica="Flor de lótus dourada: abundância sem apego (simbologia)", fonte=F_ORIEN, nucleo="""
Em várias tradições orientais, a flor de lótus nasce do lodo e se abre limpa e luminosa. É a imagem de quem prospera sem se sujar.

Hoje o lótus é para «ALVO».

[pausa 4]

Imagine um lago de águas paradas, com o fundo escuro e lodoso. Na superfície, um botão de lótus fechado, rosa e dourado.

[pausa 8]

Observe o botão se abrindo pétala por pétala, devagar, sob a luz do sol.

«IMAGEM»

[pausa 10]

No centro da flor, uma pequena luz dourada. É a prosperidade que não precisa agarrar.

[pausa 8]

A água escorre das pétalas sem molhá-las. Assim também o dinheiro passa por você sem prender você.

Repita três vezes: {«FRASE»}

[pausa 12]

Fique olhando a flor aberta. Seu coração fica aberto também.

[pausa 10]""", intencoes=[
        I("Lótus Dourado: Prosperar sem se Prender", "Prosperidade", "uma prosperidade limpa, sem apego e sem ansiedade",
          "Eu prospero com leveza e o dinheiro passa por mim sem me prender.",
          "Veja as pétalas rosadas e o miolo dourado, limpos, sobre a água escura."),
    ]),
    dict(id="pros_dar", tecnica="Dar para receber: o ciclo da generosidade (mão que dá, mão que recebe)", fonte=F_HAB, nucleo="""
Muitos ensinamentos dizem o mesmo: o que circula, cresce. Quem dá um pouco, com alegria, treina o corpo e a mente a esperar a volta.

Hoje a generosidade é para «ALVO».

[pausa 4]

Estenda as duas mãos à sua frente, com as palmas para cima.

[pausa 6]

Imagine algo pequeno nelas: uma moeda, um pão, uma flor.

«IMAGEM»

[pausa 8]

Vire uma das mãos e deixe cair o que está nela, na mão de alguém que precisa. Veja esse alguém sorrir.

[pausa 8]

A outra mão, ainda aberta, recebe algo novo: algo maior, vindo de outra pessoa, ou de outro lugar, ou da própria vida.

Repita três vezes: {«FRASE»}

[pausa 12]

Dar e receber são duas mãos do mesmo corpo. Uma não vive sem a outra.

[pausa 10]""", intencoes=[
        I("Mão que Dá, Mão que Recebe", "Prosperidade", "um ciclo de generosidade que volta",
          "Eu dou com alegria e recebo com gratidão.",
          "Veja as duas mãos abertas: uma entregando, a outra recebendo."),
    ]),
    dict(id="pros_receber", tecnica="Receber sem culpa: a cadeira do merecimento", fonte=F_MENTE, nucleo="""
Muita gente sabe pedir e não sabe receber. Recebe um elogio e devolve. Recebe um pagamento e sente culpa. A prática de hoje é aprender a receber.

O que será recebido hoje é «ALVO».

[pausa 4]

Imagine uma cadeira confortável, de madeira clara, com uma almofada macia. Sente-se nela.

[pausa 8]

Sinta que a cadeira aguenta o seu peso sem reclamar. Você pode descansar nela.

«IMAGEM»

[pausa 10]

Do outro lado, alguém se aproxima com um presente embrulhado. Não é pagamento, não é favor: é presente.

[pausa 8]

Receba com as duas mãos. Diga apenas: obrigado.

Repita três vezes: {«FRASE»}

[pausa 12]

Sinta que merecer não é conquistar. É permitir.

[pausa 10]""", intencoes=[
        I("A Cadeira do Merecimento: Receber sem Culpa", "Prosperidade", "receber o que é seu, sem culpa e sem se justificar",
          "Eu mereço receber e recebo com gratidão.",
          "Veja o presente embrulhado e a cadeira firme sob você."),
    ]),

    # ===================================================== CRENÇAS, METAS E ORGANIZAÇÃO
    dict(id="pros_crenca", tecnica="Reescrever a crença sobre dinheiro (soltar a escassez antiga)", fonte=F_MENTE, nucleo="""
Muitas das nossas frases sobre dinheiro vêm da infância: dinheiro não dá em árvore; rico é ruim; é difícil ganhar. Hoje vamos olhar para uma delas.

O trabalho é sobre «ALVO».

[pausa 4]

Imagine um quadro-negro numa sala vazia. Nele, escrita em giz, uma frase antiga sobre dinheiro que você aprendeu em casa.

[pausa 8]

Leia a frase e pergunte-se com calma: ela é verdade? Sempre? Para todo mundo?

«IMAGEM»

[pausa 10]

Pegue um apagador e apague a frase, devagar. O giz solta um pó branco que cai no chão.

[pausa 8]

No lugar, escreva uma nova frase, mais gentil e mais verdadeira.

Repita três vezes: {«FRASE»}

[pausa 12]

Olhe o quadro. A nova frase está lá, firme. Você pode lê-la sempre que quiser.

[pausa 10]""", intencoes=[
        I("Reescrever a Crença: Dinheiro Não É Sujo", "Prosperidade", "uma relação mais tranquila e honesta com o dinheiro",
          "O dinheiro é uma ferramenta e eu posso usá-lo para o bem.",
          "Veja a frase antiga sendo apagada e a nova brilhando no quadro."),
    ]),
    dict(id="pros_tres_potes", tecnica="Os três potes: gastar, guardar e dar", fonte=F_HAB, nucleo="""
Um método simples e antigo para organizar o dinheiro é dividi-lo em três potes: um para gastar, um para guardar e um para dar.

Hoje a divisão é para «ALVO».

[pausa 4]

Imagine três potes de vidro lado a lado sobre uma mesa. O primeiro é azul, o segundo é verde, o terceiro é dourado.

[pausa 8]

O pote azul é o dos gastos: contas, comida, necessidades.

[pausa 6]

O pote verde é o do futuro: o que cresce, o que protege, o que fica.

[pausa 6]

O pote dourado é o do dar: ajudar, presentear, devolver.

«IMAGEM»

[pausa 10]

Reparta uma quantia imaginária entre os três, sem culpa e sem pressa. Veja cada pote recebendo a sua parte.

Repita três vezes: {«FRASE»}

[pausa 12]

Os três potes estão em paz. O dinheiro sabe para onde vai.

[pausa 10]""", intencoes=[
        I("Os Três Potes: Gastar, Guardar e Dar", "Prosperidade", "um jeito simples e tranquilo de dividir o dinheiro",
          "Cada parte do meu dinheiro tem um lugar e um propósito.",
          "Veja os potes azul, verde e dourado, cada um com a sua luz."),
    ]),
    dict(id="pros_carta", tecnica="Carta ao dinheiro: recebê-lo como visita", fonte=F_MENTE, nucleo="""
Escrever uma carta para o dinheiro parece estranho, mas ajuda a ver a relação que você tem com ele: de medo, de raiva, de confiança?

Hoje a carta é sobre «ALVO».

[pausa 4]

Imagine uma folha de papel creme e uma caneta boa. Comece a escrever: Querido dinheiro...

[pausa 8]

Diga o que sente. O que já sentiu falta. O que já esperou. O que já temeu.

«IMAGEM»

[pausa 12]

Agora escreva o que você promete: cuidar, respeitar, usar com sabedoria e gratidão.

[pausa 8]

Assine com o seu nome e dobre a carta com cuidado.

Repita três vezes: {«FRASE»}

[pausa 12]

Guarde a carta no seu lugar mais seguro. Ela é o começo de uma nova amizade.

[pausa 10]""", intencoes=[
        I("Carta ao Dinheiro: Querido Dinheiro", "Prosperidade", "uma relação de amizade e respeito com o dinheiro",
          "Eu sou amigo do dinheiro e o dinheiro é amigo meu.",
          "Veja a sua letra enchendo a página e a assinatura no fim."),
    ]),
    dict(id="pros_reuniao", tecnica="Reunião com o seu dinheiro: olhar as contas com calma", fonte=F_HAB, nucleo="""
Muita angústia vem de não olhar. Uma reunião semanal, curta e calma, com as próprias contas, tira o medo da sombra.

Hoje a reunião é para «ALVO».

[pausa 4]

Imagine uma mesa limpa, uma xícara de chá e uma pasta com os seus papéis.

[pausa 8]

Abra a pasta. Olhe cada conta, uma por uma, sem julgar. Só olhar.

«IMAGEM»

[pausa 10]

Escreva três coisas: o que entrou, o que saiu, o que sobrou.

[pausa 8]

Escolha uma única ação para a semana: pagar uma conta, cortar um gasto, guardar um valor pequeno.

Repita três vezes: {«FRASE»}

[pausa 12]

Feche a pasta. O medo diminuiu porque a luz entrou na mesa.

[pausa 10]""", intencoes=[
        I("Reunião com o Dinheiro: Olhar sem Medo", "Prosperidade", "olhar as suas contas com calma e clareza",
          "Eu olho o meu dinheiro com calma e escolho o próximo passo.",
          "Veja a xícara de chá, a pasta aberta e a luz da lâmpada sobre a mesa."),
    ]),
    dict(id="pros_escada", tecnica="A escada da renda: metas em degraus", fonte=F_HAB, nucleo="""
Metas grandes assustam. Metas em degraus caminham. Esta é uma escada para subir um degrau de cada vez.

Hoje a escada é para «ALVO».

[pausa 4]

Imagine uma escada de madeira clara, com dez degraus, apoiada numa parede dourada.

[pausa 8]

No degrau mais alto está a meta final. No primeiro, onde você está, uma ação pequena.

«IMAGEM»

[pausa 10]

Suba o primeiro degrau. Sinta o apoio sob o pé. Suba o segundo.

[pausa 8]

Em cada degrau, escreva mentalmente a ação do dia: telefonar, estudar, ofertar, ajustar o preço.

Repita três vezes: {«FRASE»}

[pausa 12]

Não olhe para o topo agora. Olhe para o degrau seguinte. Ele sempre cabe.

[pausa 10]""", intencoes=[
        I("A Escada da Renda: Um Degrau por Vez", "Prosperidade", "uma meta de renda alcançada em degraus pequenos e possíveis",
          "Eu subo um degrau por vez e cada degrau me leva mais alto.",
          "Veja a escada e a ação do dia escrita em cada degrau."),
    ]),
    dict(id="pros_preco", tecnica="Meu dom, meu preço: valorizar o que você faz", fonte=F_MENTE, nucleo="""
Muita gente trabalha bem e cobra mal, porque sente culpa de cobrar. O valor do que você faz não é favor: é troca justa.

Hoje a prática é sobre «ALVO».

[pausa 4]

Imagine uma balança antiga, de dois pratos, sobre uma mesa de madeira.

[pausa 8]

No primeiro prato, coloque o seu trabalho: as horas, o estudo, o cuidado, a experiência de uma vida.

«IMAGEM»

[pausa 10]

No outro prato, vá colocando moedas, uma a uma, até a balança se equilibrar.

[pausa 8]

Quando os pratos ficam parados no mesmo nível, o preço é justo. Nem a mais, nem a menos.

Repita três vezes: {«FRASE»}

[pausa 12]

Respire e diga o seu preço em voz alta, uma vez, com calma.

[pausa 10]""", intencoes=[
        I("Meu Dom, Meu Preço: A Balança Justa", "Prosperidade", "cobrar um preço justo pelo que você faz",
          "O meu trabalho tem valor e o meu preço é justo.",
          "Veja a balança parando no mesmo nível, os dois pratos em paz."),
    ]),
    dict(id="pros_aumento", tecnica="A conversa do aumento: ensaiar a sala e a fala", fonte=F_MENTE, nucleo="""
Pedir um aumento, uma revisão de preço ou uma proposta nova exige coragem, e a coragem se treina antes, na imaginação.

A conversa de hoje é sobre «ALVO».

[pausa 4]

Imagine a sala onde a conversa vai acontecer. Veja a mesa, as cadeiras, a janela, a luz.

[pausa 8]

Veja você entrando com o corpo reto e a respiração calma. Sente-se.

«IMAGEM»

[pausa 10]

Fale com clareza: o que você fez, o que gerou de resultado, o que deseja. Sem pedir desculpa, sem se diminuir.

[pausa 10]

Ouça a resposta com atenção. Seja qual for, responda com respeito e firmeza.

Repita três vezes: {«FRASE»}

[pausa 12]

Saia da sala sentindo que falou o que era verdade. Esse é o ganho que ninguém tira.

[pausa 10]""", intencoes=[
        I("A Conversa do Aumento: Ensaiar com Calma", "Prosperidade", "pedir um aumento ou rever o seu preço com firmeza e respeito",
          "Eu peço com clareza e com respeito, e mereço ser ouvido.",
          "Veja a sala clara, a mesa limpa e a sua postura firme."),
    ]),
    dict(id="pros_loja", tecnica="A loja cheia: preparar o espaço do negócio (visualização)", fonte=F_MENTE, nucleo="""
Quem tem um negócio, pequeno ou grande, pode preparar o espaço na imaginação antes do primeiro cliente chegar.

O espaço de hoje é para «ALVO».

[pausa 4]

Imagine a porta do seu negócio se abrindo pela manhã. A luz entra e ilumina o balcão.

[pausa 8]

Veja tudo limpo e arrumado. Cada coisa no seu lugar, cada preço bem escrito.

«IMAGEM»

[pausa 10]

A porta se abre e entra o primeiro cliente, com um sorriso. Depois outro. Depois outro.

[pausa 8]

Você atende com atenção e sem pressa. Cada um sai satisfeito e promete voltar.

Repita três vezes: {«FRASE»}

[pausa 12]

À noite, você fecha a porta cansado e contente. O balcão está cheio de agradecimentos.

[pausa 10]""", intencoes=[
        I("A Loja Cheia: A Porta que se Abre Cedo", "Prosperidade", "clientes bem atendidos e um negócio que se enche",
          "Meu negócio está aberto, limpo e cheio de gente satisfeita.",
          "Veja a luz entrando pela porta e a fila de clientes sorrindo."),
    ]),
    dict(id="pros_divida", tecnica="A lista da dívida: pagar com ordem e sem pânico", fonte=F_HAB, nucleo="""
A dívida pesa mais no escuro. Quando ela vira uma lista, com nomes, valores e datas, o peso vira tarefa.

Hoje a lista é sobre «ALVO».

[pausa 4]

Imagine uma folha de papel e uma caneta. Escreva em colunas: a quem se deve, quanto e até quando.

[pausa 8]

Cada linha é um pequeno monstro que agora tem rosto. Monstros com rosto são mais fáceis de enfrentar.

«IMAGEM»

[pausa 10]

Marque qual é a menor e qual é a mais urgente. Escolha uma para começar.

[pausa 8]

Veja a sua mão riscando a primeira linha. Um traço firme. Um alívio.

Repita três vezes: {«FRASE»}

[pausa 12]

Respire. Dívida paga com ordem é dívida que acaba.

[pausa 10]""", intencoes=[
        I("A Lista da Dívida: Pagar com Ordem", "Prosperidade", "organizar e quitar as dívidas com calma e sem pânico",
          "Eu pago cada dívida com ordem e a minha vida respira.",
          "Veja a lista escrita e uma linha sendo riscada com firmeza."),
    ]),
    dict(id="pros_cofre", tecnica="O cofre de luz: proteger o que você guarda", fonte=F_MENTE, nucleo="""
Quem guarda também precisa proteger. O cofre de luz é uma imagem para sentir que o seu dinheiro está seguro, sem precisar vigiá-lo o tempo inteiro.

Hoje o cofre é para «ALVO».

[pausa 4]

Imagine um cofre de metal escuro, pesado, no fundo de uma sala tranquila.

[pausa 8]

Abra a porta redonda. Por dentro, ele brilha: uma luz dourada, quente, calma.

«IMAGEM»

[pausa 10]

Coloque o que quer proteger lá dentro: o dinheiro, os documentos, o futuro. Feche a porta.

[pausa 8]

Gire o botão do segredo, três voltas. O som é firme e leve.

Repita três vezes: {«FRASE»}

[pausa 12]

Afaste-se e perceba que não precisa estar ali para o cofre ficar seguro. Ele cuida de si.

[pausa 10]""", intencoes=[
        I("O Cofre de Luz: Guardar com Segurança", "Prosperidade", "a sensação de que o seu dinheiro está seguro",
          "O que eu guardo está seguro e cresce em silêncio.",
          "Veja o cofre brilhando de dentro, em ouro quente."),
    ]),
    dict(id="pros_mes", tecnica="Abrir o mês: o primeiro passo do dia um", fonte=F_HAB, nucleo="""
O primeiro dia do mês é um recomeço pequeno. Quem dá nele um bom passo costuma sentir que o resto do mês cabe na mão.

O passo de hoje é para «ALVO».

[pausa 4]

Imagine uma folha de calendário nova, branca, com os dias ainda em branco.

[pausa 8]

Escolha uma única coisa que quer que aconteça neste mês e escreva-a no topo da folha.

«IMAGEM»

[pausa 10]

Depois, marque um primeiro passo concreto para hoje. Não amanhã. Hoje.

[pausa 8]

Veja a sua mão fazendo o gesto. Sinta a satisfação de ter começado.

Repita três vezes: {«FRASE»}

[pausa 12]

O mês está aberto e com um fio de luz entrando por ele.

[pausa 10]""", intencoes=[
        I("Abrir o Mês: O Primeiro Passo do Dia Um", "Prosperidade", "um mês que começa com um passo concreto",
          "Eu abro este mês com um passo firme e o mês me responde.",
          "Veja a página nova do calendário, branca e a sua primeira anotação."),
    ]),
    dict(id="pros_dia", tecnica="O dia da fartura: ensaiar um dia comum com tudo em ordem", fonte=F_MENTE, nucleo="""
Em vez de imaginar um grande acontecimento, imagine um dia comum em que a sua vida financeira está em ordem. É mais fácil de acreditar e de construir.

O dia de hoje é sobre «ALVO».

[pausa 4]

Acorde, no pensamento, numa manhã tranquila. A luz entra pela janela e você não acorda com medo.

[pausa 8]

Tome o café. Abra o celular e veja que as contas estão pagas e que há uma reserva.

«IMAGEM»

[pausa 10]

Vá para o trabalho com calma. Faça o que sabe fazer. Receba o que é seu.

[pausa 8]

À noite, volte para casa e sinta o alívio de quem sabe que o dia seguinte também está coberto.

Repita três vezes: {«FRASE»}

[pausa 12]

Deite-se. Hoje, no pensamento, foi um dia comum e bom. Amanhã começa a copiar este.

[pausa 10]""", intencoes=[
        I("O Dia da Fartura: Ensaiar um Dia Tranquilo", "Prosperidade", "um dia comum com a vida financeira em ordem",
          "Meus dias são tranquilos e o meu dinheiro está em ordem.",
          "Veja o café, a luz na janela e o celular mostrando contas pagas."),
    ]),
    dict(id="pros_vela_porta", tecnica="A vela dourada da entrada: a luz na porta da casa", fonte=F_POP, nucleo="""
Uma vela acesa perto da porta é um gesto antigo de acolhida: a casa chama o que é bom e espera o que é bom.

Hoje a vela é para «ALVO».

[pausa 4]

Imagine uma vela dourada, grossa, sobre um pires branco, perto da porta de entrada.

[pausa 8]

Acenda o pavio com cuidado. A chama nasce pequena e depois se firma.

«IMAGEM»

[pausa 10]

Observe a chama sem pestanejar por alguns instantes. Ela é calma e alta, sem tremer.

[pausa 8]

Quem entra por aquela porta sente o calor da casa e a vontade de ficar.

Repita três vezes: {«FRASE»}

[pausa 12]

Deixe a vela queimando em segurança. A luz é um convite que fica acesa.

[pausa 10]""", intencoes=[
        I("A Vela Dourada da Entrada: A Casa que Acolhe a Fartura", "Prosperidade", "uma casa acolhedora que atrai o bem",
          "Esta luz chama o bem e a fartura para dentro da minha casa.",
          "Veja a chama dourada, firme e quieta, ao lado da porta."),
    ]),
    dict(id="pros_semente", tecnica="Semente do negócio: plantar e esperar a estação", fonte=F_FOLC, nucleo="""
Todo negócio começa como uma semente: uma ideia pequena, quase invisível. O trabalho é plantar, regar e esperar a estação certa.

A semente de hoje é para «ALVO».

[pausa 4]

Imagine um pacotinho de sementes numa mesa de madeira. Abra-o e deixe algumas caírem na palma da mão.

[pausa 8]

Cada semente é uma ideia sua. Escolha uma delas para plantar hoje.

«IMAGEM»

[pausa 10]

Plante-a em uma terra boa, escura e úmida. Cubra e dê uma palmadinha de leve.

[pausa 8]

Agora imagine as estações passando: a primavera traz o broto, o verão a folhagem, o outono o fruto.

Repita três vezes: {«FRASE»}

[pausa 12]

Você não precisa ver a planta para saber que ela está crescendo. Confie na terra e no tempo.

[pausa 10]""", intencoes=[
        I("Semente do Negócio: Plantar e Esperar a Estação", "Prosperidade", "uma ideia de negócio que começa a ser plantada",
          "Eu planto com cuidado e espero com confiança.",
          "Veja o broto verde furando a terra escura, bem devagar."),
    ]),
]
