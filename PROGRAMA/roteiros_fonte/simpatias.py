# -*- coding: utf-8 -*-
"""Simpatias de prosperidade, trabalho e proteção da compilação "Poderosos rituais de magia negra" (que reúne o Manual de Magias, Feitiços e
Simpatias de Luiz Henrique de Castro e trechos de A Magia das Velas, de Gerina Dunwich), lidas pelo Claude em 07/12/2026 a pedido do doug
(varredura dos livros do disco D). Cada técnica segue a ORDEM do livro (materiais, passos, palavra dita) e foi reescrita com texto próprio,
como visualização guiada. Ficaram de fora, de propósito, os rituais de dominação, amarração forçada, pacto e renúncia com sangue da mesma
compilação: eles mandam na vontade ou ferem a pessoa, e a conferência do programa bloqueia isso. Nenhum trecho copiado.
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

F_SIM = "Compilação de simpatias 'Poderosos rituais de magia negra' (reúne o Manual de Magias, Feitiços e Simpatias, de Luiz Henrique de Castro); forma guiada escrita por Claude"
F_SIM_DUN = "Compilação de simpatias 'Poderosos rituais de magia negra' (trechos de A Magia das Velas, de Gerina Dunwich); forma guiada escrita por Claude"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    dict(id="sim_meias", tecnica="Vela amarela ao anjo e as meias novas (simpatia do emprego)", fonte=F_SIM, nucleo="""
Esta simpatia popular é para quem vai sair em busca de emprego. Ela tem uma ordem de passos, e cada passo prepara o seguinte.

Hoje o pedido é «ALVO».

[pausa 4]

Primeiro passo: um dia antes de sair, às seis da tarde em ponto, acenda uma vela amarela para o seu anjo da guarda e peça ajuda com fé.

[pausa 6]

Segundo passo: ao pé da vela, ponha um par de meias novas, que nunca foram usadas. Deixe a vela queimar até o fim.

«IMAGEM»

[pausa 8]

Terceiro passo: à noite, ao ir dormir, vista as meias pelo avesso.

[pausa 6]

Quarto passo: no dia seguinte, ao sair, vista o par do jeito certo e acredite na sua empreitada.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: vá. O que você preparou vai com você.

[pausa 10]""", intencoes=[
        I("Meias Novas e Vela Amarela: O Emprego que Você Quer", "Prosperidade", "o emprego com que você sonha",
          "Anjo da minha guarda, abre-me o caminho para o trabalho que eu sonho.",
          "Veja a vela amarela acesa e as meias novas ao pé dela, dobradas."),
    ]),
    dict(id="sim_mesa", tecnica="Domingo de arroz e dendê: a mesa de fartura", fonte=F_SIM, nucleo="""
Uma simpatia popular de fartura pede só duas coisas: uma refeição preparada com carinho e a mente firme.

Hoje o foco é «ALVO».

[pausa 4]

Primeiro passo: num domingo, faça uma receita com arroz e azeite de dendê.

[pausa 6]

Segundo passo: sirva em sua mesa a todas as pessoas que estiverem na casa.

«IMAGEM»

[pausa 8]

Terceiro passo: coma com o pensamento firme em ter sempre muita fartura. Não deixe restos: o que foi servido é recebido.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: agradeça a comida e a companhia. A fartura começa em reconhecer a mesa que você já tem.

[pausa 10]""", intencoes=[
        I("Domingo de Arroz e Dendê: A Mesa de Fartura", "Prosperidade", "uma mesa sempre farta",
          "Que a minha mesa seja sempre farta, e que sobre para repartir.",
          "Veja a mesa posta, o arroz fumegante e as pessoas servidas, sem restos."),
    ]),
    dict(id="sim_loja", tecnica="Altarzinho e doce para abrir uma loja", fonte=F_SIM, nucleo="""
Uma simpatia popular pede um pequeno altar, uma vela branca e um doce para quem vai abrir um negócio.

Hoje o negócio é «ALVO».

[pausa 4]

Primeiro passo: faça um altarzinho num lugar discreto do seu espaço.

[pausa 6]

