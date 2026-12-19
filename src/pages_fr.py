"""French versions of the guides and FAQ (built by build_pages.py into fr/).

Written the way French cubers talk (speedcubing.fr, French YouTube): friendly "tu"
form, "Rubik’s Cube" or "cube" for the puzzle, the English cube words French cubers
use (F2L, OLL, PLL, slot, AUF, look-ahead), with coin, arête, centre, couche, paire
and croix for the rest. Algs, case names (Sune, T perm...) and notation stay exactly
as in English. Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []
COMMON_Q = 'Questions fréquentes'


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'fr/guides/quest-ce-que-cfop/', 'Méthode CFOP : c’est quoi ? Résoudre le Rubik’s Cube rapidement, étape par étape · cfop.io',
       'La méthode CFOP est la façon la plus populaire de résoudre le Rubik’s Cube rapidement. Les quatre étapes (Cross, F2L, OLL et PLL) expliquées simplement, combien d’algorithmes il te faut, quoi apprendre en premier et un entraînement gratuit pour chaque étape.',
       'C’est quoi, CFOP ?', 'Les quatre étapes expliquées simplement, combien d’algorithmes il te faut vraiment et par où commencer.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP est la façon la plus populaire de résoudre le Rubik’s Cube rapidement. Tu résous le cube en quatre étapes : <b>Cross, F2L, OLL et PLL</b>. Le nom, ce sont simplement les premières lettres de ces étapes.</p>
<p>La plupart des cubeurs les plus rapides du monde l’utilisent. C’est aussi la suite logique quand tu sais déjà résoudre le cube avec la méthode débutant. Tu ne sais pas encore ? Lis <a href="{pg.link('fr/guides/comment-resoudre-un-rubiks-cube/')}">comment résoudre un Rubik’s Cube</a>, ou essaie la <a href="{pg.app('beginner')}">résolution guidée</a> avec ton propre cube.</p>

<h2>Les quatre étapes en bref</h2>
<ol>
<li><b>Cross (la croix).</b> Fais une croix blanche en bas, avec chaque arête alignée sur le centre à côté d’elle. Pas d’algorithmes : tu réfléchis toi-même.</li>
<li><b>F2L (First Two Layers, les deux premières couches).</b> En haut, associe un coin avec son arête, puis insère cette paire dans son slot. Quatre paires, et les deux couches du bas sont finies.</li>
<li><b>OLL (Orient the Last Layer).</b> Rends toute la face du haut jaune. Les côtés peuvent encore être mélangés.</li>
<li><b>PLL (Permute the Last Layer).</b> Remets les pièces du haut à leur place. Et voilà, le cube est résolu !</li>
</ol>
<div class="note"><p>Les cubeurs tiennent le cube avec la croix blanche <b>en bas</b> et le jaune <b>en haut</b>. Tous les guides de ce site le tiennent de la même façon.</p></div>

<h2>Étape 1 : Cross (la croix)</h2>
<p><b>Objectif :</b> les quatre arêtes blanches en bas, chacune alignée sur le centre à côté d’elle.</p>
<p><b>Pourquoi directement en bas ?</b> Dans la méthode débutant, tu fais d’abord une marguerite en haut, puis tu tournes chaque pétale vers le bas. En CFOP, tu sautes la marguerite et tu fais la croix directement en bas. Ça fait moins de mouvements, et tu gardes le haut sous les yeux pour chercher les pièces du F2L.</p>
<p><b>Comment progresser :</b></p>
<ul>
<li>Avant de tourner quoi que ce soit, repère les quatre arêtes blanches. En compétition, tu as 15 secondes pour inspecter le cube.</li>
<li>Si deux arêtes sont déjà côte à côte, résous-les ensemble.</li>
<li>Une bonne croix se fait en 8 mouvements ou moins. Si la tienne en prend 15, ralentis et planifie-la.</li>
<li>Au début, c’est dur parce que tu ne vois pas le bas. Cette sensation disparaît en quelques jours.</li>
</ul>
<p>Plus de détails dans <a href="{pg.link('fr/guides/planifier-la-croix/')}">comment planifier la croix</a>.</p>

<h2>Étape 2 : F2L (les deux premières couches)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Basic F2L insert'), 'Paire prête', 'Le coin et l’arête sont déjà associés en haut. Insère-les dans le slot :', F2L[1]['alg'], iso=True)}</div>
<p><b>Objectif :</b> résoudre les deux couches du bas en même temps, un coin et une arête à la fois.</p>
<p><b>Pourquoi c’est plus rapide :</b> dans la méthode débutant, tu places d’abord quatre coins puis quatre arêtes : huit tâches. En F2L, tu associes d’abord chaque coin avec son arête, donc il n’y a que quatre tâches et moins de mouvements.</p>
<p><b>Comment l’apprendre :</b> commence par les 4 insertions de base, puis apprends à former les paires en comprenant ce que tu fais, pas par cœur. C’est comme ça que presque tout le monde fait le F2L ; on appelle ça le F2L intuitif. Tout est expliqué dans le guide <a href="{pg.link('fr/guides/apprendre-f2l/')}">apprendre le F2L</a>, et tu as aussi les <a href="{pg.link('fr/algorithmes-f2l/')}">41 cas de F2L</a> quand tu en auras besoin.</p>
<p><b>Essaie tout de suite :</b> <a href="{pg.app('f2l-unl', ess=True)}">entraîne-toi sur les 4 insertions de base</a> avec des mélanges illimités.</p>

<h2>Étape 3 : OLL (Orient the Last Layer)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'Le premier algorithme OLL que presque tout le monde apprend :', sune['alg'])}</div>
<p><b>Objectif :</b> rendre toute la face du haut jaune avec un seul algorithme.</p>
<p><b>Comment l’apprendre :</b> l’OLL a 57 cas, mais tu commences par l’<a href="{pg.link('fr/guides/oll-2-look/')}">OLL 2-look</a> : 3 algorithmes pour la croix jaune et 7 pour finir la face. Seulement 10 algorithmes, et tu résous n’importe quel cas. Plus tard, remplace-le petit à petit par l’<a href="{pg.link('fr/algorithmes-oll/')}">OLL complet</a>, quelques cas à la fois.</p>
<p><b>Essaie tout de suite :</b> <a href="{pg.app('unl', ess=True)}">entraîne-toi sur les 7 cas de coins</a>, ou laisse le <a href="{pg.app('learn')}">mode Apprendre</a> t’apprendre quelques cas chaque jour.</p>

<h2>Étape 4 : PLL (Permute the Last Layer)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'L’algorithme PLL le plus connu :', tperm['alg'])}</div>
<p><b>Objectif :</b> déplacer les pièces jaunes à leur place pour que tous les côtés correspondent.</p>
<p><b>Comment l’apprendre :</b> commence par la <a href="{pg.link('fr/guides/pll-2-look/')}">PLL 2-look</a> : 2 algorithmes pour les coins et 4 pour les arêtes. Ensuite, apprends <a href="{pg.link('fr/algorithmes-pll/')}">les 21 PLL</a>. La plupart des gens apprennent la PLL complète avant l’OLL complète : elle a moins de cas et tu t’en sers dans presque chaque résolution.</p>
<p><b>Essaie tout de suite :</b> <a href="{pg.app('pll-unl', ess=True)}">entraîne-toi sur les 6 PLL de base</a>.</p>

{go_box(pg, 'Entraîne-toi à chaque étape', 'cfop.io t’apprend quelques cas chaque jour et te fait réviser chacun avant que tu l’oublies. Gratuit, sans compte.', [('S’entraîner au F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>Combien d’algorithmes faut-il ?</h2>
<p>Un algorithme (un « alg ») est une courte suite de mouvements, comme {a("R U R' U'")}, qui fait une chose précise. CFOP complet a 57 algorithmes OLL et 21 algorithmes PLL. Pour commencer, tu n’as pas besoin de tous.</p>
<ul>
<li><b>Pour commencer :</b> OLL 2-look (10) et PLL 2-look (6). 16 algorithmes en tout, et certains sont très courts.</li>
<li><b>Ensuite :</b> la PLL complète, 21 algorithmes.</li>
<li><b>Enfin :</b> l’OLL complète, 57 algorithmes.</li>
<li><b>F2L :</b> 41 cas, mais tu en résous la plupart en comprenant ce que tu fais, pas en les apprenant par cœur.</li>
</ul>

<h2>Ton parcours et des temps indicatifs</h2>
<p>Chacun progresse à son rythme. Voici les temps que les gens atteignent souvent à chaque étape quand ils s’entraînent régulièrement.</p>
<ol>
<li><b>Méthode débutant :</b> la première résolution prend quelques minutes. Avec de l’entraînement, 1 à 2 minutes.</li>
<li><b>Croix en bas, F2L intuitif, OLL et PLL 2-look :</b> moins d’une minute, puis plus près de 30 secondes.</li>
<li><b>PLL complète et meilleur F2L :</b> souvent 20 à 30 secondes.</li>
<li><b>OLL complète et bon look-ahead :</b> moins de 20 secondes, et encore plus vite avec le temps.</li>
</ol>
<p>La vitesse vient surtout du F2L. Chercher la paire suivante pendant que tu résous celle en cours (le look-ahead) fait gagner plus de temps qu’apprendre de nouveaux algorithmes. Les meilleurs cubeurs du monde ont une moyenne sous les 5 secondes. Pour un plan à chaque niveau, lis <a href="{pg.link('fr/guides/etre-plus-rapide/')}">comment être plus rapide</a>, et suis tes temps avec le <a href="{pg.link('fr/chrono/')}">chrono</a> gratuit.</p>

<h2>CFOP, Roux et ZZ</h2>
<p>CFOP n’est pas la seule méthode rapide. Les deux autres grandes sont :</p>
<ul>
<li><b>Roux</b> construit deux blocs 1x2x3 à gauche et à droite, puis finit la couche du milieu et la face du haut. Elle demande moins de mouvements et moins d’algorithmes, mais plus de rotations de la couche du milieu (mouvements M).</li>
<li><b>ZZ</b> oriente d’abord toutes les arêtes au début, donc tu résous le reste uniquement avec les faces gauche, droite et du haut.</li>
</ul>
<p>Avec les trois, on peut descendre sous les 10 secondes. Pour la plupart des gens, CFOP est le meilleur point de départ, parce que c’est de loin celle qui a le plus de guides, d’algorithmes et d’outils d’entraînement.</p>

<h2>Qui a inventé CFOP ?</h2>
<p>On appelle aussi CFOP la <b>méthode Fridrich</b>, d’après Jessica Fridrich. Elle a publié sa version sur Internet en 1997 et a contribué à la rendre célèbre. Beaucoup de cubeurs ont apporté des idées pour les différentes étapes.</p>

<h2>{COMMON_Q}</h2>
<h3>CFOP est-elle la méthode la plus rapide ?</h3><p>CFOP est la méthode la plus populaire chez les cubeurs les plus rapides, et beaucoup de records du monde ont été battus avec elle. D’autres méthodes sont rapides aussi, comme Roux et ZZ. Pour la plupart des gens, CFOP a le plus de guides et d’aide, donc c’est la plus facile à apprendre.</p>
<h3>CFOP est-elle difficile à apprendre ?</h3><p>Pas plus difficile que la méthode débutant, juste plus longue. Commence avec 16 algorithmes et le F2L intuitif. Apprends le reste petit à petit, quelques cas par jour.</p>
<h3>Les enfants peuvent-ils apprendre CFOP ?</h3><p>Oui. Beaucoup des cubeurs les plus rapides ont commencé enfants. Si tu sais résoudre le cube avec la méthode débutant, tu es prêt.</p>
<h3>Quoi apprendre après CFOP ?</h3><p>Beaucoup de cubeurs rapides ajoutent COLL ou ZBLL, qui résolvent une plus grande partie de la dernière couche d’un coup. Ce sont de gros ensembles, alors lance-toi seulement quand tu connais l’OLL et la PLL complètes.</p>
"""


