# -*- coding: utf-8 -*-
"""Técnicas dos 3 livros-base (texto próprio de Claude, 15/11/2026).

Nenhum dos 3 livros está no disco (busca em D:, E:, Downloads, Documentos em 15/11).
As técnicas vêm do que se sabe publicamente dos livros, conferido na internet:
- Peter J. Carroll, "Liber Null & Psiconauta" (Penumbra, 2016; orig. 1978/1987).
  Sumário (Liber MMM: controle da mente, sonho; Liber LUX: gnose, evocação, invocação):
  archive.org/download/Birdsfrogsandmirrors ; gnose e riso após o banimento: tetragrammaton.com/article/rebelphsyics
- Joe Dispenza, "Como se Tornar Sobrenatural" (Becoming Supernatural, 2017). Capítulos: Bênção dos
  Centros de Energia (cap. 4), Meditação Caminhando (cap. 9), Espaço-Tempo e Tempo-Espaço (cap. 11);
  respiração que sobe a energia pela coluna: insight-timer (soundsciencesoul).
- Carol Dweck, "Mindset: a nova psicologia do sucesso" (2006; ed. atualizada 2016). "Ainda" (TED 2014, ascd.org);
  4 passos da voz fixa e dar nome à persona fixa (cap. 8 da ed. atualizada).
Campos: «ALVO» o que se quer; «FRASE» a frase de poder; «IMAGEM» a cena.
"""

F_CARROLL = "Peter J. Carroll, Liber Null & Psiconauta (fora do disco; pesquisa: sumário em archive.org e tetragrammaton.com)"
F_DISPENZA = "Joe Dispenza, Como se Tornar Sobrenatural (fora do disco; pesquisa: sumário do livro e insight-timer)"
F_DWECK = "Carol Dweck, Mindset (fora do disco; pesquisa: TED 'o poder do ainda', ascd.org, singjupost)"


def I(titulo, categoria, alvo, frase, imagem, **kw):
    d = dict(titulo=titulo, categoria=categoria, alvo=alvo, frase=frase, imagem=imagem)
    d.update(kw)
    return d