Segundo passo: acenda uma vela branca e peça ao seu anjo que ajude a dar sorte ao negócio.

«IMAGEM»

[pausa 8]

Terceiro passo: deixe no altar uma paçoca ou um doce de leite.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: no dia seguinte, antes de inaugurar, parta o doce e ponha os pedaços ao redor da entrada de um formigueiro. É uma oferta aos pequenos trabalhadores.

[pausa 10]""", intencoes=[
        I("Doce no Altar: Abrir uma Loja com Sorte", "Prosperidade", "um negócio que abre bem e dura",
          "Que a minha loja abra com sorte, e que muita gente passe por esta porta.",
          "Veja o altarzinho com a vela branca e o doce ao lado."),
    ]),
    dict(id="sim_esmolas", tecnica="Sete portas e sete esmolas: a generosidade que volta (simpatia das sete igrejas)", fonte=F_SIM, nucleo="""
Uma simpatia popular manda visitar sete igrejas numa sexta-feira e deixar uma esmola em cada porta, pensando que o dinheiro volta em dobro. O centro dela é a generosidade.

Hoje a caminhada é para «ALVO».

[pausa 4]

Primeiro passo: numa sexta-feira, comece a sua caminhada. Imagine sete portas de pedra, uma depois da outra.

[pausa 6]

Segundo passo: em cada uma, entre em silêncio e peça luz para você e para os seus caminhos.

«IMAGEM»

[pausa 8]

Terceiro passo: ao sair de cada porta, dê uma esmola para quem estiver ali, mentalizando que este dinheiro volta para você. Quanto mais generosa a doação, diz a tradição, mais você tem a ganhar.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: ao chegar na sétima porta, pare. Respire. O caminho está aberto.

[pausa 10]""", intencoes=[
        I("Sete Portas, Sete Esmolas: A Generosidade que Volta", "Prosperidade", "muita sorte e caminhos iluminados",
          "O que eu dou com alegria volta a mim, e os meus caminhos estão iluminados.",
          "Veja as sete portas e uma moeda sendo entregue em cada uma."),
    ]),
    dict(id="sim_tigela_arroz", tecnica="Tigela de arroz, seis moedas, maçã e louro (simpatia do arroz)", fonte=F_SIM, nucleo="""
Uma simpatia popular de prosperidade monta uma tigela com cinco coisas, e a ordem de montar faz parte do pedido.

Hoje a tigela é para «ALVO».

[pausa 4]

Primeiro passo: imagine uma tigela branca pequena. Despeje nela arroz cru, até a metade.

[pausa 6]

Segundo passo: sobre o arroz, coloque seis moedas antigas.

[pausa 6]

Terceiro passo: no meio, ponha uma maçã. Em volta dela, seis folhas de louro.

«IMAGEM»

[pausa 8]

Quarto passo: deixe a tigela num lugar apropriado da casa. Troque a maçã quando for preciso. A tigela fica no máximo um mês, e depois você pode refazer.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: olhe a tigela uma última vez e agradeça por tudo o que ela representa.

[pausa 10]""", intencoes=[
        I("Tigela do Arroz: Moedas, Maçã e Louro", "Prosperidade", "a prosperidade da sua casa",
          "Que a prosperidade more nesta casa, e que nunca me falte o que preciso.",
          "Veja as moedas brilhando sobre o arroz e a maçã no meio, rodeada de louro."),
    ]),
    dict(id="sim_bolo_branco", tecnica="Bolo branco e coroa de velas no dia de Santa Luzia (prosperidade da casa e do trabalho)", fonte=F_SIM, nucleo="""
No dia 13 de dezembro, dia de Santa Luzia, e antes disso dedicado à deusa solar Lucina, uma simpatia popular pede um bolo claro com uma coroa de velas, para a prosperidade da casa ou do local de trabalho.

Hoje o bolo é para «ALVO».

[pausa 4]

Primeiro passo: faça um bolo branco, de qualquer sabor, mas claro.

[pausa 6]

Segundo passo: faça uma coroa de velas sobre ele.

«IMAGEM»

[pausa 8]

Terceiro passo: acenda as velas e diga o pedido, olhando a luz.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: ao fim da noite, ofereça o bolo à família ou aos colegas. O que se reparte aumenta.

