"""Czech versions of the guides and FAQ (built by build_pages.py into cs/).

Written the way Czech cubers talk: friendly "ty" form, "Rubikova kostka" for the
cube, and the English cube words Czech cubers use (F2L, OLL, PLL, slot, AUF,
look-ahead), with roh, hrana, střed, vrstva, pár and kříž for the rest.
Algs, case names (Sune, T perm...) and notation stay exactly as in English.
Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []
COMMON_Q = 'Časté otázky'


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'cs/navody/co-je-cfop/', 'Co je metoda CFOP? CFOP návod: jak rychle složit Rubikovu kostku · cfop.io',
       'Metoda CFOP je nejoblíbenější způsob, jak rychle složit Rubikovu kostku. Jednoduše vysvětlené čtyři kroky (Cross, F2L, OLL a PLL), kolik algoritmů potřebuješ, co se učit nejdřív a trénink zdarma pro každý krok.',
       'Co je CFOP?', 'Čtyři kroky jednoduše vysvětlené, kolik algoritmů opravdu potřebuješ a kde začít.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP je nejoblíbenější způsob, jak rychle složit Rubikovu kostku. Kostku skládáš ve čtyřech krocích: <b>Cross, F2L, OLL a PLL</b>. Název jsou prostě první písmena těch kroků.</p>
<p>Používá ho většina nejrychlejších skladačů na světě. Je to taky přirozený další krok, když už umíš kostku složit metodou pro začátečníky. Ještě to neumíš? Přečti si <a href="{pg.link('cs/navody/jak-slozit-rubikovu-kostku/')}">jak složit Rubikovu kostku</a>, nebo zkus <a href="{pg.app('beginner')}">skládání s průvodcem</a> se svou vlastní kostkou.</p>

<h2>Čtyři kroky v kostce</h2>
<ol>
<li><b>Cross (kříž).</b> Postav dole bílý kříž, kde každá hrana sedí se středem vedle sebe. Žádné algoritmy: přemýšlíš sám.</li>
<li><b>F2L (First Two Layers, první dvě vrstvy).</b> Nahoře spoj roh s jeho hranou a pak ten pár vlož do jeho slotu. Čtyři páry a spodní dvě vrstvy jsou hotové.</li>
<li><b>OLL (Orient the Last Layer).</b> Udělej celou horní stranu žlutou. Boky můžou být pořád zamíchané.</li>
<li><b>PLL (Permute the Last Layer).</b> Přesuň horní dílky na správná místa. Hotovo, kostka je složená!</li>
</ol>
<div class="note"><p>Skladači drží kostku s bílým křížem <b>dole</b> a žlutou <b>nahoře</b>. Všechny návody na tomhle webu ji drží stejně.</p></div>

<h2>Krok 1: Cross (kříž)</h2>
<p><b>Cíl:</b> čtyři bílé hrany dole, každá sedí se středem vedle sebe.</p>
<p><b>Proč rovnou dole?</b> V metodě pro začátečníky nejdřív nahoře postavíš kytičku a pak každý lístek otočíš dolů. V CFOP kytičku přeskočíš a kříž postavíš rovnou dole. Je to míň tahů a horní část máš pořád na očích, když hledáš dílky pro F2L.</p>
<p><b>Jak se v tom zlepšit:</b></p>
<ul>
<li>Než cokoli otočíš, najdi všechny čtyři bílé hrany. Na soutěžích máš 15 sekund na prohlídku kostky.</li>
<li>Když jsou dvě hrany už vedle sebe, vyřeš je naráz.</li>
<li>Dobrý kříž má 8 tahů nebo míň. Pokud ten tvůj má 15, zpomal a naplánuj si ho.</li>
<li>Ze začátku je to těžké, protože spodek nevidíš. Ten pocit za pár dní zmizí.</li>
</ul>

<h2>Krok 2: F2L (první dvě vrstvy)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Basic F2L insert'), 'Hotový pár', 'Roh a hrana už jsou nahoře spojené. Vlož je do slotu:', F2L[1]['alg'], iso=True)}</div>
<p><b>Cíl:</b> složit spodní dvě vrstvy najednou, vždy jeden roh a jednu hranu.</p>
<p><b>Proč je to rychlejší:</b> v metodě pro začátečníky dáváš nejdřív čtyři rohy a pak čtyři hrany: osm úkolů. V F2L nejdřív spojíš každý roh s jeho hranou, takže jsou to jen čtyři úkoly a méně tahů.</p>
<p><b>Jak se to naučit:</b> začni 4 základními vloženími a pak se nauč stavět páry tak, že tomu rozumíš, ne že se to biflíš. Takhle skládá F2L skoro každý; říká se tomu intuitivní F2L. Všechno najdeš v návodu <a href="{pg.link('cs/navody/jak-se-naucit-f2l/')}">jak se naučit F2L</a> a když je budeš potřebovat, máš tu i <a href="{pg.link('cs/algoritmy-f2l/')}">41 případů F2L</a>.</p>
<p><b>Zkus to hned:</b> <a href="{pg.app('f2l-unl', ess=True)}">trénuj 4 základní vložení</a> s nekonečným zamícháním.</p>

<h2>Krok 3: OLL (Orient the Last Layer)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'První OLL algoritmus, který se naučí skoro každý:', sune['alg'])}</div>
<p><b>Cíl:</b> udělat celou horní stranu žlutou jedním algoritmem.</p>
<p><b>Jak se to naučit:</b> OLL má 57 případů, ale ty začneš s <a href="{pg.link('cs/navody/oll-2-look/')}">OLL 2-look</a>: 3 algoritmy na žlutý kříž a 7 na dokončení strany. Jen 10 algoritmů a zvládneš jakýkoli případ. Později ho postupně vyměň za <a href="{pg.link('cs/algoritmy-oll/')}">celé OLL</a>, vždy pár případů najednou.</p>
<p><b>Zkus to hned:</b> <a href="{pg.app('unl', ess=True)}">trénuj 7 rohových případů</a>, nebo nech <a href="{pg.app('learn')}">režim Učit se</a>, ať tě každý den naučí pár případů.</p>

<h2>Krok 4: PLL (Permute the Last Layer)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'Nejznámější PLL algoritmus:', tperm['alg'])}</div>
<p><b>Cíl:</b> přesunout žluté dílky na správná místa, aby všechny boky seděly.</p>
<p><b>Jak se to naučit:</b> začni s <a href="{pg.link('cs/navody/pll-2-look/')}">PLL 2-look</a>: 2 algoritmy na rohy a 4 na hrany. Pak se nauč <a href="{pg.link('cs/algoritmy-pll/')}">všech 21 PLL</a>. Většina lidí se naučí celé PLL dřív než celé OLL: má míň případů a použiješ ho skoro v každém složení.</p>
<p><b>Zkus to hned:</b> <a href="{pg.app('pll-unl', ess=True)}">trénuj 6 základních PLL</a>.</p>

{go_box(pg, 'Trénuj každý krok', 'cfop.io tě každý den naučí pár případů a každý zopakuje dřív, než ho zapomeneš. Zdarma, bez účtu.', [('Trénovat F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>Kolik algoritmů potřebuješ?</h2>
<p>Algoritmus („alg“) je krátká řada tahů, třeba {a("R U R' U'")}, která dělá jednu konkrétní věc. Celé CFOP má 57 algoritmů OLL a 21 algoritmů PLL. Na začátek nepotřebuješ všechny.</p>
<ul>
<li><b>Na začátek:</b> OLL 2-look (10) a PLL 2-look (6). Dohromady 16 algoritmů a některé jsou hodně krátké.</li>
<li><b>Potom:</b> celé PLL, 21 algoritmů.</li>
<li><b>Nakonec:</b> celé OLL, 57 algoritmů.</li>
<li><b>F2L:</b> 41 případů, ale většinu vyřešíš tak, že rozumíš, co děláš, ne že se to učíš nazpaměť.</li>
</ul>

<h2>Tvoje cesta a orientační časy</h2>
<p>Každý se zlepšuje jinak rychle. Tohle jsou časy, kterých lidé v každé fázi obvykle dosáhnou, když pravidelně trénují.</p>
<ol>
<li><b>Metoda pro začátečníky:</b> první složení trvá pár minut. S tréninkem 1 až 2 minuty.</li>
<li><b>Kříž dole, intuitivní F2L, OLL a PLL 2-look:</b> pod minutu, pak blíž k 30 sekundám.</li>
<li><b>Celé PLL a lepší F2L:</b> často 20 až 30 sekund.</li>
<li><b>Celé OLL a dobrý look-ahead:</b> pod 20 sekund a časem ještě rychleji.</li>
</ol>
<p>Rychlost většinou přichází z F2L. Hledat další pár, zatímco skládáš ten současný (look-ahead), ušetří víc času než učit se nové algoritmy. Nejlepší skladači na světě mají průměr pod 5 sekund.</p>

<h2>CFOP, Roux a ZZ</h2>
<p>CFOP není jediná rychlá metoda. Další dvě velké jsou:</p>
<ul>
<li><b>Roux</b> postaví vlevo a vpravo dva bloky 1x2x3 a pak dokončí prostřední vrstvu a horní stranu. Potřebuje méně tahů a méně algoritmů, ale víc otáčení prostřední vrstvou (tahy M).</li>
<li><b>ZZ</b> na začátku srovná orientaci všech hran, takže zbytek složíš jen tahy levé, pravé a horní strany.</li>
</ul>
<p>Se všemi třemi se dá dostat pod 10 sekund. Pro většinu lidí je CFOP nejlepší začátek, protože k němu je zdaleka nejvíc návodů, algoritmů a nástrojů na trénink. Co dál: <a href="{pg.link('cs/navody/jak-skladat-rychleji/')}">jak skládat rychleji</a> a <a href="{pg.link('cs/navody/jak-naplanovat-kriz/')}">jak naplánovat kříž</a>.</p>

<h2>Kdo vymyslel CFOP?</h2>
<p>CFOP se taky říká <b>Fridrichova metoda</b>, podle Jessiky Fridrich. Svou verzi zveřejnila na internetu v roce 1997 a pomohla ji proslavit. Nápady pro jednotlivé kroky přidalo mnoho skladačů.</p>

<h2>{COMMON_Q}</h2>
<h3>Je CFOP nejrychlejší metoda?</h3><p>CFOP je nejoblíbenější metoda mezi nejrychlejšími skladači a padla s ní spousta světových rekordů. Rychlé jsou i jiné metody, třeba Roux a ZZ. Pro většinu lidí má CFOP nejvíc návodů a pomoci, takže se učí nejsnáz.</p>
<h3>Je CFOP těžké se naučit?</h3><p>Není těžší než metoda pro začátečníky, jen delší. Začni s 16 algoritmy a intuitivním F2L. Zbytek se uč postupně, pár případů denně.</p>
<h3>Můžou se CFOP naučit děti?</h3><p>Ano. Spousta nejrychlejších skladačů začínala jako děti. Pokud umíš složit kostku metodou pro začátečníky, jsi připravený.</p>
<h3>Co se učit po CFOP?</h3><p>Hodně rychlých skladačů přidává COLL nebo ZBLL, které vyřeší větší část poslední vrstvy najednou. Jsou to velké sady, takže se do nich pusť, až budeš umět celé OLL a PLL.</p>
"""