TECNICAS = [
    # ===================================================== PETER J. CARROLL
    dict(id="car_imob", tecnica="Imobilidade total (controle da mente, Liber MMM)", fonte=F_CARROLL, nucleo="""
Este exercício vem da magia do caos. Ele é simples e é difícil: ficar completamente imóvel.

Escolha agora a posição em que você vai ficar. A partir de agora, nenhum músculo se mexe por vontade própria.

[pausa 4]

Se vier uma coceira, observe a coceira. Não coce. Ela passa.

Se vier vontade de engolir, de ajeitar o ombro, de mexer o dedo... observe a vontade. Não obedeça.

[pausa 15]

Você está treinando uma coisa só: quem manda aqui é a sua vontade, não o impulso.

[pausa 15]

Enquanto o corpo fica parado como pedra, traga para a mente «ALVO».

«IMAGEM»

[pausa 10]

O mesmo controle que mantém o corpo parado é o controle que vai sustentar isso no seu dia.

Repita por dentro: {«FRASE»}

[pausa 20]

Continue imóvel. Só mais um pouco. Cada segundo parado é força guardada.

[pausa 20]""", intencoes=[
        I("Imobilidade: Foco para o Trabalho", "Workflow", "o trabalho que você vai fazer hoje",
          "Eu escolho onde a minha atenção fica.",
          "Veja a sua mesa, a tarefa aberta à sua frente, e você trabalhando nela sem pular para o celular, sem pular para outra coisa."),
        I("Imobilidade: Quebrar a Compulsão", "Banimento", "o hábito que você quer largar",
          "O impulso vem, e eu não obedeço.",
          "Veja o momento exato em que o hábito costuma chegar. E veja você parado, observando a vontade passar, como uma onda que volta para o mar."),
        I("Imobilidade: Corpo de Pedra Antes de Dormir", "Sono e descanso", "o descanso desta noite",
          "Meu corpo para, minha mente para.",
          "Sinta o corpo virando pedra morna, pesada, quieta, afundando na cama."),
    ]),
    dict(id="car_vazio", tecnica="Não-pensamento: gnose inibitória (Liber MMM / Liber LUX)", fonte=F_CARROLL, nucleo="""
Agora o treino é de silêncio por dentro. Na magia do caos isso se chama gnose: um estado em que a mente para de falar.

Observe os pensamentos que aparecem. Não brigue com eles. Apenas perceba que um pensamento chegou...

E deixe que ele vá, como uma folha descendo um rio.

[pausa 15]

Entre um pensamento e outro existe um espaço. Um pequeno vazio. Procure esse espaço.

[pausa 15]

Fique nele. Quando um pensamento vier, volte para o espaço.

[pausa 20]

Nesse vazio, sem palavras, deixe cair uma única semente: «ALVO».

Não pense sobre ela. Só deixe cair.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 5]

E agora solte até isso. Volte ao vazio. A semente já caiu, e o que caiu no vazio cresce sozinho.

[pausa 25]""", intencoes=[
        I("O Vazio que Responde", "Conexão espiritual", "a pergunta que está te acompanhando",
          "No silêncio, a resposta encontra o caminho.",
          "Imagine a pergunta escrita num papel que você solta num poço escuro e muito fundo. Você não ouve ele chegar ao fundo. Não precisa."),
        I("Mente Vazia, Possibilidade Aberta", "Possibilidade", "uma possibilidade que você ainda não enxergou",
          "Onde não há certeza, há espaço para o novo.",
          "Imagine um quarto vazio, de paredes brancas, com uma porta que você nunca tinha visto. Ela está entreaberta."),
        I("Silêncio Contra a Ansiedade", "Limpeza energética", "a paz que existe por baixo do barulho",
          "Por baixo do barulho, eu sou silêncio.",
          "Imagine o fundo de um lago. Na superfície há vento e ondas. Lá embaixo, a água está parada e clara."),
    ]),
    dict(id="car_sigilo", tecnica="Sigilo: frase de desejo vira símbolo, é carregado e esquecido (magia do caos)", fonte=F_CARROLL, nucleo="""
Agora vamos fazer um sigilo. É uma das técnicas mais usadas na magia do caos.

O desejo de hoje é: «ALVO». A frase que guarda esse desejo é: «FRASE»

Na sua mente, escreva essa frase em letras grandes, num quadro escuro.

[pausa 6]

Agora apague as letras que se repetem. Cada letra fica uma vez só.

[pausa 6]

Pegue as letras que sobraram e junte umas às outras. Uma perna de uma vira o braço da outra. Elas se encostam, se cruzam, se misturam.

[pausa 8]

Aos poucos, deixa de ser uma frase. Vira um desenho. Um símbolo estranho, só seu, que não quer dizer nada para mais ninguém.

[pausa 10]

Olhe para esse símbolo. Grave a forma dele.

«IMAGEM»

[pausa 8]

Agora o símbolo começa a brilhar. Respire mais rápido, com força, pelo nariz... três vezes... quatro... cinco...

E segure o ar com o símbolo inteiro na mente.

[pausa 5]

Solte! E veja o símbolo sumir num clarão.

[pausa 6]

Pronto. O sigilo foi carregado. A parte mais importante agora é esquecer. Não fique lembrando dele, não fique conferindo. Deixe que ele trabalhe escondido.

[pausa 10]""", saida="""[pausa 4]

Pense em outra coisa agora. Qualquer coisa. Uma música, a comida de amanhã.

Respire fundo, mexa o corpo e abra os olhos.""", intencoes=[
        I("Sigilo da Prosperidade", "Prosperidade", "dinheiro entrando de forma limpa e constante",
          "Meu dinheiro chega fácil e fica.",
          "Imagine o símbolo gravado em ouro numa moeda antiga."),
        I("Sigilo dos Caminhos Abertos", "Abertura de caminhos", "portas que se abrem no momento certo",
          "As portas certas se abrem para mim.",
          "Imagine o símbolo pintado no chão de uma encruzilhada, e todas as estradas acendendo."),
        I("Sigilo do Projeto Pronto", "Workflow", "o projeto entregue no prazo",
          "Meu projeto está pronto e entregue.",
          "Imagine o símbolo como carimbo no canto de uma pasta finalizada."),
        I("Sigilo da Proteção", "Proteção", "um escudo invisível ao seu redor",
          "Nada que me fere chega até mim.",
          "Imagine o símbolo gravado num escudo de metal azul."),
    ]),
    dict(id="car_excit", tecnica="Gnose excitatória: respiração acelerada e canto para disparar a intenção", fonte=F_CARROLL, nucleo="""
Existe um caminho para a gnose que não é pelo silêncio. É pela excitação. Pelo fôlego, pelo som, pelo calor.

Vamos fazer isso com segurança, sentado. Se ficar tonto, volte a respirar normalmente.

O alvo de hoje é «ALVO».

[pausa 3]

Comece a respirar mais rápido pelo nariz. Curto e forte. Como um fole.

Acompanhe o ritmo... um, dois, três, quatro... um, dois, três, quatro...

[pausa 10]

Sinta o calor subindo pelo peito. O coração acelerando.

[pausa 8]

Agora, junto com o ritmo, repita a frase. Mais rápido a cada vez. Por dentro ou em voz baixa.

{«FRASE»}

{«FRASE»}

{«FRASE»}

[pausa 6]

«IMAGEM»

[pausa 4]

E agora... pare tudo. Segure o ar no topo.

[pausa 5]

Solte. De uma vez.

[pausa 8]

Sinta o silêncio que vem depois da tempestade. É nesse silêncio que a intenção foi disparada. Ela já saiu de você. Já está no mundo.

[pausa 15]

Respire normal agora. Bem devagar.

[pausa 10]""", intencoes=[
        I("Fogo do Fôlego: Coragem", "Possibilidade", "a coragem para dar o primeiro passo",
          "Eu vou, mesmo com medo.",
          "No auge do fôlego, veja você dando o passo: a mensagem enviada, a porta aberta, a palavra dita."),
        I("Fogo do Fôlego: Energia para a Tarefa", "Workflow", "a energia para atacar a tarefa mais difícil do dia",
          "Eu começo agora.",
          "No auge do fôlego, veja a tarefa como uma pedra, e você a partindo ao meio com uma pancada só."),
        I("Fogo do Fôlego: Romper o Bloqueio", "Abertura de caminhos", "o bloqueio que está segurando a sua vida",
          "O que me travava se partiu.",
          "No auge do fôlego, veja uma parede de tijolos rachar de cima a baixo e desabar."),
    ]),
    dict(id="car_banir_riso", tecnica="Banimento seguido de riso (Carroll recomenda rir depois de banir)", fonte=F_CARROLL, nucleo="""
Este é um banimento ao estilo da magia do caos. Primeiro limpamos. Depois rimos. O riso fecha a porta.

O que vamos banir hoje: «ALVO».

[pausa 3]

Imagine-se no centro de um espaço vazio. À sua frente, para onde você está olhando, desenhe no ar uma estrela de oito pontas, feita de luz.

[pausa 6]

Gire para a direita. Desenhe outra estrela. Gire de novo, atrás de você. Outra. Gire, à sua esquerda. Mais uma.

[pausa 6]

Agora você está cercado por quatro estrelas de luz. No alto, sobre a cabeça, uma quinta. No chão, sob os pés, uma sexta.

[pausa 5]

Inspire fundo. E, ao soltar o ar, imagine que um vento forte sai de você para todos os lados e varre para fora tudo o que é «ALVO».

«IMAGEM»

[pausa 8]

Diga por dentro, com firmeza: {«FRASE»}

[pausa 5]

E agora... sorria. Sério. Deixe um sorriso vir. Se vier uma risada, deixe vir também.

Ria do quanto aquilo parecia grande. Ria do quanto ficou pequeno.

[pausa 10]

O riso é a prova de que aquilo não tem mais poder sobre você.

[pausa 10]""", intencoes=[
        I("Banimento do Caos com Riso", "Banimento", "toda energia parada e pesada do ambiente",
          "Fora daqui. Este espaço é meu.",
          "Veja uma névoa cinzenta sendo empurrada para longe, para além do horizonte, até sumir."),
        I("Rir do Medo", "Proteção", "o medo que vem te visitando",
          "Medo, você não manda aqui.",
          "Veja o medo como um bicho enorme que, empurrado pelo vento, vai encolhendo até virar um ratinho assustado e sair correndo."),
        I("Banir o Peso do Dia", "Limpeza energética", "o cansaço e as cobranças do dia",
          "O dia acabou. Eu fico leve.",
          "Veja as cobranças, as frases duras, as caras feias saindo de você como fumaça e sumindo no vento."),
    ]),
    dict(id="car_crenca", tecnica="Troca de crença: vestir um paradigma por um tempo (metamorfose, magia do caos)", fonte=F_CARROLL, nucleo="""
A magia do caos ensina uma coisa ousada: crença é uma ferramenta. Você pode vestir uma crença como quem veste uma roupa, usar por um tempo, e tirar depois.

Hoje você vai experimentar uma crença nova sobre «ALVO».

[pausa 4]

Primeiro, perceba a crença antiga. Aquela que você carrega sem perceber. Sinta onde ela pesa no corpo.

[pausa 8]

Agora imagine que essa crença é um casaco velho. Tire o casaco. Dobre. Coloque num canto.

[pausa 6]

À sua frente há um casaco novo. Nele está bordada a frase: {«FRASE»}

Vista esse casaco.

[pausa 6]

Sinta como o corpo muda. A postura. A respiração. O jeito de olhar.

«IMAGEM»

[pausa 12]

Durante os próximos dias, você vai agir como alguém que acredita nisso. Não precisa ter certeza. Só precisa vestir.

Observe o que muda ao seu redor. Esse é o experimento.

[pausa 10]""", intencoes=[
        I("Vestir a Crença da Sorte", "Possibilidade", "a sua sorte",
          "Eu sou uma pessoa de sorte.",
          "Veja-se andando na rua com esse casaco, achando coisas boas no caminho, encontrando as pessoas certas por acaso."),
        I("Vestir a Crença do Líder", "Gestão", "o seu jeito de liderar",
          "As pessoas confiam na minha direção.",
          "Veja-se entrando numa reunião vestido assim, falando com calma, e todos ouvindo."),
        I("Vestir a Crença do Merecimento", "Amor-próprio", "o que você merece receber",
          "Eu mereço o que é bom.",
          "Veja-se recebendo um presente, um elogio, um pagamento, e simplesmente dizendo obrigado, sem se diminuir."),
    ]),
    dict(id="car_invoc", tecnica="Invocação: assumir a forma de um arquétipo (Liber LUX)", fonte=F_CARROLL, nucleo="""
Agora vamos fazer uma invocação. Na magia do caos, invocar é chamar uma qualidade para dentro de você, dando a ela uma forma.

A qualidade de hoje é «ALVO».

[pausa 4]

Imagine, à sua frente, uma figura feita dessa qualidade.

«IMAGEM»

[pausa 10]

Observe os detalhes. A postura. O olhar. A força que sai dela.

[pausa 8]

Agora a figura dá um passo à frente... e mais um... e entra em você. Ela se encaixa no seu corpo, como uma mão numa luva.

[pausa 8]

Os ombros dela são os seus ombros. O olhar dela é o seu olhar. A voz dela é a sua voz.

Fale com essa voz, por dentro: {«FRASE»}

[pausa 15]

Fique assim, com a figura dentro de você. Sinta como é ser assim.

[pausa 15]

Quando precisar dessa força de novo, basta lembrar da figura e respirar fundo. Ela volta.

[pausa 6]""", intencoes=[
        I("Invocação do Guerreiro Calmo", "Proteção", "coragem serena",
          "Eu não ataco, e não recuo.",
          "Um guerreiro de armadura escura, de pé, imóvel, com a espada apoiada no chão e um olhar tranquilo."),
        I("Invocação do Rei Justo", "Gestão", "a autoridade justa de quem decide",
          "Eu decido com justiça e sustento a decisão.",
          "Um rei sentado num trono simples de madeira, de manto azul, com as mãos abertas sobre os joelhos."),
        I("Invocação do Mensageiro", "Workflow", "a rapidez e a clareza na comunicação",
          "Minhas palavras chegam rápidas e claras.",
          "Uma figura leve, de sandálias aladas, segurando um bastão com duas serpentes, já pronta para correr."),
        I("Invocação da Grande Mãe", "Conexão espiritual", "acolhimento e cuidado",
          "Eu sou acolhido e sei acolher.",
          "Uma mulher enorme, sentada na terra, de cabelos que viram raízes, com um colo largo e quente."),
    ]),
    dict(id="car_sonho", tecnica="Sonho: preparar o sonho lúcido (Liber MMM)", fonte=F_CARROLL, nucleo="""
O livro da magia do caos tem uma parte dedicada ao sonho. Ao sonhar, a mente já está em gnose sozinha. Basta aprender a acordar dentro dela.

Hoje você leva para o sono uma intenção: «ALVO».

[pausa 5]

Olhe para as suas mãos, na imaginação. Conte os dedos. Cinco na esquerda. Cinco na direita.

[pausa 6]

Esse será o seu sinal. Sempre que, no sonho, você olhar para as mãos, vai lembrar: {Isso é um sonho.}

[pausa 6]

«IMAGEM»

[pausa 10]

Repita devagar, como quem embala uma criança: {«FRASE»}

[pausa 8]

{«FRASE»}

[pausa 15]

Agora solte a intenção. Ela já está gravada. Deixe o corpo dormir enquanto uma pequena parte de você fica acordada, esperando.

[pausa 10]""", intencoes=[
        I("Sonho Lúcido: O Sinal das Mãos", "Sono e descanso", "acordar dentro do sonho",
          "Hoje eu vou perceber que estou sonhando.",
          "Imagine-se dentro de um sonho, olhando para as mãos, percebendo que os dedos estão estranhos, e rindo: é um sonho."),
        I("Sonho que Traz Resposta", "Sono e descanso", "uma resposta para o que está te preocupando",
          "Esta noite o sonho me mostra o caminho.",
          "Imagine uma porta no fim de um corredor de sonho, com a sua pergunta escrita nela, e você estendendo a mão para a maçaneta."),
        I("Sonho de Voo", "Sono e descanso", "a sensação de liberdade",
          "No sonho eu sou leve e livre.",
          "Imagine-se de pé no alto de uma colina, de noite, com um vento morno, e os pés saindo do chão devagar."),
    ]),
    dict(id="car_nemnem", tecnica="Nem-isto-nem-aquilo: segurar dois opostos até a mente se calar", fonte=F_CARROLL, nucleo="""
Este é um exercício antigo que a magia do caos usa muito: segurar dois opostos ao mesmo tempo, até que a mente desista de escolher.

O tema de hoje é «ALVO».

[pausa 4]

Pense num lado. Sinta ele com força.

[pausa 8]

Agora pense no lado contrário. Sinta com a mesma força.

[pausa 8]

Agora segure os dois juntos. Nem um. Nem outro. Os dois.

[pausa 10]

A mente vai querer escolher. Não deixe. Segure os dois até que fique engraçado... até que fique estranho... até que a mente fique quieta.

[pausa 15]

«IMAGEM»

[pausa 10]

Desse lugar, onde não há lado certo, diga: {«FRASE»}

[pausa 15]""", intencoes=[
        I("Nem Sim Nem Não: Decisão Difícil", "Possibilidade", "a decisão que você está adiando",
          "Eu enxergo a terceira saída.",
          "Entre os dois caminhos, aparece uma trilha estreita que você nunca tinha visto, subindo pelo meio."),
        I("Nem Vitória Nem Derrota", "Gestão", "o resultado que você teme",
          "Eu faço o meu melhor e fico em paz com o resultado.",
          "Veja uma balança perfeitamente parada, com os dois pratos no mesmo nível."),
        I("Nem Eu Nem o Outro: Fim da Briga", "Desamarrar", "a briga que está te prendendo a alguém",
          "Ninguém precisa perder para eu ficar em paz.",
          "Veja uma corda de cabo de guerra. Os dois lados soltam ao mesmo tempo, e a corda cai no chão."),
    ]),

    # ===================================================== JOE DISPENZA
    dict(id="dis_resp", tecnica="A Respiração: contrair o corpo e subir a energia pela coluna até o alto da cabeça", fonte=F_DISPENZA, nucleo="""
Agora vamos fazer a respiração que puxa a energia do corpo para o cérebro. É uma prática central do livro Como se Tornar Sobrenatural.

[pausa 3]

Contraia os músculos da base do corpo, o períneo, como se segurasse a urina. Segure.

Agora contraia também a barriga... o peito... e, sem soltar, puxe o ar devagar pelo nariz, imaginando que a energia sobe pela coluna...

Sobe... sobe... até o alto da cabeça.

Segure o ar lá em cima, com tudo contraído.

[pausa 4]

Solte. Solte o ar, solte os músculos.

[pausa 6]

De novo. Contraia a base. A barriga. O peito. Puxe o ar, subindo pela coluna até o alto da cabeça.

Segure.

[pausa 4]

Solte.

[pausa 6]

Mais uma vez. Contraia, suba, segure no topo.

[pausa 4]

Solte. E fique quieto, sentindo o alto da cabeça formigar.

[pausa 12]

Essa energia que estava presa na sobrevivência, no medo, na raiva, agora está livre lá em cima. Use ela para «ALVO».

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Respiração da Coluna: Energia Livre", "Conexão espiritual", "se sentir conectado a algo maior",
          "A energia que estava presa agora é minha.",
          "Sinta uma luz saindo do alto da cabeça e se abrindo como uma flor voltada para o céu."),
        I("Respiração da Coluna: Ânimo da Manhã", "Workflow", "começar o dia com energia",
          "Eu acordo inteiro e disposto.",
          "Veja-se levantando da cadeira com o corpo leve, abrindo a janela e começando o trabalho."),
        I("Respiração da Coluna: Soltar a Raiva", "Limpeza energética", "transformar a raiva em força limpa",
          "A raiva vira força, e a força vira calma.",
          "Veja a raiva como fogo vermelho no baixo-ventre, subindo pela coluna e virando uma luz branca no alto da cabeça."),
    ]),
    dict(id="dis_bencao", tecnica="Bênção dos Centros de Energia (cap. 4)", fonte=F_DISPENZA, nucleo="""
Agora vamos abençoar os centros de energia do corpo, um por um. Em cada um, você leva a atenção para o espaço ao redor dele, e envia uma intenção.

[pausa 3]

Primeiro centro: a base do corpo, entre as pernas. Sinta o espaço ao redor dele. Abençoe esse centro para que ele te dê segurança.

[pausa 10]

Segundo centro: abaixo do umbigo. Sinta o espaço. Abençoe para que ele te dê prazer e criatividade.

[pausa 10]

Terceiro centro: o estômago. Sinta o espaço. Abençoe para que ele te dê força de vontade.

[pausa 10]

Quarto centro: o coração. Sinta o espaço. Abençoe para que ele se abra em amor e gratidão.

[pausa 12]

Quinto centro: a garganta. Abençoe para que a sua palavra tenha poder.

[pausa 10]

Sexto centro: no meio da cabeça, atrás dos olhos. Abençoe para que ele se abra para outras formas de ver.

[pausa 10]

Sétimo centro: o alto da cabeça. Abençoe para que ele te ligue ao que é maior.

[pausa 10]

E o oitavo, um pouco acima da cabeça, fora do corpo. Abençoe esse ponto onde você se toca com o infinito.

[pausa 12]

Agora, com todos os centros acesos, coloque neles a intenção: «ALVO».

«IMAGEM»

{«FRASE»}

[pausa 20]""", intencoes=[
        I("Bênção dos Centros: Saúde e Inteireza", "Conexão espiritual", "um corpo inteiro e em harmonia",
          "Cada parte de mim está em harmonia.",
          "Veja os oito pontos de luz alinhados ao longo do corpo, como contas de um colar, brilhando no mesmo ritmo."),
        I("Bênção dos Centros: Antes de Dormir", "Sono e descanso", "um sono reparador",
          "Enquanto eu durmo, meu corpo se refaz.",
          "Veja os centros diminuindo o brilho devagar, como luzes de uma casa se apagando para a noite."),
        I("Bênção dos Centros: Amor por Mim", "Amor-próprio", "o amor por si mesmo",
          "Eu me abençoo inteiro.",
          "Veja a luz do coração se espalhar e tocar cada um dos outros centros, como um abraço por dentro."),
    ]),
    dict(id="dis_ninguem", tecnica="Ser ninguém, nenhum corpo, nenhum lugar, nenhum tempo: o momento presente", fonte=F_DISPENZA, nucleo="""
Agora vamos deixar de ser alguém. Por alguns minutos, você não tem nome, não tem corpo, não tem idade, não tem endereço.

[pausa 4]

Comece pelo espaço. Leve a atenção para o espaço que existe à frente do seu rosto... o espaço atrás da sua cabeça... acima... abaixo...

[pausa 10]

Agora o espaço do quarto inteiro. E agora o espaço que vai além do quarto, sem fim.

[pausa 12]

Você não é um corpo. Você é a atenção que percebe o espaço.

[pausa 10]

Você não é alguém. Não é a sua profissão, não é o seu problema, não é o seu passado.

[pausa 10]

Você não está em lugar nenhum. E não é hora nenhuma. É só agora.

[pausa 20]

Desse lugar, onde você é pura consciência, coloque «ALVO».

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 20]

Não volte ainda para quem você era. Fique mais um pouco sendo ninguém.

[pausa 15]""", intencoes=[
        I("Ser Ninguém: O Campo das Possibilidades", "Possibilidade", "uma vida que você ainda não viveu",
          "No escuro do infinito, tudo é possível.",
          "No espaço escuro e infinito, uma pequena luz se acende. É uma possibilidade. Você só observa. Ela fica mais forte."),
        I("Ser Ninguém: Largar o Problema", "Limpeza energética", "a liberdade de não carregar o problema",
          "Eu não sou o meu problema.",
          "Veja o problema lá embaixo, pequeno, enquanto você, sem corpo, é espaço aberto lá em cima."),
        I("Ser Ninguém: Sono Sem Pensamento", "Sono e descanso", "um descanso sem pensamentos",
          "Sem corpo, sem nome, sem pressa.",
          "Deixe-se espalhar no espaço escuro, como tinta que se dissolve na água."),
    ]),
    dict(id="dis_coracao", tecnica="Coerência do coração: sentir a emoção elevada antes do fato", fonte=F_DISPENZA, nucleo="""
Agora leve a atenção para o centro do peito. Para a região do coração.

Respire como se o ar entrasse e saísse pelo coração. Devagar. Mais devagar do que o normal.

[pausa 12]

Agora traga uma emoção elevada. Gratidão. Amor. Alegria. Escolha uma e deixe ela crescer no peito.

[pausa 10]

O segredo desta técnica é este: sentir agora a emoção de quem já recebeu. Antes de receber.

O seu corpo não sabe a diferença entre o que você imagina com emoção e o que aconteceu de verdade.

[pausa 8]

Então sinta a gratidão por «ALVO», como se já fosse real.

«IMAGEM»

[pausa 12]

{«FRASE»}

[pausa 8]

Mantenha a emoção no peito. Se ela diminuir, traga de volta. Isso é treino.

[pausa 20]

Você está ensinando o seu corpo a viver o futuro antes dele chegar.

[pausa 10]""", intencoes=[
        I("Coração Grato: Já Recebido", "Manifestação", "o que você mais deseja agora",
          "Obrigado. Já é meu.",
          "Veja o momento em que você recebe a notícia boa. Sinta o abraço, o alívio, o riso."),
        I("Coração Grato: Prosperidade Sentida", "Prosperidade", "a sua vida financeira tranquila",
          "Eu sou grato pela fartura que vive em mim.",
          "Veja-se pagando as contas com calma, sobrando dinheiro, sem aquele aperto no peito."),
        I("Coração Grato: Amor que Chega", "Amor-próprio", "o amor que você quer viver",
          "Eu já sou amado, e o amor me encontra.",
          "Sinta como seria acordar ao lado de alguém que te enxerga de verdade."),
        I("Coração Grato: Equipe em Harmonia", "Institucional", "um ambiente de trabalho em harmonia",
          "O lugar onde eu trabalho é um lugar de respeito.",
          "Veja a equipe reunida, rindo junto, resolvendo um problema em conjunto."),
    ]),
    dict(id="dis_filme", tecnica="Filme mental (mind movie) e caleidoscópio", fonte=F_DISPENZA, nucleo="""
Agora vamos usar uma técnica do livro: o filme mental. Primeiro, um caleidoscópio para soltar a mente.

Imagine, no escuro dos olhos fechados, um caleidoscópio girando. Cores e formas que se abrem, se fecham, se transformam.

Acompanhe o movimento. Não pense, só olhe.

[pausa 20]

Agora, aos poucos, o caleidoscópio vai ficando mais lento... e no meio dele começa a aparecer uma tela.

Nessa tela passa um filme curto. O filme da sua vida com «ALVO».

[pausa 4]

Primeira cena:

«IMAGEM»

[pausa 12]

Segunda cena: você contando para alguém querido que deu certo. Veja o rosto dessa pessoa.

[pausa 10]

Terceira cena: você sozinho, num momento qualquer do dia, sorrindo, sentindo que a vida mudou.

[pausa 10]

Agora volte para o começo do filme e assista de novo. Mais rápido. Com mais cor. Com mais emoção.

[pausa 15]

Embaixo da tela, aparece uma frase escrita: {«FRASE»}

[pausa 10]

O caleidoscópio volta a girar e leva o filme para dentro dele. Ele guarda o filme no seu corpo.

[pausa 10]""", intencoes=[
        I("Filme Mental: A Casa Nova", "Manifestação", "a casa onde você quer morar",
          "Esta casa já é minha.",
          "você girando a chave na porta da casa nova, entrando, sentindo o cheiro, abrindo as janelas."),
        I("Filme Mental: O Emprego Certo", "Abertura de caminhos", "o trabalho que combina com você",
          "Eu estou no lugar certo, fazendo o que eu amo.",
          "você recebendo a ligação com a proposta, ouvindo a voz do outro lado dizer que você foi escolhido."),
        I("Filme Mental: O Negócio Crescendo", "Prosperidade", "o seu negócio crescendo",
          "Meu negócio cresce todos os dias.",
          "você olhando o painel de vendas, os pedidos chegando um atrás do outro."),
        I("Filme Mental: A Reunião que Deu Certo", "Gestão", "a reunião importante dando certo",
          "Eu conduzo a reunião com clareza e todos saem satisfeitos.",
          "você terminando a apresentação e as pessoas acenando com a cabeça, concordando."),
    ]),
    dict(id="dis_caminhar", tecnica="Meditação caminhando: andar como o eu do futuro (cap. 9)", fonte=F_DISPENZA, nucleo="""
Esta prática pode ser feita de pé, andando devagar, de olhos semiabertos. Ou sentado, só imaginando.

A ideia é simples: andar como a pessoa que você vai ser. A pessoa que já tem «ALVO».

[pausa 4]

Primeiro, pare. Sinta essa pessoa. Como ela respira? Como ela segura os ombros? Que expressão ela tem no rosto?

«IMAGEM»

[pausa 10]

Agora dê um passo, como ela. Devagar.

Outro passo. Sinta o pé tocando o chão. Calcanhar... planta... dedos.

[pausa 8]

A cada passo, você deixa para trás um pedaço da pessoa antiga. E entra um pouco mais na nova.

[pausa 12]

Continue andando, no seu ritmo. Repita a cada passo, por dentro: {«FRASE»}

[pausa 20]

Agora pare. Fique de pé, inteiro, sendo essa pessoa.

[pausa 10]

Durante o dia, sempre que você andar de um lugar para outro, lembre: é ela quem está andando.

[pausa 6]""", intencoes=[
        I("Caminhando como Quem Já Venceu", "Possibilidade", "a vitória que você busca",
          "Eu ando como quem já chegou.",
          "Ela anda de cabeça erguida, sem pressa, com um leve sorriso de quem sabe."),
        I("Caminhando para o Trabalho", "Workflow", "um dia de trabalho produtivo",
          "Cada passo me leva para o que importa.",
          "Ela anda decidida, sabendo exatamente qual é a primeira coisa que vai fazer quando chegar."),
        I("Caminhando com Saúde", "Amor-próprio", "um corpo saudável e forte",
          "Meu corpo é forte e eu cuido dele.",
          "Ela anda leve, com as costas retas, respirando fundo, sentindo prazer em ter um corpo."),
    ]),
    dict(id="dis_tempo", tecnica="Espaço-tempo e tempo-espaço: sair do tempo para entrar no campo (cap. 11)", fonte=F_DISPENZA, nucleo="""
No dia a dia, vivemos no espaço-tempo: um corpo num lugar, correndo contra o relógio. Agora você vai para o outro lado: o tempo-espaço. Onde não há lugar fixo, e todo tempo está aqui.

[pausa 4]

Sinta o corpo. Agora perceba que o corpo está num lugar. E o lugar está numa cidade. E a cidade está no planeta. E o planeta está girando no escuro.

[pausa 12]

Agora deixe de lado o lugar. Você está em toda parte e em parte nenhuma.

[pausa 10]

Deixe de lado o relógio. Não é manhã nem noite. Não há antes nem depois.

[pausa 12]

Aqui, o passado e o futuro estão lado a lado, como cartas sobre uma mesa.

Procure, entre essas cartas, o momento em que «ALVO» já é real.

«IMAGEM»

[pausa 12]

Entre nesse momento. Ele não está longe. Ele está aqui.

{«FRASE»}

[pausa 20]

Agora traga esse momento de volta com você para o espaço-tempo. Ele vai se desdobrar no seu ritmo.

[pausa 8]""", intencoes=[
        I("Fora do Tempo: O Futuro Já Existe", "Manifestação", "o futuro que você quer",
          "Este futuro já existe, e eu caminho para ele.",
          "Veja uma carta virada para cima, brilhante, com a cena da sua vida realizada desenhada nela."),
        I("Fora do Tempo: Cura do Passado", "Desamarrar", "a cura de uma lembrança que ainda dói",
          "O passado não me prende. Eu sou livre agora.",
          "Veja a carta da lembrança antiga. Você a vira para baixo, com carinho, e ela perde o peso."),
        I("Fora do Tempo: Sem Pressa", "Sono e descanso", "o descanso sem relógio",
          "Não há pressa. Tudo tem o seu tempo.",
          "Veja um relógio na parede derretendo devagar, até virar uma poça dourada e quieta."),
    ]),
    dict(id="dis_pineal", tecnica="Ativar a glândula pineal: luz no centro da cabeça", fonte=F_DISPENZA, nucleo="""
No meio da sua cabeça, atrás dos olhos, existe uma pequena glândula do tamanho de um grão de arroz. O livro de Dispenza fala dela como uma antena para outras formas de percepção.

[pausa 4]

Leve a atenção para esse ponto. No centro exato da cabeça.

[pausa 8]

Imagine ali uma pequena pinha de cristal. Ela começa a brilhar fraquinho.

[pausa 6]

Faça a respiração de subir a energia: contraia a base, a barriga, o peito, puxe o ar subindo pela coluna até esse cristal. Segure.

[pausa 4]

Solte.

[pausa 6]

O cristal brilha mais forte. Ele começa a vibrar.

[pausa 10]

Agora, de dentro dessa luz, peça para ver «ALVO».

Não force. Apenas espere. Imagens podem vir. Cores. Sensações. Ou nada. Tudo é válido.

[pausa 20]

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Cristal da Pineal: Visão Interior", "Conexão espiritual", "uma mensagem do seu eu mais alto",
          "Eu vejo além dos olhos.",
          "Uma luz violeta se abre dentro da cabeça, como uma janela para um céu estrelado."),
        I("Cristal da Pineal: Intuição para Decidir", "Possibilidade", "a intuição sobre um caminho",
          "Eu confio no que eu sinto.",
          "Veja duas portas. Uma delas brilha um pouco mais. Você não sabe por quê. Mas sabe."),
        I("Cristal da Pineal: Lua e Visão", "Rituais lunares", "a sabedoria da lua",
          "A lua acende a minha visão.",
          "A lua cheia aparece dentro da sua cabeça, refletida no cristal, e tudo fica prateado."),
    ]),
    dict(id="dis_habito", tecnica="Quebrar o hábito de ser você: reconhecer, admitir, declarar, entregar, observar", fonte=F_DISPENZA, nucleo="""
Este trabalho é para deixar de ser quem você era em relação a «ALVO».

Vamos seguir passos simples.

[pausa 3]

Primeiro: reconhecer. Que pensamentos você repete sobre isso? Que emoções você sente todos os dias? Só perceba, sem julgar.

[pausa 15]

Segundo: admitir. Diga por dentro, com honestidade: É assim que eu tenho sido.

[pausa 10]

Terceiro: declarar. Diga: Eu não quero mais ser assim.

[pausa 8]

Quarto: entregar. Imagine que você coloca esse jeito antigo de ser nas mãos de algo maior que você. Uma luz, um céu, o universo. E pede: Leve isso de mim.

[pausa 15]

Quinto: observar. A partir de agora você vai notar quando o velho jeito tentar voltar. E vai dizer: {Mudar.}

[pausa 8]

Agora, no lugar do antigo, deixe entrar o novo.

«IMAGEM»

{«FRASE»}

[pausa 20]""", intencoes=[
        I("Quebrar o Hábito: Fim da Procrastinação", "Workflow", "o hábito de deixar para depois",
          "Eu sou alguém que começa.",
          "Veja-se diante de uma tarefa chata, respirando fundo e começando, sem negociar consigo mesmo."),
        I("Quebrar o Hábito: Fim da Vítima", "Amor-próprio", "o costume de se sentir vítima",
          "Eu sou responsável pela minha vida, e isso me liberta.",
          "Veja-se tirando um casaco pesado, cinzento, e jogando no rio."),
        I("Quebrar o Hábito: Fim da Preocupação", "Limpeza energética", "a preocupação constante",
          "Eu escolho a confiança.",
          "Veja-se acordando de manhã e, em vez da lista de medos, sentindo o sol na janela."),
    ]),

    # ===================================================== CAROL DWECK
    dict(id="dwe_ainda", tecnica="O poder do 'ainda' (not yet)", fonte=F_DWECK, nucleo="""
Este trabalho vem do livro Mindset, de Carol Dweck, e da palestra dela sobre o poder de uma palavra pequena: ainda.

[pausa 3]

Pense em «ALVO». Pense naquilo que, nessa área, você diz que não consegue.

[pausa 8]

Ouça a frase dentro de você: Eu não consigo.

[pausa 4]

Agora acrescente uma palavra no fim. Eu não consigo... ainda.

[pausa 6]

Sinta a diferença no corpo. Eu não consigo é uma porta fechada. Eu não consigo ainda é uma porta que está abrindo.

[pausa 10]

O cérebro muda com o esforço e a prática. Como um músculo. O que você não sabe hoje é só o que você ainda não aprendeu.

[pausa 8]

«IMAGEM»

[pausa 10]

Repita: {«FRASE»}

[pausa 15]

De hoje em diante, toda vez que você ouvir dentro de si um não consigo, complete com a palavra: {ainda}.

[pausa 6]""", intencoes=[
        I("O Poder do Ainda: Aprender Algo Novo", "Possibilidade", "aprender algo que parece difícil",
          "Eu ainda não sei. E estou aprendendo.",
          "Veja-se daqui a seis meses fazendo com facilidade aquilo que hoje parece impossível."),
        I("O Poder do Ainda: Dinheiro", "Prosperidade", "ganhar o dinheiro que você quer",
          "Eu ainda não ganho o que quero. E estou chegando lá.",
          "Veja uma escada, e você em um dos degraus do meio, olhando para cima com vontade."),
        I("O Poder do Ainda: Equipe que Aprende", "Institucional", "a equipe crescer junto",
          "Nós ainda não chegamos lá. E estamos crescendo juntos.",
          "Veja a equipe numa sala, olhando um erro no quadro, e alguém dizendo: ainda não. Vamos de novo."),
    ]),
    dict(id="dwe_voz", tecnica="Os 4 passos: ouvir a voz da mentalidade fixa, reconhecer a escolha, responder, agir", fonte=F_DWECK, nucleo="""
Dentro de cada pessoa existem duas vozes. Uma diz: você nasceu assim, não adianta tentar. A outra diz: você pode aprender.

Hoje você vai treinar como responder à primeira voz, sobre «ALVO».

[pausa 4]

Passo um: ouvir. Escute a voz fixa. O que ela diz? Talvez: e se você falhar? Talvez: os outros são melhores. Deixe ela falar.

[pausa 12]

Passo dois: reconhecer que você tem escolha. Essa voz não é a verdade. É só uma voz. Você pode escolher como interpretar.

[pausa 8]

Passo três: responder. Fale com a voz de crescimento, calma e firme: {«FRASE»}

[pausa 10]

Passo quatro: agir. Imagine a ação concreta que vem depois.

«IMAGEM»

[pausa 12]

A cada vez que você faz isso, a voz de crescimento fica mais alta. E a voz fixa fica mais baixa.

[pausa 10]""", intencoes=[
        I("Responder à Voz Fixa: O Desafio", "Possibilidade", "um desafio que te dá medo",
          "Se eu errar, eu aprendo. Se eu não tentar, eu não aprendo nada.",
          "Veja-se se inscrevendo, mandando a mensagem, levantando a mão. Uma ação pequena e real."),
        I("Responder à Voz Fixa: A Crítica", "Amor-próprio", "uma crítica que você recebeu",
          "A crítica é informação, não é sentença.",
          "Veja-se lendo de novo a crítica, com calma, e anotando uma coisa útil que dá para tirar dela."),
        I("Responder à Voz Fixa: A Entrega", "Workflow", "um trabalho que você tem medo de entregar",
          "Feito é melhor que perfeito. Eu entrego e melhoro.",
          "Veja-se apertando o botão de enviar, respirando aliviado."),
    ]),
    dict(id="dwe_persona", tecnica="Dar nome à persona da mentalidade fixa (edição atualizada de Mindset)", fonte=F_DWECK, nucleo="""
Na edição atualizada de Mindset, Carol Dweck sugere algo curioso: dar um nome ao seu lado de mentalidade fixa. Como se ele fosse um personagem.

Hoje vamos conhecer o personagem que aparece quando o assunto é «ALVO».

[pausa 4]

Quando ele aparece? Numa situação de pressão? Quando alguém é melhor que você? Quando você erra?

[pausa 10]

Agora imagine a cara dele. Como ele é? Que roupa usa? Que tom de voz tem?

[pausa 10]

Dê um nome para ele. Pode ser um nome engraçado.

[pausa 8]

Agora olhe para ele com calma. Ele não é seu inimigo. Ele só tem medo. Ele acha que está te protegendo.

[pausa 8]

Diga para ele, pelo nome: Obrigado por tentar me proteger. Mas agora eu vou por outro caminho.

[pausa 8]

«IMAGEM»

{«FRASE»}

[pausa 15]

Da próxima vez que ele aparecer, você vai reconhecer. E vai poder sorrir para ele.

[pausa 6]""", intencoes=[
        I("Dar Nome ao Medo de Errar", "Amor-próprio", "o medo de errar",
          "Eu posso errar e continuar sendo valioso.",
          "Veja o personagem sentando num banco, mais tranquilo, enquanto você segue andando."),
        I("Dar Nome ao Chefe Interior", "Gestão", "o jeito como você trata a sua equipe sob pressão",
          "Sob pressão, eu escolho ensinar, não culpar.",
          "Veja o personagem tentando gritar numa reunião, e você colocando a mão no ombro dele: deixa comigo."),
        I("Dar Nome ao Comparador", "Possibilidade", "a mania de se comparar",
          "O sucesso do outro me ensina, não me diminui.",
          "Veja o personagem largando a régua que usava para medir todo mundo."),
    ]),
    dict(id="dwe_fracasso", tecnica="Fracasso como informação: o que esse erro me ensina", fonte=F_DWECK, nucleo="""
Para a mentalidade fixa, o fracasso diz quem você é. Para a mentalidade de crescimento, o fracasso só diz o que fazer a seguir.

Hoje vamos olhar para «ALVO» com olhos de aprendiz.

[pausa 4]

Traga a lembrança. Não precisa reviver a dor. Olhe como quem assiste a um vídeo, de longe.

[pausa 10]

Agora faça três perguntas, devagar.

O que eu fiz que funcionou?

[pausa 10]

O que eu faria diferente?

[pausa 10]

O que eu aprendi que eu não sabia antes?

[pausa 12]

Veja que esse momento não foi o fim. Foi uma aula. Talvez uma aula cara. Mas uma aula.

«IMAGEM»

[pausa 8]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("O Erro que Ensina: Projeto que Falhou", "Workflow", "um projeto que não deu certo",
          "Eu levo a lição e deixo a culpa.",
          "Veja-se escrevendo num caderno três lições do projeto, e fechando o caderno com um aceno."),
        I("O Erro que Ensina: Relação que Acabou", "Desamarrar", "uma relação que terminou",
          "Eu aprendi a me amar melhor com o que vivi.",
          "Veja-se agradecendo à pessoa, de longe, pelo que aprendeu, e seguindo em frente."),
        I("O Erro que Ensina: Falha da Equipe", "Institucional", "um erro da equipe ou da empresa",
          "Aqui o erro vira aprendizado, não punição.",
          "Veja a equipe reunida, sem apontar dedos, desenhando no quadro o que vão fazer diferente."),
    ]),
    dict(id="dwe_processo", tecnica="Elogiar o processo, não o talento (esforço, estratégia, progresso)", fonte=F_DWECK, nucleo="""
Carol Dweck mostrou que elogiar o talento deixa as pessoas com medo de errar. E que elogiar o esforço, a estratégia e o progresso as deixa corajosas.

Hoje você vai treinar esse olhar, em relação a «ALVO».

[pausa 4]

Lembre de uma situação recente em que alguém fez um bom trabalho. Pode ser você mesmo.

[pausa 8]

Em vez de pensar: ele é bom nisso, pense: que esforço ele fez? Que estratégia ele usou? Quanto ele melhorou desde a última vez?

[pausa 12]

Agora imagine as palavras que você vai dizer. Palavras que falam do caminho, não do dom.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 12]

