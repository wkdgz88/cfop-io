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


@guide('guides/what-is-cfop/', 'es/guias/que-es-cfop/', '¿Qué es CFOP? El método para resolver el cubo de Rubik rápido, paso a paso · cfop.io',
       'CFOP es la forma más popular de resolver el cubo de Rubik rápido. Conoce sus cuatro pasos (Cruz, F2L, OLL y PLL) explicados fácil, cuántos algoritmos necesitas, qué aprender primero y practica cada paso gratis.',
       '¿Qué es CFOP?', 'Los cuatro pasos explicados fácil, cuántos algoritmos necesitas de verdad y por dónde empezar.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP es la forma más popular de resolver el cubo de Rubik rápido. Resuelve el cubo en cuatro pasos: <b>Cruz, F2L, OLL y PLL</b>. El nombre es simplemente la primera letra de cada paso (en inglés).</p>
<p>La mayoría de los cuberos más rápidos del mundo lo usan. Es el siguiente paso natural cuando ya sabes resolver el cubo con un método para principiantes. ¿Todavía no sabes? Lee <a href="{pg.link('es/guias/como-resolver-el-cubo-de-rubik/')}">cómo resolver el cubo de Rubik</a>, o haz una <a href="{pg.app('beginner')}">resolución guiada</a> con tu propio cubo.</p>

<h2>Los cuatro pasos de un vistazo</h2>
<ol>
<li><b>Cruz (Cross).</b> Haz una cruz blanca abajo, con cada arista igualada con el centro de al lado. Sin algoritmos: lo piensas tú.</li>
<li><b>F2L (First Two Layers, las dos primeras capas).</b> Junta una esquina con su arista arriba y mete la pareja en su hueco. Cuatro parejas y las dos capas de abajo quedan listas.</li>
<li><b>OLL (Orient the Last Layer, orientar la última capa).</b> Pon toda la cara de arriba amarilla. Los lados todavía pueden estar mezclados.</li>
<li><b>PLL (Permute the Last Layer, permutar la última capa).</b> Mueve las piezas de arriba a su sitio. Resuelto.</li>
</ol>
<div class="note"><p>Los cuberos sujetan el cubo con la cruz blanca <b>abajo</b> y el amarillo <b>arriba</b>. Todas las guías de esta web usan esa posición.</p></div>

<h2>Paso 1: Cruz</h2>
<p><b>Objetivo:</b> las cuatro aristas blancas abajo, cada una igualada con el centro de al lado.</p>
<p><b>¿Por qué directamente abajo?</b> En el método para principiantes primero haces una margarita arriba y luego bajas cada pétalo. En CFOP te saltas la margarita y haces la cruz directamente abajo. Ahorras movimientos, y la cara de arriba queda a la vista mientras buscas tus piezas de F2L.</p>
<p><b>Cómo mejorar:</b></p>
<ul>
<li>Localiza las cuatro aristas blancas antes de girar nada. En competición tienes 15 segundos para mirar primero.</li>
<li>Resuelve dos aristas a la vez cuando ya estén juntas.</li>
<li>Una buena cruz lleva 8 movimientos o menos. Si la tuya lleva 15, ve más despacio y planifica.</li>
<li>Al principio cuesta porque no ves la cara de abajo. Se pasa en unos días.</li>
</ul>
<p>Más en <a href="{pg.link('es/guias/como-planear-la-cruz/')}">cómo planear la cruz</a>.</p>

<h2>Paso 2: F2L (las dos primeras capas)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Inserción básica de F2L'), 'Una pareja lista', 'Esquina y arista juntas arriba. Métela:', F2L[1]['alg'], iso=True)}</div>
<p><b>Objetivo:</b> resolver las dos capas de abajo a la vez, una esquina y una arista cada vez.</p>
<p><b>Por qué es más rápido:</b> el método para principiantes coloca cuatro esquinas y luego cuatro aristas: ocho tareas. F2L junta cada esquina con su arista primero, así que son cuatro tareas y muchos menos movimientos.</p>
<p><b>Cómo aprenderlo:</b> empieza por las 4 inserciones básicas y luego aprende a formar parejas entendiéndolas, sin memorizar. Casi todos los cuberos hacen F2L así; se llama F2L intuitivo. <a href="{pg.link('es/guias/como-aprender-f2l/')}">Cómo aprender F2L</a> te lo explica, y tienes <a href="{pg.link('es/algoritmos-f2l/')}">los 41 casos de F2L</a> cuando los quieras.</p>
<p><b>Pruébalo ya:</b> <a href="{pg.app('f2l-unl', ess=True)}">practica las 4 inserciones básicas</a> con mezclas sin fin.</p>

<h2>Paso 3: OLL (orientar la última capa)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'La primera OLL que aprende casi todo el mundo:', sune['alg'])}</div>
<p><b>Objetivo:</b> poner toda la cara de arriba amarilla de una vez.</p>
<p><b>Cómo aprenderla:</b> hay 57 casos de OLL, pero empiezas con la <a href="{pg.link('es/guias/oll-2-look/')}">OLL en 2 pasos</a>: 3 algs para la cruz amarilla y 7 para terminar la cara. Son 10 algs y resuelven cualquier caso. Más adelante cámbiala por la <a href="{pg.link('es/algoritmos-oll/')}">OLL completa</a>, unos pocos casos cada vez.</p>
<p><b>Pruébalo ya:</b> <a href="{pg.app('unl', ess=True)}">practica los 7 casos de esquinas</a>, o deja que el <a href="{pg.app('learn')}">modo Aprender</a> te enseñe unos pocos al día.</p>