[pausa 10]""", intencoes=[
        I("Bolo Branco e Coroa de Luz: Prosperidade da Casa", "Prosperidade", "a prosperidade da casa e de quem trabalha com você",
          "Que a luz desta coroa abençoe a nossa casa, o nosso trabalho e a nossa mesa.",
          "Veja a coroa de velas acesas sobre o bolo branco, e o rosto das pessoas em volta."),
    ]),
    dict(id="sim_carteira_chave", tecnica="Carteira de trabalho aberta, chave e vela (simpatia para conseguir emprego)", fonte=F_SIM, nucleo="""
Esta simpatia popular tem três objetos: uma vela, a carteira de trabalho aberta e uma chave fina de metal.

Hoje a abertura é para «ALVO».

[pausa 4]

Primeiro passo: acenda uma vela para o seu anjo.

[pausa 6]

Segundo passo: deixe a sua carteira de trabalho aberta diante dela, numa página em branco dos contratos.

[pausa 6]

Terceiro passo: ponha uma chave fina de metal sobre a carteira.

«IMAGEM»

[pausa 8]

Quarto passo: deixe a vela queimar até o fim. A tradição pede a leitura do salmo 143 neste momento, ou uma oração de confiança que for sua.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: quando a vela acabar, feche a carteira com a chave dentro e continue procurando. A chave guarda a porta que vai se abrir.

[pausa 10]""", intencoes=[
        I("Carteira, Chave e Vela: A Porta do Emprego", "Abertura de caminhos", "uma vaga de trabalho que se abre para você",
          "A porta do meu trabalho se abre, e a chave está comigo.",
          "Veja a página em branco da carteira e a chave de metal brilhando à luz da vela."),
    ]),
    dict(id="sim_triangulo_velas", tecnica="Quatro velas em triângulo no jardim: sorte, obstáculos e prosperidade (tradição celta de Cernunnos)", fonte=F_SIM, nucleo="""
Pela tradição celta, 18 de outubro era dia de Cernunnos, o senhor da natureza e dos animais. A simpatia pede quatro velas de cores diferentes, cada uma com a sua frase.

Hoje o pedido é «ALVO».

[pausa 4]

Primeiro passo: vá, na imaginação, a um jardim ou parque onde você esteja sozinho. O ar é fresco.

[pausa 6]

Segundo passo: acenda uma vela verde e diga: eu clamo por mudanças, abre-me os caminhos, traz-me os sinais.

[pausa 6]

Terceiro passo: acenda uma vela marrom e diga: má sorte, caia, obstáculos, caiam.

[pausa 6]

Quarto passo: acenda uma vela laranja e diga: sorte e prosperidade estão agora comigo.

«IMAGEM»

[pausa 8]

Quinto passo: disponha as velas em triângulo, com a laranja na ponta de cima. Agradeça às forças da natureza.

Repita três vezes: {«FRASE»}

[pausa 10]

Sexto passo: vá embora sem olhar para trás. Dizem que a simpatia fica mais forte se, depois, você adotar um animalzinho abandonado.

[pausa 10]""", intencoes=[
        I("Triângulo de Velas: Sorte e Obstáculos que Caem", "Abertura de caminhos", "boa sorte e obstáculos que caem",
          "Eu clamo por mudanças, abre-me os caminhos, traz-me os sinais.",
          "Veja as quatro velas em triângulo, verde, marrom e laranja, cada uma com a sua chama."),
    ]),
    dict(id="sim_saquinho_comercio", tecnica="Saquinho amarelo com citrino e moedas para a casa comercial", fonte=F_SIM, nucleo="""
Uma simpatia popular para negócios pede um saquinho de cetim amarelo com moedas, um citrino e ervas, preparado nos primeiros dias de janeiro, numa lua boa.

Hoje o saquinho é para «ALVO».

[pausa 4]

Primeiro passo: imagine um saquinho de cetim amarelo, aberto.

[pausa 6]

Segundo passo: coloque nele três moedas antigas e três moedas atuais.

[pausa 6]