@guide('guides/cube-notation/', 'fr/guides/notation-du-cube/', 'Notation du Rubik’s Cube : que veulent dire R, U, F, R\' dans les algorithmes · cfop.io',
       'Un guide simple de la notation du Rubik’s Cube : ce que veulent dire R, U, F, L, D et B, ce que signifient \' et 2, plus les mouvements larges (wide), la couche du milieu M et les rotations x, y, z. Pour savoir lire les algorithmes.',
       'Comment lire les mouvements du cube', 'Ce que veulent dire R, U, F et R\', plus les mouvements larges et les rotations.')
def g_notation(pg):
    return f'''
<p class="lede">Les algorithmes du Rubik’s Cube s’écrivent avec des lettres. Chaque lettre est une rotation d’une face du cube. Avec six lettres et deux symboles, tu peux lire presque n’importe quel algorithme.</p>

<h2>D’abord, tiens le cube</h2>
<p>Tiens le cube avec une face tournée vers toi. C’est la face <b>avant</b>. Tu lis les lettres de ton point de vue. En CFOP, le jaune est en général en haut.</p>

<h2>Les six faces</h2>
<p>Les lettres viennent de l’anglais et s’utilisent de la même façon partout dans le monde :</p>
<ul>
<li>{a("R")} Droite (Right)</li>
<li>{a("L")} Gauche (Left)</li>
<li>{a("U")} Haut (Up)</li>
<li>{a("D")} Bas (Down)</li>
<li>{a("F")} Avant (Front), la face tournée vers toi</li>
<li>{a("B")} Arrière (Back)</li>
</ul>
<p>Une lettre seule veut dire : tourne cette face d’un quart de tour dans le <b>sens horaire</b>, comme si tu regardais cette face bien en face.</p>
<div class="note"><p>Astuce pour {a("R")} : l’avant de la face droite monte, et en haut elle s’éloigne de toi. Pour {a("U")} : l’avant de la face du haut part <b>vers la gauche</b>.</p></div>

<h2>Deux symboles</h2>
<ul>
<li><b>' (se dit « prime »)</b> veut dire tourner dans l’autre sens, le sens antihoraire. Avec {a("R'")} (« R prime »), l’avant de la face droite <b>descend</b>.</li>
<li><b>2</b> veut dire tourner deux fois (un demi-tour). {a("U2")} est pareil que {a("U U")}. Le sens n’a pas d’importance.</li>
</ul>
<p>Donc {a("R U R' U'")} veut dire : droite en haut, haut vers la gauche, droite en bas, haut vers la droite. Les cubeurs appellent ça le « sexy move », et on le retrouve dans énormément d’algorithmes.</p>
{go_box(pg, 'Essaie sur un vrai cas', 'Choisis n’importe quel cas sur cfop.io, lis l’algorithme et fais-le lentement sur ton cube.', [('Commencer l’OLL', pg.app('oll'))])}

<h2>Mouvements larges (wide)</h2>
<p>Une lettre minuscule veut dire que tu tournes deux couches à la fois : la face et la couche du milieu juste à côté.</p>
<ul>
<li>{a("r")} c’est R plus la couche du milieu. Sur d’autres sites, ça s’écrit {a("Rw")}.</li>
<li>{a("f")} c’est F plus la couche du milieu derrière. Tu le croiseras dans l’OLL 2-look.</li>
</ul>

<h2>Couches du milieu</h2>
<ul>
<li>{a("M")} tourne la couche du milieu entre L et R. Dans le même sens que {a("L")} : l’avant <b>descend</b>.</li>
<li>{a("E")} est la couche du milieu entre U et D, et {a("S")} celle entre F et B. Tu en auras rarement besoin.</li>
</ul>

<h2>Tourner tout le cube</h2>
<ul>
<li>{a("x")} tourne tout le cube comme {a("R")}.</li>
<li>{a("y")} tourne tout le cube comme {a("U")}.</li>
<li>{a("z")} tourne tout le cube comme {a("F")}.</li>
</ul>
<p>Une rotation ne mélange rien du tout. Elle change juste la face qui est tournée vers toi.</p>
'''


