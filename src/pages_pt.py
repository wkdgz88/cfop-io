"""Brazilian Portuguese versions of the guides and FAQ (built by build_pages.py into pt/).

Written for Brazil: "você", and the words Brazilian cubers actually use
(cubo mágico, montar, quina, meio, slot, par, faróis, alg). Algs, case names
(Sune, T perm...) and notation stay exactly as in English.
Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []
COMMON_Q = 'Perguntas comuns'


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'pt/guias/o-que-e-cfop/', 'O que é CFOP? O método para montar o cubo mágico rápido, passo a passo · cfop.io',
       'CFOP é o jeito mais popular de montar o cubo mágico rápido. Conheça as quatro etapas (Cruz, F2L, OLL e PLL) explicadas de um jeito fácil, quantos algoritmos você precisa, o que aprender primeiro, e treine cada etapa de graça.',
       'O que é CFOP?', 'As quatro etapas explicadas de um jeito fácil, quantos algoritmos você realmente precisa e por onde começar.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP é o jeito mais popular de montar o cubo mágico rápido. Ele resolve o cubo em quatro etapas: <b>Cruz, F2L, OLL e PLL</b>. O nome é só a primeira letra de cada etapa (em inglês).</p>
<p>A maioria dos cubistas mais rápidos do mundo usa esse método. É o próximo passo natural quando você já sabe montar o cubo com um método para iniciantes. Ainda não sabe? Leia <a href="{pg.link('pt/guias/como-montar-o-cubo-magico/')}">como montar o cubo mágico</a>, ou faça uma <a href="{pg.app('beginner')}">montagem guiada</a> com o seu próprio cubo.</p>

<h2>As quatro etapas num relance</h2>
<ol>
<li><b>Cruz (Cross).</b> Faça uma cruz branca embaixo, com cada meio combinando com o centro do lado. Sem algoritmos: é você quem pensa.</li>
<li><b>F2L (First Two Layers, as duas primeiras camadas).</b> Junte uma quina com o seu meio em cima e coloque o par no slot dele. Quatro pares e as duas camadas de baixo ficam prontas.</li>
<li><b>OLL (Orient the Last Layer, orientar a última camada).</b> Deixe toda a face de cima amarela. Os lados ainda podem estar misturados.</li>
<li><b>PLL (Permute the Last Layer, permutar a última camada).</b> Leve as peças de cima para o lugar certo. Pronto, resolvido.</li>
</ol>
<div class="note"><p>Os cubistas seguram o cubo com a cruz branca <b>embaixo</b> e o amarelo <b>em cima</b>. Todos os guias deste site usam essa posição.</p></div>

<h2>Etapa 1: Cruz</h2>
<p><b>Objetivo:</b> os quatro meios brancos embaixo, cada um combinando com o centro do lado.</p>
<p><b>Por que direto embaixo?</b> No método para iniciantes, primeiro você faz uma margarida em cima e depois desce cada pétala. No CFOP você pula a margarida e faz a cruz direto embaixo. Você economiza movimentos, e a face de cima fica à vista enquanto procura suas peças de F2L.</p>
<p><b>Como melhorar:</b></p>
<ul>
<li>Encontre os quatro meios brancos antes de girar qualquer coisa. Em competição você tem 15 segundos para olhar primeiro.</li>
<li>Resolva dois meios de uma vez quando eles já estiverem juntos.</li>
<li>Uma boa cruz leva 8 movimentos ou menos. Se a sua leva 15, vá mais devagar e planeje.</li>
<li>No começo é difícil porque você não vê a face de baixo. Isso passa em poucos dias.</li>
</ul>

<h2>Etapa 2: F2L (as duas primeiras camadas)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Inserção básica de F2L'), 'Um par pronto', 'Quina e meio juntos em cima. Coloque no slot:', F2L[1]['alg'], iso=True)}</div>
<p><b>Objetivo:</b> resolver as duas camadas de baixo ao mesmo tempo, uma quina e um meio de cada vez.</p>
<p><b>Por que é mais rápido:</b> o método para iniciantes coloca quatro quinas e depois quatro meios: oito tarefas. No F2L você junta cada quina com o seu meio primeiro, então são só quatro tarefas e muito menos movimentos.</p>
<p><b>Como aprender:</b> comece pelas 4 inserções básicas e depois aprenda a formar pares entendendo, sem decorar. Quase todos os cubistas fazem F2L assim; isso se chama F2L intuitivo. <a href="{pg.link('pt/guias/como-aprender-f2l/')}">Como aprender F2L</a> explica tudo, e você tem <a href="{pg.link('pt/algoritmos-f2l/')}">os 41 casos de F2L</a> quando quiser.</p>
<p><b>Experimente agora:</b> <a href="{pg.app('f2l-unl', ess=True)}">treine as 4 inserções básicas</a> com embaralhamentos sem fim.</p>

<h2>Etapa 3: OLL (orientar a última camada)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'A primeira OLL que quase todo mundo aprende:', sune['alg'])}</div>
<p><b>Objetivo:</b> deixar toda a face de cima amarela de uma vez.</p>
<p><b>Como aprender:</b> existem 57 casos de OLL, mas você começa com a <a href="{pg.link('pt/guias/oll-2-look/')}">OLL 2-look</a>: 3 algs para a cruz amarela e 7 para terminar a face. São 10 algs e eles resolvem qualquer caso. Mais tarde, troque pela <a href="{pg.link('pt/algoritmos-oll/')}">OLL completa</a>, poucos casos de cada vez.</p>
<p><b>Experimente agora:</b> <a href="{pg.app('unl', ess=True)}">treine os 7 casos de quinas</a>, ou deixe o <a href="{pg.app('learn')}">modo Aprender</a> ensinar alguns por dia.</p>

<h2>Etapa 4: PLL (permutar a última camada)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'A PLL mais famosa:', tperm['alg'])}</div>
<p><b>Objetivo:</b> levar as peças amarelas para o lugar certo, para que todos os lados combinem.</p>
<p><b>Como aprender:</b> comece com a <a href="{pg.link('pt/guias/pll-2-look/')}">PLL 2-look</a>: 2 algs para as quinas e 4 para os meios. Depois aprenda <a href="{pg.link('pt/algoritmos-pll/')}">as 21 PLL</a>. Quase todo mundo aprende a PLL completa antes da OLL completa: ela tem menos casos e você usa em quase toda montagem.</p>
<p><b>Experimente agora:</b> <a href="{pg.app('pll-unl', ess=True)}">treine as 6 PLL essenciais</a>.</p>

{go_box(pg, 'Treine cada etapa', 'O cfop.io ensina alguns casos por dia e revisa cada um logo antes de você esquecer. De graça e sem conta.', [('Treinar F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>Quantos algoritmos você precisa?</h2>
<p>Um algoritmo (ou "alg") é uma lista curta de movimentos, como {a("R U R' U'")}, que faz uma tarefa específica. O CFOP completo tem 57 algs de OLL e 21 de PLL. Você não precisa de todos para começar.</p>
<ul>
<li><b>Para começar:</b> OLL 2-look (10) e PLL 2-look (6). São 16 algs, e alguns bem curtinhos.</li>
<li><b>Depois:</b> a PLL completa, 21 algs.</li>
<li><b>Em seguida:</b> a OLL completa, 57 algs.</li>
<li><b>F2L:</b> 41 casos, mas dá para resolver quase todos entendendo em vez de decorar.</li>
</ul>

<h2>Seu caminho, com tempos aproximados</h2>
<p>Cada um vai no seu ritmo. Estes são tempos comuns que as pessoas alcançam em cada fase, treinando com regularidade.</p>
<ol>
<li><b>Método para iniciantes:</b> as primeiras montagens levam alguns minutos. Com treino, de 1 a 2 minutos.</li>
<li><b>Cruz embaixo, F2L intuitivo, OLL e PLL 2-look:</b> menos de um minuto, e depois perto dos 30 segundos.</li>
<li><b>PLL completa e F2L melhor:</b> muitas vezes de 20 a 30 segundos.</li>
<li><b>OLL completa e bom look-ahead:</b> menos de 20 segundos, e mais rápido com o tempo.</li>
</ol>
<p>A velocidade vem principalmente do F2L. Procurar o seu próximo par enquanto resolve o atual (look-ahead) economiza mais tempo do que aprender algs novos. Os melhores do mundo têm médias abaixo de 5 segundos. Para um plano em cada nível, veja <a href="{pg.link('pt/guias/como-ficar-mais-rapido/')}">como ficar mais rápido</a>, e anote seus tempos no <a href="{pg.link('pt/timer/')}">cronômetro grátis</a>.</p>

<h2>CFOP, Roux e ZZ</h2>
<p>O CFOP não é o único método de speedcubing. Os outros dois grandes são:</p>
<ul>
<li><b>Roux</b> monta dois blocos 1x2x3, um à esquerda e outro à direita, e depois termina a camada do meio e a de cima. Usa menos movimentos e menos algoritmos, mas mais giros da camada do meio (movimentos M).</li>
<li><b>ZZ</b> começa orientando todos os meios, então você resolve o resto só com giros da esquerda, da direita e de cima.</li>
</ul>
<p>Com os três dá para ficar abaixo de 10 segundos. Para quase todo mundo, o CFOP é o melhor para começar, porque tem muito mais tutoriais, algoritmos e ferramentas de treino. Próximos passos: <a href="{pg.link('pt/guias/como-ficar-mais-rapido/')}">como ficar mais rápido</a> e <a href="{pg.link('pt/guias/como-planejar-a-cruz/')}">como planejar a cruz</a>.</p>

<h2>Quem criou o CFOP?</h2>
<p>O CFOP também é chamado de <b>método Fridrich</b>, por causa de Jessica Fridrich. Ela publicou a versão dela na internet em 1997 e ajudou a deixá-lo popular. Muitos cubistas contribuíram com as ideias das etapas.</p>

<h2>{COMMON_Q}</h2>
<h3>O CFOP é o método mais rápido?</h3><p>É o método mais popular entre os cubistas mais rápidos, e muitos recordes mundiais foram batidos com ele. Outros métodos, como Roux e ZZ, também são muito rápidos. Para a maioria das pessoas, o CFOP é o que tem mais material de ajuda, então é o mais fácil de aprender.</p>
<h3>É difícil aprender CFOP?</h3><p>Não é mais difícil que o método para iniciantes, só mais longo. Comece com 16 algs e F2L intuitivo. O resto você aprende com alguns casos por dia.</p>
<h3>Crianças podem aprender CFOP?</h3><p>Sim. Muitos dos cubistas mais rápidos começaram ainda crianças. Se você sabe montar o cubo com o método para iniciantes, já está pronto.</p>
<h3>O que aprender depois do CFOP?</h3><p>Muitos cubistas rápidos acrescentam COLL ou ZBLL, que resolvem mais da última camada de uma vez. São grupos grandes, então aprenda só quando já souber bem a OLL e a PLL completas.</p>
"""