Terceiro passo: junte um quartzo citrino, um pouco de noz-moscada ralada, raiz de dandá-da-costa ralada e algumas gotas de essência de jasmim.

«IMAGEM»

[pausa 8]

Quarto passo: feche o saquinho com uma fita amarela fina. Acenda uma vela amarela e um incenso de jasmim perto dele.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: quando a vela e o incenso se apagarem, pendure o saquinho no seu estabelecimento e ofereça a prosperidade do negócio ao seu protetor de confiança.

[pausa 10]""", intencoes=[
        I("Saquinho Amarelo da Casa Comercial", "Prosperidade", "a prosperidade do seu negócio",
          "Que o meu negócio prospere, e que os clientes venham e voltem satisfeitos.",
          "Veja o cetim amarelo, as moedas e o citrino reluzindo dentro do saquinho."),
    ]),
    dict(id="sim_sete_encruzilhadas", tecnica="Sete encruzilhadas: água, moeda e pão (abrir os caminhos do dinheiro)", fonte=F_SIM, nucleo="""
Uma simpatia popular para abrir os caminhos do dinheiro manda deixar uma oferta simples em sete encruzilhadas, agradecendo aos antepassados.

Hoje a caminhada é para «ALVO».

[pausa 4]

Primeiro passo: imagine sete encruzilhadas, uma depois da outra, numa estrada de terra.

[pausa 6]

Segundo passo: em cada uma, deixe um copo com água, uma moeda e um pão.

[pausa 6]

Terceiro passo: ao deixar cada oferta, diga a frase de agradecimento.

«IMAGEM»

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: na sétima encruzilhada, deixe também uma rosa vermelha.

[pausa 8]

Quinto passo: volte sem se virar. A estrada está livre.

[pausa 10]""", intencoes=[
        I("Sete Encruzilhadas: Água, Moeda e Pão", "Abertura de caminhos", "abrir os caminhos do dinheiro e acertar as contas com a sua ancestralidade",
          "Estou pagando as minhas dívidas com os meus antepassados, muito obrigado.",
          "Veja o copo de água, a moeda e o pão em cada encruzilhada, e a rosa vermelha na última."),
    ]),
    dict(id="sim_fim_do_mes", tecnica="Simpatia do final do mês: o último dia de trabalho e a moeda enterrada", fonte=F_SIM, nucleo="""
Esta simpatia popular é um hábito: no último dia útil do mês, o trabalho é feito com todo o capricho, e ao final uma moeda é enterrada num vaso.

Hoje o hábito é para «ALVO».

[pausa 4]

Primeiro passo: no último dia de expediente do mês, trabalhe o mais duramente que puder, sem desperdiçar um minuto.

[pausa 6]

Segundo passo: ao fim do dia, escolha uma moeda de qualquer valor.

«IMAGEM»

[pausa 8]

Terceiro passo: enterre a moeda no primeiro vaso de plantas que encontrar.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: veja a planta crescendo e a moeda dentro da terra, quieta, como uma semente.

[pausa 10]""", intencoes=[
        I("Final do Mês: Trabalhar Bem e Plantar a Moeda", "Prosperidade", "fechar o mês com trabalho bem feito e plantar o próximo",
          "Eu fecho este mês com trabalho bem feito e planto o próximo com confiança.",
          "Veja a moeda caindo na terra escura do vaso, e uma folha verde ao lado."),
    ]),
    dict(id="sim_prato_girassol", tecnica="Prato do girassol: citrino, moedas, espigas e vela amarela de sete dias", fonte=F_SIM, nucleo="""
Uma simpatia popular para ganhar dinheiro monta, sobre um prato de vidro, um pequeno altar amarelo, com girassol, moedas, trigo e citrino.

Hoje o prato é para «ALVO».

[pausa 4]

Primeiro passo: imagine um prato de vidro limpo e, no meio, uma flor de girassol grande.

[pausa 6]

Segundo passo: em volta da flor, cinco moedas antigas.

[pausa 6]

Terceiro passo: no miolo do girassol, um cristal de quartzo-citrino. Em volta, cinco espigas de trigo.

«IMAGEM»

[pausa 8]