Quem é elogiado pelo caminho, continua caminhando.

[pausa 6]""", intencoes=[
        I("Elogiar o Caminho: Líder que Forma", "Gestão", "o jeito de dar retorno para a equipe",
          "Eu reconheço o esforço e a estratégia de cada pessoa.",
          "Veja-se dizendo a alguém da equipe: gostei de como você testou outras saídas até achar essa."),
        I("Elogiar o Caminho: Comigo Mesmo", "Amor-próprio", "o jeito como você fala consigo mesmo",
          "Eu me orgulho de quanto eu já caminhei.",
          "Veja-se no espelho, dizendo: você insistiu, e olha onde chegou."),
        I("Elogiar o Caminho: Cultura da Empresa", "Institucional", "a cultura do lugar onde você trabalha",
          "Aqui se celebra quem aprende, não só quem acerta.",
          "Veja um mural na parede da empresa com as maiores lições do mês, não só os maiores números."),
    ]),
    dict(id="dwe_inspira", tecnica="Achar inspiração no sucesso dos outros, não ameaça", fonte=F_DWECK, nucleo="""
Quando alguém faz sucesso, a mentalidade fixa sente inveja ou ameaça. A mentalidade de crescimento pergunta: o que eu posso aprender com isso?

Pense em alguém que conseguiu «ALVO».

