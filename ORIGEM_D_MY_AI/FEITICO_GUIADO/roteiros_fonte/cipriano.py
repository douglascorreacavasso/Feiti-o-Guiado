# -*- coding: utf-8 -*-
"""Rituais tirados do livro "São Cipriano, O Legítimo Capa Preta" (compilação de magia popular lusófona), lidos pelo Claude em 07/12/2026
a pedido do doug ("faça uma varredura mais profunda na leitura... tem até São Cipriano lá"). Cada técnica segue a ORDEM do livro (materiais,
passos, palavra dita) e foi reescrita com texto próprio, como visualização guiada: nada de sacrifício de animal, nada de ferir ninguém, nada de
pacto; as partes de "ataque" do livro entram só como defesa, devolução e corte. Nenhum trecho do livro é copiado.
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

F_CIP = "São Cipriano, O Legítimo Capa Preta (compilação de magia popular); forma guiada escrita por Claude"
F_CIP_HORAS = "São Cipriano, O Legítimo Capa Preta, 'Orações das horas abertas'; versão em texto próprio escrita por Claude"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    # ===================================================== PROSPERIDADE
    dict(id="cip_trevo", tecnica="Trevo de quatro folhas lavado em três águas (fortuna), do livro de São Cipriano", fonte=F_CIP, nucleo="""
No livro de São Cipriano, o trevo de quatro folhas é a planta da fortuna. A receita tem uma ordem, e a ordem faz parte do ritual.

Hoje vamos fazer na imaginação, para «ALVO».

[pausa 4]

Primeiro passo: escolha o trevo. Imagine um trevo de quatro folhas, verdinho e firme, na palma da sua mão.

[pausa 6]

Segundo passo: lave-o em três águas. A primeira é a água do mar, que traz a força grande. Veja o trevo mergulhando nas ondas.

[pausa 6]

A segunda é a água da cachoeira, que traz o movimento. Veja a água caindo sobre ele.

[pausa 6]

A terceira é a água da chuva, que traz o recomeço. Sinta as gotas leves.

«IMAGEM»

[pausa 8]

Terceiro passo: leve o trevo até uma pedreira, onde a pedra é antiga e firme, e diga as palavras do ritual.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: guarde o trevo na carteira. Quem trabalha com fortuna aprende a não contar para todo mundo: guarde só com gente de confiança.

[pausa 10]""", intencoes=[
        I("Três Águas e o Trevo: Achar a Fortuna", "Prosperidade", "achar a sua fortuna com trabalho e atenção",
          "Que, com este trevo, eu encontre a minha fortuna, pelas águas do mar, da cachoeira e da chuva.",
          "Veja o trevo molhado brilhando contra a pedra clara."),
    ]),
    dict(id="cip_azevinho", tecnica="Ramo de azevinho na loja: a saudação da manhã (São Cipriano)", fonte=F_CIP, nucleo="""
O livro de São Cipriano diz que o azevinho, cortado e abençoado, traz sorte nos negócios. E dá um hábito simples: saudar o ramo todas as manhãs, ao abrir a loja.

Hoje o ritual é para «ALVO».

[pausa 4]

Primeiro passo: imagine a noite, uma folhagem escura à meia-noite, e você cortando um ramo pequeno de azevinho com uma faca limpa.

[pausa 8]

Segundo passo: abençoe o ramo, cada um do seu jeito, com a mão aberta sobre ele.

[pausa 6]

Terceiro passo: leve-o até o mar e passe-o por sete ondas, uma de cada vez. Conte: uma... duas... três... quatro... cinco... seis... sete.

«IMAGEM»

[pausa 10]

Quarto passo: pendure o ramo na entrada do seu negócio. Todas as manhãs, ao chegar, cumprimente-o em voz baixa.

Repita três vezes: {«FRASE»}

[pausa 10]

Veja a porta abrindo e a manhã entrando pela loja, calma e clara.

[pausa 10]""", intencoes=[
        I("O Ramo da Loja: Saudar o Azevinho", "Prosperidade", "a sorte no seu negócio, cada manhã",
          "Deus te salve, ramo bendito, e dá sorte e fartura à minha loja.",
          "Veja o ramo verde pendurado ao lado da porta, brilhando com a luz da manhã."),
    ]),
    dict(id="cip_azeviche", tecnica="Figa de azeviche no mar: ir e voltar com fartura (São Cipriano)", fonte=F_CIP, nucleo="""