Quarto passo: acenda um incenso de madeira do lado esquerdo e uma vela amarela de sete dias do lado direito.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: deixe o prato em casa. A luz do girassol cuida do resto.

[pausa 10]""", intencoes=[
        I("Prato do Girassol: Citrino, Moedas e Trigo", "Prosperidade", "ganhar dinheiro com trabalho e atenção",
          "Como o girassol segue o sol, o meu dinheiro segue o meu trabalho.",
          "Veja o girassol amarelo no centro do prato, as moedas em roda e o citrino brilhando no miolo."),
    ]),
    dict(id="sim_fortuna", tecnica="Ritual da Fortuna: três velas e a taça de vinho (festival romano de 5 de abril)", fonte=F_SIM, nucleo="""
Pela tradição romana, 5 de abril era o festival da Boa Sorte, dia de Fortuna, deusa da prosperidade. A simpatia pede três velas, uma taça, frutas e nove palmas.

Hoje o ritual é para «ALVO».

[pausa 4]

Primeiro passo: acenda uma vela amarela, uma vermelha e uma azul, formando um triângulo.

[pausa 6]

Segundo passo: bata palmas nove vezes, contando devagar.

[pausa 6]

Terceiro passo: ponha uma taça cheia de vinho e um prato de frutas da época diante das velas.

«IMAGEM»

[pausa 8]

Quarto passo: diga as palavras da tradição.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: bata palmas outras nove vezes e ponha uma música alegre, de preferência instrumental ou medieval.

[pausa 10]""", intencoes=[
        I("Ritual da Fortuna: Três Velas e a Taça", "Prosperidade", "a prosperidade e a boa sorte do dia da Fortuna",
          "Ave, Fortuna, senhora da prosperidade, verte sobre mim a cornucópia da abundância.",
          "Veja as três velas em triângulo, a taça de vinho e as frutas coloridas."),
    ]),

    # ===================================================== PROTEÇÃO
    dict(id="sim_agua_sal_carvao", tecnica="Copo de água, sal grosso e carvão ao lado da porta (visitas invejosas)", fonte=F_SIM, nucleo="""
Uma simpatia popular de proteção é um pequeno copo ao lado da porta. Ele não pede nada de ninguém: só avisa.

Hoje o copo é para «ALVO».

[pausa 4]

Primeiro passo: ponha um copo com água ao lado da porta principal da casa.

[pausa 6]

Segundo passo: acrescente sal grosso, uma pitada boa.

[pausa 6]

Terceiro passo: ponha também uma pedrinha de carvão, flutuando. Diz a tradição que, se uma visita invejosa chegar, o carvão afunda.

«IMAGEM»

[pausa 8]

Quarto passo: diga a frase, e deixe o copo ali, cuidando dele. Troque a água de tempos em tempos.

Repita três vezes: {«FRASE»}

[pausa 10]""", intencoes=[
        I("Copo da Porta: Sal, Água e Carvão", "Proteção", "perceber e afastar a inveja que chega na sua porta",
          "A minha casa é protegida e só entra o que me faz bem.",
          "Veja o copo transparente junto à porta, com o sal no fundo e o carvão flutuando."),
    ]),
    dict(id="sim_sao_bento", tecnica="Medalha de São Bento: a oração da noite e da manhã", fonte=F_SIM, nucleo="""
Uma simpatia popular de proteção usa a medalha de São Bento, que tem uma cruz e a imagem do santo, com uma oração dita de noite e de manhã.

Hoje a medalha é para «ALVO».

[pausa 4]

Primeiro passo: compre uma medalhinha de São Bento e use-a com a cruz para cima, encostada ao corpo.

[pausa 6]

Segundo passo: à noite e pela manhã, diga as palavras de proteção.

«IMAGEM»

Repita três vezes: {«FRASE»}

[pausa 10]

Terceiro passo: reze ao menos um Pai-Nosso e ofereça a oração ao santo.

[pausa 10]""", intencoes=[
        I("Medalha de São Bento: Fechar o Corpo", "Proteção", "paz, esperança e calma, vivo ou morto",
          "São Bento, benze o meu corpo, guarda a minha alma, e dá-me paz, esperança e calma.",
          "Sinta a medalha fria no peito, com a cruz virada para cima."),
    ]),
    dict(id="sim_sache_ladroes", tecnica="Sachê vermelho acima da porta contra ladrões (Dunwich)", fonte=F_SIM_DUN, nucleo="""
