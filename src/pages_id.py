"""Indonesian versions of the guides and FAQ (built by build_pages.py into id/).

Written the way Indonesian cubers talk on YouTube and TikTok: casual "kamu",
"rubik" for the cube, "rumus" for algorithms, and cube words kept as cubers say
them (corner, edge, center, layer, slot, pair, cross, headlights).
Algs, case names (Sune, T perm...) and notation stay exactly as in English.
Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []
# App dictionary (English -> Indonesian), reused for the F2L case descriptions on id/rumus-f2l/.
F2L_T = dict(l.rstrip('\n').split('\t', 1) for l in open(B.os.path.join(B.S, 'i18n', 'id.txt'), encoding='utf-8') if '\t' in l and not l.startswith('//'))
COMMON_Q = 'Pertanyaan umum'


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'id/panduan/apa-itu-cfop/', 'Apa itu metode CFOP? Cara menyelesaikan rubik 3x3 dengan cepat · cfop.io',
       'Metode CFOP adalah cara paling populer untuk menyelesaikan rubik 3x3 dengan cepat. Empat tahapnya (Cross, F2L, OLL dan PLL) dijelaskan dengan mudah, berapa rumus yang kamu butuhkan, apa yang dipelajari duluan, dan latihan gratis untuk tiap tahap.',
       'Apa itu CFOP?', 'Empat tahap yang dijelaskan dengan mudah, berapa rumus yang benar-benar kamu butuhkan, dan mulai dari mana.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">CFOP adalah cara paling populer untuk menyelesaikan rubik dengan cepat. Rubik diselesaikan dalam empat tahap: <b>Cross, F2L, OLL dan PLL</b>. Namanya cuma huruf pertama dari tiap tahap.</p>
<p>Kebanyakan cuber tercepat di dunia pakai metode ini. Ini juga langkah lanjutan yang wajar kalau kamu sudah bisa menyelesaikan rubik dengan metode pemula. Belum bisa? Baca <a href="{pg.link('id/panduan/cara-menyelesaikan-rubik/')}">cara menyelesaikan rubik</a>, atau coba <a href="{pg.app('beginner')}">solve terpandu</a> pakai rubik kamu sendiri.</p>

<h2>Empat tahap, sekilas</h2>
<ol>
<li><b>Cross.</b> Buat cross putih di bawah, dengan tiap edge cocok dengan center di sampingnya. Tidak ada rumus, kamu pikirkan sendiri.</li>
<li><b>F2L (First Two Layers, dua layer pertama).</b> Gabungkan satu corner dengan edge-nya di atas, lalu masukkan pair itu ke slot-nya. Empat pair, dan dua layer bawah selesai.</li>
<li><b>OLL (Orient the Last Layer).</b> Buat seluruh sisi atas jadi kuning. Bagian sampingnya boleh masih acak.</li>
<li><b>PLL (Permute the Last Layer).</b> Pindahkan kepingan atas ke tempat yang benar. Beres, rubik selesai!</li>
</ol>
<div class="note"><p>Cuber memegang rubik dengan cross putih di <b>bawah</b> dan kuning di <b>atas</b>. Semua panduan di situs ini pakai posisi itu.</p></div>

<h2>Tahap 1: Cross</h2>
<p><b>Tujuan:</b> empat edge putih di bawah, masing-masing cocok dengan center di sampingnya.</p>
<p><b>Kenapa langsung di bawah?</b> Di metode pemula, kamu membuat daisy dulu di atas, lalu turunkan tiap kelopaknya. Di CFOP, kamu lewati daisy dan langsung membuat cross di bawah. Langkahnya lebih sedikit, dan kamu tetap bisa lihat bagian atas sambil mencari kepingan F2L berikutnya.</p>
<p><b>Cara jadi jago:</b></p>
<ul>
<li>Cari keempat edge putih dulu sebelum memutar apa pun. Di kompetisi, kamu dapat 15 detik untuk mengamati dulu.</li>
<li>Selesaikan dua edge sekaligus kalau posisinya sudah bersebelahan.</li>
<li>Cross yang bagus itu 8 langkah atau kurang. Kalau punyamu 15, pelan-pelan dan rencanakan dulu.</li>
<li>Awalnya terasa aneh karena kamu tidak bisa melihat bagian bawah. Rasa itu hilang setelah beberapa hari.</li>
</ul>

<h2>Tahap 2: F2L (dua layer pertama)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Basic F2L insert'), 'Satu pair yang sudah siap', 'Corner dan edge sudah menyatu di atas. Masukkan ke slot:', F2L[1]['alg'], iso=True)}</div>
<p><b>Tujuan:</b> selesaikan dua layer bawah sekaligus, satu corner dan satu edge setiap kali.</p>
<p><b>Kenapa lebih cepat:</b> di metode pemula, kamu pasang empat corner dulu, lalu empat edge: delapan pekerjaan. Di F2L, kamu gabungkan dulu tiap corner dengan edge-nya, jadi cuma empat pekerjaan dan langkahnya lebih sedikit.</p>
<p><b>Cara belajarnya:</b> mulai dari 4 insert dasar, lalu belajar membuat pair dengan memahami, bukan menghafal. Hampir semua cuber menyelesaikan F2L dengan cara ini; namanya intuitive F2L. Semuanya ada di <a href="{pg.link('id/panduan/cara-belajar-f2l/')}">cara belajar F2L</a>, dan <a href="{pg.link('id/rumus-f2l/')}">41 case F2L</a> juga tersedia kalau kamu butuh.</p>
<p><b>Coba sekarang:</b> <a href="{pg.app('f2l-unl', ess=True)}">latih 4 insert dasar</a> dengan scramble tanpa henti.</p>

<h2>Tahap 3: OLL (Orient the Last Layer)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'OLL pertama yang dipelajari hampir semua orang:', sune['alg'])}</div>
<p><b>Tujuan:</b> membuat seluruh sisi atas kuning dalam sekali jalan.</p>
<p><b>Cara belajarnya:</b> ada 57 case OLL, tapi kamu mulai dari <a href="{pg.link('id/panduan/oll-2-look/')}">OLL 2-look</a>: 3 rumus untuk cross kuning dan 7 untuk menyelesaikan sisinya. Cuma 10 rumus dan sudah bisa menangani case apa pun. Setelah itu, lanjut ke <a href="{pg.link('id/rumus-oll/')}">full OLL</a>, beberapa case setiap kali.</p>
<p><b>Coba sekarang:</b> <a href="{pg.app('unl', ess=True)}">latih 7 case corner</a>, atau biarkan <a href="{pg.app('learn')}">mode Belajar</a> mengajarkan beberapa case tiap hari.</p>

<h2>Tahap 4: PLL (Permute the Last Layer)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'PLL yang paling terkenal:', tperm['alg'])}</div>
<p><b>Tujuan:</b> pindahkan kepingan kuning ke tempat yang benar, supaya semua sisi samping cocok.</p>
<p><b>Cara belajarnya:</b> mulai dari <a href="{pg.link('id/panduan/pll-2-look/')}">PLL 2-look</a>: 2 rumus untuk corner dan 4 untuk edge. Lalu pelajari <a href="{pg.link('id/rumus-pll/')}">21 PLL</a>. Kebanyakan orang belajar full PLL sebelum full OLL: case-nya lebih sedikit dan terpakai hampir di setiap solve.</p>
<p><b>Coba sekarang:</b> <a href="{pg.app('pll-unl', ess=True)}">latih 6 PLL wajib</a>.</p>

{go_box(pg, 'Latih tiap tahap', 'cfop.io mengajarkan beberapa case tiap hari dan mengulang tiap case sebelum kamu lupa. Gratis, tanpa akun.', [('Latih F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>Berapa rumus yang kamu butuhkan?</h2>
<p>Rumus (atau algoritma, "alg") adalah urutan langkah pendek, seperti {a("R U R' U'")}, yang punya satu tugas tertentu. CFOP lengkap punya 57 rumus OLL dan 21 rumus PLL. Kamu tidak butuh semuanya untuk mulai.</p>
<ul>
<li><b>Untuk mulai:</b> OLL 2-look (10) dan PLL 2-look (6). Totalnya 16 rumus, dan beberapa di antaranya pendek sekali.</li>
<li><b>Berikutnya:</b> full PLL, 21 rumus.</li>
<li><b>Setelah itu:</b> full OLL, 57 rumus.</li>
<li><b>F2L:</b> 41 case, tapi kebanyakan bisa diselesaikan dengan memahami, bukan menghafal.</li>
</ul>

<h2>Jalur kamu, dengan perkiraan waktu</h2>
<p>Kecepatan tiap orang beda-beda. Ini waktu yang biasanya dicapai orang di tiap tahap kalau rutin latihan.</p>
<ol>
<li><b>Metode pemula:</b> solve pertama makan waktu beberapa menit. Setelah latihan, 1 sampai 2 menit.</li>
<li><b>Cross di bawah, intuitive F2L, OLL dan PLL 2-look:</b> di bawah satu menit, lalu mendekati 30 detik.</li>
<li><b>Full PLL dan F2L yang lebih bagus:</b> sering 20 sampai 30 detik.</li>
<li><b>Full OLL dan look-ahead yang bagus:</b> di bawah 20 detik, dan makin cepat seiring waktu.</li>
</ol>
<p>Biasanya kecepatan datang dari F2L. Mencari pair berikutnya sambil menyelesaikan pair yang sekarang (look-ahead) menghemat lebih banyak waktu daripada belajar rumus baru. Rata-rata cuber terbaik dunia di bawah 5 detik.</p>

<h2>CFOP vs Roux dan ZZ</h2>
<p>CFOP bukan satu-satunya metode speedcubing. Dua metode besar lainnya:</p>
<ul>
<li><b>Roux</b> menyusun dua blok 1x2x3 di kiri dan kanan, lalu menyelesaikan layer tengah dan sisi atas. Gerakan dan rumusnya lebih sedikit, tapi lebih banyak memutar slice tengah (gerakan M).</li>
<li><b>ZZ</b> dimulai dengan membetulkan orientasi semua edge, jadi sisanya bisa diselesaikan cuma dengan putaran kiri, kanan, dan atas.</li>
</ul>
<p>Ketiganya bisa membawa kamu ke bawah 10 detik. Untuk kebanyakan orang, CFOP adalah tempat mulai terbaik, karena tutorial, rumus, dan alat latihannya paling banyak. Rencana selanjutnya: <a href="{pg.link('id/panduan/cara-cepat-main-rubik/')}">cara jadi lebih cepat</a> dan <a href="{pg.link('id/panduan/cara-merencanakan-cross/')}">cara merencanakan cross</a>.</p>

<h2>Siapa yang menciptakan CFOP?</h2>
<p>CFOP juga disebut <b>metode Fridrich</b>, dari nama Jessica Fridrich. Dia memublikasikan versinya di internet tahun 1997 dan ikut membuatnya populer. Banyak cuber yang menyumbang ide untuk tahap-tahapnya.</p>

<h2>{COMMON_Q}</h2>
<h3>Apakah CFOP metode tercepat?</h3><p>CFOP paling populer di kalangan cuber tercepat, dan banyak rekor dunia dibuat pakai metode ini. Metode lain seperti Roux dan ZZ juga cepat. Buat kebanyakan orang, CFOP punya tutorial dan bantuan paling banyak, jadi paling gampang dipelajari.</p>
<h3>Apakah CFOP susah dipelajari?</h3><p>Tidak lebih susah dari metode pemula, cuma lebih panjang. Mulai dari 16 rumus dan intuitive F2L. Sisanya dipelajari sedikit-sedikit, beberapa case tiap hari.</p>
<h3>Apakah anak-anak bisa belajar CFOP?</h3><p>Bisa. Banyak cuber tercepat mulai waktu masih kecil. Kalau kamu sudah bisa menyelesaikan rubik dengan metode pemula, kamu sudah siap.</p>
<h3>Apa yang dipelajari setelah CFOP?</h3><p>Banyak cuber cepat menambah COLL atau ZBLL, yang menyelesaikan bagian last layer lebih banyak sekaligus. Set-nya besar, jadi pelajari hanya setelah kamu hafal full OLL dan PLL.</p>
"""