O livro de São Cipriano ensina um talismã de azeviche, a pedra preta e lisa, para quem sai de casa em busca de trabalho ou de fortuna e quer voltar bem.

O pedido de hoje é «ALVO».

[pausa 4]

Primeiro passo: imagine uma figa de azeviche, pequena, polida, preta como a noite.

[pausa 6]

Segundo passo: leve-a ao mar, presa numa fita. Passe a figa pela espuma das ondas três vezes.

[pausa 6]

Terceiro passo: enquanto passa, diga baixinho a oração que você tem no coração e acenda uma vela pequena à sua santa de devoção.

«IMAGEM»

[pausa 10]

O livro avisa: quem usa o talismã tem de cuidar para não se cegar pela ambição, nem se deixar levar pela cobiça. A fortuna que vale é a que você aguenta carregar.

Repita três vezes: {«FRASE»}

[pausa 10]

Pendure a figa no pescoço. Ela vai com você e volta com você.

[pausa 10]""", intencoes=[
        I("Figa de Azeviche: Ir e Voltar com Fartura", "Prosperidade", "sair em busca de trabalho e voltar com fartura, sem cobiça",
          "Que eu vá com coragem e volte com fartura, sem cobiça e em paz.",
          "Veja a figa preta brilhando na espuma e a vela pequena acesa na areia."),
    ]),

    # ===================================================== PROTEÇÃO E LIMPEZA
    dict(id="cip_chave", tecnica="Chave de aço na água de arruda: proteger a casa (os sete prodígios, São Cipriano)", fonte=F_CIP, nucleo="""
Na história do livro, o lavrador Siderol aprende sete feitiços. O primeiro é para proteger a casa contra inimigos ocultos, com uma chave de aço.

Hoje a chave é para «ALVO».

[pausa 4]

Primeiro passo: imagine uma chave de aço pequena, limpa, sem ferrugem, dentro de uma vasilha de água com arruda e espada-de-são-jorge.

[pausa 8]

Segundo passo: faça a invocação, devagar, com a mão sobre a água.

«IMAGEM»

Repita três vezes: {«FRASE»}

[pausa 10]

Terceiro passo: pelas quatro forças, a água, o fogo, a terra e o ar, veja a chave ficando firme. Onde ela fechar, nada de mau abre.

[pausa 8]

Quarto passo: leve a chave para a sua porta. Quem a carrega fica protegido: da inveja, da maldade e do que vem de longe.

[pausa 10]""", intencoes=[
        I("Chave de Aço: Fechar a Casa ao que Vem às Escondidas", "Proteção", "a proteção da casa contra o que vem às escondidas",
          "O que esta chave fechar nada de mau abre, e quem a carregar estará protegido.",
          "Veja a chave afundando na água verde e saindo brilhando, como nova."),
    ]),
    dict(id="cip_mar", tecnica="Água do mar nos cantos da casa: afastar mazelas (os sete prodígios, São Cipriano)", fonte=F_CIP, nucleo="""
O segundo prodígio do livro é a água do mar, que lava os cantos da casa. A ordem do caminho importa: da cozinha para a porta da frente.

Hoje a água é para «ALVO».

[pausa 4]

Primeiro passo: imagine uma garrafa branca, bem limpa, cheia de água do mar, trazida da praia. Sinta o cheiro de sal.

[pausa 6]

Segundo passo: entre em casa pela porta da cozinha e comece daí.

«IMAGEM»

[pausa 8]

Terceiro passo: ande pela casa, jogando um pouco de água em cada canto, de cada quarto e de cada sala, até chegar à porta da frente.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: na porta da frente, abra um pouco e deixe sair o que ficou solto. Respire fundo. A casa está leve.

[pausa 10]""", intencoes=[
        I("Água do Mar nos Cantos: Lavar a Casa", "Limpeza energética", "tirar da casa tudo o que não é limpo e bom",
          "Assim como a água apaga o fogo, e o mar é sagrado, eu afasto daqui tudo o que não seja limpo e bom.",
          "Veja os respingos brilhando nos cantos e a casa clareando, cômodo por cômodo."),
    ]),
    dict(id="cip_lenho", tecnica="Lenho de Cipriano: a cruzinha atrás da porta (os sete prodígios)", fonte=F_CIP, nucleo="""