Entre as simpatias de proteção da casa, há um sachê vermelho para pendurar acima da porta, preparado à luz da lua.

Hoje o sachê é para «ALVO».

[pausa 4]

Primeiro passo: sob a luz da lua, imagine um saquinho vermelho de sachê, aberto.

[pausa 6]

Segundo passo: encha-o com um pouco de erva em pó, alho, manjericão e um pedacinho de turquesa.

«IMAGEM»

[pausa 8]

Terceiro passo: feche o saquinho e diga a frase.

Repita três vezes: {«FRASE»}

[pausa 10]

Quarto passo: pendure o sachê acima da porta. Ele guarda a casa quando você não está.

[pausa 10]""", intencoes=[
        I("Sachê Vermelho: A Casa Guardada", "Proteção", "uma casa guardada contra roubos",
          "Esta casa é guardada, e nada do que é meu será levado.",
          "Veja o saquinho vermelho pendurado acima da porta, com um brilho de turquesa."),
    ]),
    dict(id="sim_cozinha", tecnica="Cozinha protegida: conchas, cebola, alho e garrafa mágica (Dunwich)", fonte=F_SIM_DUN, nucleo="""
Para que a cozinha fique a salvo de maus espíritos e de azar, a tradição indica três coisas no peitoril e uma garrafa escondida no armário.

Hoje a cozinha é para «ALVO».

[pausa 4]

Primeiro passo: no peitoril da janela, coloque conchas, cebolas ou uma cabeça de alho.

[pausa 6]

Segundo passo: faça a garrafa mágica. Encha uma garrafinha com pregos, alfinetes, agulhas, raiz de erva-benta, artemísia, sal e vinho tinto.

«IMAGEM»

[pausa 8]

Terceiro passo: feche bem a garrafa, sacuda nove vezes e deixe a cera de uma vela vermelha pingar sobre a tampa, selando.

[pausa 8]

Quarto passo: toque o topo da garrafa com a ponta do punhal e queime incenso de sândalo para selar o feitiço.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: guarde a garrafa num armário da cozinha.

[pausa 10]""", intencoes=[
        I("Cozinha Protegida: Alho, Conchas e Garrafa", "Proteção", "uma cozinha segura, cheia de saúde e de comida boa",
          "A minha cozinha é protegida, e só se faz aqui comida de saúde e de amor.",
          "Veja o alho e as conchas no peitoril e a garrafa de cera vermelha no armário."),
    ]),
    dict(id="sim_lareira", tecnica="Bênção da lareira de uma casa nova: cinzas de louro, sal marinho e três velas (Dunwich)", fonte=F_SIM_DUN, nucleo="""
Quem muda de casa pode abençoar a lareira, ou o fogão, ou o ponto de fogo da casa nova, com um pequeno ritual antigo.

Hoje a bênção é para «ALVO».

[pausa 4]

Primeiro passo: num lugar fora da lareira nova, queime seis galhos de loureiro, ou seis folhas de carvalho, junto com algumas ervas cheirosas.

[pausa 6]

Segundo passo: junte as cinzas com sal marinho.

[pausa 6]

Terceiro passo: acenda três velas brancas em volta da lareira.

«IMAGEM»

[pausa 8]

Quarto passo: jogue na lareira uma mão cheia da mistura de sal e cinzas e diga as palavras.

Repita três vezes: {«FRASE»}

[pausa 10]

Quinto passo: veja o fogo da casa nova aceso, calmo, e a família em volta.

[pausa 10]""", intencoes=[
        I("Lareira da Casa Nova: Cinzas, Sal e Três Velas", "Proteção", "uma casa nova com calor, amor e saúde",
          "Que todos os fogos que aqui queimarem encham esta casa com o calor e a luz do amor, da saúde e da felicidade.",
          "Veja as três velas brancas em volta do fogo e o sal brilhando entre as cinzas."),
    ]),
]