@guide('guides/cube-notation/', 'id/panduan/notasi-rubik/', 'Notasi rubik 3x3: arti R, U, F, R\' dan lainnya untuk baca rumus rubik · cfop.io',
       'Panduan notasi rubik yang simpel: arti R, U, F, L, D dan B, arti \' dan 2, plus wide move, slice M, dan rotasi x, y, z. Biar kamu bisa baca rumus rubik 3x3.',
       'Cara membaca langkah rubik', 'Arti R, U, F dan R\', plus wide move dan rotasi.')
def g_notation(pg):
    return f'''
<p class="lede">Rumus rubik ditulis pakai huruf. Tiap huruf adalah putaran satu sisi rubik. Dengan enam huruf dan dua simbol, kamu sudah bisa baca hampir semua rumus.</p>

<h2>Pertama, pegang rubiknya</h2>
<p>Pegang rubik dengan satu sisi menghadap kamu. Itu sisi <b>depan</b>. Huruf dibaca dari sudut pandang kamu. Di CFOP, kuning biasanya di atas.</p>

<h2>Enam sisi</h2>
<p>Hurufnya dari bahasa Inggris, dan dipakai sama di seluruh dunia:</p>
<ul>
<li>{a("R")} Kanan (Right)</li>
<li>{a("L")} Kiri (Left)</li>
<li>{a("U")} Atas (Up)</li>
<li>{a("D")} Bawah (Down)</li>
<li>{a("F")} Depan (Front), sisi yang menghadap kamu</li>
<li>{a("B")} Belakang (Back)</li>
</ul>
<p>Kalau cuma satu huruf, artinya: putar sisi itu seperempat putaran <b>searah jarum jam</b>, seolah-olah kamu melihat langsung ke sisi itu.</p>
<div class="note"><p>Tips untuk {a("R")}: bagian depan sisi kanan naik ke atas, menjauh dari kamu di bagian atas. Untuk {a("U")}: bagian depan sisi atas bergerak ke <b>kiri</b>.</p></div>

<h2>Dua simbol</h2>
<ul>
<li><b>' (dibaca "aksen" atau "prime")</b> artinya putar ke arah sebaliknya, berlawanan arah jarum jam. Di {a("R'")} ("R aksen"), bagian depan sisi kanan <b>turun</b>.</li>
<li><b>2</b> artinya putar dua kali (setengah putaran). {a("U2")} sama saja dengan {a("U U")}. Arahnya bebas.</li>
</ul>
<p>Jadi {a("R U R' U'")} artinya: kanan naik, atas ke kiri, kanan turun, atas ke kanan. Cuber menyebutnya "sexy move", dan gerakan ini muncul di banyak sekali rumus.</p>
{go_box(pg, 'Coba di case beneran', 'Pilih case apa saja di cfop.io, baca rumusnya, lalu lakukan pelan-pelan di rubik kamu.', [('Mulai dengan OLL', pg.app('oll'))])}

<h2>Wide move</h2>
<p>Huruf kecil artinya kamu memutar dua layer sekaligus: sisi itu plus layer tengah di sebelahnya.</p>
<ul>
<li>{a("r")} adalah R plus layer tengah. Di situs lain ditulis {a("Rw")}.</li>
<li>{a("f")} adalah F plus layer tengah di belakangnya. Kamu akan ketemu ini di OLL 2-look.</li>
</ul>

<h2>Layer tengah</h2>
<ul>
<li>{a("M")} memutar layer tengah di antara L dan R. Arahnya sama seperti {a("L")}: bagian depan <b>turun</b>.</li>
<li>{a("E")} adalah layer tengah di antara U dan D, dan {a("S")} di antara F dan B. Kamu jarang butuh ini.</li>
</ul>

<h2>Memutar seluruh rubik</h2>
<ul>
<li>{a("x")} memutar seluruh rubik seperti {a("R")}.</li>
<li>{a("y")} memutar seluruh rubik seperti {a("U")}.</li>
<li>{a("z")} memutar seluruh rubik seperti {a("F")}.</li>
</ul>
<p>Rotasi tidak mengubah susunan rubik sama sekali. Rotasi cuma mengubah sisi mana yang menghadap kamu.</p>
'''