@guide('guides/cube-notation/', 'pt/guias/notacao-do-cubo/', 'Notação do cubo mágico: o que significam R, U, F, R\' e mais · cfop.io',
       'Guia simples de notação: o que significam R, U, F, L, D e B, o que querem dizer \' e 2, os movimentos largos (wide), a camada M e as rotações x, y, z.',
       'Como ler os movimentos do cubo', 'O que significam R, U, F e R\', mais os movimentos largos (wide) e as rotações.')
def g_notation(pg):
    return f'''
<p class="lede">Os algoritmos são escritos com letras. Cada letra é um giro de uma face do cubo. Com seis letras e dois símbolos você consegue ler quase qualquer alg.</p>

<h2>Primeiro, segure o cubo</h2>
<p>Segure o cubo com uma face virada para você. Essa é a face da <b>frente</b>. As letras são lidas a partir de onde você está olhando. No CFOP normalmente o amarelo fica em cima.</p>

<h2>As seis faces</h2>
<p>As letras vêm do inglês e são usadas do mesmo jeito no mundo todo:</p>
<ul>
<li>{a("R")} Direita (Right)</li>
<li>{a("L")} Esquerda (Left)</li>
<li>{a("U")} Cima (Up)</li>
<li>{a("D")} Baixo (Down)</li>
<li>{a("F")} Frente (Front), a face que olha para você</li>
<li>{a("B")} Trás (Back)</li>
</ul>
<p>Uma letra sozinha significa: gire essa face um quarto de volta no <b>sentido horário</b>, como se você estivesse olhando para ela de frente.</p>
<div class="note"><p>Dica para {a("R")}: a parte da frente da face direita sobe, indo para longe de você por cima. Para {a("U")}: a parte da frente da face de cima vai para a <b>esquerda</b>.</p></div>

<h2>Os dois símbolos</h2>
<ul>
<li><b>' (fala-se "linha")</b> significa girar ao contrário, no sentido anti-horário. {a("R'")} ("R linha") faz a parte da frente da face direita <b>descer</b>.</li>
<li><b>2</b> significa girar duas vezes (meia volta). {a("U2")} é o mesmo que {a("U U")}. Tanto faz para qual lado.</li>
</ul>
<p>Então {a("R U R' U'")} é: direita para cima, cima para a esquerda, direita para baixo, cima para a direita. Os cubistas chamam isso de "sexy move", e ele aparece em um monte de algs.</p>
{go_box(pg, 'Teste com um caso de verdade', 'Escolha qualquer caso no cfop.io, leia o alg e faça devagar no seu cubo.', [('Começar com OLL', pg.app('oll'))])}

<h2>Movimentos largos (wide)</h2>
<p>Uma letra minúscula significa girar duas camadas juntas: a face e a camada do meio que fica ao lado dela.</p>
<ul>
<li>{a("r")} é R mais a camada do meio. Alguns sites escrevem {a("Rw")}.</li>
<li>{a("f")} é F mais a camada do meio que fica atrás dela. Você vai ver isso na OLL 2-look.</li>
</ul>

<h2>A camada do meio</h2>
<ul>
<li>{a("M")} gira a camada do meio entre L e R. Ela gira igual a {a("L")}: a parte da frente <b>desce</b>.</li>
<li>{a("E")} é a camada do meio entre U e D, e {a("S")} a que fica entre F e B. Você quase não vai precisar delas.</li>
</ul>

<h2>Girar o cubo inteiro</h2>
<ul>
<li>{a("x")} gira o cubo inteiro como {a("R")}.</li>
<li>{a("y")} gira o cubo inteiro como {a("U")}.</li>
<li>{a("z")} gira o cubo inteiro como {a("F")}.</li>
</ul>
<p>As rotações não mudam o quebra-cabeça. Só mudam qual face está olhando para você.</p>
'''