@guide('guides/cube-notation/', 'cs/navody/notace-kostky/', 'Notace Rubikovy kostky: co znamená R, U, F, R\' a další v algoritmech · cfop.io',
       'Jednoduchý návod na notaci Rubikovy kostky: co znamenají R, U, F, L, D a B, co znamená \' a 2, plus široké tahy, prostřední vrstva M a rotace x, y, z. Ať umíš číst algoritmy.',
       'Jak číst tahy na kostce', 'Co znamenají R, U, F a R\', plus široké tahy a rotace.')
def g_notation(pg):
    return f'''
<p class="lede">Algoritmy na Rubikovu kostku se zapisují písmeny. Každé písmeno je otočení jedné strany kostky. Se šesti písmeny a dvěma značkami přečteš skoro jakýkoli algoritmus.</p>

<h2>Nejdřív chyť kostku</h2>
<p>Drž kostku tak, aby jedna strana mířila k tobě. To je <b>přední</b> strana. Písmena čteš z tvého pohledu. V CFOP je žlutá obvykle nahoře.</p>

<h2>Šest stran</h2>
<p>Písmena pocházejí z angličtiny a používají se stejně po celém světě:</p>
<ul>
<li>{a("R")} Pravá (Right)</li>
<li>{a("L")} Levá (Left)</li>
<li>{a("U")} Horní (Up)</li>
<li>{a("D")} Dolní (Down)</li>
<li>{a("F")} Přední (Front), strana, která míří k tobě</li>
<li>{a("B")} Zadní (Back)</li>
</ul>
<p>Samotné písmeno znamená: otoč tou stranou o čtvrt otáčky <b>po směru hodinových ručiček</b>, jako by ses na tu stranu díval přímo zepředu.</p>
<div class="note"><p>Tip pro {a("R")}: přední část pravé strany jde nahoru a nahoře se od tebe vzdaluje. Pro {a("U")}: přední část horní strany jde <b>doleva</b>.</p></div>

<h2>Dvě značky</h2>
<ul>
<li><b>' (čte se „čárka“)</b> znamená otočit opačně, proti směru hodinových ručiček. U {a("R'")} („R čárka“) jde přední část pravé strany <b>dolů</b>.</li>
<li><b>2</b> znamená otočit dvakrát (o půl otáčky). {a("U2")} je totéž co {a("U U")}. Na směru nezáleží.</li>
</ul>
<p>Takže {a("R U R' U'")} znamená: pravá nahoru, horní doleva, pravá dolů, horní doprava. Skladači tomu říkají „sexy move“ a objevuje se v obrovském množství algoritmů.</p>
{go_box(pg, 'Zkus to na skutečném případu', 'Vyber si na cfop.io jakýkoli případ, přečti si algoritmus a pomalu ho udělej na své kostce.', [('Začít s OLL', pg.app('oll'))])}

<h2>Široké tahy</h2>
<p>Malé písmeno znamená, že otáčíš dvě vrstvy naráz: tu stranu a prostřední vrstvu vedle ní.</p>
<ul>
<li>{a("r")} je R plus prostřední vrstva. Na jiných webech se píše {a("Rw")}.</li>
<li>{a("f")} je F plus prostřední vrstva za ní. Potkáš ho v OLL 2-look.</li>
</ul>

<h2>Prostřední vrstvy</h2>
<ul>
<li>{a("M")} otáčí prostřední vrstvou mezi L a R. Stejným směrem jako {a("L")}: přední část jde <b>dolů</b>.</li>
<li>{a("E")} je prostřední vrstva mezi U a D a {a("S")} mezi F a B. Ty budeš potřebovat jen zřídka.</li>
</ul>

<h2>Otočení celé kostky</h2>
<ul>
<li>{a("x")} otočí celou kostku jako {a("R")}.</li>
<li>{a("y")} otočí celou kostku jako {a("U")}.</li>
<li>{a("z")} otočí celou kostku jako {a("F")}.</li>
</ul>
<p>Rotace na kostce vůbec nic nezamíchá. Jen změní, která strana míří k tobě.</p>
'''