[pausa 8]

Note o primeiro sentimento que aparece. Talvez admiração. Talvez um aperto. Tudo bem. Só observe.

[pausa 8]

Agora troque a pergunta. Em vez de: por que ele e não eu? Pergunte: como ele fez isso?

[pausa 10]

Que hábitos ele tem? Que riscos ele correu? Quanto tempo ele levou?

[pausa 12]

O sucesso dele não tira nada de você. Ele mostra que é possível.

«IMAGEM»

{«FRASE»}

[pausa 15]""", intencoes=[
        I("O Sucesso do Outro é um Mapa", "Abertura de caminhos", "o caminho que você quer trilhar",
          "Se alguém chegou lá, existe um caminho. E eu posso achar o meu.",
          "Veja as pegadas dessa pessoa na areia, e você colocando os pés nelas, depois saindo para um lado só seu."),
        I("Sem Inveja, com Mapa: Dinheiro", "Prosperidade", "a prosperidade de alguém que você conhece",
          "A fartura do outro me mostra que a fartura existe.",
          "Veja-se conversando com essa pessoa, fazendo perguntas, anotando."),
        I("Sem Inveja, com Mapa: Colega", "Institucional", "o destaque de um colega de trabalho",
          "Quando o colega cresce, a equipe cresce.",
          "Veja-se dando os parabéns de coração e pedindo para ele te ensinar."),
    ]),
    dict(id="dwe_desafio", tecnica="Escolher o desafio: preferir a tarefa que faz crescer", fonte=F_DWECK, nucleo="""