@guide('guides/2-look-oll/', 'id/panduan/oll-2-look/', 'Rumus OLL 2-look: 10 rumus rubik 3x3 dengan gambar · cfop.io',
       'Pelajari OLL 2-look: 3 rumus untuk membuat cross kuning dan 7 rumus untuk menyelesaikan sisi kuning rubik 3x3. Dengan gambar, penjelasan simpel, dan trainer gratis.',
       'OLL 2-look', 'Buat sisi atas jadi kuning dengan 10 rumus. Mulai dari sini sebelum full OLL.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">OLL adalah tahap di mana kamu membuat seluruh sisi atas jadi kuning. Full OLL punya 57 case. OLL 2-look membaginya jadi dua tahap yang lebih kecil dengan cuma 10 rumus.</p>
<ol><li><b>Tahap 1:</b> membuat cross kuning (3 rumus).</li><li><b>Tahap 2:</b> hadapkan corner kuning ke atas (7 rumus).</li></ol>
<p>Pegang rubik dengan kuning di atas. Gambar-gambarnya menunjukkan sisi atas, seolah kamu melihat dari atas. Kotak kuning adalah stiker kuning. Kotak abu-abu adalah warna lain apa saja. Garis kecil di sekelilingnya adalah stiker samping yang menghadap ke luar.</p>

<h2>Tahap 1: cross kuning</h2>
<p>Lihat cuma empat <b>edge</b> di atas (kepingan tengah di tiap sisi). Lupakan corner dulu, di gambar mereka dibuat samar. Kamu akan lihat salah satu dari tiga bentuk ini.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Garis kuning'), 'Garis', 'Posisikan garisnya dari kiri ke kanan.', LINE)}
{case_card(oll_svg(P_ELL, 'L kuning'), 'Bentuk L', 'Posisikan L di belakang-kiri, seperti di gambar.', ELL)}
{case_card(oll_svg(P_DOT, 'Titik kuning'), 'Titik', 'Lakukan rumus garis sekali. Sekarang kamu punya L atau garis, jadi lakukan rumus itu.', DOT)}
</div>
<p>Untuk titik, kamu juga bisa langsung pakai rumus panjang di bawahnya sekaligus. Itu rumus garis, diikuti gerakan yang sama tapi dengan {a("f")} wide.</p>
<p>Ketiga rumus pakai ide yang sama: {a("F")}, satu gerakan pendek, lalu {a("F'")}. Kalau kamu sudah tahu {a("R U R' U'")}, kamu sudah hampir tahu semuanya.</p>
{go_box(pg, 'Sudah dapat cross-nya?', 'Sekarang latih 7 case corner. cfop.io memberi scramble tanpa henti cuma dengan 7 case ini.', [('Latih 7 case wajib', pg.app('unl', ess=True)), ('Pelajari satu per satu', pg.app('learn'))])}

<h2>Tahap 2: sisi kuning (7 case)</h2>
<p>Kamu sudah punya cross kuning. Hitung berapa corner yang kuningnya menghadap ke atas: <b>nol</b>, <b>satu</b> atau <b>dua</b>. Itu yang menentukan kelompok mana yang kamu lihat.</p>
<ul>
<li><b>Satu corner menghadap atas:</b> Sune atau Antisune. Ini dua rumus pertama yang sebaiknya kamu pelajari.</li>
<li><b>Nol corner menghadap atas:</b> H atau Pi. Lihat di mana stiker kuning di bagian samping.</li>
<li><b>Dua corner menghadap atas:</b> U, T atau L.</li>
</ul>
<p>Putar sisi atas (pakai {a("U")}) sampai mirip dengan salah satu gambar, lalu lakukan rumusnya.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Mentok?</b> Kalau cuma mau belajar satu rumus, pilih Sune. Kamu bisa menyelesaikan ketujuh case ini dengan Sune, lihat lagi, dan ulangi. Cuma agak lama.</p></div>

<h2>Lalu apa?</h2>
<p>Kalau OLL 2-look sudah terasa gampang, pelajari <a href="{pg.link('id/panduan/pll-2-look/')}">PLL 2-look</a>. Setelah itu, kebanyakan orang belajar <a href="{pg.link('id/rumus-pll/')}">full PLL</a> dulu sebelum <a href="{pg.link('id/rumus-oll/')}">full OLL</a>, karena case-nya lebih sedikit dan tiap rumus menghemat lebih banyak waktu.</p>
{go_box(pg, 'Latih OLL 2-look', 'Mode Belajar dimulai persis dari 7 case ini, beberapa tiap hari, dan mengulang tiap case sebelum kamu lupa.', [('Mulai belajar', pg.app('learn')), ('Lihat 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'id/panduan/pll-2-look/', 'Rumus PLL 2-look: 6 rumus rubik 3x3 yang kamu butuhkan · cfop.io',
       'Pelajari PLL 2-look: tukar corner pakai T perm atau Y perm, lalu atur edge pakai Ua, Ub, H atau Z perm. Dengan gambar dan trainer gratis untuk rubik 3x3.',
       'PLL 2-look', 'Selesaikan rubik dengan 6 rumus: 2 untuk corner dan 4 untuk edge.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Headlights cuma di satu sisi. Taruh di <b>kiri</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'Tidak ada headlights di sisi mana pun. Lakukan dari sisi mana saja.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'Ada satu sisi yang sudah jadi. Taruh di <b>belakang</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Satu sisi sudah jadi, di belakang. Edge-nya berputar ke arah sebaliknya.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Tidak ada sisi yang jadi. Tiap edge ada di seberang tempat aslinya.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Tidak ada sisi yang jadi. Edge bertukar dengan tetangganya. Pegang seperti di gambar.', PLL['Z']))
    return f'''
<p class="lede">PLL adalah tahap terakhir. Sisi atas sudah kuning, dan sekarang kamu memindahkan kepingan atas ke tempat yang benar. Full PLL punya 21 case. PLL 2-look membaginya jadi dua tahap dengan cuma 6 rumus.</p>
<ol><li><b>Tahap 1:</b> atur corner (2 rumus).</li><li><b>Tahap 2:</b> atur edge (4 rumus).</li></ol>
<p>Gambar-gambarnya menunjukkan sisi atas dari atas, dengan stiker samping layer atas di sekelilingnya.</p>

<h2>Tahap 1: corner</h2>
<p>Cari <b>headlights</b> di sisi-sisi layer atas: dua corner di satu sisi yang warnanya sama. Putar sisi atas untuk mengecek keempat sisi.</p>
<ul>
<li><b>Ada headlights di semua sisi:</b> corner sudah benar. Lanjut ke tahap 2.</li>
<li><b>Ada headlights di satu sisi:</b> taruh di kiri dan lakukan T perm.</li>
<li><b>Tidak ada headlights:</b> lakukan Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Setelah tahap ini, mungkin kamu perlu memutar sisi atas pakai {a("U")} supaya corner cocok dengan sisi-sisinya.</p>

<h2>Tahap 2: edge</h2>
<p>Sekarang semua sisi punya headlights. Cari sisi yang sudah <b>jadi</b> (tiga stikernya sama semua).</p>
<ul>
<li><b>Satu sisi jadi:</b> ini U perm. Taruh sisi yang jadi di belakang.</li>
<li><b>Tidak ada sisi yang jadi:</b> H perm atau Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>Terakhir, putar sisi atas pakai {a("U")} kalau perlu, dan selesai.</p>
<div class="note"><p><b>Bingung Ua atau Ub?</b> Lakukan Ua. Kalau rubiknya belum selesai, lakukan Ua sekali lagi. Dua kali Ua sama dengan satu Ub.</p></div>
{go_box(pg, 'Latih PLL 2-look', 'Latih cuma 6 case ini dengan scramble tanpa henti, atau pelajari sedikit-sedikit.', [('Latih 6 case wajib', pg.app('pll-unl', ess=True)), ('Pelajari satu per satu', pg.app('pll-learn'))])}

<h2>Lalu apa?</h2>
<p>Pelajari sisa <a href="{pg.link('id/rumus-pll/')}">PLL</a> sedikit-sedikit. Aa, Ab, Jb dan Ja bagus untuk dipelajari berikutnya, karena pendek dan sering muncul. Mode Belajar di trainer juga kurang lebih mengikuti urutan ini.</p>
{go_box(pg, '21 PLL', 'Lihat tiap case lengkap dengan rumusnya dan pilih mana yang mau kamu latih.', [('Buka koleksi PLL', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Corner di atas, putihnya menghadap kanan.', 2: 'Corner di atas, putihnya menghadap depan.',
            3: 'Corner di atas, putihnya menghadap depan.', 4: 'Corner di atas, putihnya menghadap kanan.'}


@guide('guides/how-to-learn-f2l/', 'id/panduan/cara-belajar-f2l/', 'Cara belajar F2L rubik: 4 insert dasar dan cara membuat pair · cfop.io',
       'Panduan F2L rubik 3x3 untuk pemula: apa itu F2L, 4 insert dasar, cara menggabungkan corner dan edge, dan cara melatih 41 case dengan rumus F2L.',
       'Cara belajar F2L', '4 insert dasar, cara pair terbentuk, dan cara latihannya.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Insert'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">F2L artinya First Two Layers: dua layer pertama. Setelah cross, kamu menyelesaikan dua layer bawah sekaligus, satu corner dan satu edge setiap kali. Ini tahap terbesar di CFOP dan paling banyak makan waktu kamu.</p>

<h2>Idenya</h2>
<p>Tiap slot di antara dua center samping butuh satu corner (yang ada putihnya) dan satu edge. Daripada memasukkan mereka terpisah:</p>
<ol><li>cari corner dan edge-nya,</li><li>gabungkan mereka di atas jadi satu <b>pair</b>,</li><li>masukkan pair itu ke slot-nya.</li></ol>
<p>Lakukan empat kali dan dua layer pertama selesai.</p>

<h2>Mulai dari 4 insert dasar</h2>
<p>Ini case di mana pair-nya sudah jadi, atau hampir jadi. Pelajari ini dulu: kebanyakan case F2L lain ujung-ujungnya jadi salah satu dari ini. Gambarnya menunjukkan slot depan-kanan.</p>
<div class="cases">{cards}</div>
<p>{a("y'")} di awal rumus artinya putar seluruh rubik dulu sebelum mulai, supaya slot lain pindah ke depan-kanan. Ada cuber yang pakai {a("F' U' F")} sebagai ganti {a("y' R' U' R")}. Dua-duanya bisa.</p>
{go_box(pg, 'Latih 4 insert dasar', 'cfop.io menunjukkan pair-nya dan kamu yang memasukkannya ke slot. Scramble tanpa henti, di slot mana saja.', [('Latih insert', pg.app('f2l-unl', ess=True)), ('Belajar F2L', pg.app('f2l-learn'))])}

<h2>Buat pair sendiri</h2>
<p>Hampir semua case F2L bisa diselesaikan dengan berpikir, bukan menghafal. Beberapa tips:</p>
<ul>
<li><b>Jauhkan edge-nya.</b> Putar sisi atas supaya edge tidak berada tepat di atas slot yang mau kamu pakai.</li>
<li><b>Pakai slot kosong.</b> Angkat pair keluar dari slot pakai {a("R U R'")} atau {a("R U' R'")}, atur posisinya, lalu masukkan lagi.</li>
<li><b>Ubah jadi insert dasar.</b> Tujuanmu selalu mengubah case jadi salah satu dari 4 di atas.</li>
<li><b>Pelan-pelan saja.</b> Lambat tapi lancar lebih cepat daripada buru-buru tapi sering berhenti lama. Ini namanya look-ahead.</li>
</ul>

<h2>Kapan belajar rumus F2L</h2>
<p>Ada 41 case F2L. Kamu tidak perlu menghafal semuanya. Kalau kamu sudah bisa membuat pair sendiri, cari case yang terasa lambat atau aneh, misalnya kalau kedua kepingan tersangkut di slot. Lihat <a href="{pg.link('id/rumus-f2l/')}">41 rumus F2L</a> dengan gambar.</p>
{go_box(pg, 'Lihat 41 case', 'Masing-masing punya rumus sendiri, gambar, dan bisa dipakai di slot mana saja dari empat slot.', [('Buka koleksi F2L', pg.app('f2l-lib')), ('Belajar F2L', pg.app('f2l-learn'))])}
'''


# ---------- jadi lebih cepat (jawaban langsung untuk yang sering dicari) ----------
@guide('guides/how-to-get-faster/', 'id/panduan/cara-cepat-main-rubik/', 'Cara cepat main rubik 3x3: rencana simpel untuk tiap level · cfop.io',
       'Cara cepat main rubik 3x3: kurangi berhenti, rencanakan cross dulu, pelajari 2-look lalu full CFOP, dan latih rumus sampai jalan sendiri. Rencana jelas untuk tiap waktu.',
       'Cara jadi lebih cepat main rubik', 'Ke mana sebenarnya waktumu habis, dan apa yang dipelajari berikutnya di tiap level.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">Kebanyakan waktu habis bukan karena memutar terlalu pelan, tapi karena <b>berhenti</b>. Supaya lebih cepat, pelajari CFOP satu tahap demi satu tahap, rencanakan cross sebelum mulai, cari kepingan berikutnya sambil memutar, dan latih rumus sampai kamu tidak perlu berpikir lagi.</p>

<h2>Ke mana waktumu habis</h2>
<p>Coba rekam satu solve kamu. Kamu akan lihat momen-momen saat tangan berhenti dan mata sibuk mencari kepingan berikutnya. Jeda-jeda ini makan waktu lebih banyak daripada memutar. Jadi cara paling gampang untuk jadi lebih cepat bukan memutar lebih cepat, tapi lebih jarang berhenti.</p>

<h2>Apa yang dipelajari berikutnya, sesuai waktumu</h2>
<h3>Lebih dari 1 menit</h3>
<p>Kuasai dulu <a href="{L('id/panduan/cara-menyelesaikan-rubik/')}">metode pemula</a>, lalu pelajari <a href="{L('id/panduan/oll-2-look/')}">OLL 2-look</a> dan <a href="{L('id/panduan/pll-2-look/')}">PLL 2-look</a> untuk last layer. Total 16 rumus pendek, dan ini lompatan terbesar.</p>
<h3>1 menit sampai 40 detik</h3>
<p>Pelajari <a href="{L('id/panduan/cara-belajar-f2l/')}">F2L</a> untuk dua layer pertama: gabungkan corner dengan edge-nya dan masukkan berdua sekaligus. Mulai buat cross di bawah, supaya kepingan berikutnya tetap kelihatan.</p>
<h3>40 sampai 25 detik</h3>
<p>Pelajari <a href="{L('id/rumus-pll/')}">full PLL</a> (21 rumus). PLL muncul di setiap solve, jadi hasilnya cepat terasa. Latih <a href="{L('id/panduan/cara-merencanakan-cross/')}">merencanakan seluruh cross</a> saat inspeksi.</p>
<h3>25 sampai 15 detik</h3>
<p>Pelajari <a href="{L('id/rumus-oll/')}">full OLL</a> sedikit-sedikit, dan latih look-ahead di F2L: putar cukup pelan supaya kamu tidak pernah berhenti.</p>
<h3>Di bawah 15 detik</h3>
<p>Sekarang hal-hal kecil yang menentukan: rumus yang lebih bagus untuk case F2L yang susah, lebih jarang memutar seluruh rubik, dan bisa solve dengan warna apa saja di bawah.</p>

<h2>5 kebiasaan yang membantu di semua level</h2>
<ol>
<li><b>Pelan-pelan supaya cepat.</b> Lakukan beberapa solve dengan setengah kecepatan, tanpa berhenti sekali pun. Rasanya lambat, tapi waktumu turun.</li>
<li><b>Manfaatkan inspeksi.</b> Di kompetisi, kamu dapat 15 detik untuk mengamati rubik sebelum mulai. Pakai waktu itu untuk merencanakan cross.</li>
<li><b>Latihan, jangan cuma nonton.</b> Nonton video sekali membuat kamu paham rumusnya. Mengingatnya sendiri berulang-ulang yang membuatnya nempel.</li>
<li><b>Latih bagian yang paling lambat.</b> Lihat waktu tiap tahap. Kalau setengah waktumu habis di F2L, latih F2L.</li>
<li><b>Pakai speedcube.</b> Speedcube magnetik berputar dengan lancar dan tidak nyangkut. Speedcube saja tidak membuatmu cepat, tapi rubik lama yang seret bisa menahanmu.</li>
</ol>
{go_box(pg, 'Latih tahap yang paling lambat', 'Mode Belajar mengajarkan beberapa case tiap hari dan mengulangnya sebelum kamu lupa. Gratis, tanpa akun.', [('Latih F2L', pg.app('f2l')), ('Latih OLL', pg.app('oll')), ('Latih PLL', pg.app('pll'))])}
''' + _alg_faq([('Berapa lama sampai bisa di bawah 1 menit?', 'Dengan beberapa sesi latihan singkat tiap minggu, kebanyakan orang bisa di bawah 1 menit beberapa minggu setelah belajar OLL dan PLL 2-look.'),
                ('Apakah harus hafal semua rumus supaya cepat?', 'Tidak. Dengan OLL 2-look, full PLL dan intuitive F2L, banyak orang bisa di bawah 20 detik. Setelah itu, full OLL yang paling membantu.'),
                ('Apakah rubik yang bagus membuat kamu lebih cepat?', 'Sedikit. Speedcube magnetik lebih lancar daripada rubik dari toko mainan dan tidak nyangkut. Tapi latihan jauh lebih berpengaruh.')]) + \
        f'<p>Mau mencatat waktumu? Pakai <a href="{L("id/timer/")}">timer rubik</a> gratis.</p>'


@guide('guides/how-to-plan-the-cross/', 'id/panduan/cara-merencanakan-cross/', 'Cara membuat cross rubik dengan cepat: rencanakan dalam 8 langkah atau kurang · cfop.io',
       'Cara membuat cross putih rubik 3x3 dengan cepat: rencanakan saat inspeksi, buat di bawah, dan selesaikan dalam 8 langkah atau kurang. Tips simpel dan latihan untuk pemula.',
       'Cara merencanakan cross', 'Rencanakan sebelum mulai, buat di bawah, 8 langkah atau kurang.')
def g_cross(pg):
    return f'''
<p class="lede">Cross adalah tahap pertama CFOP: empat edge putih di sekeliling center putih, masing-masing cocok dengan center di sampingnya. Setiap cross bisa diselesaikan dalam <b>8 langkah atau kurang</b>, dan cuber yang jago merencanakan seluruh cross sebelum memutar.</p>

<h2>Buat cross di bawah</h2>
<p>Waktu baru mulai, banyak orang membuat cross di atas supaya kelihatan. Di CFOP, cross dibuat di <b>bawah</b>, karena tahap berikutnya, F2L, dibangun di atasnya. Kalau putih selalu di bawah, kamu tidak perlu membalik rubik setelah cross. Beberapa hari pertama terasa aneh, lalu jadi biasa.</p>

<h2>Cara merencanakannya, langkah demi langkah</h2>
<ol>
<li><b>Cari keempat edge putih.</b> Sebelum memutar apa pun, lihat di mana posisi tiap edge.</li>
<li><b>Rencanakan dua yang pertama.</b> Pilih dua edge yang gampang diturunkan, dan pikirkan langkahnya di kepala.</li>
<li><b>Perhatikan dua sisanya.</b> Lihat ke mana dua edge terakhir pindah setelah langkah pertama.</li>
<li><b>Buat tanpa berhenti.</b> Selesaikan seluruh cross sekaligus, sambil mata mencari pair F2L pertama.</li>
</ol>
<p>Di awal, tidak usah khawatir harus merencanakan keempatnya. Bisa merencanakan dua saja sudah awal yang bagus. Di kompetisi, kamu dapat 15 detik untuk mengamati rubik sebelum mulai. Ini namanya inspeksi, dan di situlah cross direncanakan.</p>

<h2>Tips supaya cross lebih pendek</h2>
<ul>
<li><b>Atur edge relatif satu sama lain.</b> Kalau dua edge putih sudah bersebelahan dengan urutan yang benar, kamu bisa memasukkan keduanya sekaligus.</li>
<li><b>Cocokkan center di akhir.</b> Pasang edge dengan urutan yang benar, lalu putar layer bawah sekali di akhir supaya semuanya cocok.</li>
<li><b>Hitung langkahmu.</b> Kalau cross kamu sering lebih dari 8 langkah, sebenarnya ada jalan yang lebih pendek. Ulangi scramble yang sama dan cari jalannya.</li>
</ul>

<h2>Satu latihan simpel</h2>
<p>Acak rubiknya, amati selama 15 detik, lalu tutup mata dan coba buat cross tanpa melihat. Buka mata dan cek. Awalnya bakal sering salah, dan memang itu tujuannya: latihan ini mengajarkan kamu berpikir dulu sebelum memutar.</p>
{go_box(pg, 'Berikutnya: dua layer pertama', 'Setelah cross ada F2L, tahap yang paling banyak makan waktu. Latih dengan scramble tanpa henti.', [('Belajar F2L', pg.app('f2l-learn')), ('Panduan F2L', pg.link('id/panduan/cara-belajar-f2l/'))])}
''' + _alg_faq([('Cross harusnya berapa langkah?', 'Setiap cross bisa diselesaikan dalam 8 langkah atau kurang, dan jalan terpendek untuk cross putih rata-rata sekitar 6 langkah. Kalau punyamu sering 10 langkah atau lebih, latih cara merencanakannya.'),
                ('Apakah cross harus dibuat di bawah?', 'Untuk CFOP, iya. Dengan cross di bawah, kepingan F2L tetap kelihatan, dan kamu tidak perlu membalik rubik setelah cross.'),
                ('Mulai dari warna apa?', 'Kebanyakan orang mulai dari putih, dan itu tidak apa-apa. Beberapa cuber cepat bisa mulai dari warna apa saja, jadi sering dapat cross yang lebih gampang. Ini dipelajari nanti saja.')])


@guide('guides/good-rubiks-cube-time/', 'id/panduan/waktu-rubik-yang-bagus/', 'Berapa waktu rubik yang bagus? Rata-rata waktu tiap level, sampai rekor rubik · cfop.io',
       'Berapa waktu rubik 3x3 yang bagus? Untuk pemula, di bawah 1 menit itu bagus, di bawah 30 detik itu cepat, dan di bawah 20 detik keren banget. Waktu tiap level sampai rekor rubik, dan cara mencapainya.',
       'Berapa waktu rubik yang bagus?', 'Waktu yang umum di tiap level, dan apa yang dipelajari untuk naik level.')
def g_goodtime(pg):
    rows = [('Solve pertama', 'Sering 5 sampai 30 menit', 'Normal banget. Kamu baru pertama kali mengikuti langkah-langkahnya.'),
            ('Metode pemula', '1 sampai 2 menit', 'Kamu bisa solve tanpa melihat panduan.'),
            ('OLL dan PLL 2-look', '40 detik sampai 1 menit', 'Kamu sudah pakai tahap-tahap pertama CFOP.'),
            ('Full PLL, sedikit F2L', '25 sampai 40 detik', 'Lebih cepat dari kebanyakan orang yang kamu kenal.'),
            ('Full CFOP', 'Di bawah 20 detik', 'Keren banget. Banyak cuber menargetkan "sub-20".'),
            ('Kompetitor top', 'Rata-rata di bawah 7 detik', 'Latihan tiap hari selama bertahun-tahun.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Untuk pemula, menyelesaikan rubik <b>di bawah 1 menit</b> itu waktu yang bagus. Di bawah 30 detik itu cepat, dan di bawah 20 detik keren banget. Cuber tercepat di dunia bisa menyelesaikannya di bawah 3 detik, tapi itu butuh latihan bertahun-tahun.</p>

<h2>Waktu di tiap level</h2>
<p>Ini perkiraan waktu yang umum. Setiap orang belajar dengan kecepatannya sendiri.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Level</th><th>Waktu umum</th><th>Artinya</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Arti "sub-20" dan "ao5"</h2>
<p><b>Sub-20</b> artinya "di bawah 20 detik". Cuber memakainya untuk target: sub-1 (menit), sub-30, sub-20, sub-10.</p>
<p><b>ao5</b> artinya "average of 5", rata-rata dari 5. Kamu melakukan 5 solve, buang yang terbaik dan terburuk, lalu rata-ratakan 3 sisanya. Begitulah peringkat di kompetisi dihitung, supaya satu solve yang hoki tidak terlalu berpengaruh. <b>ao12</b> sama saja, dengan 12 solve.</p>

<h2>Cara naik ke level berikutnya</h2>
<p>Jalan dari pemula ke cepat kebanyakan adalah belajar <a href="{L('id/panduan/apa-itu-cfop/')}">CFOP</a> satu tahap demi satu tahap dan latihan tanpa berhenti. Lihat rencana untuk tiap level: <a href="{L('id/panduan/cara-cepat-main-rubik/')}">cara jadi lebih cepat</a>.</p>
{go_box(pg, 'Cek waktumu', 'Timer rubik gratis dengan scramble, ao5 dan ao12. Waktumu tetap tersimpan di perangkatmu.', [('Buka timer', L('id/timer/')), ('Jadi lebih cepat', L('id/panduan/cara-cepat-main-rubik/'))])}
''' + _alg_faq([('Berapa waktu yang bagus untuk pemula?', 'Untuk pemula, di bawah 1 menit adalah target yang bagus. Di bawah 2 menit dengan metode pemula juga sudah keren.'),
                ('Berapa rata-rata waktu menyelesaikan rubik?', 'Kebanyakan orang yang belajar metode pemula butuh 1 sampai 2 menit. Yang belajar CFOP biasanya bisa turun ke bawah 30 detik.'),
                ('Apakah 30 detik itu waktu yang bagus?', 'Iya. Solve 30 detik lebih cepat dari hampir semua orang yang bisa menyelesaikan rubik. Target berikutnya sub-20.')])


INDEX = ('id/panduan/', 'Panduan metode CFOP: notasi rubik, F2L, OLL dan PLL 2-look · cfop.io',
         'Panduan singkat dan simpel metode CFOP untuk rubik 3x3: apa itu CFOP, cara membaca langkah, cara menyelesaikan rubik, F2L, OLL 2-look dan PLL 2-look.',
         'Panduan', 'Panduan singkat metode CFOP, ditulis supaya siapa pun bisa mengikutinya. Tiap panduan diakhiri tombol yang langsung membawa kamu ke latihan.',
         'Ada pertanyaan cepat? Lihat <a href="{faq}">FAQ</a>.')

FAQ_PAGE = ('id/faq/', 'FAQ tentang metode CFOP dan rubik 3x3: rumus, OLL dan PLL 2-look, waktu, dan lainnya · cfop.io',
            'Jawaban singkat tentang metode CFOP: artinya apa, berapa rumusnya, OLL dan PLL 2-look, apa yang dipelajari duluan, dan cara kerja cfop.io.',
            'Pertanyaan yang sering diajukan', 'Jawaban singkat tentang CFOP dan situs ini. Untuk bantuan langkah demi langkah, lihat <a href="{guides}">panduan</a>.',
            ('Siap latihan?', 'Pilih satu tahap dan mulai. Tidak perlu akun.'))


def faq_items(pg):
    L = pg.link
    return [
        ('Apa arti CFOP?',
         f'<p>Cross, F2L (First Two Layers, dua layer pertama), OLL (Orient the Last Layer) dan PLL (Permute the Last Layer). Itu empat tahap metodenya, berurutan. <a href="{L("id/panduan/apa-itu-cfop/")}">Selengkapnya tentang CFOP</a>.</p>'),
        ('Apakah CFOP cocok untuk pemula?',
         f'<p>Ya, asalkan kamu sudah bisa menyelesaikan rubik dengan metode pemula. Mulai dengan membuat cross di bawah, pelajari 4 insert dasar F2L, lalu <a href="{L("id/panduan/oll-2-look/")}">OLL 2-look</a> dan <a href="{L("id/panduan/pll-2-look/")}">PLL 2-look</a>. Cuma 16 rumus untuk mulai.</p>'),
        ('Berapa jumlah rumus CFOP?',
         '<p>CFOP lengkap punya 57 case OLL dan 21 case PLL, jadi 78 rumus untuk last layer. F2L punya 41 case, tapi kebanyakan orang menyelesaikannya dengan memahami, bukan menghafal. Versi singkatnya, OLL dan PLL 2-look, cuma 16 rumus.</p>'),
        ('Apa itu OLL 2-look?',
         f'<p>Cara mengerjakan OLL dalam dua tahap, bukan satu: membuat cross kuning dulu (3 rumus), lalu buat corner jadi kuning (7 rumus). <a href="{L("id/panduan/oll-2-look/")}">Lihat 10 rumusnya dengan gambar</a>.</p>'),
        ('Apa itu PLL 2-look?',
         f'<p>PLL dalam dua tahap: corner dulu (T perm atau Y perm), lalu edge (Ua, Ub, H atau Z perm). Total 6 rumus. <a href="{L("id/panduan/pll-2-look/")}">Lihat panduannya</a>.</p>'),
        ('Mana yang dipelajari duluan, full OLL atau full PLL?',
         '<p>Kebanyakan orang belajar full PLL dulu. Cuma 21 case, muncul di setiap solve, dan rumusnya gampang dikenali. Setelah itu, pelajari full OLL sedikit-sedikit.</p>'),
        ('Apa bedanya OLL dan PLL?',
         '<p>OLL membuat seluruh sisi atas jadi satu warna (kuning). Setelah itu, PLL memindahkan kepingan kuning itu ke tempat yang benar, supaya sisi-sisi samping cocok dan rubik selesai.</p>'),
        ('Berapa lama belajar CFOP?',
         '<p>Tergantung seberapa sering kamu latihan. Banyak orang bisa OLL dan PLL 2-look dalam satu atau dua minggu dengan latihan singkat tiap hari. Full OLL dan PLL biasanya butuh beberapa bulan. Belajar 2 atau 3 case baru tiap hari sambil mengulang yang lama lebih efektif daripada menghafal semuanya sekaligus.</p>'),
        ('Berapa waktu yang bagus pakai CFOP?',
         '<p>Sub-1 menit adalah target pertama yang bagus. Dengan last layer 4-look dan F2L yang rapi, banyak orang sampai sub-30 detik. Cuber terbaik dunia punya rata-rata sekitar 4 atau 5 detik.</p>'),
        ('Apakah aku butuh speedcube?',
         f'<p>Tidak wajib, tapi sangat membantu. Speedcube magnetik yang murah berputar jauh lebih lancar daripada rubik lama dari toko mainan, jadi rumus lebih gampang dilakukan. Lihat <a href="{L("resources/")}">tempat membelinya</a> (dalam bahasa Inggris).</p>'),
        ('Bisakah aku belajar rumus cuma dengan menonton video?',
         f'<p>Video bagus untuk mempelajari satu rumus, tapi cuma menonton jarang membuatnya melekat di ingatan. Kamu juga perlu mengingatnya tanpa melihat dan mengulanginya selama beberapa hari. <a href="{L("learn-algorithms/")}">Kenapa video saja tidak cukup</a> (dalam bahasa Inggris).</p>'),
        ('Timer apa yang sebaiknya aku pakai?',
         f'<p>csTimer adalah timer gratis yang dipakai kebanyakan cuber di komputer. cfop.io juga punya timer di setiap tahap. Timer lain dan situs bagus lainnya ada di <a href="{L("resources/")}">halaman sumber</a> kami (dalam bahasa Inggris).</p>'),
        ('Apa arti R, U dan R\'?',
         f'<p>Itu langkah putaran. R memutar sisi kanan dan U sisi atas. \' (aksen) artinya putar ke arah sebaliknya, dan 2 artinya putar dua kali. <a href="{L("id/panduan/notasi-rubik/")}">Panduan notasi lengkap</a>.</p>'),
        ('Bagaimana cara menyelesaikan rubik untuk pertama kali?',
         f'<p>Pakai metode pemula: selesaikan layer per layer, mulai dari cross putih. Baca <a href="{L("id/panduan/cara-menyelesaikan-rubik/")}">cara menyelesaikan rubik</a> dalam 8 langkah, atau coba <a href="{pg.app("beginner")}">solve terpandu</a> pakai rubik kamu sendiri dan rubik 3D yang menunjukkan tiap langkah.</p>'),
        ('Di mana semua rumus OLL, PLL dan F2L?',
         f'<p>Tiap case ada di halamannya sendiri dengan gambar: <a href="{L("id/rumus-oll/")}">57 rumus OLL</a>, <a href="{L("id/rumus-pll/")}">21 rumus PLL</a> dan <a href="{L("id/rumus-f2l/")}">41 rumus F2L</a>. Tiap rumus sudah dicek pakai simulator.</p>'),
        ('Apa itu F2L?',
         f'<p>F2L artinya First Two Layers, dua layer pertama. Ini tahap kedua CFOP. Kamu menggabungkan satu corner dan satu edge di atas lalu memasukkan pair itu ke slot-nya, empat kali. <a href="{L("id/panduan/cara-belajar-f2l/")}">Cara belajar F2L</a>.</p>'),
        ('Apa arti "perm" di PLL?',
         '<p>"Perm" berasal dari permutation, artinya menukar posisi kepingan. Tiap case PLL punya nama dan rumus, seperti T perm atau Ua perm. Namanya berupa huruf yang kurang lebih mirip dengan cara kepingan bergerak.</p>'),
        ('Apa urutan terbaik untuk belajar CFOP?',
         '<p>Metode pemula, lalu cross di bawah, lalu F2L dengan membuat pair, lalu OLL dan PLL 2-look, lalu full PLL dan terakhir full OLL. Setelah itu, latih look-ahead dan fingertrick (gerakan pakai jari).</p>'),
        ('Apa setelah CFOP?',
         '<p>Banyak cuber cepat menambah COLL atau ZBLL, yang menyelesaikan bagian last layer lebih banyak sekaligus. Set-nya besar, jadi pelajari hanya setelah kamu hafal full OLL dan PLL.</p>'),
        ('Apakah cfop.io gratis? Perlu akun?',
         '<p>Ya, gratis dan tanpa akun atau pendaftaran. Progres kamu disimpan di browser, di perangkat yang kamu pakai.</p>'),
        ('Bagaimana cfop.io membantuku belajar?',
         f'<p>Cross kamu kerjakan sendiri. cfop.io melatih tiga tahap berikutnya: F2L, OLL dan PLL. <b>Belajar</b> mengajarkan beberapa case baru tiap hari dan mengulang yang lama sebelum kamu lupa (namanya spaced repetition). <b>Tanpa batas</b> memberi scramble tanpa henti dari case yang kamu pilih. <b>Timer</b> mencatat waktumu dan menunjukkan solusinya setelah tiap solve. <a href="{pg.app("oll")}">Coba sekarang</a>.</p>'),
        ('Bisa pakai cfop.io di HP atau tablet?',
         '<p>Bisa. Ketuk layar sebagai ganti keyboard. Di komputer, tombol Space menjalankan aksi utama dan Esc untuk kembali.</p>'),
        ('Di mana progresku disimpan?',
         f'<p>Di browser kamu, di perangkat ini. Kalau kamu menghapus data browser, progresnya hilang. Lihat <a href="{L("privacy.html")}">kebijakan privasi</a> (dalam bahasa Inggris).</p>'),
    ]


# ---------- cara menyelesaikan rubik (metode pemula) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in Indonesian.
BEG_PARTS_ID = [
    ('Daisy', 'Pegang rubik dengan kuning di atas. Naikkan keempat edge putih ke atas, mengelilingi center kuning, dengan putih menghadap atas. Bentuknya seperti bunga.', [
        ('Di layer tengah', 'Putar sisi yang akan membawa edge itu langsung ke atas, dengan putih menghadap atas. Kalau di posisi itu sudah ada kelopak, putar sisi atas dulu supaya ada tempat.'),
        ('Di bawah, putih menghadap bawah', 'Putar sisi atas supaya tempat tepat di atasnya kosong. Lalu putar sisi itu dua kali.'),
        ('Di bawah, putih menghadap samping', 'Putar sisi itu sekali untuk menaikkan edge ke layer tengah. Naikkan seperti edge di layer tengah. Lalu kembalikan sisi pertama tadi.'),
        ('Di atas, putih menghadap samping', 'Putar sisi itu sekali untuk menurunkan edge ke layer tengah. Putar sisi atas supaya ada tempat, lalu naikkan edge-nya.')]),
    ('Cross putih', 'Turunkan tiap kelopak putih, satu per satu, untuk membuat cross putih di bawah.', [
        ('Tiap kelopak', 'Pilih satu kelopak. Putar sisi atas sampai warna lainnya cocok dengan center di bawahnya. Lalu putar sisi itu dua kali dan kelopaknya turun. Lakukan untuk keempatnya.')]),
    ('Corner putih', "Masukkan keempat corner putih. Satu pola pendek, R U R' U', mengerjakan hampir semuanya. Kamu cuma mengulanginya.", [
        ('Corner di layer atas', 'Dua warna lainnya menunjukkan ke mana corner itu pergi: di antara dua center dengan warna yang sama. Putar sisi atas sampai corner berada tepat di atas tempat itu. Lalu putar seluruh rubik supaya tempat itu ada di depan-kanan. Ulangi sampai masuk: 1, 3 atau 5 kali.'),
        ('Sudah di tempatnya tapi terpelintir', 'Taruh corner di depan-kanan dan ulangi 4 langkah yang sama sampai putihnya di bawah. Itu 2 atau 4 kali.'),
        ('Di bawah tapi salah tempat', 'Taruh corner itu di depan-kanan dan lakukan 4 langkah itu sekali. Corner-nya naik. Sekarang dia jadi corner di atas.')]),
    ('Layer tengah', 'Masukkan keempat edge layer tengah. Cari edge di atas yang tidak ada kuningnya, sejajarkan, lalu kirim ke kiri atau ke kanan.', [
        ('Ke kanan', 'Warna atasnya cocok dengan sisi kanan. Lakukan 8 langkah ini.'),
        ('Ke kiri', 'Warna atasnya cocok dengan sisi kiri. 8 langkah ini adalah cerminan dari yang ke kanan.'),
        ('Semua edge di atas ada kuningnya', 'Ada edge layer tengah yang tersangkut di tempat yang salah atau terbalik. Taruh di depan-kanan dan lakukan langkah "ke kanan". Edge-nya naik. Lalu lihat lagi.')]),
    ('Cross kuning', 'Sekarang sisi atas. Lupakan corner dulu dan lihat edge kuning. Mereka membentuk titik, L, garis atau cross.', [
        ('Titik', 'Pegang rubik dengan posisi apa saja dan lakukan 6 langkah ini sekali. Lalu lihat lagi.'),
        ('Bentuk L', 'Putar sisi atas supaya L menunjuk ke belakang dan kiri, seperti di gambar. Lalu lakukan 6 langkah ini.'),
        ('Garis', 'Putar sisi atas supaya garisnya dari kiri ke kanan, seperti di gambar. Lalu lakukan 6 langkah ini.')]),
    ('Sisi kuning', 'Buat seluruh sisi atas jadi kuning. Satu pola dengan 7 langkah sudah cukup. Cara memegang rubik tergantung berapa corner yang kuningnya menghadap atas.', [
        ('Tidak ada corner kuning menghadap atas', 'Putar sisi atas sampai kuning dari corner depan-kiri ada di sisi kirinya, seperti di gambar. Lakukan 7 langkah ini dan lihat lagi.'),
        ('Satu corner kuning menghadap atas', 'Putar sisi atas sampai corner itu ada di depan-kiri, seperti di gambar. Lakukan 7 langkah ini. Mungkin perlu dua kali.'),
        ('Dua corner kuning menghadap atas', 'Putar sisi atas sampai kuning dari corner depan-kiri menghadap kamu, seperti di gambar. Lakukan 7 langkah ini dan lihat lagi.')]),
    ('Corner kuning', 'Pindahkan corner atas ke tempat yang benar. Cari dua corner yang sama di satu sisi.', [
        ('Ada satu sisi dengan pasangan yang sama', 'Putar seluruh rubik supaya pasangan itu di belakang. Lakukan 9 langkah ini. Lalu putar sisi atas sampai corner cocok dengan sisi-sisinya.'),
        ('Tidak ada pasangan yang sama', 'Lakukan 9 langkah ini sekali, dari sisi mana saja. Setelah itu kamu akan lihat pasangan yang sama.')]),
    ('Edge kuning', 'Tahap terakhir! Tukar-tukar edge atas sampai semua sisi jadi.', [
        ('Ada satu sisi yang sudah jadi', 'Putar seluruh rubik supaya sisi yang jadi ada di belakang. Lakukan 9 langkah ini. Kalau belum selesai, lakukan sekali lagi.'),
        ('Tidak ada sisi yang jadi', 'Lakukan 9 langkah ini sekali, dari sisi mana saja. Setelah itu kamu punya satu sisi yang jadi.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_ID] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_id():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(cs, ecs)]) for (t, intro, cs), (_, _, ecs) in zip(BEG_PARTS_ID, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'id/panduan/cara-menyelesaikan-rubik/', 'Cara menyelesaikan rubik 3x3 untuk pemula: 8 langkah mudah dengan gambar · cfop.io',
       'Cara menyelesaikan rubik 3x3 dengan metode pemula: 8 langkah simpel dengan gambar, dari daisy sampai edge kuning terakhir. Tanpa daftar rumus panjang untuk dihafal. Anak-anak juga bisa mengikutinya.',
       'Cara menyelesaikan rubik', 'Metode pemula dalam 8 langkah dengan gambar. Mulai dari sini kalau kamu belum pernah menyelesaikan rubik.')
def g_beginner(pg):
    o = f'''
<p class="lede">Cara paling gampang menyelesaikan rubik adalah metode pemula. Kamu menyusun rubik layer per layer, seperti membangun rumah dari fondasinya: cross putih dulu, lalu corner putih, lalu layer tengah, dan terakhir sisi kuning. Cuma 8 langkah dan beberapa kelompok gerakan pendek.</p>
<p>Kebanyakan orang berhasil menyelesaikannya pertama kali dalam waktu kurang dari satu jam. Pegang rubik dengan <b>kuning di atas</b> dan <b>putih di bawah</b> sepanjang waktu. Belum tahu huruf seperti {a("R")} dan {a("U'")}? Baca dulu <a href="{pg.link('id/panduan/notasi-rubik/')}">cara membaca langkah rubik</a>. Cuma dua menit.</p>
{go_box(pg, 'Mau dibantu pakai rubik kamu sendiri?', 'Solve terpandu cfop.io menanyakan apa yang kamu lihat, menunjukkan gambar 3D, dan cuma memberi langkah yang kamu butuhkan. Progres kamu tersimpan.', [('Coba solve terpandu', pg.app('beginner'))])}
<h2>8 langkahnya</h2>
<ol>''' + ''.join(f'<li><a href="#step-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_ID)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_id()):
        o += f'<h2 id="step-{i+1}">Langkah {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Sudah selesai?</b> Selamat! Sekarang kamu siap jadi lebih cepat. Metode yang dipakai hampir semua cuber cepat namanya CFOP. Baca <a href="{pg.link('id/panduan/apa-itu-cfop/')}">apa itu CFOP</a> untuk lihat langkah berikutnya.</p></div>
<h2>{COMMON_Q}</h2>
<h3>Berapa lama belajarnya?</h3><p>Kebanyakan orang menyelesaikan solve pertama dalam 30 sampai 60 menit dengan panduan. Setelah seminggu latihan, banyak yang sudah bisa tanpa lihat panduan, dalam 2 atau 3 menit.</p>
<h3>Apakah aku harus menghafal banyak langkah?</h3><p>Tidak. Metode pemula cuma pakai sekitar 6 pola pendek, dan kamu akan hafal sambil jalan. Sisanya cuma memutar rubik supaya sisi yang benar ada di depan.</p>
<h3>Bagaimana kalau aku salah di tengah jalan?</h3><p>Kembali ke langkah pertama yang belum selesai dan lanjutkan dari situ. Hasil kerjamu tidak ada yang hilang untuk selamanya.</p>
'''
    return o


g_beginner.howto = ('Cara menyelesaikan rubik dengan metode pemula', 'Rubik\'s Cube 3x3', 'step', steps_id)


# ---------- algorithms (semua case) ----------
def _alg_faq(items):
    return f'<h2>{COMMON_Q}</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'id/rumus-oll/', 'Rumus OLL rubik 3x3: 57 case dengan gambar + trainer OLL gratis · cfop.io',
       '57 rumus OLL rubik 3x3, tiap case dengan gambar, dikelompokkan menurut bentuk. Tiap rumus sudah dicek pakai simulator. Plus trainer gratis.',
       'Rumus OLL', '57 case dengan gambar, dikelompokkan menurut bentuk.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'Cross kuning sudah jadi (OCLL)', 'Corners done': 'Semua corner sudah menghadap atas', 'T': 'Bentuk T', 'P': 'Bentuk P',
             'C': 'Bentuk C', 'W': 'Bentuk W', 'Square': 'Kotak (Square)', 'Lightning': 'Petir (Lightning)', 'Fish': 'Ikan (Fish)', 'Knight move': 'Langkah kuda (Knight move)',
             'Awkward': 'Bentuk aneh (Awkward)', 'L': 'Bentuk L', 'I': 'Bentuk I (garis)', 'Dot': 'Titik (tanpa edge kuning)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'Ini 7 case dari tahap 2 <a href="{0}">OLL 2-look</a>. Pelajari ini dulu.',
             'Corners done': 'Tinggal edge yang perlu dibalik.',
             'Dot': 'Belum ada edge kuning di atas. Biasanya rumusnya paling panjang, jadi kebanyakan orang mempelajarinya paling akhir.'}
    body = f'''
<p class="lede">OLL (Orient the Last Layer) adalah tahap ketiga CFOP. OLL membuat seluruh sisi atas jadi kuning dengan satu rumus. Ada 57 case OLL, dan halaman ini punya satu rumus untuk masing-masing.</p>
<p>Baru mulai OLL? Jangan mulai dari sini. Pelajari dulu <a href="{pg.link('id/panduan/oll-2-look/')}">OLL 2-look</a>: cuma butuh 10 rumus dan bisa menangani case apa pun dalam dua tahap.</p>
<div class="note"><p><b>Cara membaca gambarnya.</b> Kamu melihat sisi atas dari atas, dengan kuning di atas. Kotak kuning adalah stiker kuning. Garis kecil di sekelilingnya adalah stiker kuning di sisi samping layer atas. Putar sisi atas sampai rubik kamu mirip dengan gambar, lalu lakukan rumusnya. Belum tahu arti hurufnya? Lihat <a href="{pg.link('id/panduan/notasi-rubik/')}">cara membaca langkah rubik</a>.</p></div>
<p>Kelompoknya dinamai sesuai bentuk yang dibuat stiker kuning di atas. Langsung ke: ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('id/panduan/oll-2-look/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', '', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'Latih OLL, jangan cuma dibaca', 'Mode Belajar mengajarkan beberapa case tiap hari dan mengulang tiap case sebelum kamu lupa. Tanpa batas memberi scramble tanpa henti dari case yang kamu pilih.', [('Belajar OLL', pg.app('learn')), ('Scramble tanpa henti', pg.app('unl'))])
    body += _alg_faq([('Berapa jumlah rumus OLL?', 'Ada 57 case OLL, jadi 57 rumus. Kalau sisi atas langsung kuning semua, namanya OLL skip dan kamu tidak butuh rumus.'),
                      ('Apakah aku harus belajar 57-nya?', 'Tidak. OLL 2-look bisa menangani semua case dengan cuma 10 rumus. Banyak orang memakainya sampai sekitar sub-20 detik, lalu mempelajari full OLL sedikit-sedikit.'),
                      ('OLL mana yang dipelajari duluan?', 'Mulai dari 7 case yang cross kuningnya sudah jadi, karena kamu juga memakainya di OLL 2-look. Lalu pelajari case pendek seperti OLL 45 (T) dan OLL 44 (P), yang cuma 6 langkah.')])
    body += go_box(pg, 'Latih 57-nya', 'Pilih case apa saja di koleksi dan latih dengan scramble beneran. Gratis, tanpa akun.', [('Buka trainer OLL', pg.app('oll')), ('Koleksi', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'id/rumus-pll/', 'Rumus PLL rubik 3x3: 21 case dengan gambar + trainer PLL gratis · cfop.io',
       '21 rumus PLL rubik 3x3, dari A perm sampai Z perm, dengan gambar dan cara simpel mengenali tiap case. Sudah dicek pakai simulator.',
       'Rumus PLL', '21 case dengan gambar, dikelompokkan menurut tampilannya.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Cuma edge', 'Corners only': 'Cuma corner', 'Adjacent swap': 'Dua corner bersebelahan bertukar',
             'Diagonal swap': 'Dua corner berseberangan (diagonal) bertukar', 'G perms': 'G perms'}
    notes = {'Edges only': 'Corner sudah di tempatnya: ada headlights (dua stiker corner yang sama) di semua sisi. Cuma edge yang bergerak.',
             'Corners only': 'Edge sudah di tempatnya. Cuma corner yang bergerak.',
             'Adjacent swap': 'Headlights cuma di satu sisi. Dua corner bertukar tempat, dan beberapa edge juga.',
             'Diagonal swap': 'Tidak ada headlights di sisi mana pun. Dua corner yang berseberangan bertukar tempat, dan beberapa edge juga.',
             'G perms': 'Corner dan edge berputar keliling. Ini yang paling susah dikenali, jadi kebanyakan orang mempelajarinya paling akhir.'}
    body = f'''
<p class="lede">PLL (Permute the Last Layer) adalah tahap terakhir CFOP. Sisi atas sudah kuning, dan PLL memindahkan kepingan atas ke tempat yang benar sampai rubik selesai. Ada 21 case PLL, masing-masing dinamai dengan huruf, seperti T perm atau Ua perm.</p>
<p>Baru mulai PLL? Mulai dari <a href="{pg.link('id/panduan/pll-2-look/')}">PLL 2-look</a>, yang bisa menangani semua case dengan cuma 6 rumus. Kebanyakan orang belajar full PLL sebelum full OLL: case-nya lebih sedikit dan muncul di setiap solve.</p>
<div class="note"><p><b>Cara membaca gambarnya.</b> Kamu melihat sisi atas dari atas. Garis berwarna di sekelilingnya adalah stiker samping layer atas. Putar sisi atas sampai rubik kamu mirip dengan gambar, lalu lakukan rumusnya. Di akhir, mungkin kamu perlu memutar sisi atas sekali lagi.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], '', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'Latih PLL, jangan cuma dibaca', 'Mode Belajar mengajarkan beberapa PLL tiap hari. Tanpa batas memberi scramble tanpa henti dari yang kamu pilih.', [('Belajar PLL', pg.app('pll-learn')), ('Scramble tanpa henti', pg.app('pll-unl'))])
    body += _alg_faq([('Berapa jumlah rumus PLL?', 'Ada 21 case PLL, masing-masing punya rumus sendiri. Kadang setelah OLL rubik sudah selesai dan kamu cuma perlu memutar sisi atas. Itu namanya PLL skip.'),
                      ('PLL mana yang dipelajari duluan?', 'Pertama 6 PLL dari PLL 2-look: T, Y, Ua, Ub, H dan Z. Lalu tambah yang pendek dan sering muncul seperti Aa, Ab, Ja dan Jb. G perm belakangan.'),
                      ('Berapa lama belajar full PLL?', 'Kalau kamu belajar 2 atau 3 case baru tiap hari dan mengulang yang lama, kebanyakan orang sudah hafal 21-nya dalam beberapa minggu.')])
    body += go_box(pg, 'Latih 21-nya', 'Latih PLL apa saja dengan scramble beneran atau catat waktu solve kamu. Gratis, tanpa akun.', [('Buka trainer PLL', pg.app('pll')), ('Koleksi', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'id/rumus-f2l/', 'Rumus F2L rubik 3x3: 41 case dengan gambar + trainer F2L gratis · cfop.io',
       '41 rumus F2L rubik 3x3, tiap case dengan gambar 3D dan alternatif tanpa memutar rubik. Plus cara belajar F2L dengan memahami.',
       'Rumus F2L', '41 case dengan gambar, dikelompokkan menurut posisi kepingannya.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Insert dasar', 'Both on top, white to the side': 'Dua-duanya di atas, putih menghadap samping',
             'Both on top, white facing up': 'Dua-duanya di atas, putih menghadap atas', 'Corner in place, edge in U face': 'Corner di slot, edge di atas',
             'Edge in place, corner in U face': 'Edge di slot, corner di atas', 'Edge and corner in place': 'Dua-duanya di slot'}
    notes = {'Basic inserts': 'Pair-nya sudah jadi, atau hampir jadi. Hampir semua case lain ujung-ujungnya jadi salah satu dari ini, jadi pelajari ini dulu.',
             'Edge and corner in place': 'Kedua kepingan sudah di slot, tapi posisinya salah. Ini yang paling layak untuk dihafal.'}
    body = f'''
<p class="lede">F2L (First Two Layers, dua layer pertama) adalah tahap kedua CFOP, langsung setelah cross. Kamu menggabungkan satu corner dengan edge-nya lalu memasukkan pair itu ke slot-nya, empat kali. Ada 41 case F2L, dan halaman ini punya satu rumus untuk masing-masing.</p>
<p>Kamu tidak perlu menghafal 41-nya. Kebanyakan cuber menyelesaikan F2L dengan memahami cara kepingan bergerak, dan cuma mencari rumus untuk case yang terasa lambat. <a href="{pg.link('id/panduan/cara-belajar-f2l/')}">Cara belajar F2L</a> menjelaskan caranya.</p>
<div class="note"><p><b>Cara membaca gambarnya.</b> Tiap case ada di slot depan-kanan, dengan cross di bawah. Lihat sisi atas dan corner depan-kanan rubik kamu. Kalau rumus diawali {a("y")} atau {a("y'")}, putar seluruh rubik dulu. Baris "Atau" adalah cara lain, sering tanpa memutar rubik.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], esc(F2L_T.get(c['desc'], '')), c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='Atau',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'Latih F2L, jangan cuma dibaca', 'cfop.io menunjukkan satu case di slot mana saja dan kamu yang menyelesaikannya. Scramble tanpa henti dan beberapa case baru tiap hari.', [('Belajar F2L', pg.app('f2l-learn')), ('Scramble tanpa henti', pg.app('f2l-unl'))])
    body += _alg_faq([('Berapa jumlah case F2L?', 'Ada 41 case F2L untuk satu slot. Case yang sama muncul di keempat slot, cuma dari sisi yang berbeda.'),
                      ('Apakah aku harus menghafal rumus F2L?', 'Di awal, tidak. Kebanyakan orang belajar F2L dengan memahami cara menggabungkan corner dan edge, yang disebut intuitive F2L. Pelajari rumus cuma untuk case yang terasa lambat, misalnya kalau kedua kepingan tersangkut di slot.'),
                      ('Kenapa F2L-ku lambat?', 'Biasanya karena sering berhenti, bukan karena putarannya. Latihan dengan putaran lebih pelan, dan cari pair berikutnya sambil masih menyelesaikan yang sekarang. Ini namanya look-ahead.')])
    body += go_box(pg, 'Latih 41-nya', 'Tiap case bisa dipakai di keempat slot. Gratis, tanpa akun.', [('Buka trainer F2L', pg.app('f2l')), ('Koleksi', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'id/panduan/cara-menyelesaikan-rubik/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]

LANG = 'id'
CRUMB = 'Panduan'
INDEX_NAME = 'Panduan cfop.io'
LLMS = ('Dalam bahasa Indonesia', 'cfop.io dalam bahasa Indonesia: trainer yang sama, dalam bahasa Indonesia', 'FAQ')

TIMER = dict(
    path='id/timer/', title='Timer rubik gratis: dengan scramble, ao5 dan ao12 · cfop.io',
    desc='Timer rubik 3x3 yang gratis dan simpel. Tahan spasi (atau timer di HP), lepas untuk mulai, dan dapat scramble baru di setiap solve. Mencatat waktu terbaik, ao5 dan ao12.',
    h1='Timer rubik', crumb=('Panduan', 'id/panduan/'),
    js=dict(startHint='Tahan spasi, lepas untuk mulai', touchHint='Tahan timer, lepas untuk mulai', stopHint='Tekan tombol apa saja atau ketuk untuk berhenti',
            inspHint='Inspeksi. Tahan, lalu lepas untuk mulai', clear='Hapus waktu', sure='Ketuk lagi untuk menghapus'),
    scr='Scramble', new='Scramble baru', best='Terbaik', ao5='ao5', ao12='ao12', n='Solve', p2='+2', dnf='DNF', dl='Hapus',
    insp='Inspeksi 15 detik', saved='Cuma tersimpan di perangkat ini.',
    text='''<h2>Cara pakai timer</h2>
<ol><li>Acak rubik kamu dengan langkah di atas, putih di atas dan hijau di depan.</li>
<li>Tahan tombol spasi (di HP, tahan timer-nya). Kalau waktunya jadi hijau, kamu siap.</li>
<li>Lepas untuk mulai. Selesaikan rubiknya. Tekan tombol apa saja, atau ketuk, untuk berhenti.</li></ol>
<p>Waktumu tetap di perangkat ini. Tidak ada yang dikirim ke mana pun, dan tidak perlu akun.</p>
<h2>Apa arti ao5 dan ao12?</h2>
<p><b>ao5</b> adalah rata-rata 5 solve terakhir kamu, setelah yang terbaik dan terburuk dibuang. <b>ao12</b> sama saja, untuk 12 solve. Kompetisi pakai rata-rata supaya satu solve yang hoki tidak terlalu berpengaruh. Lihat <a href="{good}">berapa waktu rubik yang bagus</a>.</p>
<h2>Apa itu inspeksi?</h2>
<p>Di kompetisi, kamu dapat 15 detik untuk mengamati rubik sebelum mulai. Kalau mulai lewat dari 15 detik, waktumu ditambah 2 detik (+2), dan lewat dari 17 detik solve-nya tidak dihitung (DNF). Nyalakan inspeksi di atas untuk latihan seperti di kompetisi, dan pakai waktunya untuk <a href="{cross}">merencanakan cross</a>.</p>
<h2>Tentang scramble</h2>
<p>Setiap scramble terdiri dari 20 langkah acak. Kompetisi pakai scramble buatan komputer yang memilih posisi acak, tapi untuk latihan, 20 langkah acak sudah mengacak rubik sama baiknya.</p>''',
    go=('Lambat di satu tahap?', 'Timer memberi tahu seberapa cepat kamu. Latihan yang membuatmu lebih cepat. Latih F2L, OLL dan PLL dengan scramble tanpa henti, gratis.', 'Latih F2L', 'Cara jadi lebih cepat'),
    good='id/panduan/waktu-rubik-yang-bagus/', cross='id/panduan/cara-merencanakan-cross/', faster='id/panduan/cara-cepat-main-rubik/')
TOOLS = ('Alat', 'Timer rubik', 'Timer gratis dengan scramble, ao5 dan ao12.')