<h2>Paso 4: PLL (permutar la última capa)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'La PLL más conocida:', tperm['alg'])}</div>
<p><b>Objetivo:</b> mover las piezas amarillas a su sitio para que todos los lados coincidan.</p>
<p><b>Cómo aprenderla:</b> empieza con la <a href="{pg.link('es/guias/pll-2-look/')}">PLL en 2 pasos</a>: 2 algs para las esquinas y 4 para las aristas. Después aprende <a href="{pg.link('es/algoritmos-pll/')}">las 21 PLL</a>. Casi todo el mundo aprende la PLL completa antes que la OLL completa: tiene menos casos y la usas en casi cada resolución.</p>
<p><b>Pruébalo ya:</b> <a href="{pg.app('pll-unl', ess=True)}">practica las 6 PLL esenciales</a>.</p>

{go_box(pg, 'Practica cada paso', 'cfop.io te enseña unos pocos casos al día y te los repasa justo antes de que los olvides. Gratis y sin cuenta.', [('Practicar F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>¿Cuántos algoritmos necesitas?</h2>
<p>Un algoritmo (o "alg") es una lista corta de movimientos, como {a("R U R' U'")}, que hace una tarea concreta. CFOP completo tiene 57 algs de OLL y 21 de PLL. No los necesitas todos para empezar.</p>
<ul>
<li><b>Para empezar:</b> OLL en 2 pasos (10) y PLL en 2 pasos (6). Son 16 algs, y algunos muy cortos.</li>
<li><b>Después:</b> la PLL completa, 21 algs.</li>
<li><b>Luego:</b> la OLL completa, 57 algs.</li>
<li><b>F2L:</b> 41 casos, pero puedes resolver casi todos entendiéndolos en vez de memorizarlos.</li>
</ul>

<h2>Tu camino, con tiempos aproximados</h2>
<p>Cada uno va a su ritmo. Estos son tiempos típicos que la gente alcanza en cada etapa practicando con regularidad.</p>
<ol>
<li><b>Método para principiantes:</b> las primeras resoluciones llevan unos minutos. Con práctica, de 1 a 2 minutos.</li>
<li><b>Cruz abajo, F2L intuitivo, OLL y PLL en 2 pasos:</b> menos de un minuto, y luego hacia los 30 segundos.</li>
<li><b>PLL completa y mejor F2L:</b> a menudo de 20 a 30 segundos.</li>
<li><b>OLL completa y buen look-ahead:</b> menos de 20 segundos, y más rápido con el tiempo.</li>
</ol>
<p>La velocidad sale sobre todo del F2L. Buscar tu siguiente pareja mientras resuelves la actual (look-ahead) ahorra más tiempo que aprender algs nuevos. Los mejores del mundo tienen medias de menos de 5 segundos. Para un plan en cada nivel, mira <a href="{pg.link('es/guias/como-ser-mas-rapido/')}">cómo ser más rápido</a>, y apunta tus tiempos con el <a href="{pg.link('es/cronometro/')}">cronómetro gratis</a>.</p>

<h2>CFOP, Roux y ZZ</h2>
<p>CFOP no es el único método de speedcubing. Los otros dos grandes son:</p>
<ul>
<li><b>Roux</b> construye dos bloques de 1x2x3 a izquierda y derecha y luego termina la capa del medio y la de arriba. Usa menos movimientos y menos algoritmos, pero más giros de la capa del medio (movimientos M).</li>
<li><b>ZZ</b> empieza orientando todas las aristas, así que puedes resolver el resto solo con giros de la izquierda, la derecha y arriba.</li>
</ul>
<p>Con los tres se puede bajar de 10 segundos. Para casi todo el mundo, CFOP es el mejor para empezar, porque tiene muchísimos más tutoriales, algoritmos y herramientas de práctica.</p>

<h2>¿Quién creó CFOP?</h2>
<p>A CFOP también se le llama <b>método Fridrich</b>, por Jessica Fridrich. Publicó su versión en internet en 1997 y ayudó a hacerlo popular. Muchos cuberos aportaron las ideas de sus pasos.</p>

<h2>Preguntas comunes</h2>
<h3>¿CFOP es el método más rápido?</h3><p>Es el método más popular entre los cuberos más rápidos, y con él se han batido muchos récords del mundo. Otros métodos como Roux y ZZ también son muy rápidos. Para la mayoría, CFOP es el que tiene más ayuda disponible, así que es el más fácil de aprender.</p>
<h3>¿Es difícil aprender CFOP?</h3><p>No más que el método para principiantes, solo más largo. Empieza con 16 algs y F2L intuitivo. El resto lo aprendes con unos pocos casos al día.</p>
<h3>¿Pueden los niños aprender CFOP?</h3><p>Sí. Muchos de los cuberos más rápidos empezaron de niños. Si sabes resolver el cubo con el método para principiantes, estás listo.</p>
<h3>¿Qué aprendo después de CFOP?</h3><p>Muchos cuberos rápidos añaden COLL o ZBLL, que resuelven más parte de la última capa de una vez. Son grupos grandes, así que apréndelos solo cuando tengas la OLL y la PLL completas bien sabidas.</p>
"""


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
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', f'<a href="{pg.link(B.oll_slug(n, "es"))}">Más sobre este caso →</a>', OLL[n]['alg']) for n in ess)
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
    pages = '<p>Cada uno tiene su propia página con trucos para reconocerlo: ' + ', '.join(f'<a href="{pg.link(B.pll_slug(k, "es"))}">{k} perm</a>' for k in ('T', 'Y', 'Ua', 'Ub', 'H', 'Z')) + '.</p>'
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
{pages}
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


# ---------- ser más rápido (respuestas a búsquedas exactas) ----------
@guide('guides/how-to-get-faster/', 'es/guias/como-ser-mas-rapido/', 'Cómo ser más rápido con el cubo de Rubik: un plan sencillo para cada nivel · cfop.io',
       'Cómo ser más rápido con el cubo de Rubik: menos pausas, planea la cruz, aprende CFOP en 2 pasos y luego completo, y practica los algs hasta que salgan solos. Un plan para cada tiempo.',
       'Cómo ser más rápido con el cubo de Rubik', 'Dónde se va de verdad tu tiempo y qué aprender después en cada nivel.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">Casi todo el tiempo se pierde en <b>pausas</b>, no en girar lento. Para ser más rápido, aprende CFOP paso a paso, planea la cruz antes de empezar, busca la siguiente pieza mientras giras y practica los algoritmos hasta que no tengas que pensarlos.</p>

<h2>Dónde se va tu tiempo</h2>
<p>Grábate resolviendo y mira el vídeo. Verás momentos en los que tus manos se paran mientras los ojos buscan la siguiente pieza. Esas paradas suman más tiempo que los giros. Así que la forma más rápida de mejorar no es girar más rápido. Es pararte menos.</p>

<h2>Qué aprender después, según tu tiempo</h2>
<h3>Más de 1 minuto</h3>
<p>Coge soltura con el <a href="{L('es/guias/como-resolver-el-cubo-de-rubik/')}">método para principiantes</a> y después cambia la última capa por la <a href="{L('es/guias/oll-2-look/')}">OLL en 2 pasos</a> y la <a href="{L('es/guias/pll-2-look/')}">PLL en 2 pasos</a>. Son 16 algs cortos y es el mayor salto que vas a dar.</p>
<h3>De 1 minuto a 40 segundos</h3>
<p>Cambia las primeras capas del método para principiantes por <a href="{L('es/guias/como-aprender-f2l/')}">F2L</a>: junta una esquina con su arista y mételas juntas. Empieza a hacer la cruz abajo para ver las piezas que necesitas después.</p>
<h3>De 40 a 25 segundos</h3>
<p>Aprende la <a href="{L('es/algoritmos-pll/')}">PLL completa</a> (21 algs). Sale en cada resolución, así que se nota rápido. Practica <a href="{L('es/guias/como-planear-la-cruz/')}">planear la cruz entera</a> en la inspección.</p>
<h3>De 25 a 15 segundos</h3>
<p>Aprende la <a href="{L('es/algoritmos-oll/')}">OLL completa</a> poco a poco y practica el look-ahead en F2L: gira lo bastante despacio para no pararte nunca.</p>
<h3>Menos de 15 segundos</h3>
<p>Ahora cuentan los detalles: mejores algs de F2L para los casos incómodos, menos giros de cubo y resolver con cualquier color abajo.</p>

<h2>Cinco hábitos que te hacen más rápido en cualquier nivel</h2>
<ol>
<li><b>Ve despacio para ir rápido.</b> Haz unas resoluciones a media velocidad sin ninguna pausa. Parece lento, pero tus tiempos bajan.</li>
<li><b>Usa la inspección.</b> En competición tienes 15 segundos para mirar antes de empezar. Úsalos para planear la cruz.</li>
<li><b>Practica, no solo mires.</b> Ver un alg una vez te lo enseña. Recordarlo una y otra vez es lo que hace que se quede. Mira <a href="{L('es/aprender-algoritmos/')}">por qué los vídeos no bastan</a>.</li>
<li><b>Practica la parte lenta.</b> Cronometra cada paso. Si F2L se lleva la mitad de tu tiempo, practica F2L.</li>
<li><b>Consigue un speedcube.</b> Un speedcube magnético gira suave y no se traba. No te hará rápido por sí solo, pero un cubo viejo y duro te frena.</li>
</ol>
{go_box(pg, 'Practica el paso que te frena', 'El modo Aprender te enseña unos pocos casos al día y te los repasa antes de que los olvides. Gratis y sin cuenta.', [('Practicar F2L', pg.app('f2l')), ('Practicar OLL', pg.app('oll')), ('Practicar PLL', pg.app('pll'))])}
''' + _alg_faq([('¿Cuánto se tarda en bajar de 1 minuto?', 'Con unas pocas sesiones cortas a la semana, casi todo el mundo pasa de su primera resolución a menos de un minuto en unas semanas, cuando aprende la OLL y la PLL en 2 pasos.'),
                ('¿Tengo que aprender todos los algoritmos para ser rápido?', 'No. Con la OLL en 2 pasos, la PLL completa y F2L intuitivo, mucha gente baja de 20 segundos. La OLL completa ayuda sobre todo a partir de ahí.'),
                ('¿Un cubo mejor te hace más rápido?', 'Un poco. Un speedcube magnético es más suave y estable que un cubo de tienda, y te ayuda a girar sin trabarte. Practicar importa mucho más.')]) + \
        f'<p>¿Quieres seguir tu progreso? Usa el <a href="{L("es/cronometro/")}">cronómetro gratis</a>.</p>'


@guide('guides/how-to-plan-the-cross/', 'es/guias/como-planear-la-cruz/', 'Cómo planear la cruz del cubo de Rubik (en 8 movimientos o menos) · cfop.io',
       'Cómo planear y hacer la cruz blanca más rápido: planéala en la inspección, hazla abajo y en 8 movimientos o menos. Consejos y ejercicios sencillos para principiantes.',
       'Cómo planear la cruz', 'Planéala antes de empezar, hazla abajo, en 8 movimientos o menos.')
def g_cross(pg):
    return f'''
<p class="lede">La cruz es el primer paso de CFOP: las cuatro aristas blancas alrededor del centro blanco, cada una a juego con el centro de su lado. Cualquier cruz se puede hacer en <b>8 movimientos o menos</b>, y los buenos cuberos la planean entera antes de empezar a girar.</p>

<h2>Hazla abajo</h2>
<p>Al empezar, mucha gente hace la cruz arriba para verla. En CFOP se hace <b>abajo</b>, porque el siguiente paso, F2L, se construye encima. Si siempre pones el blanco abajo, nunca tienes que darle la vuelta al cubo después de la cruz. Cuesta unos días y luego es lo normal.</p>

<h2>Cómo planearla, paso a paso</h2>
<ol>
<li><b>Encuentra las cuatro aristas blancas.</b> Antes de girar nada, localiza dónde está cada una.</li>
<li><b>Planea las dos primeras.</b> Elige dos aristas fáciles de bajar y piensa los movimientos.</li>
<li><b>Sigue a las otras.</b> Fíjate dónde acaban las dos últimas después de tus primeros movimientos.</li>
<li><b>Hazla sin parar.</b> Haz la cruz entera de una vez, con los ojos ya buscando la primera pareja de F2L.</li>
</ol>
<p>Al principio no te preocupes por planear las cuatro. Planear dos ya es un gran comienzo. En competición tienes 15 segundos para mirar el cubo antes de empezar. Eso se llama inspección, y es cuando planeas la cruz.</p>

<h2>Trucos para una cruz más corta</h2>
<ul>
<li><b>Coloca las aristas unas respecto a otras.</b> Si dos aristas blancas están juntas y en el orden correcto, puedes ponerlas a la vez.</li>
<li><b>Ajusta los centros al final.</b> Puedes montar la cruz con las aristas en el orden correcto y girar la capa de abajo una vez al final para alinearlas.</li>
<li><b>Cuenta tus movimientos.</b> Si tu cruz suele pasar de 8 movimientos, había un camino más corto. Repite la misma mezcla y búscalo.</li>
</ul>

<h2>Un ejercicio sencillo</h2>
<p>Mezcla, mira 15 segundos, cierra los ojos e intenta hacer la cruz sin mirar. Abre los ojos y comprueba. Al principio fallarás mucho, y de eso se trata: te entrena a planear en vez de reaccionar.</p>
{go_box(pg, 'Siguiente: las dos primeras capas', 'Después de la cruz viene F2L, donde se va casi todo tu tiempo. Practícalo con mezclas sin fin.', [('Aprender F2L', pg.app('f2l-learn')), ('Guía de F2L', pg.link('es/guias/como-aprender-f2l/'))])}
''' + _alg_faq([('¿Cuántos movimientos debe tener la cruz?', 'Cualquier cruz se puede hacer en 8 movimientos o menos, y la cruz blanca más corta lleva unos 6 movimientos de media. Si las tuyas suelen llevar 10 o más, practica planearla.'),
                ('¿Tengo que hacer la cruz abajo?', 'Sí, para CFOP. Con la cruz abajo ves las piezas que necesitas para F2L y no tienes que darle la vuelta al cubo después.'),
                ('¿Con qué color empiezo?', 'Casi todo el mundo empieza con el blanco, y está bien. Algunos cuberos rápidos pueden empezar con cualquier color, lo que les da una cruz más fácil más a menudo. Eso, más adelante.')])


@guide('guides/good-rubiks-cube-time/', 'es/guias/buen-tiempo-cubo-de-rubik/', '¿Cuál es un buen tiempo en el cubo de Rubik? Tiempos medios por nivel · cfop.io',
       '¿Qué es un buen tiempo resolviendo el cubo de Rubik? Menos de 1 minuto es bueno para un principiante, menos de 30 segundos es rápido y menos de 20 es muy bueno. Tiempos por nivel.',
       '¿Cuál es un buen tiempo en el cubo de Rubik?', 'Tiempos típicos por nivel y qué aprender para llegar al siguiente.')
def g_goodtime(pg):
    rows = [('Primera resolución', 'a menudo de 5 a 30 minutos', 'Totalmente normal. Sigues los pasos por primera vez.'),
            ('Método para principiantes', 'de 1 a 2 minutos', 'Lo resuelves sin mirar nada.'),
            ('OLL y PLL en 2 pasos', 'de 40 segundos a 1 minuto', 'Ya usas los primeros pasos de CFOP.'),
            ('PLL completa, algo de F2L', 'de 25 a 40 segundos', 'Rápido para casi cualquiera que conozcas.'),
            ('CFOP completo', 'menos de 20 segundos', 'Muy bueno. Muchos cuberos aficionados buscan el "sub-20".'),
            ('Mejores competidores', 'menos de 7 segundos de media', 'Años de práctica diaria.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Para un principiante, resolver el cubo en <b>menos de 1 minuto</b> es un buen tiempo. Menos de 30 segundos es rápido y menos de 20 es muy bueno. Los mejores del mundo pueden resolverlo en menos de 3 segundos, pero eso lleva años.</p>

<h2>Tiempos por nivel</h2>
<p>Son tiempos típicos y aproximados. Cada uno aprende a su ritmo.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Nivel</th><th>Tiempo típico</th><th>Qué significa</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Qué significan "sub-20" y "ao5"</h2>
<p><b>Sub-20</b> significa "menos de 20 segundos". Los cuberos lo usan para sus metas: sub-1 (minuto), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> significa "media de 5" (average of 5). Haces 5 resoluciones, quitas la mejor y la peor y haces la media de las 3 del medio. Así se clasifica en competición, porque una resolución con suerte no cuenta mucho. <b>ao12</b> es lo mismo con 12.</p>

<h2>Cómo llegar al siguiente nivel</h2>
<p>El salto de principiante a rápido consiste sobre todo en aprender <a href="{L('es/guias/que-es-cfop/')}">CFOP</a> paso a paso y practicar sin pausas. Mira <a href="{L('es/guias/como-ser-mas-rapido/')}">cómo ser más rápido</a> para un plan en cada nivel.</p>
{go_box(pg, 'Descubre tu tiempo', 'Un cronómetro gratis con mezclas, ao5 y ao12. Tus tiempos se quedan en tu dispositivo.', [('Abrir el cronómetro', L('es/cronometro/')), ('Ser más rápido', L('es/guias/como-ser-mas-rapido/'))])}
''' + _alg_faq([('¿Cuál es un buen tiempo para un principiante?', 'Menos de 1 minuto es una buena meta para un principiante. Menos de 2 minutos con el método para principiantes ya está muy bien.'),
                ('¿Cuál es el tiempo medio en resolver el cubo de Rubik?', 'Casi todo el mundo que aprende con el método para principiantes tarda de 1 a 2 minutos. Quien aprende CFOP suele bajar de 30 segundos.'),
                ('¿30 segundos es un buen tiempo?', 'Sí. Resolverlo en 30 segundos es más rápido que casi cualquiera que sepa resolver el cubo. La siguiente meta es el sub-20.')])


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
        ('¿Puedo aprender algoritmos solo viendo vídeos?',
         f'<p>Los vídeos son geniales para aprender un alg, pero solo verlos casi nunca hace que se te quede. También tienes que recordarlo sin mirar y repasarlo durante unos días. <a href="{L("es/aprender-algoritmos/")}">Por qué los vídeos no bastan</a>.</p>'),
        ('¿Necesito un speedcube?',
         '<p>No, pero ayuda mucho. Un speedcube magnético barato gira mucho más suave que un cubo viejo de juguetería, así que los algs salen más fácil.</p>'),
        ('¿Qué significan R, U y R\'?',
         f'<p>Son movimientos. R gira la cara derecha y U la de arriba. Un \' (prima) significa girar al revés, y un 2 significa girar dos veces. <a href="{L("es/guias/notacion-del-cubo/")}">Guía completa de notación</a>.</p>'),
        ('¿Cómo resuelvo el cubo de Rubik por primera vez?',
         f'<p>Usa un método para principiantes: resuélvelo capa por capa, empezando por una cruz blanca. Lee <a href="{L("es/guias/como-resolver-el-cubo-de-rubik/")}">cómo resolver el cubo de Rubik</a> en 8 pasos, o haz una <a href="{pg.app("beginner")}">resolución guiada</a> con tu propio cubo y un cubo en 3D que muestra cada movimiento.</p>'),
        ('¿Dónde están todos los algoritmos de OLL, PLL y F2L?',
         f'<p>Cada caso está en su página con una imagen: <a href="{L("es/algoritmos-oll/")}">los 57 algoritmos OLL</a>, <a href="{L("es/algoritmos-pll/")}">los 21 algoritmos PLL</a> y <a href="{L("es/algoritmos-f2l/")}">los 41 algoritmos F2L</a>. Cada alg está comprobado con un simulador.</p>'),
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


# ---------- cómo resolver el cubo (método para principiantes) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in Spanish.
BEG_PARTS_ES = [
    ('La margarita', 'Sujeta el cubo con el amarillo arriba. Sube las cuatro aristas blancas alrededor del centro amarillo, con el blanco mirando hacia arriba. Parece una flor.', [
        ('En la capa del medio', 'Gira la cara que la sube directo arriba, con el blanco hacia arriba. Si ya hay un pétalo en ese sitio, gira primero la cara de arriba para dejar hueco.'),
        ('Abajo, con el blanco hacia abajo', 'Gira la cara de arriba para que el sitio de encima quede libre. Luego gira esa cara dos veces.'),
        ('Abajo, con el blanco hacia fuera', 'Gira esa cara una vez para llevarla a la capa del medio. Súbela como una arista del medio. Luego devuelve la primera cara.'),
        ('Arriba, con el blanco hacia fuera', 'Gira esa cara una vez para bajarla a la capa del medio. Gira la cara de arriba para dejar hueco y luego súbela.')]),
    ('Cruz blanca', 'Baja cada pétalo blanco, uno a uno, para hacer una cruz blanca abajo.', [
        ('Cada pétalo', 'Elige un pétalo. Gira la cara de arriba hasta que su otro color coincida con el centro de debajo. Luego gira esa cara dos veces y el pétalo baja. Hazlo con los cuatro.')]),
    ('Esquinas blancas', "Coloca las cuatro esquinas blancas. Un patrón corto, R U R' U', hace casi todo el trabajo. Solo tienes que repetirlo.", [
        ('Esquina en la capa de arriba', 'Sus otros dos colores te dicen dónde va: entre los dos centros de esos colores. Gira la cara de arriba hasta que la esquina quede justo encima de ese sitio. Luego gira todo el cubo para que ese sitio quede delante a la derecha. Repite hasta que entre: 1, 3 o 5 veces.'),
        ('En su sitio, pero girada', 'Ponla delante a la derecha y repite los mismos 4 movimientos hasta que el blanco quede abajo. Son 2 o 4 veces.'),
        ('Abajo, en el sitio equivocado', 'Pon esa esquina delante a la derecha y haz los 4 movimientos una vez. Sube arriba. Ahora es una esquina de arriba.')]),
    ('Capa del medio', 'Coloca las cuatro aristas de la capa del medio. Busca una arista arriba sin amarillo, alinéala y mándala a la izquierda o a la derecha.', [
        ('Va a la derecha', 'Su color de arriba coincide con la cara derecha. Haz estos 8 movimientos.'),
        ('Va a la izquierda', 'Su color de arriba coincide con la cara izquierda. Estos 8 movimientos son el espejo de los de la derecha.'),
        ('Todas las aristas de arriba tienen amarillo', 'Hay una arista del medio atascada en el sitio equivocado o girada. Ponla delante a la derecha y haz los movimientos de "va a la derecha". Sube arriba. Luego vuelve a mirar.')]),
    ('Cruz amarilla', 'Ahora la cara de arriba. Olvida las esquinas y mira las aristas amarillas. Forman un punto, una L, una línea o una cruz.', [
        ('Punto', 'Sujeta el cubo como quieras y haz estos 6 movimientos una vez. Luego vuelve a mirar.'),
        ('Forma de L', 'Gira la cara de arriba para que la L apunte atrás y a la izquierda, como en la imagen. Luego haz estos 6 movimientos.'),
        ('Línea', 'Gira la cara de arriba para que la línea vaya de izquierda a derecha, como en la imagen. Luego haz estos 6 movimientos.')]),
    ('Cara amarilla', 'Pon toda la cara de arriba amarilla. Lo hace un solo patrón de 7 movimientos. Cómo sujetas el cubo depende de cuántas esquinas ya tienen el amarillo arriba.', [
        ('Ninguna esquina amarilla arriba', 'Gira la cara de arriba hasta que la esquina de delante a la izquierda tenga el amarillo en su lado izquierdo, como en la imagen. Haz estos 7 movimientos y vuelve a mirar.'),
        ('Una esquina amarilla arriba', 'Gira la cara de arriba hasta que esa esquina quede delante a la izquierda, como en la imagen. Haz estos 7 movimientos. Puede que tengas que hacerlos dos veces.'),
        ('Dos esquinas amarillas arriba', 'Gira la cara de arriba hasta que la esquina de delante a la izquierda tenga el amarillo mirando hacia ti, como en la imagen. Haz estos 7 movimientos y vuelve a mirar.')]),
    ('Esquinas amarillas', 'Lleva las esquinas de arriba a su sitio. Busca dos esquinas iguales en un mismo lado.', [
        ('Un lado tiene la pareja igual', 'Gira todo el cubo para que la pareja quede atrás. Haz estos 9 movimientos. Luego gira la cara de arriba hasta que las esquinas coincidan con sus lados.'),
        ('Ninguna pareja igual', 'Haz estos 9 movimientos una vez desde cualquier lado. Después encontrarás una pareja igual.')]),
    ('Aristas amarillas', '¡Último paso! Cambia de sitio las aristas de arriba hasta que todos los lados estén completos.', [
        ('Un lado está terminado', 'Gira todo el cubo para que el lado terminado quede atrás. Haz estos 9 movimientos. Si todavía no está resuelto, hazlos otra vez.'),
        ('Ningún lado está terminado', 'Haz estos 9 movimientos una vez desde cualquier lado. Después tendrás un lado terminado.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_ES] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_es():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(cs, ecs)]) for (t, intro, cs), (_, _, ecs) in zip(BEG_PARTS_ES, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'es/guias/como-resolver-el-cubo-de-rubik/', 'Cómo resolver el cubo de Rubik: método fácil para principiantes en 8 pasos · cfop.io',
       'Resuelve el cubo de Rubik con el método para principiantes: 8 pasos sencillos con imágenes, de la margarita a las últimas aristas amarillas. Sin listas largas que memorizar. Pensado para que lo sigan hasta los niños.',
       'Cómo resolver el cubo de Rubik', 'El método para principiantes en 8 pasos con imágenes. Empieza aquí si nunca lo has resuelto.')
def g_beginner(pg):
    o = f'''
<p class="lede">La forma más fácil de resolver el cubo de Rubik es el método para principiantes. Construyes el cubo capa por capa, como una casa desde el suelo: primero una cruz blanca, luego las esquinas blancas, luego la capa del medio y por último la cara amarilla. Son 8 pasos y solo unos pocos grupos cortos de movimientos.</p>
<p>Casi todo el mundo lo resuelve por primera vez en menos de una hora. Sujeta el cubo con el <b>amarillo arriba</b> y el <b>blanco abajo</b> todo el rato. ¿No conoces letras como {a("R")} y {a("U'")}? Lee primero <a href="{pg.link('es/guias/notacion-del-cubo/')}">cómo leer los movimientos</a>. Son dos minutos.</p>
{go_box(pg, '¿Quieres ayuda con tu propio cubo?', 'La resolución guiada de cfop.io te pregunta qué ves, te enseña una imagen en 3D y te da solo los movimientos que necesitas. Guarda tu progreso.', [('Hacer una resolución guiada', pg.app('beginner'))])}
<h2>Los 8 pasos</h2>
<ol>''' + ''.join(f'<li><a href="#paso-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_ES)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_es()):
        o += f'<h2 id="paso-{i+1}">Paso {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>¿Lo resolviste?</b> ¡Enhorabuena! Ya estás listo para ir más rápido. El método que usan casi todos los cuberos rápidos se llama CFOP. Lee <a href="{pg.link('es/guias/que-es-cfop/')}">qué es CFOP</a> para ver por dónde seguir.</p></div>
<h2>Preguntas comunes</h2>
<h3>¿Cuánto se tarda en aprender?</h3><p>Casi todo el mundo termina su primera resolución en 30 a 60 minutos con una guía. Tras una semana de práctica, muchos lo hacen de memoria en 2 o 3 minutos.</p>
<h3>¿Tengo que memorizar muchos movimientos?</h3><p>No. El método para principiantes usa unos 6 patrones cortos, y los aprendes haciéndolos. El resto es girar el lado correcto hacia delante.</p>
<h3>¿Y si me equivoco a mitad?</h3><p>Vuelve al primer paso que no esté terminado y sigue desde ahí. Nada de lo que hiciste se pierde para siempre.</p>
'''
    return o


g_beginner.howto = ('Cómo resolver el cubo de Rubik con el método para principiantes', 'Cubo de Rubik 3x3', 'paso', steps_es)


# ---------- algoritmos (todos los casos) ----------
def _alg_faq(items):
    return '<h2>Preguntas comunes</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'es/algoritmos-oll/', 'Algoritmos OLL: los 57 casos con imágenes + entrenador OLL gratis · cfop.io',
       'Los 57 algoritmos OLL del cubo de Rubik, con una imagen de cada caso, agrupados por forma. Cada alg está comprobado con un simulador. Incluye entrenador gratis.',
       'Algoritmos OLL', 'Los 57 casos con imágenes, agrupados por forma.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Cruz amarilla ya hecha (OCLL)', 'Corners done': 'Todas las esquinas ya orientadas', 'T': 'Formas de T', 'P': 'Formas de P',
             'C': 'Formas de C', 'W': 'Formas de W', 'Square': 'Cuadrados', 'Lightning': 'Rayos', 'Fish': 'Peces', 'Knight move': 'Saltos de caballo',
             'Awkward': 'Formas raras', 'L': 'Formas de L', 'I': 'Formas de I (líneas)', 'Dot': 'Casos de punto (sin aristas amarillas)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'Son los 7 casos del paso 2 de la <a href="{0}">OLL en 2 pasos</a>. Apréndelos primero.',
             'Corners done': 'Solo falta orientar las aristas.',
             'Dot': 'Ninguna arista de arriba es amarilla todavía. Suelen ser los algs más largos, así que casi todo el mundo los deja para el final.'}
    body = f'''
<p class="lede">La OLL (Orient the Last Layer, orientar la última capa) es el tercer paso de CFOP. Pone toda la cara de arriba amarilla con un solo algoritmo. Hay 57 casos de OLL, y esta página muestra un algoritmo para cada uno.</p>
<p>¿Empiezas con la OLL? No empieces aquí. Aprende primero la <a href="{pg.link('es/guias/oll-2-look/')}">OLL en 2 pasos</a>: solo necesita 10 algs y resuelve cualquier caso en dos pasos.</p>
<div class="note"><p><b>Cómo leer las imágenes.</b> Miras la cara de arriba desde encima, con el amarillo arriba. Los cuadrados amarillos son pegatinas amarillas. Las tiras alrededor son pegatinas amarillas en los lados de la capa de arriba. Gira la cara de arriba hasta que tu cubo se parezca a la imagen y haz el alg. ¿No sabes qué significan las letras? Mira <a href="{pg.link('es/guias/notacion-del-cubo/')}">cómo leer los movimientos</a>.</p></div>
<p>Los grupos se llaman según la forma que hacen las pegatinas amarillas arriba. Ir a: ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('es/guias/oll-2-look/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', f'<a href="{pg.link(B.oll_slug(c["n"], "es"))}">Cómo reconocerla →</a>', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'Practica la OLL, no solo la leas', 'El modo Aprender te enseña unos pocos casos al día y te los repasa antes de que los olvides. Sin límite te da mezclas sin fin de los casos que elijas.', [('Aprender OLL', pg.app('learn')), ('Mezclas sin fin', pg.app('unl'))])
    body += _alg_faq([('¿Cuántos algoritmos OLL hay?', 'Hay 57 casos de OLL, así que 57 algoritmos. Cuando la cara de arriba ya sale toda amarilla se llama OLL skip y no necesitas alg.'),
                      ('¿Tengo que aprender los 57?', 'No. La OLL en 2 pasos resuelve todos los casos con solo 10 algs. Mucha gente sigue con ella hasta bajar de unos 20 segundos y luego aprende la OLL completa poco a poco.'),
                      ('¿Qué OLL aprendo primero?', 'Empieza por los 7 casos con la cruz amarilla ya hecha, porque también los usas en la OLL en 2 pasos. Después aprende casos cortos como la OLL 45 (T) y la OLL 44 (P), de solo 6 movimientos.')])
    body += go_box(pg, 'Practica los 57', 'Elige cualquier caso de la biblioteca y practícalo con mezclas reales. Gratis y sin cuenta.', [('Abrir el entrenador de OLL', pg.app('oll')), ('Biblioteca', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'es/algoritmos-pll/', 'Algoritmos PLL: los 21 casos con imágenes + entrenador PLL gratis · cfop.io',
       'Los 21 algoritmos PLL del cubo de Rubik, de la A perm a la Z perm, con imágenes y formas sencillas de reconocer cada uno. Comprobados con un simulador.',
       'Algoritmos PLL', 'Los 21 casos con imágenes, agrupados por cómo se ven.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Solo aristas', 'Corners only': 'Solo esquinas', 'Adjacent swap': 'Se cambian dos esquinas vecinas',
             'Diagonal swap': 'Se cambian dos esquinas opuestas', 'G perms': 'G perms'}
    notes = {'Edges only': 'Las esquinas ya están en su sitio: ves faros (dos pegatinas de esquina iguales) en todos los lados. Solo se mueven aristas.',
             'Corners only': 'Las aristas ya están en su sitio. Solo se mueven esquinas.',
             'Adjacent swap': 'Faros en un solo lado. Se cambian dos esquinas, y también algunas aristas.',
             'Diagonal swap': 'Sin faros en ningún lado. Se cambian dos esquinas opuestas, y también algunas aristas.',
             'G perms': 'Esquinas y aristas giran en ciclo. Son las más difíciles de distinguir, así que casi todo el mundo las deja para el final.'}
    body = f'''
<p class="lede">La PLL (Permute the Last Layer, permutar la última capa) es el último paso de CFOP. La cara de arriba ya es amarilla, y la PLL mueve las piezas de arriba a su sitio para resolver el cubo. Hay 21 casos de PLL, cada uno con nombre de letra, como la T perm o la Ua perm.</p>
<p>¿Empiezas con la PLL? Empieza por la <a href="{pg.link('es/guias/pll-2-look/')}">PLL en 2 pasos</a>, que resuelve todos los casos con solo 6 algs. Casi todo el mundo aprende la PLL completa antes que la OLL completa: tiene menos casos y sale en cada resolución.</p>
<div class="note"><p><b>Cómo leer las imágenes.</b> Miras la cara de arriba desde encima. Las tiras de colores alrededor son las pegatinas de los lados de la capa de arriba. Gira la cara de arriba hasta que tu cubo se parezca a la imagen y haz el alg. Al final puede que tengas que girar arriba una vez más.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], f'<a href="{pg.link(B.pll_slug(c["n"], "es"))}">Cómo reconocerla →</a>', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'Practica la PLL, no solo la leas', 'El modo Aprender te enseña unas pocas PLL al día. Sin límite te da mezclas sin fin de las que elijas.', [('Aprender PLL', pg.app('pll-learn')), ('Mezclas sin fin', pg.app('pll-unl'))])
    body += _alg_faq([('¿Cuántos algoritmos PLL hay?', 'Hay 21 casos de PLL, cada uno con su alg. A veces, tras la OLL, el cubo ya está resuelto salvo girar arriba. Eso se llama PLL skip.'),
                      ('¿Qué PLL aprendo primero?', 'Primero las 6 de la PLL en 2 pasos: T, Y, Ua, Ub, H y Z. Después añade casos cortos y frecuentes como Aa, Ab, Ja y Jb. Deja las G perms para el final.'),
                      ('¿Cuánto se tarda en aprender la PLL completa?', 'Aprendiendo 2 o 3 casos nuevos al día y repasando los viejos, casi todo el mundo se sabe las 21 en unas pocas semanas.')])
    body += go_box(pg, 'Practica las 21', 'Practica cualquier PLL con mezclas reales o cronometra tus resoluciones. Gratis y sin cuenta.', [('Abrir el entrenador de PLL', pg.app('pll')), ('Biblioteca', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'es/algoritmos-f2l/', 'Algoritmos F2L: los 41 casos con imágenes + entrenador F2L gratis · cfop.io',
       'Los 41 algoritmos F2L del cubo de Rubik, con una imagen en 3D de cada caso y alternativas sin girar el cubo. Y cómo aprender F2L entendiéndolo.',
       'Algoritmos F2L', 'Los 41 casos con imágenes, agrupados por dónde están las piezas.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Inserciones básicas', 'Both on top, white to the side': 'Las dos piezas arriba, blanco hacia un lado',
             'Both on top, white facing up': 'Las dos piezas arriba, blanco hacia arriba', 'Corner in place, edge in U face': 'Esquina en el hueco, arista arriba',
             'Edge in place, corner in U face': 'Arista en el hueco, esquina arriba', 'Edge and corner in place': 'Las dos piezas en el hueco'}
    notes = {'Basic inserts': 'La pareja ya está hecha, o casi. Casi todos los demás casos acaban en una de estas, así que apréndelas primero.',
             'Edge and corner in place': 'Las dos piezas están metidas en el hueco, pero mal colocadas. Son las que más vale la pena memorizar.'}
    body = f'''
<p class="lede">F2L (First Two Layers, las dos primeras capas) es el segundo paso de CFOP, justo después de la cruz. Juntas una esquina con su arista y metes la pareja en su hueco, cuatro veces. Hay 41 casos de F2L, y esta página muestra un algoritmo para cada uno.</p>
<p>No hace falta memorizar los 41. Casi todos los cuberos resuelven F2L entendiendo cómo se mueven las piezas, y buscan solo los casos que les resultan lentos. <a href="{pg.link('es/guias/como-aprender-f2l/')}">Cómo aprender F2L</a> te explica cómo.</p>
<div class="note"><p><b>Cómo leer las imágenes.</b> Cada caso se muestra en el hueco de delante a la derecha, con la cruz abajo. Mira la cara de arriba y la esquina de delante a la derecha de tu cubo. Si un alg empieza por {a("y")} o {a("y'")}, gira primero todo el cubo. La línea "O" es otra forma de hacerlo, a menudo sin girar el cubo.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], '', c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='O',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'Practica F2L, no solo lo leas', 'cfop.io te muestra un caso en cualquier hueco y tú lo resuelves. Mezclas sin fin y unos pocos casos nuevos al día.', [('Aprender F2L', pg.app('f2l-learn')), ('Mezclas sin fin', pg.app('f2l-unl'))])
    body += _alg_faq([('¿Cuántos casos de F2L hay?', 'Hay 41 casos de F2L para un hueco. Los mismos casos salen en los cuatro huecos, solo que desde otro lado.'),
                      ('¿Tengo que memorizar los algoritmos de F2L?', 'Al principio no. Casi todos aprenden F2L entendiendo cómo juntar esquina y arista, lo que se llama F2L intuitivo. Aprende algs solo para los casos que te resulten lentos, como cuando las dos piezas están atascadas en el hueco.'),
                      ('¿Por qué mi F2L es lento?', 'Casi siempre son las pausas, no los giros. Practica girando más despacio y buscando tu siguiente pareja mientras resuelves la actual. A esto se le llama look-ahead.')])
    body += go_box(pg, 'Practica los 41', 'Cada caso funciona en los cuatro huecos. Gratis y sin cuenta.', [('Abrir el entrenador de F2L', pg.app('f2l')), ('Biblioteca', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'es/guias/como-resolver-el-cubo-de-rubik/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]