Nas pesquisas de Carol Dweck, as pessoas de mentalidade de crescimento escolhem a tarefa mais difícil. Não porque gostam de sofrer. Porque gostam de crescer.

Hoje imagine uma escolha sobre «ALVO».

[pausa 4]

À sua esquerda, uma tarefa fácil. Você já sabe fazer. Vai sair bonito. Ninguém vai te ver errar.

[pausa 8]

À sua direita, uma tarefa difícil. Você não sabe direito. Talvez erre. Mas, se fizer, vai sair diferente do que entrou.

[pausa 8]

Sinta o medo da direita. E sinta também a curiosidade.

[pausa 8]

Agora escolha a direita. Dê um passo para esse lado.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]

O esforço não é sinal de que você não é capaz. É o próprio caminho da capacidade.

[pausa 6]""", intencoes=[
        I("Escolher o Difícil: Novo Cargo", "Abertura de caminhos", "uma oportunidade maior do que você",
          "Eu aceito o que me faz crescer.",
          "Veja-se dizendo sim à proposta e sentindo o frio na barriga virar animação."),
        I("Escolher o Difícil: A Tarefa do Dia", "Workflow", "a tarefa mais difícil da lista",
          "Eu começo pela tarefa que mais me ensina.",
          "Veja-se riscando da lista a tarefa mais pesada antes do almoço."),
        I("Escolher o Difícil: Liderar a Mudança", "Gestão", "uma mudança na equipe que ninguém quer puxar",
          "Eu puxo a mudança, mesmo sem ter todas as respostas.",
          "Veja-se na frente da equipe dizendo: eu não sei tudo, mas vamos descobrir juntos."),
    ]),
    dict(id="dwe_relacao", tecnica="Mentalidade de crescimento nas relações: sem culpa, crescer juntos", fonte=F_DWECK, nucleo="""