@guide('guides/2-look-oll/', 'pt/guias/oll-2-look/', 'OLL 2-look (OLL em 2 etapas): os 10 algoritmos com imagens · cfop.io',
       'Aprenda a OLL 2-look: 3 algoritmos para fazer a cruz amarela e 7 para terminar a face amarela do cubo mágico. Com imagens, explicações simples e um treinador grátis.',
       'OLL 2-look', 'Deixe a face de cima amarela com 10 algs. Comece por aqui antes da OLL completa.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">A OLL é a etapa em que você deixa toda a face de cima amarela. A OLL completa tem 57 casos. A OLL 2-look (OLL em 2 etapas) faz isso em duas etapas menores com só 10 algoritmos.</p>
<ol><li><b>Etapa 1:</b> faça uma cruz amarela (3 algs).</li><li><b>Etapa 2:</b> vire as quinas amarelas para cima (7 algs).</li></ol>
<p>Segure o cubo com o amarelo em cima. Nas imagens você vê a face de cima, olhando por cima. Os quadrados amarelos são adesivos amarelos. Os cinzas são de qualquer outra cor. As tirinhas em volta são os adesivos dos lados, virados para fora.</p>

<h2>Etapa 1: a cruz amarela</h2>
<p>Olhe só para os quatro <b>meios</b> de cima (a peça do meio de cada lado). Esqueça as quinas por enquanto, elas aparecem apagadas nas imagens. Você vai ver uma destas três formas.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Linha amarela'), 'Linha', 'Deixe a linha da esquerda para a direita.', LINE)}
{case_card(oll_svg(P_ELL, 'Forma de L amarela'), 'Forma de L', 'Coloque o L atrás à esquerda, como na imagem.', ELL)}
{case_card(oll_svg(P_DOT, 'Ponto amarelo'), 'Ponto', 'Faça uma vez o alg da linha. Agora você tem um L ou uma linha, então faça o alg dele.', DOT)}
</div>
<p>Para o ponto, você também pode fazer de uma vez o alg longo que está embaixo dele. É o alg da linha seguido da mesma coisa com um {a("f")} largo (wide).</p>
<p>Os três algs usam a mesma ideia: {a("F")}, um movimento curto e depois {a("F'")}. Se você sabe {a("R U R' U'")}, já sabe quase tudo.</p>
{go_box(pg, 'Já fez a cruz?', 'Agora treine os 7 casos de quinas. O cfop.io dá embaralhamentos sem fim só com esses 7.', [('Treinar os 7 essenciais', pg.app('unl', ess=True)), ('Aprender um por um', pg.app('learn'))])}

<h2>Etapa 2: a face amarela (7 casos)</h2>
<p>Agora você tem a cruz amarela. Conte quantas quinas já estão com o amarelo para cima: <b>nenhuma</b>, <b>uma</b> ou <b>duas</b>. Isso diz em qual grupo procurar.</p>
<ul>
<li><b>Uma quina para cima:</b> Sune ou Antisune. São os dois primeiros que você deve aprender.</li>
<li><b>Nenhuma quina para cima:</b> H ou Pi. Repare onde estão os adesivos amarelos dos lados.</li>
<li><b>Duas quinas para cima:</b> U, T ou L.</li>
</ul>
<p>Gire a face de cima (com {a("U")}) até ficar igual a uma imagem e faça o alg.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Travou?</b> Se for aprender um alg só, que seja o Sune. Você resolve qualquer um destes 7 casos fazendo o Sune, olhando de novo e repetindo. Só demora um pouco mais.</p></div>

<h2>E depois?</h2>
<p>Quando a OLL 2-look estiver fácil, aprenda a <a href="{pg.link('pt/guias/pll-2-look/')}">PLL 2-look</a>. Depois disso, quase todo mundo aprende a <a href="{pg.link('pt/algoritmos-pll/')}">PLL completa</a> antes da <a href="{pg.link('pt/algoritmos-oll/')}">OLL completa</a>, porque ela tem menos casos e cada alg economiza mais tempo.</p>
{go_box(pg, 'Treine a OLL 2-look', 'O modo Aprender começa justamente com esses 7 casos, alguns por dia, e revisa cada um antes que você esqueça.', [('Começar a aprender', pg.app('learn')), ('Ver as 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'pt/guias/pll-2-look/', 'PLL 2-look (PLL em 2 etapas): os 6 algoritmos que você precisa · cfop.io',
       'Aprenda a PLL 2-look: troque as quinas com a T perm ou a Y perm e depois arrume os meios com Ua, Ub, H ou Z perm. Com imagens e um treinador grátis para o cubo mágico.',
       'PLL 2-look', 'Termine o cubo com 6 algs: 2 para as quinas e 4 para os meios.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Faróis em um lado só. Coloque-os à <b>esquerda</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'Nenhum lado tem faróis. Faça de qualquer lado.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'Um lado está resolvido. Coloque-o <b>atrás</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Um lado resolvido, atrás. Os meios giram no outro sentido.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Nenhum lado resolvido. Cada meio está no lado oposto ao lugar certo dele.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Nenhum lado resolvido. Os meios trocam com o vizinho. Segure como na imagem.', PLL['Z']))
    return f'''
<p class="lede">A PLL é a última etapa. A face de cima já está amarela, e agora você leva as peças de cima para o lugar certo. A PLL completa tem 21 casos. A PLL 2-look (PLL em 2 etapas) faz isso em duas etapas com só 6 algs.</p>
<ol><li><b>Etapa 1:</b> posicione as quinas (2 algs).</li><li><b>Etapa 2:</b> posicione os meios (4 algs).</li></ol>
<p>As imagens mostram a face de cima vista de cima, com os adesivos dos lados da camada de cima em volta.</p>

<h2>Etapa 1: as quinas</h2>
<p>Procure <b>faróis</b> nos lados da camada de cima: duas quinas do mesmo lado com a mesma cor. Gire a face de cima para conferir os quatro lados.</p>
<ul>
<li><b>Faróis em todos os lados:</b> as quinas já estão certas. Vá para a etapa 2.</li>
<li><b>Faróis em um lado:</b> coloque-os à esquerda e faça a T perm.</li>
<li><b>Sem faróis:</b> faça a Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Depois desta etapa, talvez você precise girar a face de cima com {a("U")} para alinhar as quinas com os lados.</p>

<h2>Etapa 2: os meios</h2>
<p>Agora todos os lados têm faróis. Procure um lado que esteja <b>completo</b> (os três adesivos iguais).</p>
<ul>
<li><b>Um lado completo:</b> é uma U perm. Coloque o lado completo atrás.</li>
<li><b>Nenhum lado completo:</b> H perm ou Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>No final, gire a face de cima com {a("U")} se precisar, e pronto.</p>
<div class="note"><p><b>Não sabe se é Ua ou Ub?</b> Faça a Ua. Se o cubo não ficar resolvido, faça a Ua de novo. Duas Ua valem uma Ub.</p></div>
{go_box(pg, 'Treine a PLL 2-look', 'Treine só esses 6 casos com embaralhamentos sem fim, ou aprenda aos poucos.', [('Treinar as 6 essenciais', pg.app('pll-unl', ess=True)), ('Aprender uma por uma', pg.app('pll-learn'))])}

<h2>E depois?</h2>
<p>Aprenda o resto da <a href="{pg.link('pt/algoritmos-pll/')}">PLL</a> aos poucos. Boas próximas são Aa, Ab, Jb e Ja, porque são curtas e aparecem bastante. O modo Aprender do treinador segue uma ordem parecida.</p>
{go_box(pg, 'As 21 PLL', 'Veja cada caso com o seu algoritmo e escolha os que quer treinar.', [('Abrir a biblioteca de PLL', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Quina em cima com o branco para a direita.', 2: 'Quina em cima com o branco para a frente.',
            3: 'Quina em cima com o branco para a frente.', 4: 'Quina em cima com o branco para a direita.'}


@guide('guides/how-to-learn-f2l/', 'pt/guias/como-aprender-f2l/', 'Como aprender F2L: as 4 inserções básicas e como formar pares · cfop.io',
       'Guia de F2L para iniciantes no cubo mágico: o que é F2L, as 4 inserções básicas, como juntar quina e meio, e como treinar os 41 casos.',
       'Como aprender F2L', 'As 4 inserções básicas, como os pares se formam e como treinar.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Inserção'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L significa First Two Layers: as duas primeiras camadas. Depois da cruz, você resolve as duas camadas de baixo ao mesmo tempo, uma quina e um meio de cada vez. É a maior etapa do CFOP e onde vai a maior parte do seu tempo.</p>

<h2>A ideia</h2>
<p>Cada slot entre dois centros laterais precisa de uma quina (com branco) e de um meio. Em vez de colocar os dois separados:</p>
<ol><li>encontre a quina e o meio dela,</li><li>junte os dois em cima para formar um <b>par</b>,</li><li>coloque o par no slot dele.</li></ol>
<p>Faça isso quatro vezes e as duas primeiras camadas ficam prontas.</p>

<h2>Comece com as 4 inserções básicas</h2>
<p>São os casos em que o par já está formado, ou quase. Aprenda esses primeiro: a maioria dos outros casos de F2L termina em um deles. As imagens mostram o slot da frente à direita.</p>
<div class="cases">{cards}</div>
<p>Um {a("y'")} no começo de um alg significa girar o cubo inteiro antes de começar, para que outro slot fique na frente à direita. Alguns cubistas fazem {a("F' U' F")} em vez de {a("y' R' U' R")}. Os dois jeitos funcionam.</p>
{go_box(pg, 'Treine as 4 inserções básicas', 'O cfop.io mostra o par e você coloca no slot. Embaralhamentos sem fim, em qualquer slot.', [('Treinar as inserções', pg.app('f2l-unl', ess=True)), ('Aprender F2L', pg.app('f2l-learn'))])}

<h2>Forme os pares você mesmo</h2>
<p>Quase todos os casos de F2L podem ser resolvidos pensando em vez de decorando. Algumas dicas:</p>
<ul>
<li><b>Tire o meio do caminho.</b> Gire a face de cima para que o meio não fique em cima do slot que você quer usar.</li>
<li><b>Use um slot vazio.</b> Tire um par com {a("R U R'")} ou {a("R U' R'")}, posicione e coloque de volta.</li>
<li><b>Monte uma inserção básica.</b> Seu objetivo é sempre transformar o caso em um dos 4 lá de cima.</li>
<li><b>Vá devagar.</b> Devagar e sem pausas é mais rápido do que correndo com paradas longas. Isso se chama look-ahead.</li>
</ul>

<h2>Quando aprender algoritmos de F2L</h2>
<p>Existem 41 casos de F2L. Você não precisa decorar todos. Quando já souber formar pares sozinho, procure os casos que parecem lentos ou estranhos, como quando as duas peças já estão presas num slot. Veja <a href="{pg.link('pt/algoritmos-f2l/')}">os 41 algoritmos de F2L</a> com imagens.</p>
{go_box(pg, 'Veja os 41 casos', 'Cada um tem o seu alg, uma imagem e funciona em qualquer um dos quatro slots.', [('Abrir a biblioteca de F2L', pg.app('f2l-lib')), ('Aprender F2L', pg.app('f2l-learn'))])}
'''


# ---------- ficar mais rápido (respostas para as buscas mais comuns) ----------
@guide('guides/how-to-get-faster/', 'pt/guias/como-ficar-mais-rapido/', 'Como ficar mais rápido no cubo mágico: um plano simples para cada nível · cfop.io',
       'Como ficar mais rápido no cubo mágico: menos pausas, planeje a cruz, aprenda o CFOP 2-look e depois o completo, e treine os algs até saírem sozinhos. Um plano para cada tempo.',
       'Como ficar mais rápido no cubo mágico', 'Para onde o seu tempo realmente vai e o que aprender a seguir em cada nível.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">Quase todo o tempo se perde em <b>pausas</b>, não em girar devagar. Para ficar mais rápido, aprenda o CFOP uma etapa de cada vez, planeje a cruz antes de começar, procure a próxima peça enquanto gira e treine os algoritmos até não precisar pensar neles.</p>

<h2>Para onde vai o seu tempo</h2>
<p>Grave uma montagem sua e assista. Você vai ver momentos em que as mãos param enquanto os olhos procuram a próxima peça. Essas paradas somam mais tempo do que os giros. Então o jeito mais rápido de melhorar não é girar mais rápido. É parar menos.</p>

<h2>O que aprender a seguir, de acordo com o seu tempo</h2>
<h3>Mais de 1 minuto</h3>
<p>Pegue o jeito do <a href="{L('pt/guias/como-montar-o-cubo-magico/')}">método para iniciantes</a> e depois troque a última camada pela <a href="{L('pt/guias/oll-2-look/')}">OLL 2-look</a> e pela <a href="{L('pt/guias/pll-2-look/')}">PLL 2-look</a>. São 16 algs curtos, e é o maior salto que você vai dar.</p>
<h3>De 1 minuto a 40 segundos</h3>
<p>Troque as primeiras camadas do método para iniciantes pelo <a href="{L('pt/guias/como-aprender-f2l/')}">F2L</a>: junte uma quina com o seu meio e coloque os dois juntos. Comece a fazer a cruz embaixo para ver as peças que vêm depois.</p>
<h3>De 40 a 25 segundos</h3>
<p>Aprenda a <a href="{L('pt/algoritmos-pll/')}">PLL completa</a> (21 algs). Ela aparece em toda montagem, então a diferença aparece rápido. Treine <a href="{L('pt/guias/como-planejar-a-cruz/')}">planejar a cruz inteira</a> na inspeção.</p>
<h3>De 25 a 15 segundos</h3>
<p>Aprenda a <a href="{L('pt/algoritmos-oll/')}">OLL completa</a> aos poucos e treine o look-ahead no F2L: gire devagar o bastante para nunca parar.</p>
<h3>Menos de 15 segundos</h3>
<p>Agora os detalhes contam: algs melhores para os casos chatos de F2L, menos rotações do cubo e montar com qualquer cor embaixo.</p>

<h2>Cinco hábitos que deixam você mais rápido em qualquer nível</h2>
<ol>
<li><b>Vá devagar para ir rápido.</b> Faça algumas montagens na metade da velocidade, sem nenhuma pausa. Parece lento, mas os seus tempos caem.</li>
<li><b>Use a inspeção.</b> Em competição você tem 15 segundos para olhar antes de começar. Use para planejar a cruz.</li>
<li><b>Treine, não só assista.</b> Ver um alg uma vez ensina. Lembrar dele de novo e de novo é o que faz ele ficar.</li>
<li><b>Treine a parte lenta.</b> Cronometre cada etapa. Se o F2L leva metade do seu tempo, treine F2L.</li>
<li><b>Arrume um speedcube.</b> Um speedcube magnético gira macio e não trava. Sozinho ele não deixa você rápido, mas um cubo velho e duro segura você.</li>
</ol>
{go_box(pg, 'Treine a etapa que segura você', 'O modo Aprender ensina alguns casos por dia e revisa cada um antes que você esqueça. De graça e sem conta.', [('Treinar F2L', pg.app('f2l')), ('Treinar OLL', pg.app('oll')), ('Treinar PLL', pg.app('pll'))])}
''' + _alg_faq([('Quanto tempo leva para ficar abaixo de 1 minuto?', 'Com algumas sessões curtas por semana, quase todo mundo vai da primeira montagem para menos de um minuto em algumas semanas, quando aprende a OLL e a PLL 2-look.'),
                ('Preciso aprender todos os algoritmos para ser rápido?', 'Não. Com a OLL 2-look, a PLL completa e o F2L intuitivo, muita gente fica abaixo de 20 segundos. A OLL completa ajuda mais a partir daí.'),
                ('Um cubo melhor deixa você mais rápido?', 'Um pouco. Um speedcube magnético é mais macio e estável que um cubo de loja de brinquedos e ajuda você a girar sem travar. Treinar importa muito mais.')]) + \
        f'<p>Quer acompanhar o seu progresso? Use o <a href="{L("pt/timer/")}">cronômetro grátis</a>.</p>'


@guide('guides/how-to-plan-the-cross/', 'pt/guias/como-planejar-a-cruz/', 'Como fazer a cruz do cubo mágico: planeje em 8 movimentos ou menos · cfop.io',
       'Como planejar e fazer a cruz branca do cubo mágico mais rápido: planeje na inspeção, faça embaixo e em 8 movimentos ou menos. Dicas e exercícios simples para iniciantes.',
       'Como planejar a cruz', 'Planeje antes de começar, faça embaixo, em 8 movimentos ou menos.')
def g_cross(pg):
    return f'''
<p class="lede">A cruz é a primeira etapa do CFOP: os quatro meios brancos em volta do centro branco, cada um combinando com o centro do seu lado. Qualquer cruz pode ser feita em <b>8 movimentos ou menos</b>, e os bons cubistas planejam a cruz inteira antes de começar a girar.</p>

<h2>Faça embaixo</h2>
<p>No começo, muita gente faz a cruz em cima para conseguir ver. No CFOP ela é feita <b>embaixo</b>, porque a próxima etapa, o F2L, é montada em cima dela. Se você sempre deixa o branco embaixo, nunca precisa virar o cubo depois da cruz. Leva alguns dias e depois fica natural.</p>

<h2>Como planejar, passo a passo</h2>
<ol>
<li><b>Encontre os quatro meios brancos.</b> Antes de girar qualquer coisa, veja onde está cada um.</li>
<li><b>Planeje os dois primeiros.</b> Escolha dois meios fáceis de descer e pense nos movimentos.</li>
<li><b>Acompanhe os outros.</b> Repare onde os dois últimos vão parar depois dos seus primeiros movimentos.</li>
<li><b>Faça sem parar.</b> Faça a cruz inteira de uma vez, com os olhos já procurando o primeiro par de F2L.</li>
</ol>
<p>No começo, não se preocupe em planejar os quatro. Planejar dois já é um ótimo começo. Em competição você tem 15 segundos para olhar o cubo antes de começar. Isso se chama inspeção, e é quando você planeja a cruz.</p>

<h2>Dicas para uma cruz mais curta</h2>
<ul>
<li><b>Posicione os meios uns em relação aos outros.</b> Se dois meios brancos estão juntos e na ordem certa, dá para colocar os dois de uma vez.</li>
<li><b>Alinhe os centros no final.</b> Você pode montar a cruz com os meios na ordem certa e girar a camada de baixo uma vez no final para alinhar tudo.</li>
<li><b>Conte os seus movimentos.</b> Se a sua cruz costuma passar de 8 movimentos, havia um caminho mais curto. Repita o mesmo embaralhamento e procure.</li>
</ul>

<h2>Um exercício simples</h2>
<p>Embaralhe, olhe por 15 segundos, feche os olhos e tente fazer a cruz sem olhar. Abra os olhos e confira. No começo você vai errar muito, e a ideia é essa: isso treina você a planejar em vez de reagir.</p>
{go_box(pg, 'Próximo: as duas primeiras camadas', 'Depois da cruz vem o F2L, onde vai a maior parte do seu tempo. Treine com embaralhamentos sem fim.', [('Aprender F2L', pg.app('f2l-learn')), ('Guia de F2L', pg.link('pt/guias/como-aprender-f2l/'))])}
''' + _alg_faq([('Quantos movimentos a cruz deve ter?', 'Qualquer cruz pode ser feita em 8 movimentos ou menos, e a cruz branca mais curta leva em média uns 6 movimentos. Se as suas costumam levar 10 ou mais, treine o planejamento.'),
                ('Preciso fazer a cruz embaixo?', 'Sim, para o CFOP. Com a cruz embaixo você vê as peças que precisa para o F2L e não precisa virar o cubo depois.'),
                ('Com qual cor eu começo?', 'Quase todo mundo começa com o branco, e tudo bem. Alguns cubistas rápidos começam com qualquer cor, o que dá uma cruz mais fácil com mais frequência. Isso fica para depois.')])


@guide('guides/good-rubiks-cube-time/', 'pt/guias/tempo-bom-no-cubo-magico/', 'Qual é um bom tempo no cubo mágico? Tempos médios por nível · cfop.io',
       'Qual é um bom tempo no cubo mágico? Menos de 1 minuto é bom para um iniciante, menos de 30 segundos é rápido e menos de 20 é muito bom. Tempos por nível e como chegar no próximo.',
       'Qual é um bom tempo no cubo mágico?', 'Tempos típicos por nível e o que aprender para chegar no próximo.')
def g_goodtime(pg):
    rows = [('Primeira montagem', 'muitas vezes de 5 a 30 minutos', 'Totalmente normal. Você está seguindo os passos pela primeira vez.'),
            ('Método para iniciantes', 'de 1 a 2 minutos', 'Você monta sem olhar nada.'),
            ('OLL e PLL 2-look', 'de 40 segundos a 1 minuto', 'Você já usa as primeiras etapas do CFOP.'),
            ('PLL completa, um pouco de F2L', 'de 25 a 40 segundos', 'Mais rápido que quase todo mundo que você conhece.'),
            ('CFOP completo', 'menos de 20 segundos', 'Muito bom. Muitos cubistas amadores buscam o "sub-20".'),
            ('Melhores competidores', 'menos de 7 segundos de média', 'Anos de treino todo dia.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Para um iniciante, montar o cubo em <b>menos de 1 minuto</b> é um bom tempo. Menos de 30 segundos é rápido e menos de 20 é muito bom. Os melhores do mundo conseguem montar em menos de 3 segundos, mas isso leva anos.</p>

<h2>Tempos por nível</h2>
<p>São tempos típicos e aproximados. Cada um aprende no seu ritmo.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Nível</th><th>Tempo típico</th><th>O que significa</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>O que significam "sub-20" e "ao5"</h2>
<p><b>Sub-20</b> significa "menos de 20 segundos". Os cubistas usam isso para as suas metas: sub-1 (minuto), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> significa "média de 5" (average of 5). Você faz 5 montagens, tira a melhor e a pior e faz a média das 3 do meio. É assim que se classifica em competição, porque uma montagem de sorte não conta muito. <b>ao12</b> é a mesma coisa com 12.</p>

<h2>Como chegar no próximo nível</h2>
<p>O salto de iniciante para rápido é principalmente aprender o <a href="{L('pt/guias/o-que-e-cfop/')}">CFOP</a> uma etapa de cada vez e treinar sem pausas. Veja <a href="{L('pt/guias/como-ficar-mais-rapido/')}">como ficar mais rápido</a> para um plano em cada nível.</p>
{go_box(pg, 'Descubra o seu tempo', 'Um cronômetro grátis com embaralhamentos, ao5 e ao12. Seus tempos ficam no seu aparelho.', [('Abrir o cronômetro', L('pt/timer/')), ('Ficar mais rápido', L('pt/guias/como-ficar-mais-rapido/'))])}
''' + _alg_faq([('Qual é um bom tempo para um iniciante?', 'Menos de 1 minuto é uma boa meta para um iniciante. Menos de 2 minutos com o método para iniciantes já está ótimo.'),
                ('Qual é o tempo médio para montar o cubo mágico?', 'Quase todo mundo que aprende com o método para iniciantes leva de 1 a 2 minutos. Quem aprende CFOP costuma ficar abaixo de 30 segundos.'),
                ('30 segundos é um bom tempo?', 'Sim. Montar em 30 segundos é mais rápido que quase qualquer pessoa que sabe montar o cubo. A próxima meta é o sub-20.')])


INDEX = ('pt/guias/', 'Guias de CFOP para o cubo mágico: notação, F2L, OLL e PLL 2-look · cfop.io',
         'Guias curtos e simples do método CFOP para o cubo mágico: o que é CFOP, como ler os movimentos, como montar o cubo mágico, F2L, OLL 2-look e PLL 2-look.',
         'Guias', 'Guias curtos do método CFOP, escritos para qualquer pessoa conseguir seguir. Cada um termina com um botão que leva você direto para o treino.',
         'Tem uma dúvida rápida? Veja as <a href="{faq}">perguntas frequentes</a>.')

FAQ_PAGE = ('pt/perguntas-frequentes/', 'Perguntas frequentes sobre CFOP e o cubo mágico: algoritmos, OLL e PLL 2-look, tempos e mais · cfop.io',
            'Respostas rápidas sobre o método CFOP: o que significa, quantos algoritmos tem, OLL e PLL 2-look, o que aprender primeiro e como o cfop.io funciona.',
            'Perguntas frequentes', 'Respostas rápidas sobre o CFOP e sobre este site. Para ajuda passo a passo, veja os <a href="{guides}">guias</a>.',
            ('Pronto para treinar?', 'Escolha uma etapa e comece. Não precisa de conta.'))


def faq_items(pg):
    L = pg.link
    return [
        ('O que significa CFOP?',
         f'<p>Cross (cruz), F2L (First Two Layers, as duas primeiras camadas), OLL (Orient the Last Layer, orientar a última camada) e PLL (Permute the Last Layer, permutar a última camada). São as quatro etapas do método, em ordem. <a href="{L("pt/guias/o-que-e-cfop/")}">Mais sobre o CFOP</a>.</p>'),
        ('O CFOP serve para iniciantes?',
         f'<p>Sim, assim que você souber montar o cubo com um método para iniciantes. Comece fazendo a cruz embaixo, aprenda as 4 inserções básicas de F2L e depois a <a href="{L("pt/guias/oll-2-look/")}">OLL 2-look</a> e a <a href="{L("pt/guias/pll-2-look/")}">PLL 2-look</a>. São só 16 algs para começar.</p>'),
        ('Quantos algoritmos o CFOP tem?',
         '<p>O CFOP completo tem 57 casos de OLL e 21 de PLL, ou seja, 78 algs para a última camada. O F2L tem 41 casos, mas quase todo mundo resolve entendendo em vez de decorar. A versão curta, OLL e PLL 2-look, precisa de 16 algs.</p>'),
        ('O que é a OLL 2-look?',
         f'<p>Um jeito de fazer a OLL em duas etapas em vez de uma: primeiro você faz uma cruz amarela (3 algs) e depois vira as quinas amarelas (7 algs). Também é chamada de OLL em 2 etapas. <a href="{L("pt/guias/oll-2-look/")}">Veja os 10 com imagens</a>.</p>'),
        ('O que é a PLL 2-look?',
         f'<p>A PLL em duas etapas: primeiro as quinas (T perm ou Y perm) e depois os meios (Ua, Ub, H ou Z perm). 6 algs no total. <a href="{L("pt/guias/pll-2-look/")}">Ver o guia</a>.</p>'),
        ('O que aprender primeiro, a OLL completa ou a PLL completa?',
         '<p>A maioria aprende a PLL completa primeiro. São só 21 casos, aparecem em toda montagem e os algs são fáceis de reconhecer. Depois aprenda a OLL completa aos poucos.</p>'),
        ('Qual a diferença entre OLL e PLL?',
         '<p>A OLL deixa toda a face de cima de uma cor só (amarelo). Depois a PLL leva essas peças amarelas para o lugar certo, para que os lados combinem e o cubo fique resolvido.</p>'),
        ('Quanto tempo leva para aprender CFOP?',
         '<p>Depende de quanto você treina. Muita gente aprende a OLL e a PLL 2-look em uma ou duas semanas de treinos curtos todo dia. A OLL e a PLL completas costumam levar alguns meses. Aprender 2 ou 3 casos novos por dia e revisar os antigos funciona melhor do que tentar decorar tudo de uma vez.</p>'),
        ('Qual é um bom tempo com CFOP?',
         '<p>Ficar abaixo de um minuto é um ótimo primeiro objetivo. Com a última camada em 4 etapas e um F2L fluido, muita gente fica abaixo de 30 segundos. Os melhores do mundo têm médias de uns 4 ou 5 segundos.</p>'),
        ('Preciso de um speedcube?',
         '<p>Não, mas ajuda muito. Um speedcube magnético barato gira muito mais macio que um cubo mágico velho de loja de brinquedos, então os algs saem mais fácil.</p>'),
        ('O que significam R, U e R\'?',
         f'<p>São movimentos. R gira a face direita e U a de cima. Um \' (linha) significa girar ao contrário, e um 2 significa girar duas vezes. <a href="{L("pt/guias/notacao-do-cubo/")}">Guia completo de notação</a>.</p>'),
        ('Como montar o cubo mágico pela primeira vez?',
         f'<p>Use um método para iniciantes: monte camada por camada, começando por uma cruz branca. Leia <a href="{L("pt/guias/como-montar-o-cubo-magico/")}">como montar o cubo mágico</a> em 8 passos, ou faça uma <a href="{pg.app("beginner")}">montagem guiada</a> com o seu próprio cubo e um cubo em 3D que mostra cada movimento.</p>'),
        ('Onde estão todos os algoritmos de OLL, PLL e F2L?',
         f'<p>Cada caso está na sua página com uma imagem: <a href="{L("pt/algoritmos-oll/")}">os 57 algoritmos OLL</a>, <a href="{L("pt/algoritmos-pll/")}">os 21 algoritmos PLL</a> e <a href="{L("pt/algoritmos-f2l/")}">os 41 algoritmos F2L</a>. Cada alg foi conferido com um simulador.</p>'),
        ('O que é F2L?',
         f'<p>F2L significa First Two Layers, as duas primeiras camadas. É a segunda etapa do CFOP. Você junta uma quina e um meio em cima e coloca o par no slot dele, quatro vezes. <a href="{L("pt/guias/como-aprender-f2l/")}">Como aprender F2L</a>.</p>'),
        ('O que é uma "perm" de PLL?',
         '<p>"Perm" vem de permutação, que significa trocar peças de lugar. Cada caso de PLL tem um nome e um alg, como a T perm ou a Ua perm. Os nomes são letras que lembram um pouco o jeito como as peças se movem.</p>'),
        ('Qual é a melhor ordem para aprender CFOP?',
         '<p>Método para iniciantes, depois a cruz embaixo, depois F2L formando pares, depois OLL e PLL 2-look, depois a PLL completa e por último a OLL completa. Depois disso, treine o look-ahead e os fingertricks (movimentos com os dedos).</p>'),
        ('O que vem depois do CFOP?',
         '<p>Muitos cubistas rápidos acrescentam COLL ou ZBLL, que resolvem mais da última camada de uma vez. São grupos grandes, então aprenda só quando já souber bem a OLL e a PLL completas.</p>'),
        ('O cfop.io é grátis? Preciso de uma conta?',
         '<p>Sim, é grátis e não tem conta nem cadastro. Seu progresso fica salvo no seu navegador, no aparelho que você usar.</p>'),
        ('Como o cfop.io me ajuda a aprender?',
         f'<p>A cruz é com você. O cfop.io treina as três etapas que vêm depois: F2L, OLL e PLL. O modo <b>Aprender</b> ensina alguns casos novos por dia e revisa os antigos logo antes de você esquecer (isso se chama repetição espaçada). <b>Sem limite</b> dá embaralhamentos sem fim dos casos que você escolher. <b>Cronômetro</b> marca o seu tempo e mostra a solução depois de cada montagem. <a href="{pg.app("oll")}">Experimente</a>.</p>'),
        ('Posso usar o cfop.io no celular ou no tablet?',
         '<p>Sim. Toque na tela em vez de usar o teclado. No computador, a barra de espaço faz a ação principal e Esc volta.</p>'),
        ('Onde fica salvo o meu progresso?',
         f'<p>Ele fica no seu navegador, neste aparelho. Se você apagar os dados do navegador, ele se perde. Veja a <a href="{L("privacy.html")}">política de privacidade</a> (em inglês).</p>'),
    ]


# ---------- como montar o cubo mágico (método para iniciantes) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in Portuguese.
BEG_PARTS_PT = [
    ('A margarida', 'Segure o cubo com o amarelo em cima. Leve os quatro meios brancos para cima, em volta do centro amarelo, com o branco virado para cima. Parece uma flor.', [
        ('Na camada do meio', 'Gire a face que leva o meio direto para cima, com o branco para cima. Se já tiver uma pétala nesse lugar, gire primeiro a face de cima para abrir espaço.'),
        ('Embaixo, com o branco para baixo', 'Gire a face de cima para deixar livre o lugar logo acima. Depois gire essa face duas vezes.'),
        ('Embaixo, com o branco para fora', 'Gire essa face uma vez para levar o meio até a camada do meio. Suba como um meio da camada do meio. Depois volte a primeira face.'),
        ('Em cima, com o branco para fora', 'Gire essa face uma vez para descer o meio até a camada do meio. Gire a face de cima para abrir espaço e depois suba o meio.')]),
    ('Cruz branca', 'Desça cada pétala branca, uma de cada vez, para fazer uma cruz branca embaixo.', [
        ('Cada pétala', 'Escolha uma pétala. Gire a face de cima até a outra cor dela combinar com o centro logo abaixo. Depois gire essa face duas vezes e a pétala desce. Faça isso com as quatro.')]),
    ('Quinas brancas', "Coloque as quatro quinas brancas. Um padrão curto, R U R' U', faz quase todo o trabalho. Você só precisa repetir.", [
        ('Quina na camada de cima', 'As outras duas cores dela dizem para onde ela vai: entre os dois centros dessas cores. Gire a face de cima até a quina ficar logo acima desse lugar. Depois gire o cubo inteiro para que esse lugar fique na frente à direita. Repita até ela entrar: 1, 3 ou 5 vezes.'),
        ('No lugar certo, mas virada', 'Coloque a quina na frente à direita e repita os mesmos 4 movimentos até o branco ficar embaixo. São 2 ou 4 vezes.'),
        ('Embaixo, no lugar errado', 'Coloque essa quina na frente à direita e faça os 4 movimentos uma vez. Ela sobe. Agora é uma quina de cima.')]),
    ('Camada do meio', 'Coloque os quatro meios da camada do meio. Procure um meio em cima sem amarelo, alinhe e mande para a esquerda ou para a direita.', [
        ('Vai para a direita', 'A cor de cima dele combina com a face direita. Faça estes 8 movimentos.'),
        ('Vai para a esquerda', 'A cor de cima dele combina com a face esquerda. Estes 8 movimentos são o espelho dos da direita.'),
        ('Todos os meios de cima têm amarelo', 'Tem um meio da camada do meio preso no lugar errado ou virado. Coloque-o na frente à direita e faça os movimentos de "vai para a direita". Ele sobe. Depois olhe de novo.')]),
    ('Cruz amarela', 'Agora a face de cima. Esqueça as quinas e olhe para os meios amarelos. Eles formam um ponto, um L, uma linha ou uma cruz.', [
        ('Ponto', 'Segure o cubo como quiser e faça estes 6 movimentos uma vez. Depois olhe de novo.'),
        ('Forma de L', 'Gire a face de cima para que o L aponte para trás e para a esquerda, como na imagem. Depois faça estes 6 movimentos.'),
        ('Linha', 'Gire a face de cima para que a linha vá da esquerda para a direita, como na imagem. Depois faça estes 6 movimentos.')]),
    ('Face amarela', 'Deixe toda a face de cima amarela. Um único padrão de 7 movimentos faz isso. O jeito de segurar o cubo depende de quantas quinas já estão com o amarelo para cima.', [
        ('Nenhuma quina amarela para cima', 'Gire a face de cima até a quina da frente à esquerda ter o amarelo no lado esquerdo dela, como na imagem. Faça estes 7 movimentos e olhe de novo.'),
        ('Uma quina amarela para cima', 'Gire a face de cima até essa quina ficar na frente à esquerda, como na imagem. Faça estes 7 movimentos. Talvez precise fazer duas vezes.'),
        ('Duas quinas amarelas para cima', 'Gire a face de cima até a quina da frente à esquerda ter o amarelo virado para você, como na imagem. Faça estes 7 movimentos e olhe de novo.')]),
    ('Quinas amarelas', 'Leve as quinas de cima para o lugar certo. Procure duas quinas iguais no mesmo lado.', [
        ('Um lado tem o par igual', 'Gire o cubo inteiro para que o par fique atrás. Faça estes 9 movimentos. Depois gire a face de cima até as quinas combinarem com os lados.'),
        ('Nenhum par igual', 'Faça estes 9 movimentos uma vez, de qualquer lado. Depois você vai encontrar um par igual.')]),
    ('Meios amarelos', 'Última etapa! Troque os meios de cima de lugar até todos os lados ficarem completos.', [
        ('Um lado está pronto', 'Gire o cubo inteiro para que o lado pronto fique atrás. Faça estes 9 movimentos. Se ainda não estiver resolvido, faça de novo.'),
        ('Nenhum lado está pronto', 'Faça estes 9 movimentos uma vez, de qualquer lado. Depois você vai ter um lado pronto.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_PT] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_pt():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(cs, ecs)]) for (t, intro, cs), (_, _, ecs) in zip(BEG_PARTS_PT, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'pt/guias/como-montar-o-cubo-magico/', 'Como montar o cubo mágico: método fácil para iniciantes em 8 passos · cfop.io',
       'Aprenda como montar o cubo mágico com o método para iniciantes: 8 passos simples com imagens, da margarida até os últimos meios amarelos. Sem listas enormes para decorar. Feito para até crianças conseguirem seguir.',
       'Como montar o cubo mágico', 'O método para iniciantes em 8 passos com imagens. Comece aqui se você nunca montou o cubo.')
def g_beginner(pg):
    o = f'''
<p class="lede">O jeito mais fácil de montar o cubo mágico é o método para iniciantes. Você constrói o cubo camada por camada, como uma casa a partir do chão: primeiro uma cruz branca, depois as quinas brancas, depois a camada do meio e por último a face amarela. São 8 passos e só alguns grupos curtos de movimentos.</p>
<p>Quase todo mundo monta pela primeira vez em menos de uma hora. Segure o cubo com o <b>amarelo em cima</b> e o <b>branco embaixo</b> o tempo todo. Não conhece letras como {a("R")} e {a("U'")}? Leia primeiro <a href="{pg.link('pt/guias/notacao-do-cubo/')}">como ler os movimentos</a>. Leva dois minutos.</p>
{go_box(pg, 'Quer ajuda com o seu próprio cubo?', 'A montagem guiada do cfop.io pergunta o que você está vendo, mostra uma imagem em 3D e dá só os movimentos que você precisa. Ela salva o seu progresso.', [('Fazer uma montagem guiada', pg.app('beginner'))])}
<h2>Os 8 passos</h2>
<ol>''' + ''.join(f'<li><a href="#passo-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_PT)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_pt()):
        o += f'<h2 id="passo-{i+1}">Passo {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Conseguiu montar?</b> Parabéns! Agora você está pronto para ficar mais rápido. O método que quase todos os cubistas rápidos usam se chama CFOP. Leia <a href="{pg.link('pt/guias/o-que-e-cfop/')}">o que é CFOP</a> para ver qual é o próximo passo.</p></div>
<h2>{COMMON_Q}</h2>
<h3>Quanto tempo leva para aprender?</h3><p>Quase todo mundo termina a primeira montagem em 30 a 60 minutos com um guia. Depois de uma semana de treino, muita gente já monta de cabeça em 2 ou 3 minutos.</p>
<h3>Preciso decorar muitos movimentos?</h3><p>Não. O método para iniciantes usa uns 6 padrões curtos, e você aprende fazendo. O resto é virar o lado certo para a frente.</p>
<h3>E se eu errar no meio do caminho?</h3><p>Volte para o primeiro passo que não está terminado e continue dali. Nada do que você fez se perde para sempre.</p>
'''
    return o


g_beginner.howto = ('Como montar o cubo mágico com o método para iniciantes', 'Cubo mágico 3x3', 'passo', steps_pt)


# ---------- algoritmos (todos os casos) ----------
def _alg_faq(items):
    return f'<h2>{COMMON_Q}</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'pt/algoritmos-oll/', 'Algoritmos OLL: os 57 casos com imagens + treinador OLL grátis · cfop.io',
       'Os 57 algoritmos OLL do cubo mágico, com uma imagem de cada caso, agrupados por forma. Cada alg foi conferido com um simulador. Inclui treinador grátis.',
       'Algoritmos OLL', 'Os 57 casos com imagens, agrupados por forma.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Cruz amarela já feita (OCLL)', 'Corners done': 'Todas as quinas já com o amarelo para cima', 'T': 'Formas de T', 'P': 'Formas de P',
             'C': 'Formas de C', 'W': 'Formas de W', 'Square': 'Quadrados', 'Lightning': 'Raios', 'Fish': 'Peixes', 'Knight move': 'Movimento do cavalo',
             'Awkward': 'Formas esquisitas', 'L': 'Formas de L', 'I': 'Formas de I (linhas)', 'Dot': 'Casos de ponto (sem meios amarelos)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'São os 7 casos da etapa 2 da <a href="{0}">OLL 2-look</a>. Aprenda esses primeiro.',
             'Corners done': 'Só falta virar os meios.',
             'Dot': 'Nenhum meio de cima está amarelo ainda. Costumam ser os algs mais longos, então quase todo mundo deixa para o final.'}
    body = f'''
<p class="lede">A OLL (Orient the Last Layer, orientar a última camada) é a terceira etapa do CFOP. Ela deixa toda a face de cima amarela com um único algoritmo. Existem 57 casos de OLL, e esta página mostra um algoritmo para cada um.</p>
<p>Está começando com a OLL? Não comece por aqui. Aprenda primeiro a <a href="{pg.link('pt/guias/oll-2-look/')}">OLL 2-look</a>: ela precisa de só 10 algs e resolve qualquer caso em duas etapas.</p>
<div class="note"><p><b>Como ler as imagens.</b> Você vê a face de cima, olhando por cima, com o amarelo em cima. Os quadrados amarelos são adesivos amarelos. As tirinhas em volta são adesivos amarelos nos lados da camada de cima. Gire a face de cima até o seu cubo ficar igual à imagem e faça o alg. Não sabe o que as letras significam? Veja <a href="{pg.link('pt/guias/notacao-do-cubo/')}">como ler os movimentos</a>.</p></div>
<p>Os grupos têm o nome da forma que os adesivos amarelos fazem em cima. Ir para: ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('pt/guias/oll-2-look/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', '', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'Treine a OLL, não fique só lendo', 'O modo Aprender ensina alguns casos por dia e revisa cada um antes que você esqueça. Sem limite dá embaralhamentos sem fim dos casos que você escolher.', [('Aprender OLL', pg.app('learn')), ('Embaralhamentos sem fim', pg.app('unl'))])
    body += _alg_faq([('Quantos algoritmos OLL existem?', 'Existem 57 casos de OLL, então são 57 algoritmos. Quando a face de cima já sai toda amarela, isso se chama OLL skip e você não precisa de alg.'),
                      ('Preciso aprender os 57?', 'Não. A OLL 2-look resolve todos os casos com só 10 algs, em duas etapas. Muita gente usa ela até ficar abaixo de uns 20 segundos e depois aprende a OLL completa aos poucos.'),
                      ('Qual OLL aprender primeiro?', 'Comece pelos 7 casos com a cruz amarela já feita, porque você também usa eles na OLL 2-look. Depois aprenda casos curtos como a OLL 45 (T) e a OLL 44 (P), de só 6 movimentos.')])
    body += go_box(pg, 'Treine as 57', 'Escolha qualquer caso da biblioteca e treine com embaralhamentos de verdade. De graça e sem conta.', [('Abrir o treinador de OLL', pg.app('oll')), ('Biblioteca', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'pt/algoritmos-pll/', 'Algoritmos PLL: os 21 casos com imagens + treinador PLL grátis · cfop.io',
       'Os 21 algoritmos PLL do cubo mágico, da A perm à Z perm, com imagens e jeitos simples de reconhecer cada um. Conferidos com um simulador.',
       'Algoritmos PLL', 'Os 21 casos com imagens, agrupados pela aparência.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Só meios', 'Corners only': 'Só quinas', 'Adjacent swap': 'Trocam duas quinas vizinhas',
             'Diagonal swap': 'Trocam duas quinas opostas', 'G perms': 'G perms'}
    notes = {'Edges only': 'As quinas já estão no lugar: você vê faróis (dois adesivos de quina iguais) em todos os lados. Só os meios se movem.',
             'Corners only': 'Os meios já estão no lugar. Só as quinas se movem.',
             'Adjacent swap': 'Faróis em um lado só. Duas quinas trocam de lugar, e alguns meios também.',
             'Diagonal swap': 'Sem faróis em nenhum lado. Duas quinas opostas trocam de lugar, e alguns meios também.',
             'G perms': 'Quinas e meios giram em ciclo. São as mais difíceis de reconhecer, então quase todo mundo deixa para o final.'}
    body = f'''
<p class="lede">A PLL (Permute the Last Layer, permutar a última camada) é a última etapa do CFOP. A face de cima já está amarela, e a PLL leva as peças de cima para o lugar certo para resolver o cubo. Existem 21 casos de PLL, cada um com nome de letra, como a T perm ou a Ua perm.</p>
<p>Está começando com a PLL? Comece pela <a href="{pg.link('pt/guias/pll-2-look/')}">PLL 2-look</a>, que resolve todos os casos com só 6 algs. Quase todo mundo aprende a PLL completa antes da OLL completa: ela tem menos casos e aparece em toda montagem.</p>
<div class="note"><p><b>Como ler as imagens.</b> Você vê a face de cima, olhando por cima. As tirinhas coloridas em volta são os adesivos dos lados da camada de cima. Gire a face de cima até o seu cubo ficar igual à imagem e faça o alg. No final, talvez precise girar a face de cima mais uma vez.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], '', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'Treine a PLL, não fique só lendo', 'O modo Aprender ensina algumas PLL por dia. Sem limite dá embaralhamentos sem fim das que você escolher.', [('Aprender PLL', pg.app('pll-learn')), ('Embaralhamentos sem fim', pg.app('pll-unl'))])
    body += _alg_faq([('Quantos algoritmos PLL existem?', 'Existem 21 casos de PLL, cada um com o seu alg. Às vezes, depois da OLL, o cubo já está resolvido, só falta girar a face de cima. Isso se chama PLL skip.'),
                      ('Qual PLL aprender primeiro?', 'Primeiro as 6 da PLL 2-look: T, Y, Ua, Ub, H e Z. Depois acrescente casos curtos e frequentes como Aa, Ab, Ja e Jb. Deixe as G perms para o final.'),
                      ('Quanto tempo leva para aprender a PLL completa?', 'Aprendendo 2 ou 3 casos novos por dia e revisando os antigos, quase todo mundo sabe as 21 em poucas semanas.')])
    body += go_box(pg, 'Treine as 21', 'Treine qualquer PLL com embaralhamentos de verdade ou cronometre suas montagens. De graça e sem conta.', [('Abrir o treinador de PLL', pg.app('pll')), ('Biblioteca', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'pt/algoritmos-f2l/', 'Algoritmos F2L: os 41 casos com imagens + treinador F2L grátis · cfop.io',
       'Os 41 algoritmos F2L do cubo mágico, com uma imagem em 3D de cada caso e alternativas sem girar o cubo. E como aprender F2L entendendo.',
       'Algoritmos F2L', 'Os 41 casos com imagens, agrupados por onde as peças estão.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Inserções básicas', 'Both on top, white to the side': 'As duas peças em cima, branco para o lado',
             'Both on top, white facing up': 'As duas peças em cima, branco para cima', 'Corner in place, edge in U face': 'Quina no slot, meio em cima',
             'Edge in place, corner in U face': 'Meio no slot, quina em cima', 'Edge and corner in place': 'As duas peças no slot'}
    notes = {'Basic inserts': 'O par já está formado, ou quase. Quase todos os outros casos terminam em uma destas, então aprenda essas primeiro.',
             'Edge and corner in place': 'As duas peças estão presas no slot, mas do jeito errado. São as que mais vale a pena decorar.'}
    body = f'''
<p class="lede">F2L (First Two Layers, as duas primeiras camadas) é a segunda etapa do CFOP, logo depois da cruz. Você junta uma quina com o seu meio e coloca o par no slot dele, quatro vezes. Existem 41 casos de F2L, e esta página mostra um algoritmo para cada um.</p>
<p>Você não precisa decorar os 41. Quase todos os cubistas resolvem o F2L entendendo como as peças se movem, e só procuram os casos que parecem lentos. <a href="{pg.link('pt/guias/como-aprender-f2l/')}">Como aprender F2L</a> explica como.</p>
<div class="note"><p><b>Como ler as imagens.</b> Cada caso aparece no slot da frente à direita, com a cruz embaixo. Olhe para a face de cima e para a quina da frente à direita do seu cubo. Se um alg começa com {a("y")} ou {a("y'")}, gire primeiro o cubo inteiro. A linha "Ou" é outro jeito de fazer, muitas vezes sem girar o cubo.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], '', c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='Ou',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'Treine F2L, não fique só lendo', 'O cfop.io mostra um caso em qualquer slot e você resolve. Embaralhamentos sem fim e alguns casos novos por dia.', [('Aprender F2L', pg.app('f2l-learn')), ('Embaralhamentos sem fim', pg.app('f2l-unl'))])
    body += _alg_faq([('Quantos casos de F2L existem?', 'Existem 41 casos de F2L para um slot. Os mesmos casos aparecem nos quatro slots, só que de outro lado.'),
                      ('Preciso decorar os algoritmos de F2L?', 'No começo, não. Quase todo mundo aprende F2L entendendo como juntar quina e meio, o que se chama F2L intuitivo. Aprenda algs só para os casos que parecem lentos, como quando as duas peças estão presas no slot.'),
                      ('Por que o meu F2L é lento?', 'Quase sempre são as pausas, não os giros. Treine girando mais devagar e procurando o seu próximo par enquanto resolve o atual. Isso se chama look-ahead.')])
    body += go_box(pg, 'Treine os 41', 'Cada caso funciona nos quatro slots. De graça e sem conta.', [('Abrir o treinador de F2L', pg.app('f2l')), ('Biblioteca', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'pt/guias/como-montar-o-cubo-magico/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]

LANG = 'pt'
CRUMB = 'Guias'
INDEX_NAME = 'Guias do cfop.io'
LLMS = ('Em português', 'cfop.io em português: o mesmo treinador, em português', 'Perguntas frequentes')

TOOLS = ('Ferramentas', 'Cronômetro', 'Um cronômetro grátis com embaralhamentos, ao5 e ao12.')

TIMER = dict(
    path='pt/timer/', title='Cronômetro para cubo mágico: grátis, com embaralhamentos, ao5 e ao12 · cfop.io',
    desc='Um cronômetro grátis e simples para o cubo mágico. Segure a barra de espaço (ou o cronômetro no celular), solte para começar e ganhe um embaralhamento novo a cada montagem. Mostra o seu melhor tempo, ao5 e ao12.',
    h1='Cronômetro para cubo mágico', crumb=('Guias', 'pt/guias/'),
    js=dict(startHint='Segure o espaço, solte para começar', touchHint='Segure o cronômetro, solte para começar', stopHint='Qualquer tecla ou toque para',
            inspHint='Inspeção. Segure e solte para começar', clear='Apagar tempos', sure='Toque de novo para apagar'),
    scr='Embaralhamento', new='Novo embaralhamento', best='Melhor', ao5='ao5', ao12='ao12', n='Montagens', p2='+2', dnf='DNF', dl='Apagar',
    insp='Inspeção de 15 s', saved='Fica salvo só neste aparelho.',
    text='''<h2>Como usar o cronômetro</h2>
<ol><li>Embaralhe o cubo com os movimentos lá em cima, com o branco em cima e o verde na frente.</li>
<li>Segure a barra de espaço (no celular, segure o cronômetro). Quando o tempo ficar verde, você está pronto.</li>
<li>Solte para começar. Monte. Aperte qualquer tecla, ou toque, para parar.</li></ol>
<p>Seus tempos ficam neste aparelho. Nada é enviado para lugar nenhum, e não precisa de conta.</p>
<h2>O que significam ao5 e ao12?</h2>
<p><b>ao5</b> é a sua média de 5: as últimas 5 montagens, tirando a melhor e a pior, em média. <b>ao12</b> é a mesma coisa com 12. Em competição se usam médias porque uma montagem de sorte não conta muito. Veja <a href="{good}">qual é um bom tempo</a>.</p>
<h2>O que é a inspeção?</h2>
<p>Em competição você tem 15 segundos para olhar o cubo antes de começar. Se começar depois dos 15 segundos, ganha 2 segundos a mais (+2), e depois dos 17 a montagem não conta (DNF). Ative a inspeção lá em cima para treinar como numa competição, e use esse tempo para <a href="{cross}">planejar a cruz</a>.</p>
<h2>Sobre os embaralhamentos</h2>
<p>Cada embaralhamento tem 20 movimentos aleatórios. Em competição se usam embaralhamentos feitos por computador que escolhem uma posição aleatória, mas para treinar, 20 movimentos aleatórios misturam o cubo igualmente bem.</p>''',
    go=('Travando em alguma etapa?', 'O cronômetro diz o quanto você é rápido. Treinar deixa você mais rápido. Treine F2L, OLL e PLL com embaralhamentos sem fim, de graça.', 'Treinar F2L', 'Como ficar mais rápido'),
    good='pt/guias/tempo-bom-no-cubo-magico/', cross='pt/guias/como-planejar-a-cruz/', faster='pt/guias/como-ficar-mais-rapido/')