@guide('guides/2-look-oll/', 'fr/guides/oll-2-look/', 'OLL 2-look : les 10 algorithmes OLL du Rubik’s Cube avec images · cfop.io',
       'Apprends l’OLL 2-look : 3 algorithmes pour la croix jaune et 7 algorithmes pour finir la face jaune du Rubik’s Cube. Avec images, explications simples et un entraîneur gratuit.',
       'OLL 2-look', 'Rends la face du haut jaune avec 10 algorithmes. Commence ici avant l’OLL complète.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">L’OLL est l’étape où tu rends toute la face du haut jaune. L’OLL complète a 57 cas. L’OLL 2-look la découpe en deux petites étapes, et il te suffit de 10 algorithmes.</p>
<ol><li><b>Étape 1 :</b> fais la croix jaune (3 algorithmes).</li><li><b>Étape 2 :</b> tourne les coins pour mettre le jaune en haut (7 algorithmes).</li></ol>
<p>Tiens le cube avec le jaune en haut. Les images montrent la face du haut, vue d’en haut. Les carrés jaunes sont des stickers jaunes. Les carrés gris sont de n’importe quelle autre couleur. Les petits traits autour sont les stickers des côtés qui regardent vers l’extérieur.</p>

<h2>Étape 1 : la croix jaune</h2>
<p>Regarde seulement les quatre <b>arêtes</b> du haut (les pièces du milieu de chaque côté). Ignore les coins pour l’instant, ils sont pâlis sur les images. Tu verras une de ces trois formes.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Ligne jaune'), 'Ligne', 'Place la ligne de gauche à droite.', LINE)}
{case_card(oll_svg(P_ELL, 'L jaune'), 'Forme en L', 'Place le L en arrière à gauche, comme sur l’image.', ELL)}
{case_card(oll_svg(P_DOT, 'Point jaune'), 'Point', 'Fais une fois l’algorithme de la ligne. Tu as maintenant un L ou une ligne : fais son algorithme.', DOT)}
</div>
<p>Pour le point, tu peux aussi faire d’un coup l’algorithme long en dessous. C’est l’algorithme de la ligne suivi du même mouvement, mais avec le {a("f")} large.</p>
<p>Les trois algorithmes reposent sur la même idée : {a("F")}, un petit mouvement, puis {a("F'")}. Si tu connais déjà {a("R U R' U'")}, tu sais déjà faire la plupart d’entre eux.</p>
{go_box(pg, 'Tu as la croix ?', 'Maintenant, entraîne-toi sur les 7 cas de coins. cfop.io te donne des mélanges illimités avec seulement ces 7 cas.', [('S’entraîner sur les 7 cas de base', pg.app('unl', ess=True)), ('Apprendre un par un', pg.app('learn'))])}

<h2>Étape 2 : la face jaune (7 cas)</h2>
<p>Tu as déjà la croix jaune. Compte combien de coins ont le jaune en haut : <b>aucun</b>, <b>un</b> ou <b>deux</b>. Ça te dit quel groupe tu as.</p>
<ul>
<li><b>Un coin jaune en haut :</b> Sune ou Antisune. Ce sont les deux premiers algorithmes à apprendre.</li>
<li><b>Aucun coin jaune en haut :</b> H ou Pi. Regarde où sont les stickers jaunes sur les côtés.</li>
<li><b>Deux coins jaunes en haut :</b> U, T ou L.</li>
</ul>
<p>Tourne la face du haut (avec {a("U")}) jusqu’à ce qu’elle ressemble à une des images, puis fais l’algorithme.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Tu ne sais pas lequel choisir ?</b> Si tu ne veux apprendre qu’un seul algorithme, prends le Sune. Tu peux résoudre les sept cas en faisant le Sune, en regardant à nouveau et en recommençant. C’est juste plus long.</p></div>

<h2>Et ensuite ?</h2>
<p>Quand l’OLL 2-look te semble facile, apprends la <a href="{pg.link('fr/guides/pll-2-look/')}">PLL 2-look</a>. Après ça, la plupart des gens apprennent la <a href="{pg.link('fr/algorithmes-pll/')}">PLL complète</a> avant l’<a href="{pg.link('fr/algorithmes-oll/')}">OLL complète</a>, parce qu’elle a moins de cas et que chaque algorithme fait gagner plus de temps.</p>
{go_box(pg, 'Entraîne-toi à l’OLL 2-look', 'Le mode Apprendre commence justement par ces 7 cas, quelques-uns par jour, et te fait réviser chacun avant que tu l’oublies.', [('Commencer à apprendre', pg.app('learn')), ('Voir les 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'fr/guides/pll-2-look/', 'PLL 2-look : les 6 algorithmes PLL du Rubik’s Cube qu’il te faut · cfop.io',
       'Apprends la PLL 2-look : échange les coins avec la T perm ou la Y perm, puis place les arêtes avec la Ua, Ub, H ou Z perm. Avec images et un entraîneur gratuit pour le Rubik’s Cube.',
       'PLL 2-look', 'Finis le cube avec 6 algorithmes : 2 pour les coins et 4 pour les arêtes.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Des phares sur un seul côté. Mets-les <b>à gauche</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'Pas de phares, sur aucun côté. Fais-la depuis n’importe quel côté.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'Un côté est fini. Mets-le <b>à l’arrière</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Un côté est fini, à l’arrière. Les arêtes tournent dans l’autre sens.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Aucun côté n’est fini. Chaque arête est en face de sa place.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Aucun côté n’est fini. Les arêtes s’échangent avec leur voisine. Tiens le cube comme sur l’image.', PLL['Z']))
    return f'''
<p class="lede">La PLL est la dernière étape. La face du haut est déjà jaune, et maintenant tu remets les pièces du haut à leur place. La PLL complète a 21 cas. La PLL 2-look la découpe en deux étapes, et il te suffit de 6 algorithmes.</p>
<ol><li><b>Étape 1 :</b> place les coins (2 algorithmes).</li><li><b>Étape 2 :</b> place les arêtes (4 algorithmes).</li></ol>
<p>Les images montrent la face du haut vue d’en haut, avec autour les stickers des côtés de la couche du haut.</p>

<h2>Étape 1 : les coins</h2>
<p>Cherche des <b>phares</b> (headlights) sur les côtés de la couche du haut : deux coins du même côté avec la même couleur. Tourne la face du haut pour vérifier les quatre côtés.</p>
<ul>
<li><b>Des phares sur tous les côtés :</b> les coins sont bons. Passe à l’étape 2.</li>
<li><b>Des phares sur un côté :</b> mets-les à gauche et fais la T perm.</li>
<li><b>Pas de phares :</b> fais la Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Après cette étape, tu devras peut-être tourner la face du haut avec {a("U")} pour que les coins correspondent aux côtés.</p>

<h2>Étape 2 : les arêtes</h2>
<p>Maintenant, tous les côtés ont des phares. Cherche un côté <b>fini</b> (les trois stickers identiques).</p>
<ul>
<li><b>Un côté fini :</b> c’est une U perm. Mets le côté fini à l’arrière.</li>
<li><b>Aucun côté fini :</b> H perm ou Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>Pour finir, tourne la face du haut avec {a("U")} si besoin, et c’est fini.</p>
<div class="note"><p><b>Tu ne sais pas si c’est Ua ou Ub ?</b> Fais la Ua. Si le cube n’est pas résolu, refais la Ua une fois. Deux Ua, c’est pareil qu’une Ub.</p></div>
{go_box(pg, 'Entraîne-toi à la PLL 2-look', 'Entraîne-toi sur ces 6 cas seulement avec des mélanges illimités, ou apprends-les petit à petit.', [('S’entraîner sur les 6 cas de base', pg.app('pll-unl', ess=True)), ('Apprendre un par un', pg.app('pll-learn'))])}

<h2>Et ensuite ?</h2>
<p>Apprends le reste de la <a href="{pg.link('fr/algorithmes-pll/')}">PLL</a> petit à petit. Aa, Ab, Jb et Ja sont bien pour commencer, parce qu’elles sont courtes et tombent souvent. Le mode Apprendre de l’entraîneur suit à peu près cet ordre.</p>
{go_box(pg, 'Les 21 PLL', 'Regarde chaque cas avec son algorithme et choisis ceux que tu veux travailler.', [('Ouvrir la bibliothèque PLL', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Coin en haut, blanc à droite.', 2: 'Coin en haut, blanc devant.',
            3: 'Coin en haut, blanc devant.', 4: 'Coin en haut, blanc à droite.'}


@guide('guides/how-to-learn-f2l/', 'fr/guides/apprendre-f2l/', 'Apprendre le F2L : les 4 insertions de base et comment former les paires · cfop.io',
       'Tutoriel F2L pour débutants : ce qu’est le F2L, les 4 insertions de base, comment associer un coin et une arête, et comment travailler les 41 cas avec les algorithmes F2L du Rubik’s Cube.',
       'Comment apprendre le F2L', 'Les 4 insertions de base, comment se forme une paire et comment s’entraîner.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Insertion'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L veut dire First Two Layers : les deux premières couches. Après la croix, tu résous les deux couches du bas en même temps, un coin et une arête à la fois. C’est la plus grande étape de CFOP, et c’est elle qui te prend le plus de temps.</p>

<h2>Le principe</h2>
<p>Chaque slot entre deux centres de côté a besoin d’un coin (avec du blanc) et d’une arête. Au lieu de les placer séparément :</p>
<ol><li>trouve le coin et l’arête,</li><li>associe-les en haut pour former une <b>paire</b>,</li><li>insère cette paire dans son slot.</li></ol>
<p>Fais ça quatre fois et les deux premières couches sont finies.</p>

<h2>Commence par les 4 insertions de base</h2>
<p>Ce sont les cas où la paire est déjà prête, ou presque. Apprends-les en premier : la plupart des autres cas de F2L finissent par devenir l’un d’eux. Les images montrent le slot avant droit.</p>
<div class="cases">{cards}</div>
<p>Le {a("y'")} au début d’un algorithme veut dire que tu tournes d’abord tout le cube, pour amener un autre slot en avant à droite. Certains cubeurs font {a("F' U' F")} à la place de {a("y' R' U' R")}. Les deux marchent.</p>
{go_box(pg, 'Entraîne-toi aux 4 insertions de base', 'cfop.io te montre une paire, et tu l’insères dans son slot. Mélanges illimités, dans n’importe quel slot.', [('S’entraîner aux insertions', pg.app('f2l-unl', ess=True)), ('Apprendre le F2L', pg.app('f2l-learn'))])}

<h2>Forme les paires toi-même</h2>
<p>Tu peux résoudre presque tous les cas de F2L en réfléchissant, pas en apprenant par cœur. Quelques astuces :</p>
<ul>
<li><b>Écarte l’arête.</b> Tourne la face du haut pour que l’arête ne soit pas juste au-dessus du slot que tu veux utiliser.</li>
<li><b>Utilise un slot vide.</b> Sors la paire avec {a("R U R'")} ou {a("R U' R'")}, arrange-la, puis remets-la.</li>
<li><b>Ramène-toi à une insertion de base.</b> Ton but, c’est toujours de transformer le cas en l’un des 4 ci-dessus.</li>
<li><b>Prends ton temps.</b> Lent et fluide, sans aucune pause, c’est plus rapide que vite avec de longues pauses. On appelle ça le look-ahead.</li>
</ul>

<h2>Quand apprendre les algorithmes F2L</h2>
<p>Le F2L a 41 cas. Tu n’as pas besoin de tous les connaître par cœur. Quand tu sauras former les paires tout seul, repère les cas qui te paraissent lents ou bizarres, par exemple quand les deux pièces sont coincées dans le slot. Va voir les <a href="{pg.link('fr/algorithmes-f2l/')}">41 algorithmes F2L</a> avec images.</p>
{go_box(pg, 'Parcours les 41 cas', 'Chacun a son algorithme, son image, et marche dans n’importe lequel des quatre slots.', [('Ouvrir la bibliothèque F2L', pg.app('f2l-lib')), ('Apprendre le F2L', pg.app('f2l-learn'))])}
'''


# ---------- être plus rapide (réponses directes à ce que les gens cherchent) ----------
@guide('guides/how-to-get-faster/', 'fr/guides/etre-plus-rapide/', 'Comment être plus rapide au Rubik’s Cube : un plan simple pour chaque niveau · cfop.io',
       'Comment résoudre le Rubik’s Cube plus vite ? Fais moins de pauses, planifie la croix à l’avance, apprends CFOP en 2-look puis complet, et entraîne tes algorithmes jusqu’à ce qu’ils viennent tout seuls. Un plan clair pour chaque temps.',
       'Comment être plus rapide au Rubik’s Cube', 'Où part vraiment ton temps et quoi apprendre ensuite à chaque niveau.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">La plupart du temps ne se perd pas à tourner lentement, mais dans les <b>pauses</b>. Pour être plus rapide, apprends CFOP étape par étape, planifie la croix avant de commencer, cherche les pièces suivantes pendant que tu tournes, et entraîne tes algorithmes jusqu’à ne plus avoir à y penser.</p>

<h2>Où part ton temps</h2>
<p>Filme-toi pendant une résolution et regarde la vidéo. Tu verras des moments où tes mains s’arrêtent et où tes yeux cherchent la pièce suivante. Ces pauses prennent plus de temps que les rotations elles-mêmes. Le moyen le plus simple d’avoir de meilleurs temps n’est donc pas de tourner plus vite, mais de t’arrêter moins.</p>

<h2>Quoi apprendre ensuite selon ton temps</h2>
<h3>Plus d’1 minute</h3>
<p>Maîtrise bien la <a href="{L('fr/guides/comment-resoudre-un-rubiks-cube/')}">méthode débutant</a>, puis apprends l’<a href="{L('fr/guides/oll-2-look/')}">OLL 2-look</a> et la <a href="{L('fr/guides/pll-2-look/')}">PLL 2-look</a> pour la dernière couche. 16 algorithmes courts en tout, et c’est le plus grand bond.</p>
<h3>De 1 minute à 40 secondes</h3>
<p>Apprends le <a href="{L('fr/guides/apprendre-f2l/')}">F2L</a> pour les deux premières couches : associe un coin avec son arête et insère-les ensemble dans le slot. Commence à faire la croix en bas pour voir les pièces suivantes.</p>
<h3>De 40 à 25 secondes</h3>
<p>Apprends la <a href="{L('fr/algorithmes-pll/')}">PLL complète</a> (21 algorithmes). Elle tombe à chaque résolution, donc ça se voit vite. Entraîne-toi à <a href="{L('fr/guides/planifier-la-croix/')}">planifier toute la croix</a> pendant l’inspection.</p>
<h3>De 25 à 15 secondes</h3>
<p>Apprends l’<a href="{L('fr/algorithmes-oll/')}">OLL complète</a> petit à petit, quelques cas à la fois, et travaille le look-ahead en F2L : tourne assez lentement pour ne jamais devoir t’arrêter.</p>
<h3>Moins de 15 secondes</h3>
<p>Maintenant, ce sont les détails qui comptent : de meilleurs algorithmes pour les cas de F2L difficiles, moins de rotations du cube et la résolution avec n’importe quelle couleur en bas.</p>

<h2>5 habitudes qui aident à tous les niveaux</h2>
<ol>
<li><b>Ralentis pour aller plus vite.</b> Fais quelques résolutions à moitié vitesse, mais sans jamais t’arrêter. Ça te paraîtra lent, mais tes temps vont baisser.</li>
<li><b>Utilise l’inspection.</b> En compétition, tu as 15 secondes pour regarder le cube avant de commencer. Planifie ta croix pendant ce temps.</li>
<li><b>Entraîne-toi, ne te contente pas de regarder.</b> En regardant une vidéo une fois, tu comprends un algorithme. En te le rappelant toi-même encore et encore, tu le retiens.</li>
<li><b>Travaille ton étape la plus lente.</b> Chronomètre chaque étape. Si le F2L te prend la moitié du temps, travaille le F2L.</li>
<li><b>Prends un speedcube.</b> Un speedcube magnétique tourne facilement et ne bloque pas. Il ne te rendra pas rapide tout seul, mais un vieux cube dur te freine.</li>
</ol>
{go_box(pg, 'Travaille l’étape qui te freine', 'Le mode Apprendre t’apprend quelques cas chaque jour et te les fait réviser avant que tu les oublies. Gratuit, sans compte.', [('S’entraîner au F2L', pg.app('f2l')), ('S’entraîner à l’OLL', pg.app('oll')), ('S’entraîner à la PLL', pg.app('pll'))])}
''' + _alg_faq([('Combien de temps pour passer sous la minute ?', 'Avec quelques petites séances par semaine, la plupart des gens passent sous la minute en quelques semaines, une fois qu’ils ont appris l’OLL et la PLL 2-look.'),
                ('Faut-il apprendre tous les algorithmes pour être rapide ?', 'Non. Avec l’OLL 2-look, la PLL complète et le F2L intuitif, beaucoup de gens descendent sous les 20 secondes. L’OLL complète aide surtout après.'),
                ('Un meilleur cube me rendra-t-il plus rapide ?', 'Un peu. Un speedcube magnétique est plus fluide qu’un cube de magasin et ne bloque pas. Mais l’entraînement compte beaucoup plus.')]) + \
        f'<p>Tu veux suivre tes temps ? Utilise le <a href="{L("fr/chrono/")}">chrono Rubik’s Cube</a> gratuit.</p>'


@guide('guides/how-to-plan-the-cross/', 'fr/guides/planifier-la-croix/', 'Comment planifier la croix du Rubik’s Cube (en 8 mouvements ou moins) · cfop.io',
       'Comment faire la croix blanche rapidement : planifie-la pendant l’inspection, fais-la en bas et réussis-la en 8 mouvements ou moins. Des astuces simples et un exercice pour débutants.',
       'Comment planifier la croix', 'Planifie-la avant de commencer, fais-la en bas, en 8 mouvements ou moins.')
def g_cross(pg):
    return f'''
<p class="lede">La croix est la première étape de CFOP : quatre arêtes blanches autour du centre blanc, chacune alignée avec le centre de son côté. Toute croix peut se faire en <b>8 mouvements ou moins</b>, et les bons cubeurs planifient toute la croix avant de faire le premier mouvement.</p>

<h2>Fais la croix en bas</h2>
<p>Beaucoup de débutants font la croix en haut pour pouvoir la voir. En CFOP, on la fait <b>en bas</b>, parce que l’étape suivante, le F2L, se construit dessus. Si le blanc reste en bas, tu n’as pas besoin de retourner le cube après la croix. Ça te paraîtra bizarre quelques jours, puis tu t’y habitueras.</p>

<h2>Comment la planifier, étape par étape</h2>
<ol>
<li><b>Trouve les quatre arêtes blanches.</b> Avant de tourner quoi que ce soit, repère où est chacune d’elles.</li>
<li><b>Planifie les deux premières.</b> Choisis deux arêtes faciles à descendre et fais les mouvements dans ta tête.</li>
<li><b>Suis les deux autres.</b> Regarde où vont les deux dernières arêtes après les premiers mouvements.</li>
<li><b>Fais-la sans t’arrêter.</b> Fais toute la croix d’un coup, et cherche déjà des yeux la première paire de F2L.</li>
</ol>
<p>Au début, ne te prends pas la tête à planifier les quatre. En planifier deux, c’est déjà un super début. En compétition, tu as 15 secondes pour regarder le cube avant de commencer. On appelle ça l’inspection, et c’est justement là qu’on planifie la croix.</p>

<h2>Astuces pour une croix plus courte</h2>
<ul>
<li><b>Résous les arêtes les unes par rapport aux autres.</b> Si deux arêtes blanches sont déjà côte à côte dans le bon ordre, tu peux les placer ensemble.</li>
<li><b>Aligne les centres à la fin.</b> Mets les arêtes dans le bon ordre, et à la fin un seul tour de la couche du bas aligne tout.</li>
<li><b>Compte tes mouvements.</b> Si ta croix prend souvent plus de 8 mouvements, il existait un chemin plus court. Refais le même mélange et trouve-le.</li>
</ul>

<h2>Un exercice simple</h2>
<p>Mélange le cube, regarde-le 15 secondes, puis ferme les yeux et essaie de faire la croix à l’aveugle. Ouvre les yeux et vérifie. Au début, tu te tromperas souvent, et c’est justement le but : ça t’apprend à planifier à l’avance.</p>
{go_box(pg, 'Étape suivante : les deux premières couches', 'Après la croix vient le F2L, là où on perd le plus de temps. Entraîne-toi avec des mélanges illimités.', [('Apprendre le F2L', pg.app('f2l-learn')), ('Guide du F2L', pg.link('fr/guides/apprendre-f2l/'))])}
''' + _alg_faq([('Combien de mouvements pour la croix ?', 'Toute croix peut se faire en 8 mouvements ou moins, et la solution la plus courte de la croix blanche fait environ 6 mouvements en moyenne. Si la tienne en prend souvent 10 ou plus, entraîne-toi à la planifier.'),
                ('Faut-il faire la croix en bas ?', 'Pour CFOP, oui. Avec la croix en bas, tu vois les pièces du F2L et tu n’as pas besoin de retourner le cube après la croix.'),
                ('Avec quelle couleur commencer ?', 'La plupart des gens commencent par le blanc, et c’est très bien. Certains cubeurs rapides commencent avec n’importe quelle couleur, et trouvent ainsi souvent une croix plus facile. Ça, tu l’apprendras plus tard.')])


@guide('guides/good-rubiks-cube-time/', 'fr/guides/bon-temps-rubiks-cube/', 'C’est quoi un bon temps au Rubik’s Cube ? Temps moyens par niveau · cfop.io',
       'Un bon temps au Rubik’s Cube : pour un débutant, moins d’1 minute c’est bien, moins de 30 secondes c’est rapide et moins de 20 secondes c’est très bien. Les temps de chaque niveau et comment y arriver.',
       'C’est quoi un bon temps au Rubik’s Cube ?', 'Les temps habituels à chaque niveau et quoi apprendre pour passer au niveau suivant.')
def g_goodtime(pg):
    rows = [('Première résolution', 'souvent 5 à 30 minutes', 'Tout à fait normal. Tu suis un guide pour la première fois.'),
            ('Méthode débutant', '1 à 2 minutes', 'Tu résous le cube sans guide.'),
            ('OLL et PLL 2-look', '40 secondes à 1 minute', 'Tu utilises les premières étapes de CFOP.'),
            ('PLL complète, un peu de F2L', '25 à 40 secondes', 'Rapide, comparé à la plupart des gens que tu croiseras.'),
            ('CFOP complet', 'moins de 20 secondes', 'Très bien. Beaucoup de cubeurs visent le « sub-20 ».'),
            ('Meilleurs compétiteurs', 'moyenne sous les 7 secondes', 'Des années d’entraînement quotidien.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Pour un débutant, résoudre le cube en <b>moins d’1 minute</b> est un bon temps. Moins de 30 secondes, c’est rapide, et moins de 20 secondes, c’est très bien. Les meilleurs du monde le résolvent même en moins de 3 secondes, mais ça prend des années.</p>

<h2>Les temps par niveau</h2>
<p>Ce sont des temps approximatifs et habituels. Chacun apprend à son rythme.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Niveau</th><th>Temps habituel</th><th>Ce que ça veut dire</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Que veulent dire « sub-20 » et « ao5 »</h2>
<p><b>Sub-20</b> veut dire « moins de 20 secondes ». Les cubeurs nomment ainsi leurs objectifs : sub-1 (minute), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> veut dire « moyenne de 5 » (average of 5). Tu fais 5 résolutions, tu enlèves la meilleure et la pire, et tu fais la moyenne des 3 qui restent. C’est comme ça qu’on calcule les classements en compétition, pour qu’une seule résolution chanceuse ne compte pas trop. <b>ao12</b>, c’est pareil avec 12 résolutions.</p>

<h2>Comment passer au niveau suivant</h2>
<p>Pour passer de débutant à des temps rapides, il s’agit surtout d’apprendre <a href="{L('fr/guides/quest-ce-que-cfop/')}">CFOP</a> étape par étape et de t’entraîner sans pauses. Tu trouveras un plan pour chaque niveau dans le guide <a href="{L('fr/guides/etre-plus-rapide/')}">comment être plus rapide</a>.</p>
{go_box(pg, 'Mesure ton temps', 'Un chrono Rubik’s Cube gratuit, avec mélange, ao5 et ao12. Tes temps restent uniquement sur ton appareil.', [('Ouvrir le chrono', L('fr/chrono/')), ('Comment aller plus vite', L('fr/guides/etre-plus-rapide/'))])}
''' + _alg_faq([('C’est quoi un bon temps pour un débutant ?', 'Pour un débutant, moins d’1 minute est un bon objectif. Avec la méthode débutant, moins de 2 minutes, c’est déjà super.'),
                ('Quel est le temps moyen pour résoudre un Rubik’s Cube ?', 'La plupart des gens qui apprennent la méthode débutant résolvent le cube en 1 à 2 minutes. Ceux qui apprennent CFOP passent en général sous les 30 secondes.'),
                ('30 secondes, c’est un bon temps ?', 'Oui. Résoudre le cube en 30 secondes, c’est plus rapide que presque tous ceux qui savent le résoudre. L’objectif suivant, c’est le sub-20.')])


INDEX = ('fr/guides/', 'Guides CFOP : notation du Rubik’s Cube, F2L, OLL et PLL 2-look · cfop.io',
         'Des guides courts et simples sur la méthode CFOP pour le Rubik’s Cube : c’est quoi CFOP, comment lire les mouvements, comment résoudre un Rubik’s Cube, F2L, OLL 2-look et PLL 2-look.',
         'Guides', 'Des guides courts sur la méthode CFOP, écrits pour que tout le monde puisse suivre. Chaque guide se termine par un bouton qui t’emmène directement à l’entraînement.',
         'Une petite question ? Jette un œil aux <a href="{faq}">questions fréquentes</a>.')

FAQ_PAGE = ('fr/faq/', 'FAQ méthode CFOP et Rubik’s Cube : algorithmes, OLL et PLL 2-look, temps et plus · cfop.io',
            'Des réponses courtes sur la méthode CFOP : ce que ça veut dire, combien d’algorithmes il y a, OLL et PLL 2-look, quoi apprendre en premier et comment marche cfop.io.',
            'Questions fréquentes', 'Des réponses courtes sur CFOP et sur ce site. Pour de l’aide étape par étape, va voir les <a href="{guides}">guides</a>.',
            ('Envie de t’entraîner ?', 'Choisis une étape et lance-toi. Pas besoin de compte.'))


def faq_items(pg):
    L = pg.link
    return [
        ('Que veut dire CFOP ?',
         f'<p>Cross (la croix), F2L (First Two Layers, les deux premières couches), OLL (Orient the Last Layer) et PLL (Permute the Last Layer). Ce sont les quatre étapes de la méthode, dans cet ordre. <a href="{L("fr/guides/quest-ce-que-cfop/")}">En savoir plus sur CFOP</a>.</p>'),
        ('CFOP est-elle adaptée aux débutants ?',
         f'<p>Oui, si tu sais déjà résoudre le cube avec la méthode débutant. Commence par faire la croix en bas, apprends les 4 insertions de base du F2L, puis l’<a href="{L("fr/guides/oll-2-look/")}">OLL 2-look</a> et la <a href="{L("fr/guides/pll-2-look/")}">PLL 2-look</a>. Pour commencer, 16 algorithmes suffisent.</p>'),
        ('Combien d’algorithmes y a-t-il dans CFOP ?',
         '<p>CFOP complet a 57 cas OLL et 21 cas PLL, donc 78 algorithmes pour la dernière couche. Le F2L a 41 cas, mais la plupart des gens les résolvent en comprenant ce qu’ils font, pas par cœur. La version courte, OLL et PLL 2-look, n’a que 16 algorithmes.</p>'),
        ('C’est quoi l’OLL 2-look ?',
         f'<p>Une façon de faire l’OLL en deux étapes au lieu d’une : d’abord la croix jaune (3 algorithmes), puis l’orientation des coins jaunes (7 algorithmes). <a href="{L("fr/guides/oll-2-look/")}">Voir les 10 algorithmes avec images</a>.</p>'),
        ('C’est quoi la PLL 2-look ?',
         f'<p>La PLL en deux étapes : d’abord les coins (T perm ou Y perm), puis les arêtes (Ua, Ub, H ou Z perm). 6 algorithmes en tout. <a href="{L("fr/guides/pll-2-look/")}">Voir le guide</a>.</p>'),
        ('Quoi apprendre d’abord, l’OLL complète ou la PLL complète ?',
         '<p>La plupart des gens apprennent d’abord la PLL complète. Elle n’a que 21 cas, tombe à chaque résolution, et ses algorithmes sont faciles à reconnaître. Ensuite, apprends l’OLL complète petit à petit.</p>'),
        ('Quelle est la différence entre OLL et PLL ?',
         '<p>L’OLL rend toute la face du haut d’une seule couleur (le jaune). La PLL déplace ensuite ces pièces jaunes à leur place, pour que les côtés correspondent et que le cube soit résolu.</p>'),
        ('Combien de temps faut-il pour apprendre CFOP ?',
         '<p>Ça dépend de combien tu t’entraînes. Beaucoup de gens maîtrisent l’OLL et la PLL 2-look en une ou deux semaines avec un petit entraînement quotidien. L’OLL et la PLL complètes prennent en général quelques mois. Apprendre 2 ou 3 nouveaux cas par jour et réviser les anciens marche mieux que tout apprendre d’un coup.</p>'),
        ('C’est quoi un bon temps avec CFOP ?',
         '<p>Passer sous la minute est un super premier objectif. Avec une dernière couche en 4-look (OLL et PLL 2-look) et un F2L fluide, beaucoup de gens descendent sous les 30 secondes. Les meilleurs cubeurs du monde ont une moyenne d’environ 4 à 5 secondes.</p>'),
        ('Ai-je besoin d’un speedcube ?',
         '<p>Ce n’est pas obligatoire, mais ça aide beaucoup. Un speedcube magnétique pas cher tourne bien plus facilement qu’un vieux cube de magasin de jouets, donc les algorithmes sont plus faciles à faire.</p>'),
        ('Que veulent dire R, U et R\' ?',
         f'<p>Ce sont des mouvements. R tourne la face droite et U la face du haut. \' (prime) veut dire tourner dans l’autre sens, et 2 veut dire tourner deux fois. <a href="{L("fr/guides/notation-du-cube/")}">Le guide complet de la notation</a>.</p>'),
        ('Comment résoudre un Rubik’s Cube pour la première fois ?',
         f'<p>Utilise la méthode débutant : résous le cube couche par couche, en commençant par la croix blanche. Lis <a href="{L("fr/guides/comment-resoudre-un-rubiks-cube/")}">comment résoudre un Rubik’s Cube</a> en 8 étapes, ou essaie la <a href="{pg.app("beginner")}">résolution guidée</a> avec ton propre cube et un cube 3D qui montre chaque mouvement.</p>'),
        ('Où trouver tous les algorithmes OLL, PLL et F2L ?',
         f'<p>Chaque cas a sa page avec images : <a href="{L("fr/algorithmes-oll/")}">57 algorithmes OLL</a>, <a href="{L("fr/algorithmes-pll/")}">21 algorithmes PLL</a> et <a href="{L("fr/algorithmes-f2l/")}">41 algorithmes F2L</a>. Chaque algorithme est vérifié sur un simulateur.</p>'),
        ('C’est quoi le F2L ?',
         f'<p>F2L veut dire First Two Layers, les deux premières couches. C’est la deuxième étape de CFOP. En haut, tu associes un coin avec une arête, puis tu insères cette paire dans son slot, et ça quatre fois. <a href="{L("fr/guides/apprendre-f2l/")}">Comment apprendre le F2L</a>.</p>'),
        ('Que veut dire « perm » dans PLL ?',
         '<p>« Perm » est l’abréviation de permutation, c’est-à-dire l’échange de pièces. Chaque cas de PLL a un nom et un algorithme, comme la T perm ou la Ua perm. Les noms sont des lettres qui rappellent à peu près comment les pièces bougent.</p>'),
        ('Dans quel ordre apprendre CFOP ?',
         '<p>La méthode débutant, puis la croix en bas, puis le F2L en formant les paires, puis l’OLL et la PLL 2-look, puis la PLL complète et enfin l’OLL complète. Ensuite, travaille le look-ahead et les finger tricks (les mouvements avec les doigts).</p>'),
        ('Et après CFOP ?',
         '<p>Beaucoup de cubeurs rapides ajoutent COLL ou ZBLL, qui résolvent une plus grande partie de la dernière couche d’un coup. Ce sont de gros ensembles, alors lance-toi seulement quand tu connais l’OLL et la PLL complètes.</p>'),
        ('cfop.io est-il gratuit ? Faut-il un compte ?',
         '<p>Oui, c’est gratuit, sans compte ni inscription. Ta progression est enregistrée dans le navigateur de l’appareil que tu utilises.</p>'),
        ('Comment cfop.io m’aide-t-il à apprendre ?',
         f'<p>La croix, tu la fais toi-même. cfop.io entraîne les trois autres étapes : F2L, OLL et PLL. <b>Apprendre</b> t’apprend quelques nouveaux cas chaque jour et te fait réviser les anciens avant que tu les oublies (on appelle ça la répétition espacée). <b>Illimité</b> te donne des mélanges sans fin à partir des cas que tu choisis. <b>Chrono</b> mesure ton temps et montre la solution après chaque résolution. <a href="{pg.app("oll")}">Essaie</a>.</p>'),
        ('Puis-je utiliser cfop.io sur mobile ou tablette ?',
         '<p>Oui. Au lieu du clavier, touche l’écran. Sur ordinateur, la barre d’espace lance l’action principale et Échap te ramène en arrière.</p>'),
        ('Où est enregistrée ma progression ?',
         f'<p>Dans ton navigateur, sur cet appareil. Si tu effaces les données du navigateur, ta progression disparaît. Consulte la <a href="{L("privacy.html")}">politique de confidentialité</a> (en anglais).</p>'),
    ]


# ---------- comment résoudre un Rubik's Cube (méthode débutant) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in French.
BEG_PARTS_FR = [
    ('La marguerite', 'Tiens le cube avec le jaune en haut. Mets les quatre arêtes blanches en haut autour du centre jaune, blanc vers le haut. Ça ressemble à une marguerite.', [
        ('Dans la couche du milieu', 'Tourne la face qui amène cette arête directement en haut, blanc vers le haut. S’il y a déjà un pétale à cet endroit, tourne d’abord la face du haut pour faire de la place.'),
        ('En bas, blanc vers le bas', 'Tourne la face du haut pour que la place juste au-dessus de l’arête soit libre. Puis tourne cette face deux fois.'),
        ('En bas, blanc sur le côté', 'Tourne cette face une fois pour amener l’arête dans la couche du milieu. Monte-la comme une arête de la couche du milieu. Puis remets la première face en place.'),
        ('En haut, blanc sur le côté', 'Tourne cette face une fois pour que l’arête descende dans la couche du milieu. Tourne la face du haut pour faire de la place, puis monte l’arête.')]),
    ('La croix blanche', 'Descends chaque pétale blanc, un par un, et une croix blanche se forme en bas.', [
        ('Chaque pétale', 'Choisis un pétale. Tourne la face du haut jusqu’à ce que son autre couleur corresponde au centre en dessous. Puis tourne cette face deux fois et le pétale descend. Fais-le pour les quatre.')]),
    ('Les coins blancs', "Mets les quatre coins blancs à leur place. Une petite formule, R U R' U', fait presque tout le travail. Tu la répètes, c’est tout.", [
        ('Coin dans la couche du haut', 'Ses deux autres couleurs te disent où il va : entre les deux centres de ces couleurs. Tourne la face du haut jusqu’à ce que le coin soit juste au-dessus de cet endroit. Puis tourne tout le cube pour que cet endroit soit en avant à droite. Répète jusqu’à ce qu’il soit en place : 1, 3 ou 5 fois.'),
        ('À sa place, mais mal tourné', 'Mets le coin en avant à droite et répète les mêmes 4 mouvements jusqu’à ce que le blanc soit en bas. C’est 2 ou 4 fois.'),
        ('En bas, mais au mauvais endroit', 'Mets ce coin en avant à droite et fais les 4 mouvements une fois. Le coin monte. C’est maintenant un coin du haut.')]),
    ('La couche du milieu', 'Place les quatre arêtes de la couche du milieu. Trouve en haut une arête sans jaune, aligne-la et envoie-la à gauche ou à droite.', [
        ('Vers la droite', 'Sa couleur du haut correspond à la face droite. Fais ces 8 mouvements.'),
        ('Vers la gauche', 'Sa couleur du haut correspond à la face gauche. Ces 8 mouvements sont le miroir de ceux vers la droite.'),
        ('Toutes les arêtes du haut ont du jaune', 'Une arête de la couche du milieu est coincée au mauvais endroit ou à l’envers. Mets-la en avant à droite et fais les mouvements « vers la droite ». L’arête monte. Puis regarde à nouveau.')]),
    ('La croix jaune', 'Maintenant la face du haut. Ignore les coins pour l’instant et regarde les arêtes jaunes. Elles forment un point, un L, une ligne ou une croix.', [
        ('Point', 'Tiens le cube comme tu veux et fais ces 6 mouvements une fois. Puis regarde à nouveau.'),
        ('Forme en L', 'Tourne la face du haut pour que le L pointe vers l’arrière et la gauche, comme sur l’image. Puis fais ces 6 mouvements.'),
        ('Ligne', 'Tourne la face du haut pour que la ligne aille de gauche à droite, comme sur l’image. Puis fais ces 6 mouvements.')]),
    ('La face jaune', 'Rends toute la face du haut jaune. Une seule formule de 7 mouvements suffit. La façon de tenir le cube dépend du nombre de coins qui ont le jaune en haut.', [
        ('Aucun coin jaune en haut', 'Tourne la face du haut jusqu’à ce que le jaune du coin avant gauche soit sur son côté gauche, comme sur l’image. Fais ces 7 mouvements et regarde à nouveau.'),
        ('Un coin jaune en haut', 'Tourne la face du haut jusqu’à ce que ce coin soit en avant à gauche, comme sur l’image. Fais ces 7 mouvements. Il faudra peut-être le faire deux fois.'),
        ('Deux coins jaunes en haut', 'Tourne la face du haut jusqu’à ce que le jaune du coin avant gauche soit tourné vers toi, comme sur l’image. Fais ces 7 mouvements et regarde à nouveau.')]),
    ('Les coins jaunes', 'Place les coins du haut au bon endroit. Cherche, sur un même côté, deux coins assortis (de la même couleur sur ce côté).', [
        ('Un côté avec une paire assortie', 'Tourne tout le cube pour que cette paire soit à l’arrière. Fais ces 9 mouvements. Puis tourne la face du haut jusqu’à ce que les coins correspondent aux côtés.'),
        ('Aucune paire assortie', 'Fais ces 9 mouvements une fois, depuis n’importe quel côté. Ensuite, tu verras une paire assortie.')]),
    ('Les arêtes jaunes', 'Dernière étape ! Échange les arêtes du haut jusqu’à ce que tous les côtés soient finis.', [
        ('Un côté est déjà fini', 'Tourne tout le cube pour que le côté fini soit à l’arrière. Fais ces 9 mouvements. Si le cube n’est pas résolu, refais-les une fois.'),
        ('Aucun côté n’est fini', 'Fais ces 9 mouvements une fois, depuis n’importe quel côté. Ensuite, tu auras un côté fini.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_FR] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_fr():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(fr, efr)]) for (t, intro, fr), (_, _, efr) in zip(BEG_PARTS_FR, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'fr/guides/comment-resoudre-un-rubiks-cube/', 'Comment résoudre un Rubik’s Cube : méthode débutant facile en 8 étapes avec images · cfop.io',
       'Comment résoudre un Rubik’s Cube 3x3 avec la méthode débutant : 8 étapes simples avec images, de la marguerite aux dernières arêtes jaunes. Pas de longue liste d’algorithmes à apprendre par cœur. Même les enfants y arrivent.',
       'Comment résoudre un Rubik’s Cube', 'La méthode débutant en 8 étapes avec images. Commence ici si tu n’as jamais résolu le cube.')
def g_beginner(pg):
    o = f'''
<p class="lede">La façon la plus simple de résoudre un Rubik’s Cube, c’est la méthode débutant. Tu résous le cube couche par couche, comme quand on construit une maison en partant des fondations : d’abord la croix blanche, puis les coins blancs, puis la couche du milieu et enfin la face jaune. Il n’y a que 8 étapes et quelques petits groupes de mouvements.</p>
<p>La plupart des gens le résolvent pour la première fois en moins d’une heure. Tiens toujours le cube avec le <b>jaune en haut</b> et le <b>blanc en bas</b>. Tu ne connais pas les lettres comme {a("R")} et {a("U'")} ? Lis d’abord <a href="{pg.link('fr/guides/notation-du-cube/')}">comment lire les mouvements du cube</a>. Ça prend deux minutes.</p>
{go_box(pg, 'Besoin d’aide avec ton propre cube ?', 'La résolution guidée de cfop.io te demande ce que tu vois, te montre une image 3D et te donne seulement les mouvements dont tu as besoin. Ta progression est enregistrée.', [('Essayer la résolution guidée', pg.app('beginner'))])}
<h2>Les 8 étapes</h2>
<ol>''' + ''.join(f'<li><a href="#step-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_FR)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_fr()):
        o += f'<h2 id="step-{i+1}">Étape {i+1} : {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t} : {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Résolu ?</b> Bravo ! Maintenant, tu peux commencer à aller plus vite. La méthode qu’utilisent presque tous les cubeurs rapides s’appelle CFOP. Lis <a href="{pg.link('fr/guides/quest-ce-que-cfop/')}">c’est quoi CFOP</a> pour voir ce qui t’attend.</p></div>
<h2>{COMMON_Q}</h2>
<h3>Combien de temps faut-il pour apprendre ?</h3><p>Avec un guide, la plupart des gens résolvent le cube pour la première fois en 30 à 60 minutes. Après une semaine d’entraînement, beaucoup le résolvent sans guide en 2 à 3 minutes.</p>
<h3>Faut-il apprendre beaucoup de mouvements par cœur ?</h3><p>Non. La méthode débutant n’utilise qu’environ 6 petites formules, et tu les retiens en chemin. Le reste, c’est juste tourner le cube pour que la bonne face soit devant.</p>
<h3>Et si je me trompe en cours de route ?</h3><p>Reviens à la première étape qui n’est pas finie et reprends à partir de là. Rien de ce que tu as déjà fait n’est perdu pour toujours.</p>
'''
    return o


g_beginner.howto = ('Comment résoudre un Rubik’s Cube avec la méthode débutant', 'Rubik’s Cube 3x3', 'step', steps_fr)


# ---------- algorithmes (tous les cas) ----------
def _alg_faq(items):
    return f'<h2>{COMMON_Q}</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'fr/algorithmes-oll/', 'Algorithmes OLL : les 57 cas avec images + entraîneur OLL gratuit · cfop.io',
       'Les 57 algorithmes OLL du Rubik’s Cube, chaque cas avec une image, classés par forme. Chaque algorithme est vérifié sur un simulateur. Avec un entraîneur gratuit.',
       'Algorithmes OLL', 'Les 57 cas avec images, classés par forme.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Croix jaune faite (OCLL)', 'Corners done': 'Coins faits', 'T': 'Forme en T', 'P': 'Forme en P',
             'C': 'Forme en C', 'W': 'Forme en W', 'Square': 'Carré (Square)', 'Lightning': 'Éclair (Lightning)', 'Fish': 'Poisson (Fish)', 'Knight move': 'Cavalier (Knight move)',
             'Awkward': 'Bizarres (Awkward)', 'L': 'Forme en L', 'I': 'Forme en I (ligne)', 'Dot': 'Point (aucune arête jaune)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'Ce sont les 7 cas de l’étape 2 de l’<a href="{0}">OLL 2-look</a>. Apprends-les en premier.',
             'Corners done': 'Il ne reste qu’à orienter les arêtes.',
             'Dot': 'Il n’y a encore aucune arête jaune en haut. Ces algorithmes sont souvent les plus longs, donc la plupart des gens les apprennent en dernier.'}
    body = f'''
<p class="lede">L’OLL (Orient the Last Layer) est la troisième étape de CFOP. Avec un seul algorithme, elle rend toute la face du haut jaune. L’OLL a 57 cas, et sur cette page tu trouveras un algorithme pour chacun d’eux.</p>
<p>Tu débutes avec l’OLL ? Ne commence pas ici. Apprends d’abord l’<a href="{pg.link('fr/guides/oll-2-look/')}">OLL 2-look</a> : 10 algorithmes suffisent, et elle résout n’importe quel cas en deux étapes.</p>
<div class="note"><p><b>Comment lire les images.</b> Tu regardes la face du haut d’en haut, avec le jaune en haut. Les carrés jaunes sont des stickers jaunes. Les petits traits autour sont les stickers jaunes sur les côtés de la couche du haut. Tourne la face du haut jusqu’à ce que ton cube ressemble à l’image, puis fais l’algorithme. Tu ne sais pas ce que veulent dire les lettres ? Regarde <a href="{pg.link('fr/guides/notation-du-cube/')}">comment lire les mouvements du cube</a>.</p></div>
<p>Les groupes portent le nom de la forme que font les stickers jaunes en haut. Aller à : ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('fr/guides/oll-2-look/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', '', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'Entraîne-toi à l’OLL, ne fais pas que lire', 'Le mode Apprendre t’apprend quelques cas chaque jour et te fait réviser chacun avant que tu l’oublies. Illimité te donne des mélanges sans fin à partir des cas que tu choisis.', [('Apprendre l’OLL', pg.app('learn')), ('Mélanges illimités', pg.app('unl'))])
    body += _alg_faq([('Combien y a-t-il d’algorithmes OLL ?', 'L’OLL a 57 cas, donc 57 algorithmes. Quand la face du haut est déjà toute jaune, on appelle ça un OLL skip et tu n’as besoin d’aucun algorithme.'),
                      ('Faut-il apprendre les 57 ?', 'Non. L’OLL 2-look résout tous les cas avec seulement 10 algorithmes. Beaucoup de gens s’en contentent jusqu’à environ 20 secondes, puis apprennent l’OLL complète petit à petit, quelques cas à la fois.'),
                      ('Quelles OLL apprendre en premier ?', 'Commence par les 7 cas où la croix jaune est déjà faite, puisque tu les utilises aussi dans l’OLL 2-look. Ensuite, apprends les cas courts comme l’OLL 45 (T) et l’OLL 44 (P), qui ne font que 6 mouvements.')])
    body += go_box(pg, 'Entraîne-toi sur les 57', 'Choisis n’importe quel cas dans la bibliothèque et entraîne-toi avec de vrais mélanges. Gratuit, sans compte.', [('Ouvrir l’entraîneur OLL', pg.app('oll')), ('Bibliothèque', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'fr/algorithmes-pll/', 'Algorithmes PLL : les 21 cas avec images + entraîneur PLL gratuit · cfop.io',
       'Les 21 algorithmes PLL du Rubik’s Cube, de la A perm à la Z perm, avec images et une explication simple pour reconnaître chaque cas. Vérifiés sur un simulateur.',
       'Algorithmes PLL', 'Les 21 cas avec images, classés selon leur apparence.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Arêtes seulement', 'Corners only': 'Coins seulement', 'Adjacent swap': 'Échange de deux coins voisins',
             'Diagonal swap': 'Échange de deux coins opposés (en diagonale)', 'G perms': 'G perms'}
    notes = {'Edges only': 'Les coins sont déjà en place : il y a des phares (headlights, deux stickers de coin identiques) sur tous les côtés. Seules les arêtes bougent.',
             'Corners only': 'Les arêtes sont déjà en place. Seuls les coins bougent.',
             'Adjacent swap': 'Des phares sur un seul côté. Deux coins échangent leur place, et certaines arêtes aussi.',
             'Diagonal swap': 'Pas de phares, sur aucun côté. Deux coins opposés échangent leur place, et certaines arêtes aussi.',
             'G perms': 'Les coins et les arêtes tournent en rond. Ce sont les plus durs à reconnaître, donc la plupart des gens les apprennent en dernier.'}
    body = f'''
<p class="lede">La PLL (Permute the Last Layer) est la dernière étape de CFOP. La face du haut est déjà jaune, et la PLL déplace les pièces du haut à leur place jusqu’à ce que le cube soit résolu. La PLL a 21 cas, et chacun porte le nom d’une lettre, comme la T perm ou la Ua perm.</p>
<p>Tu débutes avec la PLL ? Commence par la <a href="{pg.link('fr/guides/pll-2-look/')}">PLL 2-look</a>, qui résout tous les cas avec seulement 6 algorithmes. La plupart des gens apprennent la PLL complète avant l’OLL complète : elle a moins de cas et tombe à chaque résolution.</p>
<div class="note"><p><b>Comment lire les images.</b> Tu regardes la face du haut d’en haut. Les traits de couleur autour sont les stickers des côtés de la couche du haut. Tourne la face du haut jusqu’à ce que ton cube ressemble à l’image, puis fais l’algorithme. À la fin, tu devras peut-être encore tourner la face du haut une fois.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], '', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'Entraîne-toi à la PLL, ne fais pas que lire', 'Le mode Apprendre t’apprend quelques PLL chaque jour. Illimité te donne des mélanges sans fin à partir de celles que tu choisis.', [('Apprendre la PLL', pg.app('pll-learn')), ('Mélanges illimités', pg.app('pll-unl'))])
    body += _alg_faq([('Combien y a-t-il d’algorithmes PLL ?', 'La PLL a 21 cas, et chacun a son algorithme. Parfois, le cube est déjà résolu après l’OLL et il suffit de tourner la face du haut. On appelle ça un PLL skip.'),
                      ('Quelles PLL apprendre en premier ?', 'D’abord les 6 PLL de la PLL 2-look : T, Y, Ua, Ub, H et Z. Ensuite, ajoute les courtes et fréquentes, comme Aa, Ab, Ja et Jb. Garde les G perms pour plus tard.'),
                      ('Combien de temps pour apprendre toute la PLL ?', 'Si tu apprends 2 ou 3 nouveaux cas chaque jour et que tu révises les anciens, la plupart des gens connaissent les 21 en quelques semaines.')])
    body += go_box(pg, 'Entraîne-toi sur les 21', 'Entraîne-toi sur n’importe quelle PLL avec de vrais mélanges, ou chronomètre tes résolutions. Gratuit, sans compte.', [('Ouvrir l’entraîneur PLL', pg.app('pll')), ('Bibliothèque', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'fr/algorithmes-f2l/', 'Algorithmes F2L : les 41 cas avec images + entraîneur F2L gratuit · cfop.io',
       'Les 41 algorithmes F2L du Rubik’s Cube, chaque cas avec une image 3D et une alternative sans tourner le cube. Avec un guide pour apprendre le F2L en le comprenant.',
       'Algorithmes F2L', 'Les 41 cas avec images, classés selon l’endroit où sont les pièces.')
def p_f2l(pg):
    global _FRD
    _FRD = {}
    for _l in open(B.os.path.join(B.S, 'i18n', 'fr.txt'), encoding='utf-8'):
        if '\t' in _l and not _l.startswith('//'):
            _en, _fr = _l.rstrip('\n').split('\t', 1)
            _FRD[_en] = _fr
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Insertions de base', 'Both on top, white to the side': 'Les deux en haut, blanc sur le côté',
             'Both on top, white facing up': 'Les deux en haut, blanc vers le haut', 'Corner in place, edge in U face': 'Coin dans le slot, arête en haut',
             'Edge in place, corner in U face': 'Arête dans le slot, coin en haut', 'Edge and corner in place': 'Les deux dans le slot'}
    notes = {'Basic inserts': 'La paire est déjà prête, ou presque. Presque tous les autres cas finissent par devenir l’un d’eux, alors apprends-les en premier.',
             'Edge and corner in place': 'Les deux pièces sont déjà dans le slot, mais mal placées. Ce sont ceux qui valent le plus la peine d’être appris par cœur.'}
    body = f'''
<p class="lede">Le F2L (First Two Layers, les deux premières couches) est la deuxième étape de CFOP, juste après la croix. Tu associes un coin avec son arête et tu insères cette paire dans son slot, et ça quatre fois. Le F2L a 41 cas, et sur cette page tu trouveras un algorithme pour chacun d’eux.</p>
<p>Tu n’as pas besoin d’apprendre les 41 par cœur. La plupart des cubeurs font le F2L en comprenant comment bougent les pièces, et ne cherchent des algorithmes que pour les cas qui leur paraissent lents. Le guide <a href="{pg.link('fr/guides/apprendre-f2l/')}">apprendre le F2L</a> explique comment faire.</p>
<div class="note"><p><b>Comment lire les images.</b> Chaque cas est dans le slot avant droit, avec la croix en bas. Regarde la face du haut et le coin avant droit de ton cube. Quand un algorithme commence par {a("y")} ou {a("y'")}, tourne d’abord tout le cube. La ligne « Ou » est une autre façon de faire, souvent sans tourner le cube.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], esc(B.tr_es(c['desc'], _FRD) or ''), c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='Ou',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'Entraîne-toi au F2L, ne fais pas que lire', 'cfop.io te montre un cas dans n’importe quel slot, et tu le résous. Mélanges illimités et quelques nouveaux cas chaque jour.', [('Apprendre le F2L', pg.app('f2l-learn')), ('Mélanges illimités', pg.app('f2l-unl'))])
    body += _alg_faq([('Combien y a-t-il de cas de F2L ?', 'Le F2L a 41 cas pour un slot. Les mêmes cas apparaissent dans les quatre slots, juste vus d’un autre côté.'),
                      ('Faut-il apprendre les algorithmes F2L par cœur ?', 'Pas au début. La plupart des gens apprennent le F2L en comprenant comment associer un coin et une arête, ce qu’on appelle le F2L intuitif. N’apprends des algorithmes que pour les cas qui te paraissent lents, par exemple quand les deux pièces sont coincées dans le slot.'),
                      ('Pourquoi mon F2L est-il lent ?', 'En général à cause des pauses, pas des rotations. Entraîne-toi en tournant plus lentement et cherche la paire suivante pendant que tu résous celle en cours. On appelle ça le look-ahead.')])
    body += go_box(pg, 'Entraîne-toi sur les 41', 'Chaque cas marche dans les quatre slots. Gratuit, sans compte.', [('Ouvrir l’entraîneur F2L', pg.app('f2l')), ('Bibliothèque', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'fr/guides/comment-resoudre-un-rubiks-cube/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]

LANG = 'fr'
CRUMB = 'Guides'
INDEX_NAME = 'Guides cfop.io'
LLMS = ('En français', 'cfop.io en français : le même entraîneur, en français', 'Questions fréquentes')

TIMER = dict(
    path='fr/chrono/', title='Chrono Rubik’s Cube : gratuit, avec mélange, ao5 et ao12 · cfop.io',
    desc='Un chrono Rubik’s Cube simple et gratuit. Maintiens la barre d’espace (ou le chrono sur mobile), relâche et c’est parti. Un nouveau mélange à chaque résolution. Affiche ton meilleur temps, ton ao5 et ton ao12.',
    h1='Chrono Rubik’s Cube', crumb=('Guides', 'fr/guides/'),
    js=dict(startHint='Maintiens Espace, relâche et c’est parti', touchHint='Maintiens le chrono, relâche et c’est parti', stopHint='Appuie sur n’importe quelle touche ou touche l’écran pour arrêter',
            inspHint='Inspection. Maintiens et relâche pour lancer le chrono', clear='Effacer les temps', sure='Touche encore pour effacer'),
    scr='Mélange', new='Nouveau mélange', best='Meilleur', ao5='ao5', ao12='ao12', n='Résolutions', p2='+2', dnf='DNF', dl='Supprimer',
    insp='Inspection 15 s', saved='Enregistré uniquement sur cet appareil.',
    text='''<h2>Comment utiliser le chrono</h2>
<ol><li>Mélange ton cube avec les mouvements en haut, blanc en haut et vert devant.</li>
<li>Maintiens la barre d’espace (sur mobile, maintiens le chrono). Quand le temps passe au vert, tu es prêt.</li>
<li>Relâche et c’est parti. Résous le cube. Appuie sur n’importe quelle touche ou touche l’écran pour arrêter.</li></ol>
<p>Tes temps restent sur cet appareil. Rien n’est envoyé nulle part et tu n’as pas besoin de compte.</p>
<h2>Que veulent dire ao5 et ao12 ?</h2>
<p><b>ao5</b> est ta moyenne de 5 : tes 5 dernières résolutions, sans la meilleure ni la pire, en moyenne. <b>ao12</b>, c’est pareil sur 12 résolutions. En compétition, on compte les moyennes, pour qu’une seule résolution chanceuse ne compte pas trop. Regarde <a href="{good}">ce qu’est un bon temps</a>.</p>
<h2>C’est quoi l’inspection ?</h2>
<p>En compétition, tu as 15 secondes pour regarder le cube avant de commencer. Si tu commences après 15 secondes, on ajoute 2 secondes (+2), et après 17 secondes, la résolution ne compte pas (DNF). Active l’inspection en haut pour t’entraîner comme en compétition, et profites-en pour <a href="{cross}">planifier ta croix</a>.</p>
<h2>À propos des mélanges</h2>
<p>Chaque mélange fait 20 mouvements aléatoires. En compétition, on utilise des mélanges générés par ordinateur qui choisissent une position au hasard, mais pour s’entraîner, 20 mouvements aléatoires mélangent le cube tout aussi bien.</p>''',
    go=('Bloqué sur une étape ?', 'Le chrono te dit à quelle vitesse tu vas. C’est l’entraînement qui te rend plus rapide. Entraîne-toi au F2L, à l’OLL et à la PLL avec des mélanges illimités, gratuitement.', 'S’entraîner au F2L', 'Comment être plus rapide'),
    good='fr/guides/bon-temps-rubiks-cube/', cross='fr/guides/planifier-la-croix/', faster='fr/guides/etre-plus-rapide/')

TOOLS = ('Outils', 'Chrono', 'Chrono Rubik’s Cube gratuit, avec mélange, ao5 et ao12.')