Mindset também fala de relações. Na mentalidade fixa, um problema na relação prova que a pessoa é ruim, ou que a relação não presta. Na de crescimento, o problema é algo para resolver a dois.

Hoje pense em «ALVO».

[pausa 6]

Lembre de um atrito recente. Veja a cena de longe.

[pausa 8]

Note se você está procurando um culpado. Você... ou o outro.

[pausa 8]

Agora largue a busca pelo culpado. Coloque o problema no meio da mesa, entre vocês dois, como um objeto.

[pausa 8]

Os dois olham para ele juntos. Não um contra o outro. Os dois contra o problema.

«IMAGEM»

[pausa 10]

{«FRASE»}

[pausa 15]""", intencoes=[
        I("Crescer a Dois", "Amarrar", "a relação com a pessoa amada",
          "Nós crescemos juntos, e o problema não nos separa.",
          "Veja os dois, lado a lado, segurando as mãos e olhando o problema encolher."),
        I("Crescer com a Família", "Amor-próprio", "a relação com alguém da família",
          "Eu não preciso vencer. Preciso entender.",
          "Veja-se sentado à mesa da cozinha com essa pessoa, ouvindo de verdade."),
        I("Crescer com o Sócio", "Gestão", "a relação com um sócio ou colega próximo",
          "Somos parceiros, não adversários.",
          "Veja os dois diante de um quadro branco, cada um desenhando uma parte da solução."),
    ]),
]