@guide('guides/2-look-oll/', 'cs/navody/oll-2-look/', 'OLL 2-look: 10 OLL algoritmů na Rubikovu kostku s obrázky · cfop.io',
       'Nauč se OLL 2-look: 3 algoritmy na žlutý kříž a 7 algoritmů na dokončení žluté strany Rubikovy kostky. S obrázky, jednoduchým vysvětlením a trenažérem zdarma.',
       'OLL 2-look', 'Udělej horní stranu žlutou s 10 algoritmy. Začni tady, než se pustíš do celého OLL.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">OLL je krok, ve kterém uděláš celou horní stranu žlutou. Celé OLL má 57 případů. OLL 2-look ho rozdělí na dva menší kroky a stačí ti jen 10 algoritmů.</p>
<ol><li><b>Krok 1:</b> udělej žlutý kříž (3 algoritmy).</li><li><b>Krok 2:</b> otoč rohy žlutou nahoru (7 algoritmů).</li></ol>
<p>Drž kostku se žlutou nahoře. Obrázky ukazují horní stranu, jako by ses na ni díval shora. Žluté čtverečky jsou žluté nálepky. Šedé čtverečky jsou jakákoli jiná barva. Tenké čárky kolem jsou boční nálepky, které míří ven.</p>

<h2>Krok 1: žlutý kříž</h2>
<p>Dívej se jen na čtyři <b>hrany</b> nahoře (prostřední dílky na každé straně). Rohy teď ignoruj, na obrázcích jsou vybledlé. Uvidíš jeden z těchto tří tvarů.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Žlutá čára'), 'Čára', 'Natoč čáru zleva doprava.', LINE)}
{case_card(oll_svg(P_ELL, 'Žluté L'), 'Tvar L', 'Natoč L dozadu doleva, jako na obrázku.', ELL)}
{case_card(oll_svg(P_DOT, 'Žlutá tečka'), 'Tečka', 'Udělej jednou algoritmus na čáru. Teď máš L nebo čáru, tak udělej jejich algoritmus.', DOT)}
</div>
<p>U tečky můžeš taky udělat rovnou dlouhý algoritmus pod ní naráz. Je to algoritmus na čáru a po něm stejný pohyb, ale se širokým {a("f")}.</p>
<p>Všechny tři algoritmy stojí na stejném nápadu: {a("F")}, krátký pohyb a pak {a("F'")}. Pokud už znáš {a("R U R' U'")}, většinu z nich vlastně umíš.</p>
{go_box(pg, 'Máš kříž?', 'Teď trénuj 7 rohových případů. cfop.io ti dá nekonečné zamíchání jen s těmi 7 případy.', [('Trénovat 7 základních případů', pg.app('unl', ess=True)), ('Učit se po jednom', pg.app('learn'))])}

<h2>Krok 2: žlutá strana (7 případů)</h2>
<p>Žlutý kříž už máš. Spočítej, kolik rohů má žlutou nahoře: <b>žádný</b>, <b>jeden</b> nebo <b>dva</b>. Podle toho víš, kterou skupinu vidíš.</p>
<ul>
<li><b>Jeden roh žlutou nahoru:</b> Sune nebo Antisune. To jsou první dva algoritmy, které by ses měl naučit.</li>
<li><b>Žádný roh žlutou nahoru:</b> H nebo Pi. Podívej se, kde jsou žluté nálepky na bocích.</li>
<li><b>Dva rohy žlutou nahoru:</b> U, T nebo L.</li>
</ul>
<p>Otáčej horní stranou (tahem {a("U")}), dokud nevypadá jako jeden z obrázků, a pak udělej algoritmus.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Nevíš si rady?</b> Pokud se chceš naučit jen jeden algoritmus, vyber Sune. Všech sedm případů vyřešíš tak, že uděláš Sune, znovu se podíváš a opakuješ. Jen to trvá déle.</p></div>

<h2>Co dál?</h2>
<p>Až ti OLL 2-look půjde snadno, nauč se <a href="{pg.link('cs/navody/pll-2-look/')}">PLL 2-look</a>. Potom se většina lidí učí <a href="{pg.link('cs/algoritmy-pll/')}">celé PLL</a> dřív než <a href="{pg.link('cs/algoritmy-oll/')}">celé OLL</a>, protože má méně případů a každý algoritmus ušetří víc času.</p>
{go_box(pg, 'Trénuj OLL 2-look', 'Režim Učit se začíná přesně těmito 7 případy, pár denně, a každý zopakuje dřív, než ho zapomeneš.', [('Začít se učit', pg.app('learn')), ('Prohlédnout 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'cs/navody/pll-2-look/', 'PLL 2-look: 6 PLL algoritmů na Rubikovu kostku, které potřebuješ · cfop.io',
       'Nauč se PLL 2-look: prohoď rohy pomocí T perm nebo Y perm a pak srovnej hrany pomocí Ua, Ub, H nebo Z perm. S obrázky a trenažérem zdarma pro Rubikovu kostku.',
       'PLL 2-look', 'Dokonči kostku 6 algoritmy: 2 na rohy a 4 na hrany.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Headlights jen na jedné straně. Dej je <b>doleva</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'Žádné headlights na žádné straně. Udělej ho z jakékoli strany.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'Jedna strana je hotová. Dej ji <b>dozadu</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Jedna strana je hotová, vzadu. Hrany se točí opačným směrem.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Žádná strana není hotová. Každá hrana je naproti svému místu.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Žádná strana není hotová. Hrany se prohazují se sousedem. Drž kostku jako na obrázku.', PLL['Z']))
    return f'''
<p class="lede">PLL je poslední krok. Horní strana už je žlutá a teď přesouváš horní dílky na správná místa. Celé PLL má 21 případů. PLL 2-look ho rozdělí na dva kroky a stačí ti jen 6 algoritmů.</p>
<ol><li><b>Krok 1:</b> srovnej rohy (2 algoritmy).</li><li><b>Krok 2:</b> srovnej hrany (4 algoritmy).</li></ol>
<p>Obrázky ukazují horní stranu shora a kolem ní boční nálepky horní vrstvy.</p>

<h2>Krok 1: rohy</h2>
<p>Hledej na bocích horní vrstvy <b>headlights</b> (světla): dva rohy na jedné straně se stejnou barvou. Otáčej horní stranou, ať zkontroluješ všechny čtyři strany.</p>
<ul>
<li><b>Headlights na všech stranách:</b> rohy jsou v pořádku. Pokračuj krokem 2.</li>
<li><b>Headlights na jedné straně:</b> dej je doleva a udělej T perm.</li>
<li><b>Žádné headlights:</b> udělej Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Po tomhle kroku možná budeš muset otočit horní stranu tahem {a("U")}, aby rohy seděly s boky.</p>

<h2>Krok 2: hrany</h2>
<p>Teď mají headlights všechny strany. Hledej stranu, která je <b>hotová</b> (všechny tři nálepky stejné).</p>
<ul>
<li><b>Jedna strana hotová:</b> je to U perm. Dej hotovou stranu dozadu.</li>
<li><b>Žádná strana hotová:</b> H perm nebo Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>Nakonec v případě potřeby otoč horní stranu tahem {a("U")} a máš hotovo.</p>
<div class="note"><p><b>Ua, nebo Ub?</b> Udělej Ua. Pokud kostka není složená, udělej Ua ještě jednou. Dvakrát Ua je totéž co jednou Ub.</p></div>
{go_box(pg, 'Trénuj PLL 2-look', 'Trénuj jen těchto 6 případů s nekonečným zamícháním, nebo se je uč postupně.', [('Trénovat 6 základních případů', pg.app('pll-unl', ess=True)), ('Učit se po jednom', pg.app('pll-learn'))])}

<h2>Co dál?</h2>
<p>Zbytek <a href="{pg.link('cs/algoritmy-pll/')}">PLL</a> se uč postupně. Aa, Ab, Jb a Ja jsou dobré na začátek, protože jsou krátké a objevují se často. Režim Učit se v trenažéru jde zhruba v tomhle pořadí.</p>
{go_box(pg, '21 PLL', 'Prohlédni si každý případ s jeho algoritmem a vyber, které chceš trénovat.', [('Otevřít knihovnu PLL', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Roh nahoře, bílou doprava.', 2: 'Roh nahoře, bílou dopředu.',
            3: 'Roh nahoře, bílou dopředu.', 4: 'Roh nahoře, bílou doprava.'}


@guide('guides/how-to-learn-f2l/', 'cs/navody/jak-se-naucit-f2l/', 'Jak se naučit F2L: 4 základní vložení a jak stavět páry · cfop.io',
       'F2L návod pro začátečníky: co je F2L, 4 základní vložení, jak spojit roh s hranou a jak trénovat 41 případů s F2L algoritmy na Rubikovu kostku.',
       'Jak se naučit F2L', '4 základní vložení, jak vzniká pár a jak to trénovat.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Vložení'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L znamená First Two Layers: první dvě vrstvy. Po kříži složíš spodní dvě vrstvy najednou, vždy jeden roh a jednu hranu. Je to největší krok CFOP a zabere ti nejvíc času.</p>

<h2>Princip</h2>
<p>Každý slot mezi dvěma bočními středy potřebuje jeden roh (s bílou) a jednu hranu. Místo abys je vkládal zvlášť:</p>
<ol><li>najdi roh a hranu,</li><li>spoj je nahoře do <b>páru</b>,</li><li>vlož ten pár do jeho slotu.</li></ol>
<p>Udělej to čtyřikrát a první dvě vrstvy jsou hotové.</p>

<h2>Začni 4 základními vloženími</h2>
<p>To jsou případy, kde je pár už hotový nebo skoro hotový. Nauč se je jako první: většina ostatních případů F2L nakonec skončí jako jeden z nich. Obrázky ukazují přední pravý slot.</p>
<div class="cases">{cards}</div>
<p>{a("y'")} na začátku algoritmu znamená, že nejdřív otočíš celou kostku, aby se jiný slot dostal dopředu doprava. Někteří skladači místo {a("y' R' U' R")} dělají {a("F' U' F")}. Fungují obě možnosti.</p>
{go_box(pg, 'Trénuj 4 základní vložení', 'cfop.io ti ukáže pár a ty ho vložíš do slotu. Nekonečné zamíchání, v jakémkoli slotu.', [('Trénovat vložení', pg.app('f2l-unl', ess=True)), ('Učit se F2L', pg.app('f2l-learn'))])}

<h2>Stav páry sám</h2>
<p>Skoro každý případ F2L vyřešíš přemýšlením, ne biflováním. Pár tipů:</p>
<ul>
<li><b>Odsuň hranu.</b> Otoč horní stranu tak, aby hrana nebyla přímo nad slotem, který chceš použít.</li>
<li><b>Využij prázdný slot.</b> Vytáhni pár pomocí {a("R U R'")} nebo {a("R U' R'")}, srovnej ho a vlož zpátky.</li>
<li><b>Udělej z toho základní vložení.</b> Tvůj cíl je vždycky převést případ na jeden ze 4 výše.</li>
<li><b>Klidně pomalu.</b> Pomalu a plynule je rychlejší než rychle s dlouhými pauzami. Tomu se říká look-ahead.</li>
</ul>

<h2>Kdy se učit F2L algoritmy</h2>
<p>F2L má 41 případů. Nemusíš je umět všechny nazpaměť. Až budeš umět stavět páry sám, najdi si případy, které ti připadají pomalé nebo divné, třeba když oba dílky uvíznou ve slotu. Podívej se na <a href="{pg.link('cs/algoritmy-f2l/')}">41 F2L algoritmů</a> s obrázky.</p>
{go_box(pg, 'Prohlédni si 41 případů', 'Každý má svůj algoritmus, obrázek a funguje v kterémkoli ze čtyř slotů.', [('Otevřít knihovnu F2L', pg.app('f2l-lib')), ('Učit se F2L', pg.app('f2l-learn'))])}
'''


# ---------- být rychlejší (přímé odpovědi na to, co lidé hledají) ----------
@guide('guides/how-to-get-faster/', 'cs/navody/jak-skladat-rychleji/', 'Jak skládat Rubikovu kostku rychleji: jednoduchý plán pro každou úroveň · cfop.io',
       'Jak skládat Rubikovu kostku rychleji? Méně se zastavuj, plánuj kříž dopředu, nauč se nejdřív CFOP 2-look a pak celé, a trénuj algoritmy, dokud nejedou samy. Jasný plán pro každý čas.',
       'Jak skládat Rubikovu kostku rychleji', 'Kam ti doopravdy mizí čas a co se naučit dál na každé úrovni.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">Většina času se neztrácí pomalým otáčením, ale <b>pauzami</b>. Abys byl rychlejší, uč se CFOP krok po kroku, plánuj kříž ještě před začátkem, hledej další dílky, zatímco otáčíš, a trénuj algoritmy, dokud nad nimi nemusíš přemýšlet.</p>

<h2>Kam ti mizí čas</h2>
<p>Nahraj si jedno složení a pusť si ho. Uvidíš chvíle, kdy se ruce zastaví a oči hledají další dílek. Tyhle pauzy zaberou víc času než samotné otáčení. Nejsnazší cesta k rychlejším časům tedy není rychleji točit, ale méně se zastavovat.</p>

<h2>Co se naučit dál podle tvého času</h2>
<h3>Víc než 1 minuta</h3>
<p>Dobře si osvoj <a href="{L('cs/navody/jak-slozit-rubikovu-kostku/')}">metodu pro začátečníky</a> a pak se na poslední vrstvu nauč <a href="{L('cs/navody/oll-2-look/')}">OLL 2-look</a> a <a href="{L('cs/navody/pll-2-look/')}">PLL 2-look</a>. Celkem 16 krátkých algoritmů, a to je ten největší skok.</p>
<h3>Od 1 minuty do 40 sekund</h3>
<p>Nauč se <a href="{L('cs/navody/jak-se-naucit-f2l/')}">F2L</a> na první dvě vrstvy: spoj roh s jeho hranou a vlož je do slotu najednou. Začni stavět kříž dole, ať vidíš další dílky.</p>
<h3>Od 40 do 25 sekund</h3>
<p>Nauč se <a href="{L('cs/algoritmy-pll/')}">celé PLL</a> (21 algoritmů). Objeví se v každém složení, takže se to rychle projeví. Trénuj, jak během inspekce <a href="{L('cs/navody/jak-naplanovat-kriz/')}">naplánovat celý kříž</a>.</p>
<h3>Od 25 do 15 sekund</h3>
<p>Uč se <a href="{L('cs/algoritmy-oll/')}">celé OLL</a> postupně, po pár případech, a v F2L trénuj look-ahead: toč tak pomalu, aby ses nikdy nemusel zastavit.</p>
<h3>Pod 15 sekund</h3>
<p>Teď rozhodují detaily: lepší algoritmy na těžké případy F2L, méně otáčení celou kostkou a skládání s jakoukoli barvou dole.</p>

<h2>5 návyků, které pomůžou na každé úrovni</h2>
<ol>
<li><b>Zpomal, abys zrychlil.</b> Udělej pár složení napůl rychlosti, ale ani jednou se nezastav. Bude ti to připadat pomalé, ale časy půjdou dolů.</li>
<li><b>Využij inspekci.</b> Na soutěži máš 15 sekund na prohlédnutí kostky, než začneš. Naplánuj si v nich kříž.</li>
<li><b>Trénuj, nejen se dívej.</b> Když se jednou podíváš na video, algoritmus pochopíš. Když si ho znovu a znovu sám vybavíš, zapamatuješ si ho.</li>
<li><b>Trénuj svůj nejpomalejší krok.</b> Měř si čas každého kroku. Jestli ti F2L zabere polovinu času, trénuj F2L.</li>
<li><b>Pořiď si speedcube.</b> Magnetický speedcube se točí lehce a nezasekává se. Sám tě rychlým neudělá, ale stará tuhá kostka tě brzdí.</li>
</ol>
{go_box(pg, 'Trénuj krok, který tě brzdí', 'Režim Učit se tě každý den naučí pár případů a zopakuje je, než je zapomeneš. Zdarma, bez účtu.', [('Trénovat F2L', pg.app('f2l')), ('Trénovat OLL', pg.app('oll')), ('Trénovat PLL', pg.app('pll'))])}
''' + _alg_faq([('Jak dlouho trvá dostat se pod 1 minutu?', 'S pár krátkými tréninky týdně se většina lidí dostane pod minutu během několika týdnů, jakmile se naučí OLL a PLL 2-look.'),
                ('Musím se naučit všechny algoritmy, abych byl rychlý?', 'Ne. S OLL 2-look, celým PLL a intuitivním F2L se spousta lidí dostane pod 20 sekund. Celé OLL pomáhá nejvíc až potom.'),
                ('Udělá mě lepší kostka rychlejším?', 'Trochu. Magnetický speedcube je plynulejší než kostka z obchodu a nezasekává se. Trénink je ale mnohem důležitější.')]) + \
        f'<p>Chceš sledovat svoje časy? Použij <a href="{L("cs/stopky/")}">stopky na Rubikovu kostku</a> zdarma.</p>'


@guide('guides/how-to-plan-the-cross/', 'cs/navody/jak-naplanovat-kriz/', 'Jak naplánovat kříž na Rubikově kostce (na 8 tahů nebo méně) · cfop.io',
       'Jak rychle složit bílý kříž: naplánuj ho během inspekce, stav ho dole a zvládni ho na 8 tahů nebo méně. Jednoduché tipy a cvičení pro začátečníky.',
       'Jak naplánovat kříž', 'Naplánuj ho před začátkem, stav ho dole, na 8 tahů nebo méně.')
def g_cross(pg):
    return f'''
<p class="lede">Kříž je první krok CFOP: čtyři bílé hrany kolem bílého středu, každá sladěná se středem své strany. Každý kříž jde složit na <b>8 tahů nebo méně</b> a dobří skladači si celý kříž naplánují dřív, než udělají první tah.</p>

<h2>Stav kříž dole</h2>
<p>Hodně začátečníků staví kříž nahoře, aby na něj viděli. V CFOP se staví <b>dole</b>, protože další krok, F2L, se staví na něm. Když máš bílou pořád dole, nemusíš po kříži kostku otáčet. Pár dní ti to bude připadat divné, pak si zvykneš.</p>

<h2>Jak ho naplánovat, krok za krokem</h2>
<ol>
<li><b>Najdi všechny čtyři bílé hrany.</b> Než cokoli otočíš, zjisti, kde je každá z nich.</li>
<li><b>Naplánuj první dvě.</b> Vyber dvě hrany, které jdou snadno dolů, a v hlavě si projdi tahy.</li>
<li><b>Sleduj zbylé dvě.</b> Všimni si, kam se poslední dvě hrany posunou po prvních tazích.</li>
<li><b>Slož ho bez zastavení.</b> Postav celý kříž najednou a očima už hledej první pár F2L.</li>
</ol>
<p>Ze začátku se netrap plánováním všech čtyř. Naplánovat dvě je skvělý začátek. Na soutěži máš 15 sekund na prohlédnutí kostky, než začneš. Tomu se říká inspekce a právě v ní se plánuje kříž.</p>

<h2>Tipy na kratší kříž</h2>
<ul>
<li><b>Řeš hrany vůči sobě.</b> Když jsou dvě bílé hrany už vedle sebe ve správném pořadí, můžeš je vložit najednou.</li>
<li><b>Středy srovnej až nakonec.</b> Dej hrany do správného pořadí a na konci jedním otočením spodní vrstvy všechno sladíš.</li>
<li><b>Počítej tahy.</b> Jestli ti kříž často zabere víc než 8 tahů, existovala kratší cesta. Zamíchej stejně znovu a najdi ji.</li>
</ul>

<h2>Jednoduché cvičení</h2>
<p>Zamíchej kostku, 15 sekund se dívej, pak zavři oči a zkus postavit kříž naslepo. Otevři oči a zkontroluj to. Ze začátku se často spleteš, a o to právě jde: učí tě to plánovat dopředu.</p>
{go_box(pg, 'Další krok: první dvě vrstvy', 'Po kříži přichází F2L, kde se ztrácí nejvíc času. Trénuj s nekonečným zamícháním.', [('Učit se F2L', pg.app('f2l-learn')), ('Návod na F2L', pg.link('cs/navody/jak-se-naucit-f2l/'))])}
''' + _alg_faq([('Kolik tahů má mít kříž?', 'Každý kříž jde složit na 8 tahů nebo méně a nejkratší řešení bílého kříže má v průměru asi 6 tahů. Pokud ti často zabere 10 a víc, trénuj plánování.'),
                ('Musím stavět kříž dole?', 'Pro CFOP ano. S křížem dole vidíš dílky pro F2L a po kříži nemusíš kostku otáčet.'),
                ('Jakou barvou mám začínat?', 'Většina lidí začíná bílou a to je v pořádku. Někteří rychlí skladači začínají jakoukoli barvou, a tak často najdou snazší kříž. To se uč až později.')])


@guide('guides/good-rubiks-cube-time/', 'cs/navody/dobry-cas-rubikova-kostka/', 'Jaký je dobrý čas na Rubikově kostce? Průměrné časy podle úrovně · cfop.io',
       'Dobrý čas na Rubikově kostce: pro začátečníka je dobré pod 1 minutu, pod 30 sekund je rychlé a pod 20 sekund výborné. Časy pro každou úroveň a jak se na ně dostat.',
       'Jaký je dobrý čas na Rubikově kostce?', 'Běžné časy pro každou úroveň a co se naučit, abys postoupil o úroveň výš.')
def g_goodtime(pg):
    rows = [('První složení', 'často 5 až 30 minut', 'Úplně normální. Postupuješ podle návodu poprvé.'),
            ('Metoda pro začátečníky', '1 až 2 minuty', 'Složíš kostku bez návodu.'),
            ('OLL a PLL 2-look', '40 sekund až 1 minuta', 'Používáš první kroky CFOP.'),
            ('Celé PLL, trochu F2L', '25 až 40 sekund', 'Rychlejší než skoro všichni, koho znáš.'),
            ('Celý CFOP', 'pod 20 sekund', 'Výborné. Spousta skladačů si dává za cíl „sub-20“.'),
            ('Nejlepší závodníci', 'průměr pod 7 sekund', 'Roky každodenního tréninku.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Pro začátečníka je dobrý čas složit kostku <b>pod 1 minutu</b>. Pod 30 sekund je rychlé a pod 20 sekund výborné. Nejrychlejší skladači na světě ji složí i pod 3 sekundy, ale to trvá roky.</p>

<h2>Časy podle úrovně</h2>
<p>Jsou to přibližné, běžné časy. Každý se učí svým tempem.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Úroveň</th><th>Běžný čas</th><th>Co to znamená</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Co znamená „sub-20“ a „ao5“</h2>
<p><b>Sub-20</b> znamená „pod 20 sekund“. Skladači tak označují cíle: sub-1 (minuta), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> znamená „průměr z 5“ (average of 5). Uděláš 5 složení, nejlepší a nejhorší vyškrtneš a zbylá 3 zprůměruješ. Takhle se počítá pořadí na soutěžích, aby jedno šťastné složení moc neznamenalo. <b>ao12</b> je totéž s 12 složeními.</p>

<h2>Jak se dostat o úroveň výš</h2>
<p>Cesta od začátečníka k rychlým časům je hlavně v tom, naučit se <a href="{L('cs/navody/co-je-cfop/')}">CFOP</a> krok po kroku a trénovat bez pauz. Plán pro každou úroveň najdeš v návodu <a href="{L('cs/navody/jak-skladat-rychleji/')}">jak skládat rychleji</a>.</p>
{go_box(pg, 'Změř si svůj čas', 'Stopky na Rubikovu kostku zdarma, se zamícháním, ao5 a ao12. Tvoje časy zůstanou jen ve tvém zařízení.', [('Otevřít stopky', L('cs/stopky/')), ('Jak zrychlit', L('cs/navody/jak-skladat-rychleji/'))])}
''' + _alg_faq([('Jaký je dobrý čas pro začátečníka?', 'Pro začátečníka je dobrý cíl pod 1 minutu. S metodou pro začátečníky je skvělé i pod 2 minuty.'),
                ('Jaký je průměrný čas složení Rubikovy kostky?', 'Většina lidí, kteří se naučí metodu pro začátečníky, skládá za 1 až 2 minuty. Kdo se naučí CFOP, obvykle se dostane pod 30 sekund.'),
                ('Je 30 sekund dobrý čas?', 'Ano. Složit kostku za 30 sekund je rychlejší než skoro každý, kdo ji umí složit. Dalším cílem je sub-20.')])


INDEX = ('cs/navody/', 'CFOP návod: notace Rubikovy kostky, F2L, OLL a PLL 2-look · cfop.io',
         'Krátké a jednoduché návody na metodu CFOP pro Rubikovu kostku: co je CFOP, jak číst tahy, jak složit Rubikovu kostku, F2L, OLL 2-look a PLL 2-look.',
         'Návody', 'Krátké návody na metodu CFOP, napsané tak, aby je zvládl každý. Každý návod končí tlačítkem, které tě vezme rovnou k tréninku.',
         'Máš rychlou otázku? Mrkni na <a href="{faq}">časté otázky</a>.')

FAQ_PAGE = ('cs/caste-dotazy/', 'Časté otázky o metodě CFOP a Rubikově kostce: algoritmy, OLL a PLL 2-look, časy a další · cfop.io',
            'Krátké odpovědi o metodě CFOP: co znamená, kolik má algoritmů, OLL a PLL 2-look, co se učit nejdřív a jak funguje cfop.io.',
            'Časté otázky', 'Krátké odpovědi o CFOP a o tomhle webu. Pro pomoc krok za krokem se podívej do <a href="{guides}">návodů</a>.',
            ('Chceš trénovat?', 'Vyber si krok a začni. Nepotřebuješ účet.'))


def faq_items(pg):
    L = pg.link
    return [
        ('Co znamená CFOP?',
         f'<p>Cross (kříž), F2L (First Two Layers, první dvě vrstvy), OLL (Orient the Last Layer) a PLL (Permute the Last Layer). To jsou čtyři kroky metody, v tomhle pořadí. <a href="{L("cs/navody/co-je-cfop/")}">Víc o CFOP</a>.</p>'),
        ('Je CFOP vhodné pro začátečníky?',
         f'<p>Ano, pokud už umíš složit kostku metodou pro začátečníky. Začni tím, že budeš stavět kříž dole, nauč se 4 základní vložení F2L a pak <a href="{L("cs/navody/oll-2-look/")}">OLL 2-look</a> a <a href="{L("cs/navody/pll-2-look/")}">PLL 2-look</a>. Na začátek stačí jen 16 algoritmů.</p>'),
        ('Kolik algoritmů má CFOP?',
         '<p>Celé CFOP má 57 případů OLL a 21 případů PLL, tedy 78 algoritmů na poslední vrstvu. F2L má 41 případů, ale většina lidí je řeší tak, že rozumí, co dělají, ne nazpaměť. Krátká verze, OLL a PLL 2-look, má jen 16 algoritmů.</p>'),
        ('Co je OLL 2-look?',
         f'<p>Způsob, jak udělat OLL ve dvou krocích místo jednoho: nejdřív žlutý kříž (3 algoritmy) a pak otočení žlutých rohů (7 algoritmů). <a href="{L("cs/navody/oll-2-look/")}">Podívej se na těch 10 algoritmů s obrázky</a>.</p>'),
        ('Co je PLL 2-look?',
         f'<p>PLL ve dvou krocích: nejdřív rohy (T perm nebo Y perm) a pak hrany (Ua, Ub, H nebo Z perm). Celkem 6 algoritmů. <a href="{L("cs/navody/pll-2-look/")}">Podívej se na návod</a>.</p>'),
        ('Co se učit dřív, celé OLL, nebo celé PLL?',
         '<p>Většina lidí se nejdřív učí celé PLL. Má jen 21 případů, objeví se v každém složení a algoritmy se snadno poznávají. Potom se postupně uč celé OLL.</p>'),
        ('Jaký je rozdíl mezi OLL a PLL?',
         '<p>OLL udělá celou horní stranu jednou barvou (žlutou). PLL pak přesune ty žluté dílky na správná místa, aby boky seděly a kostka byla složená.</p>'),
        ('Jak dlouho trvá naučit se CFOP?',
         '<p>Záleží na tom, jak často trénuješ. Hodně lidí zvládne OLL a PLL 2-look za týden nebo dva s krátkým denním tréninkem. Celé OLL a PLL obvykle trvá pár měsíců. Učit se 2 nebo 3 nové případy denně a opakovat ty staré funguje líp než se naučit všechno naráz.</p>'),
        ('Jaký je dobrý čas s CFOP?',
         '<p>Pod minutu je skvělý první cíl. S poslední vrstvou na 4 looky a plynulým F2L se hodně lidí dostane pod 30 sekund. Nejlepší skladači na světě mají průměr kolem 4 až 5 sekund.</p>'),
        ('Potřebuju speedcube?',
         '<p>Není to nutné, ale hodně to pomůže. Levný magnetický speedcube se točí mnohem plynuleji než stará kostka z hračkářství, takže se algoritmy dělají snáz.</p>'),
        ('Co znamená R, U a R\'?',
         f'<p>To jsou tahy. R otočí pravou stranou a U horní stranou. \' (čárka) znamená otočit opačně a 2 znamená otočit dvakrát. <a href="{L("cs/navody/notace-kostky/")}">Celý návod na notaci</a>.</p>'),
        ('Jak složit Rubikovu kostku poprvé?',
         f'<p>Použij metodu pro začátečníky: skládej vrstvu po vrstvě, začni bílým křížem. Přečti si <a href="{L("cs/navody/jak-slozit-rubikovu-kostku/")}">jak složit Rubikovu kostku</a> v 8 krocích, nebo zkus <a href="{pg.app("beginner")}">skládání s průvodcem</a> se svou vlastní kostkou a 3D kostkou, která ukazuje každý tah.</p>'),
        ('Kde najdu všechny algoritmy OLL, PLL a F2L?',
         f'<p>Každý případ má svoji stránku s obrázky: <a href="{L("cs/algoritmy-oll/")}">57 OLL algoritmů</a>, <a href="{L("cs/algoritmy-pll/")}">21 PLL algoritmů</a> a <a href="{L("cs/algoritmy-f2l/")}">41 F2L algoritmů</a>. Každý algoritmus je ověřený na simulátoru.</p>'),
        ('Co je F2L?',
         f'<p>F2L znamená First Two Layers, první dvě vrstvy. Je to druhý krok CFOP. Nahoře spojíš roh s hranou a ten pár vložíš do jeho slotu, a to čtyřikrát. <a href="{L("cs/navody/jak-se-naucit-f2l/")}">Jak se naučit F2L</a>.</p>'),
        ('Co znamená „perm“ v PLL?',
         '<p>„Perm“ je zkratka slova permutation (permutace), tedy prohození dílků. Každý případ PLL má jméno a algoritmus, třeba T perm nebo Ua perm. Jména jsou písmena, která zhruba připomínají, jak se dílky pohybují.</p>'),
        ('V jakém pořadí se CFOP nejlíp učit?',
         '<p>Metoda pro začátečníky, pak kříž dole, pak F2L se stavěním párů, pak OLL a PLL 2-look, pak celé PLL a nakonec celé OLL. Potom trénuj look-ahead a fingertricky (tahy prsty).</p>'),
        ('Co po CFOP?',
         '<p>Hodně rychlých skladačů přidává COLL nebo ZBLL, které vyřeší větší část poslední vrstvy najednou. Jsou to velké sady, takže se do nich pusť, až budeš umět celé OLL a PLL.</p>'),
        ('Je cfop.io zdarma? Potřebuju účet?',
         '<p>Ano, je zdarma a bez účtu nebo registrace. Tvůj pokrok se ukládá v prohlížeči na zařízení, které používáš.</p>'),
        ('Jak mi cfop.io pomůže se učit?',
         f'<p>Kříž děláš sám. cfop.io trénuje další tři kroky: F2L, OLL a PLL. <b>Učit se</b> tě každý den naučí pár nových případů a ty staré zopakuje dřív, než je zapomeneš (tomu se říká spaced repetition, rozložené opakování). <b>Bez omezení</b> ti dává nekonečné zamíchání z případů, které si vybereš. <b>Stopky</b> měří tvůj čas a po každém složení ukážou řešení. <a href="{pg.app("oll")}">Vyzkoušej to</a>.</p>'),
        ('Můžu cfop.io používat na mobilu nebo tabletu?',
         '<p>Ano. Místo klávesnice ťukej na obrazovku. Na počítači mezerník spustí hlavní akci a Esc tě vrátí zpátky.</p>'),
        ('Kde se ukládá můj pokrok?',
         f'<p>V tvém prohlížeči, na tomhle zařízení. Pokud smažeš data prohlížeče, pokrok zmizí. Podívej se na <a href="{L("privacy.html")}">zásady ochrany soukromí</a> (v angličtině).</p>'),
    ]


# ---------- jak složit Rubikovu kostku (metoda pro začátečníky) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in Czech.
BEG_PARTS_CS = [
    ('Kytička', 'Drž kostku se žlutou nahoře. Dej všechny čtyři bílé hrany nahoru kolem žlutého středu, bílou nahoru. Vypadá to jako kytička.', [
        ('V prostřední vrstvě', 'Otoč stranou, která tu hranu dostane přímo nahoru, bílou nahoru. Pokud už na tom místě je lístek, nejdřív otoč horní stranou, ať uděláš místo.'),
        ('Dole, bílou dolů', 'Otoč horní stranou tak, aby místo přímo nad hranou bylo volné. Pak otoč tou stranou dvakrát.'),
        ('Dole, bílou do strany', 'Otoč tou stranou jednou, ať se hrana dostane do prostřední vrstvy. Dej ji nahoru jako hranu z prostřední vrstvy. Pak vrať první stranu zpátky.'),
        ('Nahoře, bílou do strany', 'Otoč tou stranou jednou, ať hrana sjede do prostřední vrstvy. Otoč horní stranou, ať uděláš místo, a pak hranu dej nahoru.')]),
    ('Bílý kříž', 'Otoč každý bílý lístek dolů, jeden po druhém, a dole vznikne bílý kříž.', [
        ('Každý lístek', 'Vyber si lístek. Otáčej horní stranou, dokud jeho druhá barva nesedí se středem pod ním. Pak otoč tou stranou dvakrát a lístek sjede dolů. Udělej to se všemi čtyřmi.')]),
    ('Bílé rohy', "Dej na místo všechny čtyři bílé rohy. Jeden krátký vzorec, R U R' U', udělá skoro všechnu práci. Jen ho opakuješ.", [
        ('Roh v horní vrstvě', 'Jeho další dvě barvy ti řeknou, kam patří: mezi dva středy stejných barev. Otáčej horní stranou, dokud roh není přímo nad tím místem. Pak otoč celou kostku, aby to místo bylo vpředu vpravo. Opakuj, dokud nezapadne: 1, 3 nebo 5krát.'),
        ('Na svém místě, ale natočený', 'Dej roh dopředu doprava a opakuj stejné 4 tahy, dokud není bílá dole. To je 2 nebo 4krát.'),
        ('Dole, ale na špatném místě', 'Dej ten roh dopředu doprava a udělej ty 4 tahy jednou. Roh vyjede nahoru. Teď je z něj roh nahoře.')]),
    ('Prostřední vrstva', 'Dej na místo čtyři hrany prostřední vrstvy. Najdi nahoře hranu bez žluté, srovnej ji a pošli doleva nebo doprava.', [
        ('Doprava', 'Její horní barva sedí s pravou stranou. Udělej těchto 8 tahů.'),
        ('Doleva', 'Její horní barva sedí s levou stranou. Těchto 8 tahů je zrcadlo tahů doprava.'),
        ('Všechny hrany nahoře mají žlutou', 'Nějaká hrana prostřední vrstvy uvízla na špatném místě nebo je otočená. Dej ji dopředu doprava a udělej tahy „doprava“. Hrana vyjede nahoru. Pak se podívej znovu.')]),
    ('Žlutý kříž', 'Teď horní strana. Rohy zatím ignoruj a dívej se na žluté hrany. Tvoří tečku, L, čáru nebo kříž.', [
        ('Tečka', 'Drž kostku jakkoli a udělej těchto 6 tahů jednou. Pak se podívej znovu.'),
        ('Tvar L', 'Otoč horní stranou tak, aby L mířilo dozadu a doleva, jako na obrázku. Pak udělej těchto 6 tahů.'),
        ('Čára', 'Otoč horní stranou tak, aby čára vedla zleva doprava, jako na obrázku. Pak udělej těchto 6 tahů.')]),
    ('Žlutá strana', 'Udělej celou horní stranu žlutou. Stačí jeden vzorec se 7 tahy. Jak držíš kostku, záleží na tom, kolik rohů má žlutou nahoře.', [
        ('Žádný roh žlutou nahoru', 'Otáčej horní stranou, dokud žlutá předního levého rohu není na jeho levé straně, jako na obrázku. Udělej těchto 7 tahů a podívej se znovu.'),
        ('Jeden roh žlutou nahoru', 'Otáčej horní stranou, dokud ten roh není vpředu vlevo, jako na obrázku. Udělej těchto 7 tahů. Možná to bude potřeba dvakrát.'),
        ('Dva rohy žlutou nahoru', 'Otáčej horní stranou, dokud žlutá předního levého rohu nemíří k tobě, jako na obrázku. Udělej těchto 7 tahů a podívej se znovu.')]),
    ('Žluté rohy', 'Přesuň horní rohy na správná místa. Hledej dva stejné rohy na jedné straně.', [
        ('Jedna strana se stejnou dvojicí', 'Otoč celou kostku, aby ta dvojice byla vzadu. Udělej těchto 9 tahů. Pak otáčej horní stranou, dokud rohy nesedí s boky.'),
        ('Žádná stejná dvojice', 'Udělej těchto 9 tahů jednou, z jakékoli strany. Potom uvidíš stejnou dvojici.')]),
    ('Žluté hrany', 'Poslední krok! Prohazuj horní hrany, dokud nejsou hotové všechny strany.', [
        ('Jedna strana už je hotová', 'Otoč celou kostku, aby hotová strana byla vzadu. Udělej těchto 9 tahů. Pokud kostka není složená, udělej je ještě jednou.'),
        ('Žádná strana není hotová', 'Udělej těchto 9 tahů jednou, z jakékoli strany. Potom budeš mít jednu stranu hotovou.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_CS] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_cs():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(cs, ecs)]) for (t, intro, cs), (_, _, ecs) in zip(BEG_PARTS_CS, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'cs/navody/jak-slozit-rubikovu-kostku/', 'Jak složit Rubikovu kostku: návod pro začátečníky v 8 krocích s obrázky · cfop.io',
       'Jak složit Rubikovu kostku metodou pro začátečníky: 8 jednoduchých kroků s obrázky, od kytičky po poslední žluté hrany. Žádný dlouhý seznam algoritmů k biflování. Zvládnou to i děti.',
       'Jak složit Rubikovu kostku', 'Metoda pro začátečníky v 8 krocích s obrázky. Začni tady, pokud jsi kostku ještě nikdy nesložil.')
def g_beginner(pg):
    o = f'''
<p class="lede">Nejsnazší způsob, jak složit Rubikovu kostku, je metoda pro začátečníky. Skládáš kostku vrstvu po vrstvě, jako když stavíš dům od základů: nejdřív bílý kříž, pak bílé rohy, pak prostřední vrstvu a nakonec žlutou stranu. Je to jen 8 kroků a pár krátkých skupin tahů.</p>
<p>Většina lidí ji poprvé složí za méně než hodinu. Celou dobu drž kostku se <b>žlutou nahoře</b> a <b>bílou dole</b>. Neznáš písmena jako {a("R")} a {a("U'")}? Přečti si nejdřív <a href="{pg.link('cs/navody/notace-kostky/')}">jak číst tahy na kostce</a>. Zabere to dvě minuty.</p>
{go_box(pg, 'Chceš pomoct s vlastní kostkou?', 'Skládání s průvodcem na cfop.io se tě ptá, co vidíš, ukáže ti 3D obrázek a dá ti jen ty tahy, které potřebuješ. Tvůj pokrok se uloží.', [('Zkusit skládání s průvodcem', pg.app('beginner'))])}
<h2>8 kroků</h2>
<ol>''' + ''.join(f'<li><a href="#step-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_CS)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_cs()):
        o += f'<h2 id="step-{i+1}">Krok {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Složeno?</b> Gratuluju! Teď můžeš začít zrychlovat. Metoda, kterou používá skoro každý rychlý skladač, se jmenuje CFOP. Přečti si <a href="{pg.link('cs/navody/co-je-cfop/')}">co je CFOP</a> a uvidíš, co tě čeká dál.</p></div>
<h2>{COMMON_Q}</h2>
<h3>Jak dlouho trvá se to naučit?</h3><p>Většina lidí s návodem složí kostku poprvé za 30 až 60 minut. Po týdnu tréninku ji hodně z nich složí bez návodu za 2 až 3 minuty.</p>
<h3>Musím se učit nazpaměť hodně tahů?</h3><p>Ne. Metoda pro začátečníky používá jen asi 6 krátkých vzorců a ty si zapamatuješ cestou. Zbytek je jen otáčení kostky, aby správná strana byla vpředu.</p>
<h3>Co když se cestou spletu?</h3><p>Vrať se k prvnímu kroku, který není hotový, a pokračuj odtud. O nic, co jsi už udělal, nepřijdeš navždy.</p>
'''
    return o


g_beginner.howto = ('Jak složit Rubikovu kostku metodou pro začátečníky', 'Rubikova kostka 3x3', 'step', steps_cs)


# ---------- algoritmy (všechny případy) ----------
def _alg_faq(items):
    return f'<h2>{COMMON_Q}</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'cs/algoritmy-oll/', 'OLL algoritmy: všech 57 případů s obrázky + OLL trenažér zdarma · cfop.io',
       'Všech 57 OLL algoritmů na Rubikovu kostku, každý případ s obrázkem, seřazené podle tvaru. Každý algoritmus je ověřený na simulátoru. K tomu trenažér zdarma.',
       'OLL algoritmy', 'Všech 57 případů s obrázky, seřazené podle tvaru.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Žlutý kříž hotový (OCLL)', 'Corners done': 'Rohy hotové', 'T': 'Tvar T', 'P': 'Tvar P',
             'C': 'Tvar C', 'W': 'Tvar W', 'Square': 'Čtverec (Square)', 'Lightning': 'Blesk (Lightning)', 'Fish': 'Ryba (Fish)', 'Knight move': 'Skok koněm (Knight move)',
             'Awkward': 'Nešikovné (Awkward)', 'L': 'Tvar L', 'I': 'Tvar I (čára)', 'Dot': 'Tečka (žádná žlutá hrana)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'Tohle je 7 případů z kroku 2 <a href="{0}">OLL 2-look</a>. Nauč se je jako první.',
             'Corners done': 'Zbývá jen otočit hrany.',
             'Dot': 'Nahoře ještě není žádná žlutá hrana. Tyhle algoritmy bývají nejdelší, takže se je většina lidí učí jako poslední.'}
    body = f'''
<p class="lede">OLL (Orient the Last Layer) je třetí krok CFOP. Jedním algoritmem udělá celou horní stranu žlutou. OLL má 57 případů a na téhle stránce najdeš algoritmus pro každý z nich.</p>
<p>S OLL teprve začínáš? Nezačínej tady. Nejdřív se nauč <a href="{pg.link('cs/navody/oll-2-look/')}">OLL 2-look</a>: stačí 10 algoritmů a ve dvou krocích vyřeší jakýkoli případ.</p>
<div class="note"><p><b>Jak číst obrázky.</b> Díváš se na horní stranu shora, se žlutou nahoře. Žluté čtverečky jsou žluté nálepky. Tenké čárky kolem jsou žluté nálepky na bocích horní vrstvy. Otáčej horní stranou, dokud tvoje kostka nevypadá jako obrázek, a pak udělej algoritmus. Nevíš, co znamenají písmena? Podívej se, <a href="{pg.link('cs/navody/notace-kostky/')}">jak číst tahy na kostce</a>.</p></div>
<p>Skupiny jsou pojmenované podle tvaru, který nahoře tvoří žluté nálepky. Přejít na: ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('cs/navody/oll-2-look/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', '', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'OLL trénuj, ne jen čti', 'Režim Učit se tě každý den naučí pár případů a každý zopakuje dřív, než ho zapomeneš. Bez omezení ti dává nekonečné zamíchání z případů, které si vybereš.', [('Učit se OLL', pg.app('learn')), ('Nekonečné zamíchání', pg.app('unl'))])
    body += _alg_faq([('Kolik je OLL algoritmů?', 'OLL má 57 případů, takže 57 algoritmů. Když je horní strana hned celá žlutá, říká se tomu OLL skip a žádný algoritmus nepotřebuješ.'),
                      ('Musím se naučit všech 57?', 'Ne. OLL 2-look vyřeší všechny případy jen s 10 algoritmy. Hodně lidí u něj zůstane, dokud nejsou zhruba pod 20 sekund, a pak se celé OLL učí postupně, pár případů najednou.'),
                      ('Které OLL se učit jako první?', 'Začni 7 případy, kde už je žlutý kříž hotový, protože je používáš i v OLL 2-look. Pak se nauč krátké případy jako OLL 45 (T) a OLL 44 (P), které mají jen 6 tahů.')])
    body += go_box(pg, 'Trénuj všech 57', 'Vyber si v knihovně jakýkoli případ a trénuj ho se skutečným zamícháním. Zdarma, bez účtu.', [('Otevřít OLL trenažér', pg.app('oll')), ('Knihovna', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'cs/algoritmy-pll/', 'PLL algoritmy: všech 21 případů s obrázky + PLL trenažér zdarma · cfop.io',
       'Všech 21 PLL algoritmů na Rubikovu kostku, od A perm po Z perm, s obrázky a jednoduchým návodem, jak každý případ poznat. Ověřené na simulátoru.',
       'PLL algoritmy', 'Všech 21 případů s obrázky, seřazené podle toho, jak vypadají.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Jen hrany', 'Corners only': 'Jen rohy', 'Adjacent swap': 'Prohození dvou sousedních rohů',
             'Diagonal swap': 'Prohození dvou protilehlých (diagonálních) rohů', 'G perms': 'G perms'}
    notes = {'Edges only': 'Rohy už jsou na místě: na všech stranách jsou headlights (dvě stejné nálepky rohů). Hýbou se jen hrany.',
             'Corners only': 'Hrany už jsou na místě. Hýbou se jen rohy.',
             'Adjacent swap': 'Headlights jen na jedné straně. Dva rohy si vymění místa a některé hrany taky.',
             'Diagonal swap': 'Žádné headlights na žádné straně. Dva protilehlé rohy si vymění místa a některé hrany taky.',
             'G perms': 'Rohy a hrany se točí dokola. Nejhůř se poznávají, takže se je většina lidí učí jako poslední.'}
    body = f'''
<p class="lede">PLL (Permute the Last Layer) je poslední krok CFOP. Horní strana už je žlutá a PLL přesune horní dílky na správná místa, dokud není kostka složená. PLL má 21 případů a každý je pojmenovaný písmenem, třeba T perm nebo Ua perm.</p>
<p>S PLL teprve začínáš? Začni s <a href="{pg.link('cs/navody/pll-2-look/')}">PLL 2-look</a>, které vyřeší všechny případy jen se 6 algoritmy. Většina lidí se naučí celé PLL dřív než celé OLL: má míň případů a objeví se v každém složení.</p>
<div class="note"><p><b>Jak číst obrázky.</b> Díváš se na horní stranu shora. Barevné čárky kolem jsou boční nálepky horní vrstvy. Otáčej horní stranou, dokud tvoje kostka nevypadá jako obrázek, a pak udělej algoritmus. Na konci možná budeš muset horní stranu ještě jednou otočit.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], '', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'PLL trénuj, ne jen čti', 'Režim Učit se tě každý den naučí pár PLL. Bez omezení ti dává nekonečné zamíchání z těch, které si vybereš.', [('Učit se PLL', pg.app('pll-learn')), ('Nekonečné zamíchání', pg.app('pll-unl'))])
    body += _alg_faq([('Kolik je PLL algoritmů?', 'PLL má 21 případů a každý má svůj algoritmus. Někdy je kostka po OLL už složená a stačí jen otočit horní stranu. Tomu se říká PLL skip.'),
                      ('Které PLL se učit jako první?', 'Nejdřív 6 PLL z PLL 2-look: T, Y, Ua, Ub, H a Z. Pak přidej krátké a časté, třeba Aa, Ab, Ja a Jb. G perms nech na později.'),
                      ('Jak dlouho trvá naučit se celé PLL?', 'Když se každý den naučíš 2 nebo 3 nové případy a zopakuješ ty staré, většina lidí umí všech 21 za pár týdnů.')])
    body += go_box(pg, 'Trénuj všech 21', 'Trénuj jakékoli PLL se skutečným zamícháním nebo si měř čas složení. Zdarma, bez účtu.', [('Otevřít PLL trenažér', pg.app('pll')), ('Knihovna', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'cs/algoritmy-f2l/', 'F2L algoritmy: všech 41 případů s obrázky + F2L trenažér zdarma · cfop.io',
       'Všech 41 F2L algoritmů na Rubikovu kostku, každý případ s 3D obrázkem a alternativou bez otáčení kostky. K tomu návod, jak se F2L naučit s porozuměním.',
       'F2L algoritmy', 'Všech 41 případů s obrázky, seřazené podle toho, kde jsou dílky.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Základní vložení', 'Both on top, white to the side': 'Oba nahoře, bílá do strany',
             'Both on top, white facing up': 'Oba nahoře, bílá nahoru', 'Corner in place, edge in U face': 'Roh ve slotu, hrana nahoře',
             'Edge in place, corner in U face': 'Hrana ve slotu, roh nahoře', 'Edge and corner in place': 'Oba ve slotu'}
    notes = {'Basic inserts': 'Pár je už hotový nebo skoro hotový. Skoro všechny ostatní případy nakonec skončí jako jeden z nich, takže se je nauč jako první.',
             'Edge and corner in place': 'Oba dílky už jsou ve slotu, ale špatně. Tyhle se nejvíc vyplatí naučit nazpaměť.'}
    body = f'''
<p class="lede">F2L (First Two Layers, první dvě vrstvy) je druhý krok CFOP, hned po kříži. Spojíš roh s jeho hranou a ten pár vložíš do jeho slotu, a to čtyřikrát. F2L má 41 případů a na téhle stránce najdeš algoritmus pro každý z nich.</p>
<p>Nemusíš se učit všech 41 nazpaměť. Většina skladačů řeší F2L tak, že rozumí, jak se dílky pohybují, a algoritmy si hledají jen pro případy, které jim připadají pomalé. Jak na to, vysvětluje návod <a href="{pg.link('cs/navody/jak-se-naucit-f2l/')}">jak se naučit F2L</a>.</p>
<div class="note"><p><b>Jak číst obrázky.</b> Každý případ je v předním pravém slotu, s křížem dole. Dívej se na horní stranu a přední pravý roh své kostky. Když algoritmus začíná {a("y")} nebo {a("y'")}, nejdřív otoč celou kostku. Řádek „Nebo“ je jiný způsob, často bez otáčení kostky.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], '', c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='Nebo',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'F2L trénuj, ne jen čti', 'cfop.io ti ukáže případ v jakémkoli slotu a ty ho vyřešíš. Nekonečné zamíchání a každý den pár nových případů.', [('Učit se F2L', pg.app('f2l-learn')), ('Nekonečné zamíchání', pg.app('f2l-unl'))])
    body += _alg_faq([('Kolik je případů F2L?', 'F2L má 41 případů pro jeden slot. Stejné případy se objevují ve všech čtyřech slotech, jen z jiné strany.'),
                      ('Musím se učit F2L algoritmy nazpaměť?', 'Ze začátku ne. Většina lidí se F2L učí tak, že pochopí, jak spojit roh s hranou, čemuž se říká intuitivní F2L. Algoritmy se uč jen pro případy, které ti připadají pomalé, třeba když oba dílky uvíznou ve slotu.'),
                      ('Proč je moje F2L pomalé?', 'Obvykle kvůli pauzám, ne kvůli otáčení. Trénuj s pomalejšími tahy a hledej další pár, zatímco ještě skládáš ten současný. Tomu se říká look-ahead.')])
    body += go_box(pg, 'Trénuj všech 41', 'Každý případ funguje ve všech čtyřech slotech. Zdarma, bez účtu.', [('Otevřít F2L trenažér', pg.app('f2l')), ('Knihovna', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'cs/navody/jak-slozit-rubikovu-kostku/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]

LANG = 'cs'
CRUMB = 'Návody'
INDEX_NAME = 'Návody cfop.io'
LLMS = ('Česky', 'cfop.io česky: stejný trenažér, v češtině', 'Časté otázky')

TIMER = dict(
    path='cs/stopky/', title='Stopky na Rubikovu kostku: zdarma, se zamícháním, ao5 a ao12 · cfop.io',
    desc='Jednoduché stopky na Rubikovu kostku zdarma. Podrž mezerník (nebo stopky na mobilu), pusť a čas běží. Ke každému složení nové zamíchání. Ukazuje nejlepší čas, ao5 a ao12.',
    h1='Stopky na Rubikovu kostku', crumb=('Návody', 'cs/navody/'),
    js=dict(startHint='Podrž mezerník, pusť a čas běží', touchHint='Podrž stopky, pusť a čas běží', stopHint='Zastavíš libovolnou klávesou nebo klepnutím',
            inspHint='Inspekce. Podrž a pusť, čas poběží', clear='Smazat časy', sure='Klepni znovu pro smazání'),
    scr='Zamíchání', new='Nové zamíchání', best='Nejlepší', ao5='ao5', ao12='ao12', n='Složení', p2='+2', dnf='DNF', dl='Smazat',
    insp='Inspekce 15 s', saved='Uloženo jen v tomto zařízení.',
    text='''<h2>Jak stopky používat</h2>
<ol><li>Zamíchej kostku podle tahů nahoře, s bílou nahoře a zelenou vepředu.</li>
<li>Podrž mezerník (na mobilu podrž stopky). Až čas zezelená, jsi připravený.</li>
<li>Pusť a čas běží. Slož kostku. Zastavíš libovolnou klávesou nebo klepnutím.</li></ol>
<p>Tvoje časy zůstávají v tomto zařízení. Nic se nikam neposílá a nepotřebuješ účet.</p>
<h2>Co znamená ao5 a ao12?</h2>
<p><b>ao5</b> je tvůj průměr z 5: posledních 5 složení bez nejlepšího a nejhoršího, zprůměrovaných. <b>ao12</b> je totéž z 12 složení. Na soutěžích se počítají průměry, protože jedno šťastné složení pak moc neznamená. Podívej se, <a href="{good}">jaký je dobrý čas</a>.</p>
<h2>Co je inspekce?</h2>
<p>Na soutěži máš 15 sekund na prohlédnutí kostky, než začneš. Když začneš po 15 sekundách, přičtou se 2 sekundy (+2), a po 17 sekundách se složení nepočítá (DNF). Zapni si inspekci nahoře, ať trénuješ jako na soutěži, a využij ji k tomu, abys <a href="{cross}">naplánoval kříž</a>.</p>
<h2>O zamíchání</h2>
<p>Každé zamíchání má 20 náhodných tahů. Na soutěžích se používají zamíchání z počítače, která vyberou náhodnou pozici, ale na trénink zamíchá kostku 20 náhodných tahů stejně dobře.</p>''',
    go=('Zasekáváš se v jednom kroku?', 'Stopky ti řeknou, jak jsi rychlý. Rychlejším tě udělá trénink. Trénuj F2L, OLL a PLL s nekonečným zamícháním, zdarma.', 'Trénovat F2L', 'Jak skládat rychleji'),
    good='cs/navody/dobry-cas-rubikova-kostka/', cross='cs/navody/jak-naplanovat-kriz/', faster='cs/navody/jak-skladat-rychleji/')

TOOLS = ('Nástroje', 'Stopky', 'Stopky na Rubikovu kostku zdarma, se zamícháním, ao5 a ao12.')
