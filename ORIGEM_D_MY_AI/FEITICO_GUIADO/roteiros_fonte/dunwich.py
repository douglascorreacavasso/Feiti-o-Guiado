# -*- coding: utf-8 -*-
"""Rituais do livro "A Magia das Velas" (Gerina Dunwich), lidos pelo Claude em 07/12/2026 a pedido do doug (varredura dos livros do disco).
Cada técnica segue a ORDEM do livro (materiais, passos, palavra dita) e foi reescrita com texto próprio, como visualização guiada.
A "garrafa de vingança" do livro (que fere a vítima) NÃO entrou: só a versão que devolve o feitiço e corta o vínculo. Nenhum trecho copiado.
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

F_DUN = "Gerina Dunwich, A Magia das Velas (magia com velas, feitiços de cordão, garrafa e bênção da casa); forma guiada escrita por Claude"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    dict(id="dun_cordao", tecnica="Cordão vermelho de quatro nós e a bolsa da noite de São João (Dunwich)", fonte=F_DUN, nucleo="""
O livro de Gerina Dunwich descreve um feitiço do cordão vermelho: quatro nós, cada um com um pedido, e uma bolsa costurada com as cinzas.

Hoje o cordão é para «ALVO».

[pausa 4]

Primeiro passo: imagine um cordão vermelho de uns trinta centímetros, macio, nas suas mãos.

[pausa 6]

Segundo passo: dê quatro nós, dizendo a cada um o seu pedido. Um nó para a sorte.

[pausa 5]

Dois nós para a riqueza.

[pausa 5]

Três nós para o amor.

[pausa 5]

Quatro nós para a saúde.

«IMAGEM»

[pausa 8]

Terceiro passo: na véspera do dia de São João, à meia-noite, queime o cordão num recipiente seguro. Guarde as cinzas.

[pausa 6]

Quarto passo: coloque as cinzas numa bolsa vermelha, junto com um galhinho de arruda, um pedaço de pão, três sementes de cominho e uma pitada de sal marinho.

[pausa 6]

Quinto passo: costure a bolsa com linha vermelha e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Sexto passo: enterre a bolsa num vaso de flor, e ponha o vaso numa janela voltada para o leste, onde nasce o sol.

[pausa 10]""", intencoes=[
        I("Cordão Vermelho: Quatro Nós, Sorte e Riqueza", "Prosperidade", "sorte, riqueza, amor e saúde juntos",
          "Costuro esta bolsa de sorte e riqueza com linha vermelha de amor e saúde, para manter longe a desgraça.",
          "Veja os quatro nós no cordão vermelho e a bolsa costurada com linha vermelha."),
    ]),
    dict(id="dun_velas_sorte", tecnica="Velas de sorte e dinheiro: verde, de louro e vermelha (tradições do livro de Dunwich)", fonte=F_DUN, nucleo="""
O livro reúne pequenas tradições com velas para atrair sorte e dinheiro. Cada uma tem a sua hora e a sua cor.

Hoje a vela é para «ALVO».

[pausa 4]

Primeiro passo: escolha a vela do seu caminho.

[pausa 5]

Imagine a vela e o lugar onde ela vai arder: uma mesa limpa, sem vento, com um pires.

«IMAGEM»

[pausa 8]

Segundo passo: acenda o pavio com um fósforo, nunca com a fogueira, diz a tradição.

[pausa 6]

Terceiro passo: olhe a chama e diga a frase, devagar.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: deixe a vela queimar até o fim, em segurança. Quando acabar, agradeça.

[pausa 10]""", intencoes=[
        I("Vela Verde da Lua Cheia: Atrair Dinheiro", "Prosperidade", "atrair dinheiro numa noite de lua cheia",
          "Que o dinheiro venha até mim como a lua cheia vem ao céu.",
          "Veja uma vela verde acesa sob a lua cheia, e a chama calma e alta."),
        I("Vela de Louro: Sorte para a Casa e Ouro para o Bolso", "Prosperidade", "sorte para a casa e ouro para o bolso",
          "Que haja sorte na minha casa e ouro no meu bolso.",
          "Sinta o cheiro de louro da vela queimando inteira, até o fim."),
        I("Vela Vermelha de Yule: Prosperidade para o Ano Todo", "Prosperidade", "um ano seguinte de prosperidade",
          "Que o ano que vem seja de luz, de fartura e de prosperidade.",
          "Veja a vela vermelha acesa na noite mais longa do ano, com a chama quente e firme."),
    ]),
    dict(id="dun_garrafa_protecao", tecnica="Garrafa mágica de proteção: agulhas, alfinetes, ervas e cera branca (Dunwich)", fonte=F_DUN, nucleo="""
Entre os feitiços com garrafa do livro, há um de proteção: uma garrafinha de vidro com coisas pontudas e ervas, lacrada com cera branca, para destruir negatividade e afastar o dano.

Hoje a garrafa é para «ALVO».

[pausa 4]