O sexto prodígio do livro é uma cruz pequena, feita com arruda, que fica atrás da porta e guarda a casa dos feitiços.

Hoje a cruz é para «ALVO».

[pausa 4]

Primeiro passo: imagine uma cruzinha feita com dois ramos de arruda, amarrados no meio com um fio vermelho.

[pausa 8]

Segundo passo: no braço comprido, prenda um maço de ramos de cipreste.

[pausa 6]

Terceiro passo: no braço transversal, prenda um cravo vermelho.

«IMAGEM»

[pausa 8]

Quarto passo: pendure a cruz atrás da porta de entrada, no lado de dentro, e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Veja a cruz ali, quieta. Ela trabalha sem fazer barulho.

[pausa 10]""", intencoes=[
        I("Lenho de Cipriano: A Cruz de Arruda Atrás da Porta", "Proteção", "a proteção da casa contra feitiços e más intenções",
          "Esta cruz guarda a minha porta, e nada de mal passa por ela.",
          "Veja a cruzinha verde, o cravo vermelho e o fio vermelho pendurados atrás da porta."),
    ]),
    dict(id="cip_morada", tecnica="Fechar a morada: a chave benzida e a porta fechada (São Cipriano)", fonte=F_CIP, nucleo="""
No livro de São Cipriano há uma bênção para fechar a "morada": a porta por onde entra o que perturba. Hoje a morada é o seu corpo e a sua casa interior.

O foco é «ALVO».

[pausa 4]

Primeiro passo: tome uma chave pequena, de aço, nas duas mãos.

[pausa 6]

Segundo passo: faça sobre ela a bênção, com a água que for sagrada para você, em forma de cruz.

[pausa 6]

Terceiro passo: ponha a chave diante do peito, como quem fecha uma porta. Imagine uma porta grande, no centro do peito.

«IMAGEM»

[pausa 8]

Quarto passo: gire a chave e ouça o estalo da fechadura. Diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: escreva num papel o que quer afastar, queime-o num pires, e veja a fumaça subindo como a de uma chaminé.

[pausa 10]""", intencoes=[
        I("Fechar a Morada: A Porta do Peito", "Proteção", "fechar a porta do seu peito ao que quer perturbar você",
          "Esta porta está fechada ao que me perturba, e a minha paz mora aqui.",
          "Veja a porta de madeira escura no peito, fechando com um estalo firme."),
    ]),
    dict(id="cip_sete_defesas", tecnica="As sete defesas: alho, água, luz, fogo, terra, maçã e chave (reza do gato preto, São Cipriano)", fonte=F_CIP, nucleo="""
O livro conta que os ciganos têm uma reza em que a pessoa se vê com sete vidas e sete defesas. Aqui ela vira um ritual de proteção, sem nenhum animal: só as sete defesas.

O foco é «ALVO».

[pausa 4]

Vamos na ordem do livro. Primeira defesa: o alho. Veja um dente branco na sua mão, que afasta o que azeda.

[pausa 5]

Segunda: a água. Ela lava e leva.

[pausa 5]

Terceira: a luz. Ela mostra o que é.

[pausa 5]

Quarta: o fogo. Ele queima o que não serve.

[pausa 5]

Quinta: a terra. Ela segura e sustenta.

[pausa 5]

Sexta: a maçã. Ela alimenta e adoça.

[pausa 5]

Sétima: a chave de Salomão. Ela fecha o que deve ficar fechado.

«IMAGEM»

[pausa 8]

Agora junte as sete defesas ao seu redor, em roda, e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]""", intencoes=[
        I("Sete Defesas: A Roda de Proteção", "Proteção", "uma roda de sete defesas em volta de você",
          "Tenho sete defesas: o alho, a água, a luz, o fogo, a terra, a maçã e a chave, e nada me ataca.",
          "Veja as sete defesas em roda, cada uma com a sua cor, e você no centro."),
    ]),
    dict(id="cip_olho_mau", tecnica="Os amuletos do bolso contra o mau-olhado (São Cipriano)", fonte=F_CIP, nucleo="""
O apêndice do livro lista pequenos truques de defesa contra o mau-olhado: um trevo, um broto de alecrim, um ramo de salva, um tablete de cânfora no bolso e uma moedinha velha, furada no meio.

