"""Spanish versions of the guides and FAQ (built by build_pages.py into es/).

Written for Spanish speakers in Spain and Latin America: tú, no vosotros, and
the words cubers actually use (arista, esquina, hueco, faros, alg). Algs,
case names (Sune, T perm...) and notation stay exactly as in English.
Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'es/guias/que-es-cfop/', '¿Qué es CFOP? El método para resolver el cubo de Rubik rápido · cfop.io',
       'CFOP es la forma más popular de resolver el cubo de Rubik rápido. Conoce sus cuatro pasos (Cruz, F2L, OLL y PLL), cuántos algoritmos necesitas y por dónde empezar.',
       '¿Qué es CFOP?', 'Los cuatro pasos, cuántos algoritmos necesitas de verdad y por dónde empezar.')
def g_what(pg):
    return f'''
<p class="lede">CFOP es la forma más popular de resolver el cubo de Rubik rápido. Resuelve el cubo en cuatro pasos, y el nombre es simplemente la primera letra de cada uno.</p>
<p>La mayoría de los cuberos más rápidos del mundo lo usan. También es el siguiente paso ideal cuando ya sabes resolver el cubo con un método para principiantes. ¿Todavía no sabes resolverlo? Empieza con las <a href="{pg.app('beginner')}">lecciones para principiantes</a>, que te guían en tu primera resolución con tu propio cubo.</p>

<h2>Los cuatro pasos</h2>
<ol>
<li><b>Cruz (Cross).</b> Haz una cruz blanca abajo, con cada arista igualada con el centro que tiene al lado. Este paso lo piensas tú, sin algoritmos.</li>
<li><b>F2L (First Two Layers, las dos primeras capas).</b> Junta una esquina y una arista arriba y mete la pareja en su hueco. Hazlo cuatro veces y las dos capas de abajo quedan listas.</li>
<li><b>OLL (Orient the Last Layer, orientar la última capa).</b> Pon toda la cara de arriba amarilla. Los colores de los lados todavía pueden estar mezclados.</li>
<li><b>PLL (Permute the Last Layer, permutar la última capa).</b> Mueve las piezas de arriba a su sitio. El cubo queda resuelto.</li>
</ol>
<div class="note"><p>Los cuberos sujetan el cubo con la cruz blanca <b>abajo</b> y el amarillo <b>arriba</b>. Todas las guías de esta web usan esa posición.</p></div>

<h2>¿Cuántos algoritmos necesitas?</h2>
<p>Un algoritmo (o "alg") es una lista corta de movimientos, como {a("R U R' U'")}, que hace una tarea concreta. El método completo tiene 57 casos de OLL y 21 de PLL. Parecen muchos, pero no los necesitas todos para empezar.</p>
<p>Casi todo el mundo empieza con la <b>última capa en 4 pasos</b> (4-look): OLL en dos pasos y PLL en dos pasos. Son solo 10 algs de OLL y 6 de PLL, y varios son cortos.</p>
<ul>
<li><a href="{pg.link('es/guias/oll-2-look/')}">OLL en 2 pasos</a>: 3 algs para la cruz amarilla y 7 para terminar la cara amarilla.</li>
<li><a href="{pg.link('es/guias/pll-2-look/')}">PLL en 2 pasos</a>: 2 algs para las esquinas y 4 para las aristas.</li>
</ul>
<p>F2L tiene 41 casos, pero puedes resolver la mayoría entendiendo cómo se mueven las piezas. Mira <a href="{pg.link('es/guias/como-aprender-f2l/')}">cómo aprender F2L</a>.</p>

<h2>¿Por dónde empiezo?</h2>
<p>Si ya sabes resolver el cubo, aprende en este orden:</p>
<ol>
<li>Aprende a <a href="{pg.link('es/guias/notacion-del-cubo/')}">leer los movimientos</a> si aún no sabes.</li>
<li>Haz la cruz abajo en vez de arriba.</li>
<li>Aprende las cuatro inserciones básicas de F2L y luego empieza a formar parejas por tu cuenta.</li>
<li>Aprende OLL en 2 pasos y PLL en 2 pasos.</li>
<li>Más adelante, cámbialos por la PLL completa (21 algs) y después la OLL completa (57 algs).</li>
</ol>
{go_box(pg, 'Empieza a practicar', 'cfop.io te enseña unos pocos casos al día y te los repasa justo antes de que se te olviden. Gratis y sin cuenta.', [('Practicar F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>¿Qué tan rápido es CFOP?</h2>
<p>Con la última capa en 4 pasos y un buen F2L, mucha gente baja de 30 segundos, y algunos de 20. Con la OLL y la PLL completas y mucha práctica, se puede ir mucho más rápido. Los mejores del mundo tienen medias de unos 4 o 5 segundos.</p>
<p>La velocidad sale sobre todo del F2L. Mirar la siguiente pareja mientras resuelves la actual (el famoso look-ahead) ahorra más tiempo que aprender algs nuevos.</p>

<h2>¿Quién creó CFOP?</h2>
<p>A CFOP también se le llama <b>método Fridrich</b>, por Jessica Fridrich. Ella publicó su versión en internet en 1997 y ayudó a hacerlo popular. Muchos cuberos aportaron las ideas de sus pasos.</p>
'''


@guide('guides/cube-notation/', 'es/guias/notacion-del-cubo/', 'Cómo leer la notación del cubo de Rubik (R, U, F, R\' y más) · cfop.io',
       'Guía sencilla de notación: qué significan R, U, F, L, D y B, qué quieren decir \' y 2, y los movimientos dobles, la capa M y las rotaciones x, y, z.',
       'Cómo leer los movimientos del cubo', 'Qué significan R, U, F y R\', más los movimientos dobles y las rotaciones.')
def g_notation(pg):
    return f'''
<p class="lede">Los algoritmos se escriben con letras. Cada letra es un giro de una cara del cubo. Con seis letras y dos símbolos puedes leer casi cualquier alg.</p>

<h2>Primero, sujeta el cubo</h2>
<p>Sujeta el cubo con una cara mirando hacia ti. Esa es la cara <b>frontal</b>. Las letras se leen desde donde tú miras. En CFOP normalmente tienes el amarillo arriba.</p>

<h2>Las seis caras</h2>
<p>Las letras vienen del inglés, y se usan igual en todo el mundo:</p>
<ul>
<li>{a("R")} Derecha (Right)</li>
<li>{a("L")} Izquierda (Left)</li>
<li>{a("U")} Arriba (Up)</li>
<li>{a("D")} Abajo (Down)</li>
<li>{a("F")} Frente (Front), la cara que te mira</li>
<li>{a("B")} Atrás (Back)</li>
</ul>
<p>Una letra sola significa: gira esa cara un cuarto de vuelta en el <b>sentido de las agujas del reloj</b>, como si la miraras de frente.</p>
<div class="note"><p>Truco para {a("R")}: la parte de delante de la cara derecha sube, alejándose de ti por arriba. Para {a("U")}: la parte de delante de la cara de arriba se va hacia la <b>izquierda</b>.</p></div>

<h2>Los dos símbolos</h2>
<ul>
<li><b>' (se dice "prima")</b> significa girar al revés, en sentido contrario a las agujas del reloj. {a("R'")} hace que la parte de delante de la cara derecha <b>baje</b>.</li>
<li><b>2</b> significa girar dos veces (media vuelta). {a("U2")} es lo mismo que {a("U U")}. Da igual hacia qué lado.</li>
</ul>
<p>Así que {a("R U R' U'")} es: derecha arriba, arriba a la izquierda, derecha abajo, arriba a la derecha. Los cuberos lo llaman "sexy move", y aparece en muchísimos algs.</p>
{go_box(pg, 'Pruébalo con un caso real', 'Elige cualquier caso en cfop.io, lee el alg y hazlo despacio en tu cubo.', [('Empezar con OLL', pg.app('oll'))])}

<h2>Movimientos dobles</h2>
<p>Una letra minúscula significa girar dos capas juntas: la cara y la capa del medio que tiene al lado.</p>
<ul>
<li>{a("r")} es R más la capa del medio. Algunas webs lo escriben {a("Rw")}.</li>
<li>{a("f")} es F más la capa del medio que tiene detrás. Lo verás en la OLL en 2 pasos.</li>
</ul>

<h2>La capa del medio</h2>
<ul>
<li>{a("M")} gira la capa del medio entre L y R. Gira igual que {a("L")}: la parte de delante <b>baja</b>.</li>
<li>{a("E")} es la capa del medio entre U y D, y {a("S")} la que está entre F y B. Casi no las vas a necesitar.</li>
</ul>

<h2>Girar el cubo entero</h2>
<ul>
<li>{a("x")} gira todo el cubo como {a("R")}.</li>
<li>{a("y")} gira todo el cubo como {a("U")}.</li>
<li>{a("z")} gira todo el cubo como {a("F")}.</li>
</ul>
<p>Las rotaciones no cambian el puzle. Solo cambian qué cara te está mirando.</p>
'''


@guide('guides/2-look-oll/', 'es/guias/oll-2-look/', 'OLL en 2 pasos (2-look OLL): los 10 algoritmos con imágenes · cfop.io',
       'Aprende la OLL en 2 pasos: 3 algoritmos para hacer la cruz amarilla y 7 para terminar la cara amarilla. Con imágenes, explicaciones sencillas y un entrenador gratis.',
       'OLL en 2 pasos', 'Pon la cara de arriba amarilla con 10 algs. Empieza por aquí antes de la OLL completa.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">La OLL es el paso en el que pones toda la cara de arriba amarilla. La OLL completa tiene 57 casos. La OLL en 2 pasos (en inglés, 2-look OLL) lo hace en dos pasos más pequeños con solo 10 algoritmos.</p>
<ol><li><b>Paso 1:</b> haz una cruz amarilla (3 algs).</li><li><b>Paso 2:</b> pon las esquinas amarillas hacia arriba (7 algs).</li></ol>
<p>Sujeta el cubo con el amarillo arriba. En las imágenes miras la cara de arriba desde encima. Los cuadrados amarillos son stickers amarillos. Los grises son de cualquier otro color. Las tiras de alrededor son los stickers de los lados, mirando hacia fuera.</p>

<h2>Paso 1: la cruz amarilla</h2>
<p>Fíjate solo en las cuatro <b>aristas</b> de arriba (la pieza del medio de cada lado). Olvídate de las esquinas por ahora, en las imágenes salen apagadas. Verás una de estas tres formas.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Línea amarilla'), 'Línea', 'Pon la línea de izquierda a derecha.', LINE)}
{case_card(oll_svg(P_ELL, 'Forma de L amarilla'), 'Forma de L', 'Pon la L atrás a la izquierda, como en la imagen.', ELL)}
{case_card(oll_svg(P_DOT, 'Punto amarillo'), 'Punto', 'Haz una vez el alg de la línea. Ahora tienes una L o una línea, así que haz ese.', DOT)}
</div>
<p>Para el punto también puedes hacer de una vez el alg largo que tiene debajo. Es el alg de la línea seguido de lo mismo con una {a("f")} doble.</p>
<p>Los tres algs usan la misma idea: {a("F")}, un movimiento corto y luego {a("F'")}. Si te sabes {a("R U R' U'")}, ya te sabes casi todo.</p>
{go_box(pg, '¿Ya tienes la cruz?', 'Practica ahora los 7 casos de esquinas. cfop.io te da mezclas sin fin solo de estos 7.', [('Practicar los 7 esenciales', pg.app('unl', ess=True)), ('Aprenderlos uno a uno', pg.app('learn'))])}

<h2>Paso 2: la cara amarilla (7 casos)</h2>
<p>Ya tienes la cruz amarilla. Cuenta cuántas esquinas tienen ya el amarillo hacia arriba: <b>ninguna</b>, <b>una</b> o <b>dos</b>. Eso te dice en qué grupo mirar.</p>
<ul>
<li><b>Una esquina arriba:</b> Sune o Antisune. Son los dos primeros que debes aprender.</li>
<li><b>Ninguna esquina arriba:</b> H o Pi. Fíjate en dónde están los stickers amarillos de los lados.</li>
<li><b>Dos esquinas arriba:</b> U, T o L.</li>
</ul>
<p>Gira la cara de arriba (con {a("U")}) hasta que coincida con una imagen y haz el alg.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>¿Atascado?</b> Si solo vas a aprender un alg, que sea el Sune. Puedes resolver cualquiera de estos 7 casos haciendo Sune, mirando otra vez y repitiendo. Solo tardas un poco más.</p></div>

<h2>¿Y después?</h2>
<p>Cuando la OLL en 2 pasos te salga fácil, aprende la <a href="{pg.link('es/guias/pll-2-look/')}">PLL en 2 pasos</a>. Después, casi todo el mundo aprende la PLL completa antes que la OLL completa, porque tiene menos casos y cada alg ahorra más tiempo.</p>
{go_box(pg, 'Practica la OLL en 2 pasos', 'El modo Aprender empieza justo con estos 7 casos, unos pocos al día, y te los repasa antes de que se te olviden.', [('Empezar a aprender', pg.app('learn')), ('Ver las 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'es/guias/pll-2-look/', 'PLL en 2 pasos (2-look PLL): los 6 algoritmos que necesitas · cfop.io',
       'Aprende la PLL en 2 pasos: cambia las esquinas con la T perm o la Y perm y luego arregla las aristas con Ua, Ub, H o Z perm. Con imágenes y un entrenador gratis.',
       'PLL en 2 pasos', 'Termina el cubo con 6 algs: 2 para las esquinas y 4 para las aristas.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Faros en un solo lado. Ponlos a la <b>izquierda</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'No hay faros en ningún lado. Hazlo desde cualquier lado.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'Un lado está resuelto. Ponlo <b>atrás</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Un lado resuelto, atrás. Las aristas giran en el otro sentido.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Ningún lado resuelto. Cada arista está enfrente de su sitio.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Ningún lado resuelto. Las aristas se cambian con su vecina. Ponlo como en la imagen.', PLL['Z']))
    return f'''
<p class="lede">La PLL es el último paso. La cara de arriba ya está amarilla, y ahora llevas las piezas de arriba a su sitio. La PLL completa tiene 21 casos. La PLL en 2 pasos (2-look PLL) lo hace en dos pasos con solo 6 algs.</p>
<ol><li><b>Paso 1:</b> coloca las esquinas (2 algs).</li><li><b>Paso 2:</b> coloca las aristas (4 algs).</li></ol>
<p>Las imágenes muestran la cara de arriba desde encima, con los stickers de los lados de la capa de arriba alrededor.</p>

<h2>Paso 1: las esquinas</h2>
<p>Busca <b>faros</b> en los lados de la capa de arriba: dos esquinas del mismo lado con el mismo color. Gira la cara de arriba para revisar los cuatro lados.</p>
<ul>
<li><b>Faros en todos los lados:</b> las esquinas ya están. Pasa al paso 2.</li>
<li><b>Faros en un lado:</b> ponlos a la izquierda y haz la T perm.</li>
<li><b>Sin faros:</b> haz la Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Después de este paso puede que tengas que girar la cara de arriba con {a("U")} para alinear las esquinas con los lados.</p>

<h2>Paso 2: las aristas</h2>
<p>Ahora todos los lados tienen faros. Busca un lado que esté <b>completo</b> (los tres stickers iguales).</p>
<ul>
<li><b>Un lado completo:</b> una U perm. Pon el lado completo atrás.</li>
<li><b>Ningún lado completo:</b> H perm o Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>Al final, gira la cara de arriba con {a("U")} si hace falta, y listo.</p>
<div class="note"><p><b>¿No distingues Ua de Ub?</b> Haz la Ua. Si el cubo no queda resuelto, haz la Ua otra vez. Dos Ua equivalen a una Ub.</p></div>
{go_box(pg, 'Practica la PLL en 2 pasos', 'Entrena solo estos 6 casos con mezclas sin fin, o apréndelos de pocos en pocos.', [('Practicar los 6 esenciales', pg.app('pll-unl', ess=True)), ('Aprenderlos uno a uno', pg.app('pll-learn'))])}

<h2>¿Y después?</h2>
<p>Aprende el resto de la PLL poco a poco. Buenos siguientes son Aa, Ab, Jb y Ja, porque son cortos y salen a menudo. El modo Aprender del entrenador sigue un orden parecido.</p>
{go_box(pg, 'Las 21 PLL', 'Mira cada caso con su algoritmo y elige los que quieras practicar.', [('Abrir la biblioteca de PLL', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Esquina arriba con el blanco hacia la derecha.', 2: 'Esquina arriba con el blanco hacia delante.',
            3: 'Esquina arriba con el blanco hacia delante.', 4: 'Esquina arriba con el blanco hacia la derecha.'}


@guide('guides/how-to-learn-f2l/', 'es/guias/como-aprender-f2l/', 'Cómo aprender F2L: las 4 inserciones básicas y cómo formar parejas · cfop.io',
       'Guía de F2L para principiantes: qué es F2L, las 4 inserciones básicas, cómo juntar esquina y arista, y cómo practicar los 41 casos.',
       'Cómo aprender F2L', 'Las 4 inserciones básicas, cómo se forman las parejas y cómo practicar.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Inserción'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L significa First Two Layers: las dos primeras capas. Después de la cruz, resuelves las dos capas de abajo a la vez, una esquina y una arista cada vez. Es el paso más grande de CFOP y donde se te va la mayor parte del tiempo.</p>

<h2>La idea</h2>
<p>Cada hueco entre dos centros laterales necesita una esquina (con blanco) y una arista. En vez de meterlas por separado:</p>
<ol><li>busca la esquina y su arista,</li><li>júntalas arriba para formar una <b>pareja</b>,</li><li>mete la pareja en su hueco.</li></ol>
<p>Hazlo cuatro veces y las dos primeras capas quedan listas.</p>

<h2>Empieza con las 4 inserciones básicas</h2>
<p>Son los casos en los que la pareja ya está hecha, o casi. Apréndelos primero: la mayoría de los demás casos de F2L terminan en uno de ellos. Las imágenes muestran el hueco de delante a la derecha.</p>
<div class="cases">{cards}</div>
<p>Un {a("y'")} al principio de un alg significa girar el cubo entero antes de empezar, para que otro hueco quede delante a la derecha. Hay cuberos que hacen {a("F' U' F")} en vez de {a("y' R' U' R")}. Las dos formas valen.</p>
{go_box(pg, 'Practica las 4 inserciones básicas', 'cfop.io te muestra la pareja y tú la metes. Mezclas sin fin, en cualquier hueco.', [('Practicar las inserciones', pg.app('f2l-unl', ess=True)), ('Aprender F2L', pg.app('f2l-learn'))])}

<h2>Forma las parejas tú mismo</h2>
<p>Casi todos los casos de F2L se pueden resolver pensando en vez de memorizando. Algunos consejos:</p>
<ul>
<li><b>Aparta la arista.</b> Gira la cara de arriba para que la arista no quede encima del hueco que quieres usar.</li>
<li><b>Usa un hueco vacío.</b> Saca una pieza con {a("R U R'")} o {a("R U' R'")}, colócala y vuelve a meterla.</li>
<li><b>Busca una inserción básica.</b> Tu objetivo siempre es convertir el caso en uno de los 4 de arriba.</li>
<li><b>Ve despacio.</b> Despacio y sin pausas es más rápido que deprisa con paradas largas. A esto se le llama look-ahead.</li>
</ul>

<h2>Cuándo aprender algoritmos de F2L</h2>
<p>Hay 41 casos de F2L. No hace falta memorizarlos todos. Cuando ya sepas formar parejas tú solo, busca los casos que te resulten lentos o incómodos, como cuando las dos piezas ya están metidas en un hueco. La biblioteca de cfop.io tiene los 41, cada uno en todos los huecos.</p>
{go_box(pg, 'Mira los 41 casos', 'Cada uno tiene su alg, una imagen y funciona en cualquiera de los cuatro huecos.', [('Abrir la biblioteca de F2L', pg.app('f2l-lib')), ('Aprender F2L', pg.app('f2l-learn'))])}
'''


INDEX = ('es/guias/', 'Guías de CFOP: notación, F2L, OLL y PLL en 2 pasos · cfop.io',
         'Guías cortas y sencillas del método CFOP para el cubo de Rubik: qué es CFOP, cómo leer los movimientos, F2L, OLL en 2 pasos y PLL en 2 pasos.',
         'Guías', 'Guías cortas del método CFOP, escritas para que cualquiera pueda seguirlas. Cada una termina con un botón que te lleva directo a practicar.',
         '¿Tienes una pregunta rápida? Mira las <a href="{faq}">preguntas frecuentes</a>.')

FAQ_PAGE = ('es/preguntas-frecuentes/', 'Preguntas frecuentes sobre CFOP: algoritmos, OLL y PLL en 2 pasos, tiempos y más · cfop.io',
            'Respuestas rápidas sobre el método CFOP: qué significa, cuántos algoritmos tiene, OLL y PLL en 2 pasos, qué aprender primero y cómo funciona cfop.io.',
            'Preguntas frecuentes', 'Respuestas rápidas sobre CFOP y sobre esta web. Para ayuda paso a paso, mira las <a href="{guides}">guías</a>.',
            ('¿Listo para practicar?', 'Elige un paso y empieza. No necesitas cuenta.'))


def faq_items(pg):
    L = pg.link
    return [
        ('¿Qué significa CFOP?',
         f'<p>Cross (cruz), F2L (First Two Layers, las dos primeras capas), OLL (Orient the Last Layer, orientar la última capa) y PLL (Permute the Last Layer, permutar la última capa). Son los cuatro pasos del método, en orden. <a href="{L("es/guias/que-es-cfop/")}">Más sobre CFOP</a>.</p>'),
        ('¿CFOP sirve para principiantes?',
         f'<p>Sí, en cuanto sepas resolver el cubo con un método para principiantes. Empieza haciendo la cruz abajo, aprende las 4 inserciones básicas de F2L y luego la <a href="{L("es/guias/oll-2-look/")}">OLL en 2 pasos</a> y la <a href="{L("es/guias/pll-2-look/")}">PLL en 2 pasos</a>. Son solo 16 algs para empezar.</p>'),
        ('¿Cuántos algoritmos tiene CFOP?',
         '<p>CFOP completo tiene 57 casos de OLL y 21 de PLL, o sea 78 algs para la última capa. F2L tiene 41 casos, pero casi todo el mundo los resuelve entendiéndolos en vez de memorizarlos. La versión corta, OLL y PLL en 2 pasos, necesita 16 algs.</p>'),
        ('¿Qué es la OLL en 2 pasos?',
         f'<p>Una forma de hacer la OLL en dos pasos en vez de uno: primero haces una cruz amarilla (3 algs) y luego pones las esquinas amarillas (7 algs). En inglés se llama 2-look OLL. <a href="{L("es/guias/oll-2-look/")}">Mira los 10 con imágenes</a>.</p>'),
        ('¿Qué es la PLL en 2 pasos?',
         f'<p>La PLL en dos pasos: primero las esquinas (T perm o Y perm) y luego las aristas (Ua, Ub, H o Z perm). 6 algs en total. <a href="{L("es/guias/pll-2-look/")}">Ver la guía</a>.</p>'),
        ('¿Qué aprendo primero, la OLL completa o la PLL completa?',
         '<p>La mayoría aprende primero la PLL completa. Solo son 21 casos, salen en cada resolución y los algs son fáciles de reconocer. Después aprende la OLL completa poco a poco.</p>'),
        ('¿Qué diferencia hay entre OLL y PLL?',
         '<p>La OLL pone toda la cara de arriba de un color (amarillo). La PLL luego mueve esas piezas amarillas a su sitio, para que los lados coincidan y el cubo quede resuelto.</p>'),
        ('¿Cuánto se tarda en aprender CFOP?',
         '<p>Depende de cuánto practiques. Mucha gente aprende la OLL y la PLL en 2 pasos en una o dos semanas de sesiones cortas cada día. La OLL y la PLL completas suelen llevar unos meses. Aprender 2 o 3 casos nuevos al día y repasar los viejos funciona mejor que darse un atracón.</p>'),
        ('¿Qué es un buen tiempo con CFOP?',
         '<p>Bajar del minuto es un gran primer objetivo. Con la última capa en 4 pasos y un F2L fluido, mucha gente baja de 30 segundos. Los mejores del mundo tienen medias de unos 4 o 5 segundos.</p>'),
        ('¿Necesito un speedcube?',
         '<p>No, pero ayuda mucho. Un speedcube magnético barato gira mucho más suave que un cubo viejo de juguetería, así que los algs salen más fácil.</p>'),
        ('¿Qué significan R, U y R\'?',
         f'<p>Son movimientos. R gira la cara derecha y U la de arriba. Un \' (prima) significa girar al revés, y un 2 significa girar dos veces. <a href="{L("es/guias/notacion-del-cubo/")}">Guía completa de notación</a>.</p>'),
        ('¿Cómo resuelvo el cubo de Rubik por primera vez?',
         f'<p>Usa un método para principiantes: resuélvelo capa por capa, empezando por una cruz blanca. Las <a href="{pg.app("beginner")}">lecciones para principiantes de cfop.io</a> te guían paso a paso con tu propio cubo, con un cubo en 3D que muestra cada movimiento.</p>'),
        ('¿Qué es F2L?',
         f'<p>F2L significa First Two Layers, las dos primeras capas. Es el segundo paso de CFOP. Juntas una esquina y una arista arriba y metes la pareja en su hueco, cuatro veces. <a href="{L("es/guias/como-aprender-f2l/")}">Cómo aprender F2L</a>.</p>'),
        ('¿Qué es una "perm" de PLL?',
         '<p>"Perm" viene de permutación, que significa cambiar piezas de sitio. Cada caso de PLL tiene un nombre y un alg, como la T perm o la Ua perm. Se llaman como letras que se parecen un poco a cómo se mueven las piezas.</p>'),
        ('¿Cuál es el mejor orden para aprender CFOP?',
         '<p>Método para principiantes, luego la cruz abajo, luego F2L formando parejas, luego OLL y PLL en 2 pasos, luego la PLL completa y por último la OLL completa. Después, trabaja el look-ahead y los fingertricks (movimientos con los dedos).</p>'),
        ('¿Qué viene después de CFOP?',
         '<p>Muchos cuberos rápidos añaden COLL o ZBLL, que resuelven más parte de la última capa de una vez. Son grupos grandes, así que apréndelos solo cuando tengas la OLL y la PLL completas bien sabidas.</p>'),
        ('¿cfop.io es gratis? ¿Necesito una cuenta?',
         '<p>Sí, es gratis y no hay cuenta ni registro. Tu progreso se guarda en tu navegador, en el dispositivo que uses.</p>'),
        ('¿Cómo me ayuda cfop.io a aprender?',
         f'<p>La cruz la resuelves tú. cfop.io entrena los tres pasos que vienen después: F2L, OLL y PLL. El modo <b>Aprender</b> te enseña unos pocos casos nuevos al día y te repasa los viejos justo antes de que se te olviden (a esto se le llama repetición espaciada). <b>Sin límite</b> te da mezclas sin fin de los casos que elijas. <b>Cronómetro</b> es un temporizador que te muestra la solución después de cada resolución. <a href="{pg.app("oll")}">Pruébalo</a>.</p>'),
        ('¿Puedo usar cfop.io en el móvil o la tablet?',
         '<p>Sí. Toca la pantalla en vez de usar el teclado. En el ordenador, la barra espaciadora hace la acción principal y Esc vuelve atrás.</p>'),
        ('¿Dónde se guarda mi progreso?',
         f'<p>Se queda en tu navegador, en este dispositivo. Si borras los datos del navegador, se pierde. Mira la <a href="{L("privacy.html")}">política de privacidad</a> (en inglés).</p>'),
    ]