Primeiro passo: imagine uma garrafinha de vidro limpa.

[pausa 6]

Segundo passo: coloque dentro, uma a uma, as coisas pontudas: agulhas, alfinetes, pregos, pedrinhas quebradas e pedaços de vidro colorido.

[pausa 6]

Terceiro passo: acrescente as ervas, o alecrim, o manjericão e o louro.

«IMAGEM»

[pausa 8]

Quarto passo: feche bem com a rolha e lacre a tampa com cera derretida de uma vela branca.

[pausa 6]

Quinto passo: segure a vela com as duas mãos e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Sexto passo: esconda a garrafa num armário, ou enterre-a no canto mais afastado do terreno, quando a lua estiver minguante.

[pausa 10]""", intencoes=[
        I("Garrafa de Proteção: Pontas, Ervas e Cera Branca", "Proteção", "a proteção contra inimigos e o fim da negatividade",
          "Garrafa mágica de ervas, acaba com o mal e afasta os danos, e protege-me de todos os inimigos.",
          "Veja as agulhas brilhando dentro do vidro e a cera branca fechando a tampa."),
    ]),
    dict(id="dun_garrafa_espelho", tecnica="Garrafa espelho: devolver o feitiço a quem o lançou, sem ferir ninguém (inspirada no livro de Dunwich)", fonte=F_DUN, nucleo="""
O livro descreve uma garrafa para romper o poder de um feitiço maléfico e fazer com que ele volte para quem o enviou. A versão do livro quer ferir. Esta não: ela só devolve, só corta, e depois fecha.

Hoje o foco é «ALVO».

[pausa 4]

Primeiro passo: imagine uma garrafa de vidro escuro, e um espelho pequeno quebrado, com os cacos de dentro voltados para fora.

[pausa 6]

Segundo passo: coloque na garrafa os cacos do espelho, alguns pregos velhos e sementes pretas.

[pausa 6]

Terceiro passo: escreva, num papel, não o nome de uma pessoa, mas a palavra do que veio contra você. Dobre o papel e ponha na garrafa.

«IMAGEM»

[pausa 8]

Quarto passo: feche a garrafa e sacuda treze vezes, contando.

[pausa 8]

Quinto passo: lacre a tampa com cera preta e ponha a garrafa no centro de um pentagrama desenhado no chão, com cinco velas pretas nas pontas. Segure um punhal imaginário sobre a garrafa e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Sexto passo: aponte a ponta do punhal para a garrafa e veja o que veio contra você voltando para a origem, sem ferir ninguém, e se desfazendo em nada. Depois, leve a garrafa para longe e enterre-a. Fim.

[pausa 10]""", intencoes=[
        I("Garrafa Espelho: Devolver sem Ferir", "Ataques", "devolver ao que veio contra você, sem ferir ninguém",
          "O que veio contra mim volta para a origem e se desfaz, e a minha liberdade permanece.",
          "Veja os cacos do espelho refletindo a luz das cinco velas e a garrafa selada, quieta."),
    ]),
    dict(id="dun_casa", tecnica="Ritual de bênção da casa: velas, espada, incenso de rosas e sal (Dunwich)", fonte=F_DUN, nucleo="""
Um dos rituais mais completos do livro é o da bênção da casa, feito uma hora antes da meia-noite. Há uma ordem a seguir, do silêncio ao último cômodo.

Hoje o ritual é para «ALVO».

[pausa 4]

Primeiro passo: uma hora antes da meia-noite, acenda uma vela branca votiva em cada janela. Apague as luzes, desligue os telefones. A casa fica quieta.

[pausa 6]

Segundo passo: arme um altar no centro da casa. Sobre ele, uma espada de prata, um incensário de rosas, duas velas brancas, um pratinho de sal e um cálice de vinho branco.

[pausa 6]

Terceiro passo: trace um círculo de proteção em volta do altar e acenda as velas e o incenso.

[pausa 6]

Quarto passo: consagre os instrumentos com uma pitada de sal e umas gotas de vinho.

«IMAGEM»

[pausa 8]

Quinto passo: à meia-noite, com a espada na mão direita e o incensário na esquerda, diga a oração de bênção.

Repita três vezes: {«FRASE»}

[pausa 10]

Sexto passo: com a espada apontada, gire devagar no sentido horário, três voltas, imaginando um raio branco que ilumina o cômodo. Passe para o próximo cômodo e repita, até a casa inteira.

[pausa 10]

Sétimo passo: do lado de fora, diante da porta da frente, aponte a espada e veja a casa toda coberta por uma luz branca e protetora.

[pausa 10]""", intencoes=[
        I("Bênção da Casa à Meia-Noite: Cômodo por Cômodo", "Proteção", "uma casa limpa, protegida e abençoada",
          "Que esta casa fique cheia de amor e paz, que a sorte e a fortuna nunca tenham fim, e que ela seja guardada e abençoada.",
          "Veja um raio branco saindo da ponta da espada e clareando cada canto."),
    ]),
]