Hoje a defesa é para «ALVO».

[pausa 4]

Vamos arrumar o bolso, na ordem. Primeiro, o trevo ou o alecrim, um verde que vive.

[pausa 6]

Segundo, a cânfora, de cheiro forte e limpo.

[pausa 6]

Terceiro, a moedinha furada: o furo deixa passar o mau-olhado, que não encontra onde se agarrar.

«IMAGEM»

[pausa 8]

Pegue as três coisas na mão. Sinta o peso. Sinta o cheiro.

Repita três vezes: {«FRASE»}

[pausa 10]

Guarde no bolso. Pronto. Você sai de casa com a sua proteção pequena e discreta.

[pausa 10]""", intencoes=[
        I("Amuletos do Bolso: Defender-se do Mau-Olhado", "Proteção", "a defesa do dia a dia contra o mau-olhado e a inveja",
          "O olho que me olha com inveja não encontra onde pegar em mim.",
          "Veja a moedinha furada brilhando e a luz do dia passando pelo furo."),
    ]),
    dict(id="cip_guardar", tecnica="Guardar o que é seu: nada de você na mão de estranhos (São Cipriano)", fonte=F_CIP, nucleo="""
O livro de São Cipriano avisa que as nossas coisas ficam impregnadas de nós, e por isso não se deve entregar a estranhos as unhas, os cabelos, os restos de roupa ou de comida. É um conselho de privacidade, e funciona bem como ritual.

O foco de hoje é «ALVO».

[pausa 4]

Primeiro passo: imagine uma caixinha com tampa. Dentro, só coisas suas, de uso e de carinho.

[pausa 8]

Segundo passo: perceba o que de você anda por aí, na mão de gente que você não conhece bem. Uma foto? Uma peça de roupa? Uma senha?

«IMAGEM»

[pausa 8]

Terceiro passo: decida, hoje, uma coisa para recolher ou para não entregar mais.

Repita três vezes: {«FRASE»}

[pausa 10]

Feche a tampa da caixinha. O que é seu volta a ser seu.

[pausa 10]""", intencoes=[
        I("Guardar o que É Seu: A Caixinha de Privacidade", "Proteção", "guardar a sua privacidade e o que é seu",
          "O que é meu fica comigo e eu escolho a quem dou.",
          "Veja a caixinha fechando e uma luz suave em volta dela."),
    ]),
    dict(id="cip_boneco", tecnica="Desfazer o boneco: tirar os alfinetes (defesa contra feitiço, São Cipriano)", fonte=F_CIP, nucleo="""
O livro descreve, entre as pragas mais comuns, o boneco furado com alfinetes. A parte útil para quem se defende é a inversa: desfazer o boneco e tirar os alfinetes.

Hoje o ritual é para «ALVO».

[pausa 4]

Primeiro passo: imagine um boneco de pano, simples, deitado sobre uma mesa branca, com alfinetes espetados.

[pausa 8]

Segundo passo: com uma pinça de prata, tire os alfinetes, um por um. Conte: um... dois... três... até o último.

«IMAGEM»

[pausa 10]

Terceiro passo: cada alfinete que sai, a dor sai junto, como uma agulha de luz que se apaga.

[pausa 8]

Quarto passo: quando o boneco ficar limpo, desmanche as costuras devagar e solte o pano sobre a água corrente. Ele vai embora.

Repita três vezes: {«FRASE»}

[pausa 10]

Nada mais prende você. O que foi lançado volta, sem fazer mal a ninguém, para quem lançou, e fica lá.

[pausa 10]""", intencoes=[
        I("Desfazer o Boneco: Tirar os Alfinetes", "Desamarrar", "desfazer o que foi lançado contra você",
          "Tudo o que foi espetado em mim se solta, e eu estou livre.",
          "Veja os alfinetes saindo um por um, brilhando, e o pano ficando liso."),
    ]),
    dict(id="cip_ervas_santas", tecnica="Sete galhos, sete pregos, sete agulhas: quebrar o encanto na terra (São Cipriano)", fonte=F_CIP, nucleo="""
O sétimo prodígio do livro é uma receita de sete: sete galhos de erva-de-santa-maria, sete pregos velhos, sete lascas de carvalho, sete limalhas de ferro e sete agulhas, tudo enterrado no mato, para quebrar o encanto de todas as maldades.

Hoje o enterro é para «ALVO».

[pausa 4]

Vamos na ordem do livro. Primeiro, os sete galhos de erva verde, cheirosa.

[pausa 5]

Segundo, os sete pregos velhos, enferrujados.

[pausa 5]

Terceiro, as sete lascas de carvalho, a madeira forte.

[pausa 5]

Quarto, as sete limalhas de ferro, o pó escuro.

[pausa 5]

Quinto, as sete agulhas, finas e brilhantes.

«IMAGEM»

[pausa 8]

Faça, na imaginação, um buraco fundo em terra de mato. Coloque tudo lá, na ordem. Cubra com terra.

Repita três vezes: {«FRASE»}

[pausa 10]

Pise de leve em cima. Saia sem olhar para trás.

[pausa 10]""", intencoes=[
        I("Sete e Sete: Enterrar o Encanto", "Banimento", "quebrar o encanto de qualquer maldade lançada contra você",
          "Quebro o encanto de toda maldade, e a terra o guarda.",
          "Veja a terra escura se fechando sobre o que foi enterrado, e uma folha nova brotando."),
    ]),

    # ===================================================== AS QUATRO HORAS ABERTAS (rezas da antiguidade)
    dict(id="cip_horas", tecnica="Orações das horas abertas: meio-dia, três da tarde, seis da tarde e meia-noite (São Cipriano)", fonte=F_CIP_HORAS, nucleo="""
O livro de São Cipriano diz que, antes de qualquer trabalho de magia, a pessoa deve fazer uma oração das horas abertas: ela abre os caminhos e fecha o corpo às más influências. São quatro, uma para cada hora, e o livro pede que cada pessoa aprenda a sua, pessoalmente.

Esta é a hora de «ALVO».

[pausa 4]

Sente-se com a coluna reta e as mãos abertas sobre as pernas. Feche os olhos.

[pausa 6]

«IMAGEM»

[pausa 8]

Diga com voz baixa, no seu tempo, a oração desta hora.

Repita três vezes: {«FRASE»}

[pausa 12]

Fique em silêncio com as mãos abertas. A hora está aberta.

[pausa 10]""", intencoes=[
        I("Hora Aberta do Meio-Dia: Alegria e Palavra Boa", "Conexão espiritual", "a alegria da alma e a palavra boa nos lábios",
          "Traz alegria à minha alma e põe nos meus lábios palavras de amor.",
          "Veja o sol a pino, claro, e uma luz dourada pousando nos seus lábios.",
          saida="""[pausa 8]

A hora está aberta. Leve a palavra boa com você durante a tarde.

Respire fundo e abra os olhos quando quiser."""),
        I("Hora Aberta das Três: A Santíssima Companhia", "Proteção", "proteção, honra e virtude em toda a vida",
          "Que o bem me acompanhe, me guarde do mal e me dê proteção, honra e virtude.",
          "Veja três luzes se juntando sobre a sua cabeça, uma só.",
          saida="""[pausa 8]

A hora está aberta. Você tem companhia, e a proteção vai com você.

Respire fundo e abra os olhos quando quiser."""),
        I("Hora Aberta das Seis: A Grande Vibração", "Conexão espiritual", "mostrar-me o caminho da verdade ao fim do dia",
          "Mostra-me o caminho da verdade, ajuda-me a ser bom e protege-me nas aflições da rotina.",
          "Veja o fim do dia: os pássaros voltando aos ninhos, os campos em silêncio e as luzes das casas.",
          saida="""[pausa 8]

A hora está aberta. O dia termina, e o caminho fica claro.

Respire fundo e abra os olhos quando quiser."""),
        I("Hora Aberta da Meia-Noite: Livrar-se das Visões", "Proteção", "um sono sem visões aterradoras e com a guarda do seu anjo",
          "Anjo da minha guarda, livra-me das visões do mal, e eu me deito em paz e me levanto em paz.",
          "Veja uma luz pequena e quente ao lado da cama, como uma vela que não apaga.",
          saida="""[pausa 10]

Com paz eu me deito. Com paz eu me levanto.

Deixe a luz ficar ao lado da cama. Pode adormecer quando quiser."""),
    ]),
]
