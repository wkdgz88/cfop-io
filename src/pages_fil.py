"""Filipino (Taglish) versions of the guides and FAQ (built by build_pages.py into fil/).

Written the way Filipino cubers talk on YouTube and Facebook: Tagalog sentences,
English cube words (corner, edge, slot, pair, scramble, alg). Friendly "ka/mo".
Algs, case names (Sune, T perm...) and notation stay exactly as in English.
Each guide names the English page it translates, for the hreflang tags.
"""
import build_pages as B
from build_pages import a, case_card, go_box, oll_svg, pll_svg, f2l_svg, esc, OLL, PLL, PLLC, F2L, LINE, ELL, DOT, P_LINE, P_ELL, P_DOT

GUIDES = []
COMMON_Q = 'Mga karaniwang tanong'


def guide(en, path, title, desc, h1, blurb):
    def deco(fn):
        GUIDES.append((en, path, title, desc, h1, blurb, fn))
        return fn
    return deco


@guide('guides/what-is-cfop/', 'fil/guides/ano-ang-cfop/', 'Ano ang CFOP? CFOP tutorial Tagalog: paano mag-solve ng Rubik\'s Cube nang mabilis · cfop.io',
       'Ang CFOP ang pinakasikat na paraan para mabilis na ma-solve ang Rubik\'s Cube. CFOP tutorial Tagalog: ang apat na step (Cross, F2L, OLL at PLL) na madaling intindihin, ilang algorithm ang kailangan mo, ano ang unang aaralin, at libreng practice sa bawat step.',
       'Ano ang CFOP?', 'Ang apat na step na madaling intindihin, ilang algorithm talaga ang kailangan mo, at saan magsisimula.')
def g_what(pg):
    sune, tperm = OLL[27], PLLC['T']
    return f"""
<p class="lede">Ang CFOP ang pinakasikat na paraan para mabilis na ma-solve ang Rubik's Cube. Sa apat na step nito binubuo ang cube: <b>Cross, F2L, OLL at PLL</b>. Ang pangalan ay galing lang sa unang letra ng bawat step.</p>
<p>Ito ang gamit ng karamihan sa pinakamabibilis na cuber sa mundo. Ito rin ang natural na susunod na step kapag kaya mo nang buuin ang cube gamit ang beginner method. Hindi mo pa kaya? Basahin ang <a href="{pg.link('fil/guides/paano-buuin-ang-rubiks-cube/')}">paano buuin ang Rubik's Cube</a>, o subukan ang <a href="{pg.app('beginner')}">guided solve</a> gamit ang sarili mong cube.</p>

<h2>Ang apat na step, sa isang tingin</h2>
<ol>
<li><b>Cross.</b> Gumawa ng white cross sa ilalim, at dapat tugma ang bawat edge sa center sa gilid nito. Walang algorithm dito: ikaw ang mag-iisip.</li>
<li><b>F2L (First Two Layers, ang unang dalawang layer).</b> Pagsamahin ang isang corner at ang edge nito sa itaas, tapos ipasok ang pair sa slot nito. Apat na pair, at tapos na ang dalawang layer sa ilalim.</li>
<li><b>OLL (Orient the Last Layer).</b> Gawing dilaw ang buong mukha sa itaas. Puwedeng magulo pa ang mga gilid.</li>
<li><b>PLL (Permute the Last Layer).</b> Ilipat ang mga piraso sa itaas sa tamang puwesto. Tapos, solved na!</li>
</ol>
<div class="note"><p>Hawak ng mga cuber ang cube na nasa <b>ilalim</b> ang white cross at nasa <b>itaas</b> ang dilaw. Ganito ang hawak sa lahat ng guide sa site na ito.</p></div>

<h2>Step 1: Cross</h2>
<p><b>Goal:</b> ang apat na white edge sa ilalim, at tugma ang bawat isa sa center sa gilid nito.</p>
<p><b>Bakit diretso sa ilalim?</b> Sa beginner method, gagawa ka muna ng daisy sa itaas, tapos ibababa mo ang bawat petal. Sa CFOP, lalaktawan mo ang daisy at gagawin mo agad ang cross sa ilalim. Mas kaunti ang moves, at kita mo pa ang itaas habang hinahanap mo ang mga F2L piece mo.</p>
<p><b>Paano gumaling:</b></p>
<ul>
<li>Hanapin muna ang apat na white edge bago ka mag-ikot ng kahit ano. Sa competition, may 15 segundo ka para tumingin muna.</li>
<li>Sabay mong i-solve ang dalawang edge kapag magkatabi na sila.</li>
<li>Ang magandang cross ay 8 moves o mas kaunti. Kung 15 ang sa iyo, bagalan mo at magplano.</li>
<li>Mahirap sa umpisa kasi hindi mo kita ang ilalim. Mawawala rin iyan pagkalipas ng ilang araw.</li>
</ul>

<h2>Step 2: F2L (ang unang dalawang layer)</h2>
<div class="cases one">{case_card(f2l_svg(F2L[1]['d'], 'Basic F2L insert'), 'Isang pair na handa na', 'Magkasama na ang corner at edge sa itaas. Ipasok sa slot:', F2L[1]['alg'], iso=True)}</div>
<p><b>Goal:</b> i-solve nang sabay ang dalawang layer sa ilalim, isang corner at isang edge sa bawat pagkakataon.</p>
<p><b>Bakit mas mabilis:</b> sa beginner method, apat na corner muna, tapos apat na edge: walong trabaho. Sa F2L, pinagsasama mo muna ang bawat corner at edge nito, kaya apat na trabaho lang at mas kaunti ang moves.</p>
<p><b>Paano aralin:</b> magsimula sa 4 na basic insert, tapos matutong bumuo ng pair sa pag-intindi, hindi sa pagme-memorize. Ganito ang F2L ng halos lahat ng cuber; tinatawag itong intuitive F2L. Nandito ang lahat sa <a href="{pg.link('fil/guides/paano-matuto-ng-f2l/')}">paano matuto ng F2L</a>, at nandiyan din ang <a href="{pg.link('fil/f2l-algorithms/')}">41 na F2L case</a> kapag kailangan mo.</p>
<p><b>Subukan ngayon:</b> <a href="{pg.app('f2l-unl', ess=True)}">i-practice ang 4 na basic insert</a> na walang katapusang scramble.</p>

<h2>Step 3: OLL (Orient the Last Layer)</h2>
<div class="cases one">{case_card(oll_svg(sune['p'], 'OLL 27 Sune'), 'Sune (OLL 27)', 'Ang unang OLL na inaaral ng halos lahat:', sune['alg'])}</div>
<p><b>Goal:</b> gawing dilaw ang buong mukha sa itaas nang isang bagsakan.</p>
<p><b>Paano aralin:</b> may 57 OLL case, pero magsisimula ka sa <a href="{pg.link('fil/guides/2-look-oll/')}">2-look OLL</a>: 3 alg para sa yellow cross at 7 para tapusin ang mukha. 10 alg lang iyan at kaya na nito ang kahit anong case. Pagkatapos, lumipat sa <a href="{pg.link('fil/oll-algorithms/')}">full OLL</a>, ilang case lang bawat beses.</p>
<p><b>Subukan ngayon:</b> <a href="{pg.app('unl', ess=True)}">i-practice ang 7 corner case</a>, o hayaan ang <a href="{pg.app('learn')}">Matuto mode</a> na magturo ng ilan bawat araw.</p>

<h2>Step 4: PLL (Permute the Last Layer)</h2>
<div class="cases one">{case_card(pll_svg(tperm['p'], 'T perm'), 'T perm', 'Ang pinakasikat na PLL:', tperm['alg'])}</div>
<p><b>Goal:</b> ilipat ang mga dilaw na piraso sa tamang puwesto, para tugma na ang lahat ng gilid.</p>
<p><b>Paano aralin:</b> magsimula sa <a href="{pg.link('fil/guides/2-look-pll/')}">2-look PLL</a>: 2 alg para sa mga corner at 4 para sa mga edge. Tapos aralin ang <a href="{pg.link('fil/pll-algorithms/')}">21 na PLL</a>. Halos lahat ay inaaral muna ang full PLL bago ang full OLL: mas kaunti ang case at gamit mo ito sa halos bawat solve.</p>
<p><b>Subukan ngayon:</b> <a href="{pg.app('pll-unl', ess=True)}">i-practice ang 6 na essential PLL</a>.</p>

{go_box(pg, 'I-practice ang bawat step', 'Nagtuturo ang cfop.io ng ilang case bawat araw at nirerepaso ang bawat isa bago mo makalimutan. Libre at walang account.', [('I-practice ang F2L', pg.app('f2l')), ('OLL', pg.app('oll')), ('PLL', pg.app('pll'))])}

<h2>Ilang algorithm ang kailangan mo?</h2>
<p>Ang algorithm (o "alg") ay maikling listahan ng moves, gaya ng {a("R U R' U'")}, na may isang partikular na trabaho. Sa full CFOP, may 57 OLL alg at 21 PLL alg. Hindi mo kailangan lahat iyan para magsimula.</p>
<ul>
<li><b>Para magsimula:</b> 2-look OLL (10) at 2-look PLL (6). 16 alg iyan, at may ilang sobrang ikli.</li>
<li><b>Sunod:</b> ang full PLL, 21 alg.</li>
<li><b>Pagkatapos:</b> ang full OLL, 57 alg.</li>
<li><b>F2L:</b> 41 case, pero halos lahat kayang i-solve sa pag-intindi imbes na pagme-memorize.</li>
</ul>

<h2>Ang daan mo, kasama ang tantiyang oras</h2>
<p>Kanya-kanyang bilis ang bawat isa. Ito ang karaniwang oras na naaabot ng mga tao sa bawat yugto kapag regular silang nagpa-practice.</p>
<ol>
<li><b>Beginner method:</b> ilang minuto ang mga unang solve. Kapag na-practice, 1 hanggang 2 minuto.</li>
<li><b>Cross sa ilalim, intuitive F2L, 2-look OLL at PLL:</b> wala pang isang minuto, tapos malapit sa 30 segundo.</li>
<li><b>Full PLL at mas magandang F2L:</b> madalas 20 hanggang 30 segundo.</li>
<li><b>Full OLL at magandang look-ahead:</b> wala pang 20 segundo, at bibilis pa habang tumatagal.</li>
</ol>
<p>Kadalasan sa F2L nanggagaling ang bilis. Ang paghahanap ng susunod mong pair habang sino-solve mo ang kasalukuyan (look-ahead) ay mas nakakatipid ng oras kaysa pag-aaral ng bagong alg. Ang pinakamagagaling sa mundo ay may average na mga 4 o 5 segundo.</p>

<h2>CFOP, Roux at ZZ</h2>
<p>Hindi lang CFOP ang speed method. Ang dalawa pang malalaki ay:</p>
<ul>
<li><b>Roux</b>: bumubuo ng dalawang 1x2x3 block sa kaliwa at kanan, tapos tinatapos ang gitnang layer at ang itaas. Mas kaunti ang moves at algs, pero mas madalas ang pag-ikot ng gitnang slice (M moves).</li>
<li><b>ZZ</b>: inaayos muna ang orientation ng lahat ng edge, para ma-solve ang natitira gamit lang ang kaliwa, kanan at itaas na turns.</li>
</ul>
<p>Kayang umabot sa ilalim ng 10 segundo gamit ang tatlo. Para sa karamihan, CFOP ang pinakamagandang simulan, dahil ito ang may pinakamaraming tutorial, algs at practice tools. Susunod: <a href="{pg.link('fil/guides/paano-bumilis/')}">paano bumilis</a> at <a href="{pg.link('fil/guides/paano-mag-plano-ng-cross/')}">paano mag-plano ng cross</a>.</p>

<h2>Sino ang gumawa ng CFOP?</h2>
<p>Tinatawag din ang CFOP na <b>Fridrich method</b>, mula sa pangalan ni Jessica Fridrich. Inilathala niya ang bersyon niya sa internet noong 1997 at tumulong siyang pasikatin ito. Maraming cuber ang nag-ambag ng mga ideya sa mga step.</p>

<h2>{COMMON_Q}</h2>
<h3>Ang CFOP ba ang pinakamabilis na method?</h3><p>Ito ang pinakasikat sa mga pinakamabibilis na cuber, at maraming world record ang nagawa gamit ito. Mabibilis din ang ibang method, gaya ng Roux at ZZ. Para sa karamihan, CFOP ang may pinakamaraming tutorial at tulong, kaya ito ang pinakamadaling aralin.</p>
<h3>Mahirap bang aralin ang CFOP?</h3><p>Hindi ito mas mahirap kaysa beginner method, mas mahaba lang. Magsimula sa 16 na alg at intuitive F2L. Ang iba, aaralin mo nang paunti-unti, ilang case bawat araw.</p>
<h3>Kaya ba ng mga bata ang CFOP?</h3><p>Oo. Maraming pinakamabibilis na cuber ang nagsimula noong bata pa sila. Kung kaya mo nang buuin ang cube gamit ang beginner method, handa ka na.</p>
<h3>Ano ang aaralin pagkatapos ng CFOP?</h3><p>Maraming mabibilis na cuber ang nagdadagdag ng COLL o ZBLL, na nagso-solve ng mas malaking bahagi ng last layer nang sabay. Malalaking set ang mga ito, kaya aralin mo lang kapag kabisado mo na ang full OLL at PLL.</p>
"""


@guide('guides/cube-notation/', 'fil/guides/cube-notation/', 'Rubik\'s Cube notation Tagalog: ano ang ibig sabihin ng R, U, F, R\' at iba pa · cfop.io',
       'Simpleng guide sa notation: ano ang ibig sabihin ng R, U, F, L, D at B, ano ang \' at 2, at ang wide moves, ang M slice at ang rotations na x, y, z.',
       'Paano basahin ang cube moves', 'Ano ang ibig sabihin ng R, U, F at R\', pati wide moves at rotations.')
def g_notation(pg):
    return f'''
<p class="lede">Nakasulat ang mga algorithm gamit ang mga letra. Bawat letra ay pag-ikot ng isang mukha ng cube. Sa anim na letra at dalawang simbolo, mababasa mo na ang halos kahit anong alg.</p>

<h2>Una, hawakan ang cube</h2>
<p>Hawakan ang cube na may isang mukha na nakaharap sa iyo. Iyan ang mukha sa <b>harap</b>. Binabasa ang mga letra mula sa kung saan ka nakatingin. Sa CFOP, kadalasang nasa itaas ang dilaw.</p>

<h2>Ang anim na mukha</h2>
<p>Galing sa English ang mga letra, at pareho ang gamit nila sa buong mundo:</p>
<ul>
<li>{a("R")} Kanan (Right)</li>
<li>{a("L")} Kaliwa (Left)</li>
<li>{a("U")} Itaas (Up)</li>
<li>{a("D")} Ilalim (Down)</li>
<li>{a("F")} Harap (Front), ang mukhang nakaharap sa iyo</li>
<li>{a("B")} Likod (Back)</li>
</ul>
<p>Kapag isang letra lang, ibig sabihin: ikutin ang mukhang iyon nang isang quarter turn nang <b>clockwise</b>, na parang nakaharap ka mismo sa mukhang iyon.</p>
<div class="note"><p>Tip para sa {a("R")}: umaakyat ang harap ng kanang mukha, palayo sa iyo sa itaas. Para sa {a("U")}: pumupunta sa <b>kaliwa</b> ang harap ng mukha sa itaas.</p></div>

<h2>Ang dalawang simbolo</h2>
<ul>
<li><b>' (binabasang "prime")</b> ibig sabihin ay ikutin pabaliktad, counterclockwise. Sa {a("R'")} ("R prime"), <b>bumababa</b> ang harap ng kanang mukha.</li>
<li><b>2</b> ibig sabihin ay ikutin nang dalawang beses (half turn). Ang {a("U2")} ay pareho lang sa {a("U U")}. Kahit saang direksyon, okay lang.</li>
</ul>
<p>Kaya ang {a("R U R' U'")} ay: kanan pataas, itaas pakaliwa, kanan pababa, itaas pakanan. Tinatawag ito ng mga cuber na "sexy move", at lumalabas ito sa napakaraming alg.</p>
{go_box(pg, 'Subukan sa totoong case', 'Pumili ng kahit anong case sa cfop.io, basahin ang alg at gawin ito nang dahan-dahan sa cube mo.', [('Magsimula sa OLL', pg.app('oll'))])}

<h2>Wide moves</h2>
<p>Kapag maliit ang letra, ibig sabihin ay sabay mong iikutin ang dalawang layer: ang mukha at ang middle layer na katabi nito.</p>
<ul>
<li>Ang {a("r")} ay R kasama ang middle layer. Sa ibang site, {a("Rw")} ang sulat.</li>
<li>Ang {a("f")} ay F kasama ang middle layer sa likod nito. Makikita mo ito sa 2-look OLL.</li>
</ul>

<h2>Ang middle layer</h2>
<ul>
<li>Iniikot ng {a("M")} ang middle layer sa pagitan ng L at R. Pareho ang ikot nito sa {a("L")}: <b>bumababa</b> ang harap.</li>
<li>Ang {a("E")} ay ang middle layer sa pagitan ng U at D, at ang {a("S")} ay ang nasa pagitan ng F at B. Bihira mo silang kakailanganin.</li>
</ul>

<h2>Pag-ikot ng buong cube</h2>
<ul>
<li>Ang {a("x")} ay iniikot ang buong cube na parang {a("R")}.</li>
<li>Ang {a("y")} ay iniikot ang buong cube na parang {a("U")}.</li>
<li>Ang {a("z")} ay iniikot ang buong cube na parang {a("F")}.</li>
</ul>
<p>Walang binabago sa puzzle ang rotations. Binabago lang nila kung aling mukha ang nakaharap sa iyo.</p>
'''


@guide('guides/2-look-oll/', 'fil/guides/2-look-oll/', '2-look OLL Tagalog: ang 10 algorithm na may larawan · cfop.io',
       'Aralin ang 2-look OLL: 3 algorithm para gawin ang yellow cross at 7 para tapusin ang dilaw na mukha ng Rubik\'s Cube. May larawan, simpleng paliwanag at libreng trainer.',
       '2-look OLL', 'Gawing dilaw ang mukha sa itaas gamit ang 10 alg. Dito magsimula bago ang full OLL.')
def g_oll(pg):
    ess = [27, 26, 21, 22, 23, 24, 25]
    nick = {27: 'Sune', 26: 'Antisune', 21: 'H', 22: 'Pi', 23: 'U', 24: 'T', 25: 'L'}
    cards = ''.join(case_card(oll_svg(OLL[n]['p'], f'OLL {n} {OLL[n]["name"]}'), f'{nick[n]} (OLL {n})', '', OLL[n]['alg']) for n in ess)
    return f'''
<p class="lede">Ang OLL ang step kung saan gagawin mong dilaw ang buong mukha sa itaas. May 57 case ang full OLL. Ang 2-look OLL ay ginagawa ito sa dalawang mas maliit na step gamit lang ang 10 algorithm.</p>
<ol><li><b>Step 1:</b> gumawa ng yellow cross (3 alg).</li><li><b>Step 2:</b> iharap pataas ang mga yellow corner (7 alg).</li></ol>
<p>Hawakan ang cube na nasa itaas ang dilaw. Sa mga larawan, makikita mo ang mukha sa itaas, na parang nakatingin ka mula sa ibabaw. Ang mga dilaw na kuwadrado ay yellow sticker. Ang mga gray ay kahit anong ibang kulay. Ang maliliit na guhit sa paligid ay ang mga sticker sa gilid, na nakaharap palabas.</p>

<h2>Step 1: ang yellow cross</h2>
<p>Tingnan lang ang apat na <b>edge</b> sa itaas (ang gitnang piraso sa bawat gilid). Kalimutan muna ang mga corner, malabo sila sa mga larawan. Makikita mo ang isa sa tatlong hugis na ito.</p>
<div class="cases">
{case_card(oll_svg(P_LINE, 'Dilaw na linya'), 'Linya', 'Ilagay ang linya mula kaliwa pakanan.', LINE)}
{case_card(oll_svg(P_ELL, 'Dilaw na L'), 'Hugis L', 'Ilagay ang L sa likod-kaliwa, gaya ng nasa larawan.', ELL)}
{case_card(oll_svg(P_DOT, 'Dilaw na tuldok'), 'Tuldok', 'Gawin minsan ang alg ng linya. Ngayon may L o linya ka na, kaya gawin iyon.', DOT)}
</div>
<p>Para sa tuldok, puwede mo ring gawin nang isang bagsakan ang mahabang alg sa ilalim nito. Iyan ang alg ng linya, sinundan ng parehong galaw pero may wide na {a("f")}.</p>
<p>Iisang ideya lang ang gamit ng tatlong alg: {a("F")}, isang maikling galaw, tapos {a("F'")}. Kung alam mo na ang {a("R U R' U'")}, halos alam mo na lahat.</p>
{go_box(pg, 'May cross ka na?', 'Ngayon, i-practice ang 7 corner case. Bibigyan ka ng cfop.io ng walang katapusang scramble gamit lang ang 7 na ito.', [('I-practice ang 7 essentials', pg.app('unl', ess=True)), ('Aralin isa-isa', pg.app('learn'))])}

<h2>Step 2: ang dilaw na mukha (7 case)</h2>
<p>May yellow cross ka na. Bilangin kung ilang corner ang nakaharap na pataas ang dilaw: <b>wala</b>, <b>isa</b> o <b>dalawa</b>. Iyan ang magsasabi kung saang grupo ka titingin.</p>
<ul>
<li><b>Isang corner na nakaharap pataas:</b> Sune o Antisune. Ito ang unang dalawang dapat mong aralin.</li>
<li><b>Walang corner na nakaharap pataas:</b> H o Pi. Tingnan kung nasaan ang mga yellow sticker sa gilid.</li>
<li><b>Dalawang corner na nakaharap pataas:</b> U, T o L.</li>
</ul>
<p>Ikutin ang mukha sa itaas (gamit ang {a("U")}) hanggang maging kamukha ito ng isang larawan, tapos gawin ang alg.</p>
<div class="cases">{cards}</div>
<div class="note"><p><b>Stuck ka?</b> Kung isang alg lang ang aaralin mo, gawin mo nang Sune. Kaya mong i-solve ang kahit alin sa 7 case na ito sa pag-Sune, pagtingin ulit, at pag-ulit. Medyo matagal lang.</p></div>

<h2>Ano ang susunod?</h2>
<p>Kapag madali na sa iyo ang 2-look OLL, aralin ang <a href="{pg.link('fil/guides/2-look-pll/')}">2-look PLL</a>. Pagkatapos niyan, halos lahat ay inaaral muna ang <a href="{pg.link('fil/pll-algorithms/')}">full PLL</a> bago ang <a href="{pg.link('fil/oll-algorithms/')}">full OLL</a>, kasi mas kaunti ang case at mas maraming oras ang natitipid ng bawat alg.</p>
{go_box(pg, 'I-practice ang 2-look OLL', 'Sa 7 case na ito mismo nagsisimula ang Matuto mode, ilan bawat araw, at nirerepaso ang bawat isa bago mo makalimutan.', [('Magsimulang matuto', pg.app('learn')), ('Tingnan ang 57 OLL', pg.app('library'))])}
'''


@guide('guides/2-look-pll/', 'fil/guides/2-look-pll/', '2-look PLL Tagalog: ang 6 na algorithm na kailangan mo · cfop.io',
       'Aralin ang 2-look PLL: pagpalitin ang mga corner gamit ang T perm o Y perm, tapos ayusin ang mga edge gamit ang Ua, Ub, H o Z perm. May larawan at libreng trainer para sa Rubik\'s Cube.',
       '2-look PLL', 'Tapusin ang cube gamit ang 6 na alg: 2 para sa corners at 4 para sa edges.')
def g_pll(pg):
    pic = lambda n: pll_svg(PLLC[n]['p'], PLLC[n]['name'])
    corners = (case_card(pic('T'), 'T perm', 'Headlights sa isang gilid lang. Ilagay ito sa <b>kaliwa</b>.', PLL['T']) +
               case_card(pic('Y'), 'Y perm', 'Walang headlights sa kahit anong gilid. Gawin kahit saang gilid.', PLL['Y']))
    edges = (case_card(pic('Ua'), 'Ua perm', 'May isang gilid na solved. Ilagay ito sa <b>likod</b>.', PLL['Ua']) +
             case_card(pic('Ub'), 'Ub perm', 'Isang gilid ang solved, nasa likod. Pabaliktad ang ikot ng mga edge.', PLL['Ub']) +
             case_card(pic('H'), 'H perm', 'Walang solved na gilid. Bawat edge ay nasa tapat ng tamang puwesto nito.', PLL['H']) +
             case_card(pic('Z'), 'Z perm', 'Walang solved na gilid. Nagpapalit ang mga edge sa katabi nila. Hawakan gaya ng nasa larawan.', PLL['Z']))
    return f'''
<p class="lede">Ang PLL ang huling step. Dilaw na ang mukha sa itaas, at ngayon ililipat mo ang mga piraso sa itaas sa tamang puwesto. May 21 case ang full PLL. Ang 2-look PLL ay ginagawa ito sa dalawang step gamit lang ang 6 na alg.</p>
<ol><li><b>Step 1:</b> ayusin ang mga corner (2 alg).</li><li><b>Step 2:</b> ayusin ang mga edge (4 na alg).</li></ol>
<p>Ipinapakita ng mga larawan ang mukha sa itaas mula sa ibabaw, kasama ang mga sticker sa gilid ng top layer sa paligid.</p>

<h2>Step 1: ang mga corner</h2>
<p>Maghanap ng <b>headlights</b> sa mga gilid ng top layer: dalawang corner sa iisang gilid na pareho ang kulay. Ikutin ang mukha sa itaas para i-check ang apat na gilid.</p>
<ul>
<li><b>May headlights sa lahat ng gilid:</b> tama na ang mga corner. Tumuloy sa step 2.</li>
<li><b>May headlights sa isang gilid:</b> ilagay ito sa kaliwa at gawin ang T perm.</li>
<li><b>Walang headlights:</b> gawin ang Y perm.</li>
</ul>
<div class="cases">{corners}</div>
<p>Pagkatapos ng step na ito, baka kailangan mong ikutin ang mukha sa itaas gamit ang {a("U")} para tumugma ang mga corner sa mga gilid.</p>

<h2>Step 2: ang mga edge</h2>
<p>Ngayon, may headlights na ang lahat ng gilid. Maghanap ng gilid na <b>buo</b> (pare-pareho ang tatlong sticker).</p>
<ul>
<li><b>Isang gilid na buo:</b> U perm ito. Ilagay sa likod ang buong gilid.</li>
<li><b>Walang buong gilid:</b> H perm o Z perm.</li>
</ul>
<div class="cases">{edges}</div>
<p>Sa dulo, ikutin ang mukha sa itaas gamit ang {a("U")} kung kailangan, at tapos ka na.</p>
<div class="note"><p><b>Hindi sigurado kung Ua o Ub?</b> Gawin ang Ua. Kung hindi na-solve ang cube, gawin ulit ang Ua. Ang dalawang Ua ay katumbas ng isang Ub.</p></div>
{go_box(pg, 'I-practice ang 2-look PLL', 'I-practice lang ang 6 na case na ito na walang katapusang scramble, o aralin nang paunti-unti.', [('I-practice ang 6 essentials', pg.app('pll-unl', ess=True)), ('Aralin isa-isa', pg.app('pll-learn'))])}

<h2>Ano ang susunod?</h2>
<p>Aralin ang natitirang <a href="{pg.link('fil/pll-algorithms/')}">PLL</a> nang paunti-unti. Magandang isunod ang Aa, Ab, Jb at Ja, kasi maiikli sila at madalas lumabas. Halos ganitong pagkakasunod din ang sinusunod ng Matuto mode ng trainer.</p>
{go_box(pg, 'Ang 21 PLL', 'Tingnan ang bawat case kasama ang algorithm nito at piliin ang gusto mong i-practice.', [('Buksan ang PLL library', pg.app('pll-lib'))])}
'''


F2L_DESC = {1: 'Corner sa itaas, nakaharap sa kanan ang puti.', 2: 'Corner sa itaas, nakaharap sa harap ang puti.',
            3: 'Corner sa itaas, nakaharap sa harap ang puti.', 4: 'Corner sa itaas, nakaharap sa kanan ang puti.'}


@guide('guides/how-to-learn-f2l/', 'fil/guides/paano-matuto-ng-f2l/', 'Paano matuto ng F2L (Tagalog): ang 4 na basic insert at paano bumuo ng pair · cfop.io',
       'F2L guide para sa mga baguhan sa Rubik\'s Cube: ano ang F2L, ang 4 na basic insert, paano pagsamahin ang corner at edge, at paano i-practice ang 41 case.',
       'Paano matuto ng F2L', 'Ang 4 na basic insert, paano nabubuo ang mga pair, at paano mag-practice.')
def g_f2l(pg):
    cards = ''.join(case_card(f2l_svg(F2L[n]['d'], F2L[n]['name']), F2L[n]['name'].replace('F2L', 'Insert'),
                              esc(F2L_DESC[n]), F2L[n]['alg'], iso=True) for n in (1, 2, 3, 4))
    return f'''
<p class="lede">Ang F2L ay First Two Layers: ang unang dalawang layer. Pagkatapos ng cross, sabay mong sino-solve ang dalawang layer sa ilalim, isang corner at isang edge sa bawat pagkakataon. Ito ang pinakamalaking step ng CFOP at dito napupunta ang karamihan ng oras mo.</p>

<h2>Ang ideya</h2>
<p>Bawat slot sa pagitan ng dalawang side center ay nangangailangan ng isang corner (may puti) at isang edge. Imbes na ipasok sila nang magkahiwalay:</p>
<ol><li>hanapin ang corner at ang edge nito,</li><li>pagsamahin sila sa itaas para maging isang <b>pair</b>,</li><li>ipasok ang pair sa slot nito.</li></ol>
<p>Gawin ito nang apat na beses at tapos na ang unang dalawang layer.</p>

<h2>Magsimula sa 4 na basic insert</h2>
<p>Ito ang mga case kung saan buo na ang pair, o halos buo na. Aralin muna ang mga ito: karamihan sa ibang F2L case ay nauuwi sa isa sa mga ito. Ipinapakita ng mga larawan ang front-right slot.</p>
<div class="cases">{cards}</div>
<p>Ang {a("y'")} sa simula ng alg ay ibig sabihing ikutin muna ang buong cube bago magsimula, para ibang slot ang mapunta sa front-right. May mga cuber na {a("F' U' F")} ang ginagawa imbes na {a("y' R' U' R")}. Parehong gumagana.</p>
{go_box(pg, 'I-practice ang 4 na basic insert', 'Ipapakita ng cfop.io ang pair at ikaw ang magpapasok nito sa slot. Walang katapusang scramble, sa kahit anong slot.', [('I-practice ang inserts', pg.app('f2l-unl', ess=True)), ('Matuto ng F2L', pg.app('f2l-learn'))])}

<h2>Ikaw mismo ang bumuo ng pair</h2>
<p>Halos lahat ng F2L case ay kayang i-solve sa pag-iisip imbes na pagme-memorize. Ilang tip:</p>
<ul>
<li><b>Ilayo ang edge.</b> Ikutin ang mukha sa itaas para hindi nakapatong ang edge sa slot na gusto mong gamitin.</li>
<li><b>Gumamit ng bakanteng slot.</b> Ilabas ang pair gamit ang {a("R U R'")} o {a("R U' R'")}, iayos, tapos ibalik.</li>
<li><b>Gumawa ng basic insert.</b> Ang goal mo palagi ay gawing isa sa 4 na nasa itaas ang case.</li>
<li><b>Bagalan mo.</b> Ang mabagal pero tuloy-tuloy ay mas mabilis kaysa nagmamadali pero may mahahabang hinto. Look-ahead ang tawag dito.</li>
</ul>

<h2>Kailan aaralin ang mga F2L algorithm</h2>
<p>May 41 na F2L case. Hindi mo kailangang i-memorize lahat. Kapag kaya mo nang bumuo ng pair nang mag-isa, hanapin ang mga case na parang mabagal o awkward, gaya ng kapag parehong piraso ay naipit na sa slot. Tingnan ang <a href="{pg.link('fil/f2l-algorithms/')}">41 na F2L algorithm</a> na may larawan.</p>
{go_box(pg, 'Tingnan ang 41 case', 'Bawat isa ay may sariling alg, larawan, at gumagana sa kahit alin sa apat na slot.', [('Buksan ang F2L library', pg.app('f2l-lib')), ('Matuto ng F2L', pg.app('f2l-learn'))])}
'''


# ---------- pagbilis (sagot sa mga eksaktong tanong na sine-search ng tao) ----------
@guide('guides/how-to-get-faster/', 'fil/guides/paano-bumilis/', "Paano bumilis sa Rubik's Cube: simpleng plano sa bawat level · cfop.io",
       "Paano bumilis sa Rubik's Cube: bawasan ang pagtigil, i-plano ang cross, aralin muna ang 2-look tapos buong CFOP, at i-drill ang algs hanggang automatic. Malinaw na plano sa bawat oras.",
       "Paano bumilis sa Rubik's Cube", 'Saan talaga napupunta ang oras mo, at ano ang susunod na aaralin sa bawat level.')
def g_faster(pg):
    L = pg.link
    return f'''
<p class="lede">Karamihan ng oras mo ay nasasayang sa <b>pagtigil</b>, hindi sa mabagal na pag-ikot. Para bumilis, aralin ang CFOP isa-isang step, i-plano ang cross bago magsimula, hanapin ang susunod na piece habang umiikot, at i-drill ang algs hanggang hindi mo na kailangang isipin.</p>

<h2>Saan napupunta ang oras mo</h2>
<p>I-video ang isa mong solve at panoorin ulit. Makikita mo ang mga sandaling tumitigil ang kamay mo habang hinahanap ng mata ang susunod na piece. Mas malaki ang oras na kinakain ng mga pagtigil na iyon kaysa sa mismong pag-ikot. Kaya ang pinakamabilis na paraan para bumilis ay hindi ang umikot nang mas mabilis. Kundi ang tumigil nang mas kaunti.</p>

<h2>Ano ang susunod, ayon sa oras mo</h2>
<h3>Lagpas 1 minuto</h3>
<p>Masanay muna sa <a href="{L('fil/guides/paano-buuin-ang-rubiks-cube/')}">beginner method</a>, tapos palitan ang last layer ng <a href="{L('fil/guides/2-look-oll/')}">2-look OLL</a> at <a href="{L('fil/guides/2-look-pll/')}">2-look PLL</a>. 16 na maiikling alg lang, at ito ang pinakamalaking talon na gagawin mo.</p>
<h3>1 minuto hanggang 40 segundo</h3>
<p>Palitan ang beginner first layers ng <a href="{L('fil/guides/paano-matuto-ng-f2l/')}">F2L</a>: ipares ang corner sa edge nito at ipasok nang sabay. Simulan nang gawin ang cross sa ilalim para kita mo ang mga susunod na piece.</p>
<h3>40 hanggang 25 segundo</h3>
<p>Aralin ang <a href="{L('fil/pll-algorithms/')}">buong PLL</a> (21 algs). Lumalabas ito sa bawat solve, kaya mabilis ang balik. Sanayin ang <a href="{L('fil/guides/paano-mag-plano-ng-cross/')}">pag-plano ng buong cross</a> sa inspection.</p>
<h3>25 hanggang 15 segundo</h3>
<p>Aralin ang <a href="{L('fil/oll-algorithms/')}">buong OLL</a> nang paunti-unti, at sanayin ang look-ahead sa F2L: umikot nang sapat na bagal para hindi ka na tumitigil.</p>
<h3>Mas mababa sa 15 segundo</h3>
<p>Dito na mahalaga ang maliliit na bagay: mas magandang F2L algs para sa mahihirap na case, mas kaunting cube rotation, at pag-solve kahit anong kulay ang nasa ilalim.</p>

<h2>Limang habit na nagpapabilis sa kahit anong level</h2>
<ol>
<li><b>Bumagal para bumilis.</b> Gumawa ng ilang solve sa kalahating bilis nang walang kahit isang tigil. Parang mabagal, pero bababa ang oras mo.</li>
<li><b>Gamitin ang inspection.</b> Sa competition, may 15 segundo kang tingnan ang cube bago magsimula. Gamitin ito para i-plano ang cross.</li>
<li><b>Mag-drill, huwag lang manood.</b> Natututo ka ng alg sa isang panood. Pero ang paulit-ulit na pag-alala ang nagpapatanda nito.</li>
<li><b>I-practice ang mabagal na part.</b> I-time ang bawat step. Kung kalahati ng solve mo ay F2L, F2L ang i-drill.</li>
<li><b>Kumuha ng speedcube.</b> Ang magnetic speedcube ay smooth at hindi naiipit. Hindi ka nito bibilisin nang mag-isa, pero pinipigilan ka ng luma at matigas na cube.</li>
</ol>
{go_box(pg, 'I-drill ang step na nagpapabagal sa iyo', 'Ang Matuto mode ay nagtuturo ng ilang case bawat araw at ibinabalik bago mo makalimutan. Libre, walang account.', [('I-drill ang F2L', pg.app('f2l')), ('I-drill ang OLL', pg.app('oll')), ('I-drill ang PLL', pg.app('pll'))])}
''' + _alg_faq([('Gaano katagal bago maging sub-1 minute?', 'Sa ilang maiikling practice session bawat linggo, karamihan ay umaabot sa ilalim ng isang minuto sa loob ng ilang linggo, kapag natutunan na ang 2-look OLL at PLL.'),
                ('Kailangan ko bang aralin lahat ng algs para bumilis?', 'Hindi. Sa 2-look OLL, buong PLL at intuitive F2L, maraming tao ang umaabot sa ilalim ng 20 segundo. Ang buong OLL ang pinakamakakatulong pagkatapos noon.'),
                ('Bumibilis ba ako sa mas magandang cube?', 'Kaunti. Mas smooth at stable ang magnetic speedcube kaysa sa cube sa tindahan, kaya hindi ka naiipit. Mas mahalaga pa rin ang practice.')]) + \
        f'<p>Gusto mong i-track ang progress mo? Gamitin ang libreng <a href="{L("fil/timer/")}">cube timer</a>.</p>'


@guide('guides/how-to-plan-the-cross/', 'fil/guides/paano-mag-plano-ng-cross/', "Paano mag-plano ng cross sa Rubik's Cube (8 moves o mas kaunti) · cfop.io",
       'Paano i-plano at gawin nang mas mabilis ang white cross: i-plano sa inspection, gawin sa ilalim, at sa 8 moves o mas kaunti. Simpleng tips at drills para sa beginners.',
       'Paano mag-plano ng cross', 'I-plano bago magsimula, gawin sa ilalim, sa 8 moves o mas kaunti.')
def g_cross(pg):
    return f'''
<p class="lede">Ang cross ang unang step ng CFOP: apat na puting edge sa paligid ng puting center, bawat isa tugma sa center ng gilid nito. Kayang gawin ang kahit anong cross sa <b>8 moves o mas kaunti</b>, at ang magagaling na cuber ay pina-plano ang buong cross bago pa umikot.</p>

<h2>Gawin ito sa ilalim</h2>
<p>Sa umpisa, maraming gumagawa ng cross sa itaas para kita nila. Sa CFOP, ginagawa ito sa <b>ilalim</b>, dahil ang susunod na step, ang F2L, ay itinatayo sa ibabaw nito. Kung laging nasa ilalim ang puti, hindi mo na kailangang baligtarin ang cube pagkatapos ng cross. Mahirap sa unang ilang araw, tapos masasanay ka.</p>

<h2>Paano ito i-plano, step by step</h2>
<ol>
<li><b>Hanapin ang apat na puting edge.</b> Bago umikot ng kahit ano, alamin kung nasaan ang bawat isa.</li>
<li><b>I-plano ang unang dalawa.</b> Pumili ng dalawang edge na madaling ibaba, at isipin ang moves.</li>
<li><b>Bantayan ang iba.</b> Tingnan kung saan mapupunta ang huling dalawang edge pagkatapos ng unang moves mo.</li>
<li><b>Gawin nang tuloy-tuloy.</b> Gawin ang buong cross nang isang tirada, habang hinahanap na ng mata ang unang F2L pair.</li>
</ol>
<p>Sa umpisa, huwag munang alalahanin ang pag-plano ng apat. Magandang simula na ang dalawa. Sa competition, may 15 segundo kang tingnan ang cube bago magsimula. Tinatawag itong inspection, at dito mo pina-plano ang cross.</p>

<h2>Tips para sa mas maikling cross</h2>
<ul>
<li><b>Ilagay ang mga edge ayon sa isa't isa.</b> Kung magkatabi na ang dalawang puting edge sa tamang ayos, puwede mo silang ipasok nang sabay.</li>
<li><b>Ayusin ang mga center sa huli.</b> Puwede mong buuin ang cross na tama ang ayos ng edges, tapos ikutin ang bottom layer nang isang beses sa dulo para tumugma.</li>
<li><b>Bilangin ang moves mo.</b> Kung madalas lagpas 8 moves ang cross mo, may mas maikling paraan. Ulitin ang parehong scramble at hanapin ito.</li>
</ul>

<h2>Isang simpleng drill</h2>
<p>Mag-scramble, tumingin nang 15 segundo, pumikit, at subukang gawin ang cross nang hindi tumitingin. Dumilat at i-check. Madalas kang magkakamali sa umpisa, at iyon ang punto: tinuturuan ka nitong mag-plano sa halip na mag-react.</p>
{go_box(pg, 'Susunod: ang unang dalawang layer', 'Pagkatapos ng cross ay F2L, kung saan napupunta ang pinakamalaking parte ng oras mo. I-drill ito nang walang katapusang scramble.', [('Aralin ang F2L', pg.app('f2l-learn')), ('F2L guide', pg.link('fil/guides/paano-matuto-ng-f2l/'))])}
''' + _alg_faq([('Ilang moves dapat ang cross?', 'Kayang gawin ang kahit anong cross sa 8 moves o mas kaunti, at ang pinakamaikling white cross ay mga 6 moves sa average. Kung madalas 10 pataas ang sa iyo, sanayin ang pag-plano.'),
                ('Dapat bang sa ilalim ko gawin ang cross?', 'Oo, para sa CFOP. Kapag nasa ilalim ang cross, kita mo ang mga piece na kailangan mo sa F2L, at hindi mo na kailangang baligtarin ang cube.'),
                ('Anong kulay ang uunahin ko?', 'Puti ang inuuna ng karamihan, at okay iyon. Kayang magsimula ng ilang mabibilis na cuber sa kahit anong kulay, kaya mas madalas silang makakuha ng madaling cross. Aralin iyon mamaya.')])


@guide('guides/good-rubiks-cube-time/', 'fil/guides/magandang-oras/', "Ano ang magandang oras sa Rubik's Cube? Average na oras ayon sa level · cfop.io",
       "Ano ang magandang oras sa pag-solve ng Rubik's Cube? Mas mababa sa 1 minuto ay maganda para sa beginner, mas mababa sa 30 segundo ay mabilis, at mas mababa sa 20 ay napakagaling. Oras sa bawat level.",
       "Ano ang magandang oras sa Rubik's Cube?", 'Karaniwang oras sa bawat level, at ano ang aaralin para umabot sa susunod.')
def g_goodtime(pg):
    rows = [('Unang solve', 'madalas 5 hanggang 30 minuto', 'Normal na normal. Sinusundan mo pa lang ang steps sa unang beses.'),
            ('Beginner method', '1 hanggang 2 minuto', 'Kaya mo nang i-solve nang walang tinitingnan.'),
            ('2-look OLL at PLL', '40 segundo hanggang 1 minuto', 'Gamit mo na ang mga unang step ng CFOP.'),
            ('Buong PLL, may F2L na', '25 hanggang 40 segundo', 'Mas mabilis kaysa sa halos lahat ng kakilala mo.'),
            ('Buong CFOP', 'mas mababa sa 20 segundo', 'Napakagaling. Maraming cuber ang target ang "sub-20".'),
            ('Top competitors', 'average na mas mababa sa 7 segundo', 'Ilang taon ng araw-araw na practice.')]
    tbl = ''.join(f'<tr><td>{esc(a_)}</td><td><b>{esc(b)}</b></td><td>{esc(c)}</td></tr>' for a_, b, c in rows)
    L = pg.link
    return f'''
<p class="lede">Para sa beginner, magandang oras na ang pag-solve sa <b>mas mababa sa 1 minuto</b>. Mabilis na ang mas mababa sa 30 segundo, at napakagaling ang mas mababa sa 20. Kaya itong i-solve ng pinakamagagaling sa mundo sa mas mababa sa 3 segundo, pero ilang taon iyon.</p>

<h2>Oras sa bawat level</h2>
<p>Tantiya lang ito, mga karaniwang oras. Iba-iba ang bilis ng pagkatuto ng bawat isa.</p>
<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Level</th><th>Karaniwang oras</th><th>Ibig sabihin</th></tr></thead><tbody>{tbl}</tbody></table></div>

<h2>Ano ang ibig sabihin ng "sub-20" at "ao5"</h2>
<p>Ang <b>sub-20</b> ay "mas mababa sa 20 segundo". Ginagamit ito ng mga cuber para sa goals: sub-1 (minuto), sub-30, sub-20, sub-10.</p>
<p>Ang <b>ao5</b> ay "average of 5". Gagawa ka ng 5 solve, tatanggalin ang pinakamabilis at pinakamabagal, at kukunin ang average ng gitnang 3. Ganito nagra-ranking sa competition, para hindi masyadong bumilang ang isang suwerteng solve. Ang <b>ao12</b> ay pareho, sa 12 solve.</p>

<h2>Paano umabot sa susunod na level</h2>
<p>Ang talon mula beginner hanggang mabilis ay karamihang pag-aaral ng <a href="{L('fil/guides/ano-ang-cfop/')}">CFOP</a> isa-isang step at pag-practice nang walang tigil. Tingnan ang <a href="{L('fil/guides/paano-bumilis/')}">paano bumilis</a> para sa plano sa bawat level.</p>
{go_box(pg, 'Alamin ang oras mo', 'Libreng cube timer na may scramble, ao5 at ao12. Nasa device mo lang ang oras mo.', [('Buksan ang timer', L('fil/timer/')), ('Bumilis', L('fil/guides/paano-bumilis/'))])}
''' + _alg_faq([('Ano ang magandang oras para sa beginner?', 'Magandang goal para sa beginner ang mas mababa sa 1 minuto. Maayos na rin ang mas mababa sa 2 minuto gamit ang beginner method.'),
                ("Ano ang average na oras sa pag-solve ng Rubik's Cube?", 'Karamihan ng natuto gamit ang beginner method ay umaabot ng 1 hanggang 2 minuto. Ang mga natuto ng CFOP ay kadalasang bumababa sa 30 segundo.'),
                ('Maganda na ba ang 30 segundo?', 'Oo. Mas mabilis ang 30 segundo kaysa sa halos lahat ng marunong mag-solve ng cube. Ang susunod na goal ay sub-20.')])


INDEX = ('fil/guides/', 'CFOP tutorial Tagalog: mga guide sa Rubik\'s Cube notation, F2L, 2-look OLL at PLL · cfop.io',
         'Maiikli at simpleng guide sa CFOP method para sa Rubik\'s Cube, sa Tagalog: ano ang CFOP, paano basahin ang moves, paano buuin ang Rubik\'s Cube, F2L, 2-look OLL at 2-look PLL.',
         'Mga guide', 'Maiikling guide sa CFOP method, isinulat para kayang sundan ng kahit sino. Bawat isa ay nagtatapos sa button na diretsong magdadala sa iyo sa practice.',
         'May mabilis kang tanong? Tingnan ang <a href="{faq}">FAQ</a>.')

FAQ_PAGE = ('fil/faq/', 'FAQ tungkol sa CFOP at Rubik\'s Cube (Tagalog): algorithms, 2-look OLL at PLL, oras at iba pa · cfop.io',
            'Mabibilis na sagot tungkol sa CFOP method: ano ang ibig sabihin nito, ilang algorithm mayroon, 2-look OLL at PLL, ano ang unang aaralin, at paano gumagana ang cfop.io.',
            'Mga madalas itanong', 'Mabibilis na sagot tungkol sa CFOP at sa site na ito. Para sa step-by-step na tulong, tingnan ang mga <a href="{guides}">guide</a>.',
            ('Ready ka na bang mag-practice?', 'Pumili ng step at magsimula. Hindi kailangan ng account.'))


def faq_items(pg):
    L = pg.link
    return [
        ('Ano ang ibig sabihin ng CFOP?',
         f'<p>Cross, F2L (First Two Layers, ang unang dalawang layer), OLL (Orient the Last Layer) at PLL (Permute the Last Layer). Ito ang apat na step ng method, sunod-sunod. <a href="{L("fil/guides/ano-ang-cfop/")}">Higit pa tungkol sa CFOP</a>.</p>'),
        ('Para ba sa mga baguhan ang CFOP?',
         f'<p>Oo, basta kaya mo nang buuin ang cube gamit ang beginner method. Magsimula sa paggawa ng cross sa ilalim, aralin ang 4 na basic F2L insert, tapos ang <a href="{L("fil/guides/2-look-oll/")}">2-look OLL</a> at <a href="{L("fil/guides/2-look-pll/")}">2-look PLL</a>. 16 na alg lang para magsimula.</p>'),
        ('Ilang algorithm mayroon ang CFOP?',
         '<p>Sa full CFOP, may 57 OLL case at 21 PLL case, kaya 78 alg para sa last layer. May 41 case ang F2L, pero halos lahat ay sino-solve ito sa pag-intindi imbes na pagme-memorize. Ang maikling bersyon, 2-look OLL at PLL, ay 16 na alg lang.</p>'),
        ('Ano ang 2-look OLL?',
         f'<p>Paraan para gawin ang OLL sa dalawang step imbes na isa: gagawa ka muna ng yellow cross (3 alg), tapos iikutin mo ang mga yellow corner (7 alg). <a href="{L("fil/guides/2-look-oll/")}">Tingnan ang 10 na may larawan</a>.</p>'),
        ('Ano ang 2-look PLL?',
         f'<p>PLL sa dalawang step: corners muna (T perm o Y perm), tapos edges (Ua, Ub, H o Z perm). 6 na alg lahat-lahat. <a href="{L("fil/guides/2-look-pll/")}">Tingnan ang guide</a>.</p>'),
        ('Alin ang unang aaralin, full OLL o full PLL?',
         '<p>Karamihan ay inaaral muna ang full PLL. 21 case lang, lumalabas sa bawat solve, at madaling makilala ang mga alg. Pagkatapos, aralin ang full OLL nang paunti-unti.</p>'),
        ('Ano ang pagkakaiba ng OLL at PLL?',
         '<p>Ginagawa ng OLL na iisang kulay (dilaw) ang buong mukha sa itaas. Pagkatapos, inililipat ng PLL ang mga dilaw na pirasong iyon sa tamang puwesto, para tumugma ang mga gilid at ma-solve ang cube.</p>'),
        ('Gaano katagal bago matuto ng CFOP?',
         '<p>Depende kung gaano ka kadalas mag-practice. Marami ang natututo ng 2-look OLL at PLL sa loob ng isa o dalawang linggo ng maiikling practice araw-araw. Ilang buwan naman kadalasan ang full OLL at PLL. Mas epektibo ang pag-aral ng 2 o 3 bagong case bawat araw at pagrepaso sa mga luma kaysa i-memorize lahat nang sabay.</p>'),
        ('Ano ang magandang oras sa CFOP?',
         '<p>Ang sub-1 minute ay magandang unang goal. Gamit ang 4-look last layer at maayos na F2L, marami ang umaabot ng sub-30 segundo. Ang pinakamagagaling sa mundo ay may average na mga 4 o 5 segundo.</p>'),
        ('Kailangan ko ba ng speedcube?',
         '<p>Hindi, pero malaking tulong. Ang murang magnetic speedcube ay mas makinis umikot kaysa lumang Rubik\'s Cube na nabili sa toy store, kaya mas madaling gawin ang mga alg.</p>'),
        ('Ano ang ibig sabihin ng R, U at R\'?',
         f'<p>Mga move iyan. Iniikot ng R ang kanang mukha at ng U ang nasa itaas. Ang \' (prime) ay ibig sabihing ikutin pabaliktad, at ang 2 ay ikutin nang dalawang beses. <a href="{L("fil/guides/cube-notation/")}">Buong guide sa notation</a>.</p>'),
        ('Paano buuin ang Rubik\'s Cube sa unang beses?',
         f'<p>Gumamit ng beginner method: buuin layer by layer, simula sa white cross. Basahin ang <a href="{L("fil/guides/paano-buuin-ang-rubiks-cube/")}">paano buuin ang Rubik\'s Cube</a> sa 8 step, o subukan ang <a href="{pg.app("beginner")}">guided solve</a> gamit ang sarili mong cube at isang 3D cube na nagpapakita ng bawat move.</p>'),
        ('Nasaan ang lahat ng OLL, PLL at F2L algorithm?',
         f'<p>Bawat case ay nasa sarili nitong page na may larawan: <a href="{L("fil/oll-algorithms/")}">ang 57 OLL algorithm</a>, <a href="{L("fil/pll-algorithms/")}">ang 21 PLL algorithm</a> at <a href="{L("fil/f2l-algorithms/")}">ang 41 F2L algorithm</a>. Bawat alg ay na-check gamit ang simulator.</p>'),
        ('Ano ang F2L?',
         f'<p>Ang F2L ay First Two Layers, ang unang dalawang layer. Ito ang pangalawang step ng CFOP. Pagsasamahin mo ang isang corner at isang edge sa itaas at ipapasok ang pair sa slot nito, apat na beses. <a href="{L("fil/guides/paano-matuto-ng-f2l/")}">Paano matuto ng F2L</a>.</p>'),
        ('Ano ang "perm" sa PLL?',
         '<p>Ang "perm" ay galing sa permutation, ibig sabihin ay pagpapalit ng puwesto ng mga piraso. Bawat PLL case ay may pangalan at alg, gaya ng T perm o Ua perm. Ang mga pangalan ay mga letrang medyo kahawig ng paggalaw ng mga piraso.</p>'),
        ('Ano ang pinakamagandang pagkakasunod sa pag-aral ng CFOP?',
         '<p>Beginner method, tapos cross sa ilalim, tapos F2L sa pagbuo ng pair, tapos 2-look OLL at PLL, tapos full PLL at huli ang full OLL. Pagkatapos niyan, i-practice ang look-ahead at fingertricks (mga galaw gamit ang daliri).</p>'),
        ('Ano ang kasunod ng CFOP?',
         '<p>Maraming mabibilis na cuber ang nagdadagdag ng COLL o ZBLL, na nagso-solve ng mas malaking bahagi ng last layer nang sabay. Malalaking set ang mga ito, kaya aralin mo lang kapag kabisado mo na ang full OLL at PLL.</p>'),
        ('Libre ba ang cfop.io? Kailangan ko ba ng account?',
         '<p>Oo, libre ito at walang account o sign-up. Naka-save ang progress mo sa browser mo, sa device na gamit mo.</p>'),
        ('Paano ako tinutulungan ng cfop.io na matuto?',
         f'<p>Ikaw ang bahala sa cross. Pina-practice ng cfop.io ang tatlong step na kasunod: F2L, OLL at PLL. Nagtuturo ang <b>Matuto</b> ng ilang bagong case bawat araw at nirerepaso ang mga luma bago mo makalimutan (spaced repetition ang tawag dito). Nagbibigay ang <b>Walang limit</b> ng walang katapusang scramble ng mga case na pinili mo. Tino-time ka ng <b>Timer</b> at ipinapakita ang solusyon pagkatapos ng bawat solve. <a href="{pg.app("oll")}">Subukan</a>.</p>'),
        ('Puwede ko bang gamitin ang cfop.io sa phone o tablet?',
         '<p>Oo. I-tap ang screen imbes na gumamit ng keyboard. Sa computer, ang Space bar ang gumagawa ng pangunahing aksyon at ang Esc ay pabalik.</p>'),
        ('Saan naka-save ang progress ko?',
         f'<p>Nasa browser mo ito, sa device na ito. Kapag binura mo ang browser data, mawawala ito. Tingnan ang <a href="{L("privacy.html")}">privacy policy</a> (nasa English).</p>'),
    ]


# ---------- paano buuin ang Rubik's Cube (beginner method) ----------
# Same steps, moves and pictures as the English guide (B.BEG_PARTS), in Filipino.
BEG_PARTS_FIL = [
    ('Ang daisy', 'Hawakan ang cube na nasa itaas ang dilaw. Iakyat ang apat na white edge sa itaas, paikot sa yellow center, na nakaharap pataas ang puti. Mukha itong bulaklak.', [
        ('Nasa middle layer', 'Ikutin ang mukhang magdadala sa edge diretso pataas, na nakaharap pataas ang puti. Kung may petal na sa puwestong iyon, ikutin muna ang mukha sa itaas para magkaroon ng espasyo.'),
        ('Nasa ilalim, nakaharap pababa ang puti', 'Ikutin ang mukha sa itaas para bakante ang puwesto sa ibabaw mismo nito. Tapos ikutin ang mukhang iyon nang dalawang beses.'),
        ('Nasa ilalim, nakaharap palabas ang puti', 'Ikutin ang mukhang iyon nang isang beses para iakyat ang edge sa middle layer. Iakyat ito na parang edge sa middle layer. Tapos ibalik ang unang mukha.'),
        ('Nasa itaas, nakaharap palabas ang puti', 'Ikutin ang mukhang iyon nang isang beses para ibaba ang edge sa middle layer. Ikutin ang mukha sa itaas para magkaroon ng espasyo, tapos iakyat ang edge.')]),
    ('White cross', 'Ibaba ang bawat puting petal, isa-isa, para makagawa ng white cross sa ilalim.', [
        ('Bawat petal', 'Pumili ng isang petal. Ikutin ang mukha sa itaas hanggang tumugma ang isa pa nitong kulay sa center sa ilalim nito. Tapos ikutin ang mukhang iyon nang dalawang beses at bababa ang petal. Gawin ito sa apat.')]),
    ('White corners', "Ipasok ang apat na white corner. Isang maikling pattern, R U R' U', ang gumagawa ng halos lahat ng trabaho. Uulit-ulitin mo lang.", [
        ('Corner sa top layer', 'Sinasabi ng dalawa pa nitong kulay kung saan ito pupunta: sa pagitan ng dalawang center na may ganoong kulay. Ikutin ang mukha sa itaas hanggang nasa ibabaw mismo ng puwestong iyon ang corner. Tapos ikutin ang buong cube para mapunta sa front-right ang puwestong iyon. Ulitin hanggang pumasok: 1, 3 o 5 beses.'),
        ('Nasa tamang puwesto pero naka-twist', 'Ilagay ang corner sa front-right at ulitin ang parehong 4 na move hanggang nasa ilalim na ang puti. 2 o 4 na beses iyan.'),
        ('Nasa ilalim pero maling puwesto', 'Ilagay ang corner na iyon sa front-right at gawin ang 4 na move nang isang beses. Aakyat ito. Corner na ito sa itaas ngayon.')]),
    ('Middle layer', 'Ipasok ang apat na edge ng middle layer. Maghanap ng edge sa itaas na walang dilaw, ihanay, at ipadala sa kaliwa o kanan.', [
        ('Papuntang kanan', 'Tugma ang kulay nito sa itaas sa kanang mukha. Gawin ang 8 move na ito.'),
        ('Papuntang kaliwa', 'Tugma ang kulay nito sa itaas sa kaliwang mukha. Ang 8 move na ito ay salamin ng sa kanan.'),
        ('May dilaw ang lahat ng edge sa itaas', 'May edge ng middle layer na naipit sa maling puwesto o baliktad. Ilagay ito sa front-right at gawin ang mga move ng "papuntang kanan". Aakyat ito. Tapos tingnan ulit.')]),
    ('Yellow cross', 'Ngayon, ang mukha sa itaas. Kalimutan muna ang mga corner at tingnan ang mga yellow edge. Bumubuo sila ng tuldok, L, linya o cross.', [
        ('Tuldok', 'Hawakan ang cube kahit paano at gawin ang 6 na move na ito nang isang beses. Tapos tingnan ulit.'),
        ('Hugis L', 'Ikutin ang mukha sa itaas para nakaturo ang L sa likod at kaliwa, gaya ng nasa larawan. Tapos gawin ang 6 na move na ito.'),
        ('Linya', 'Ikutin ang mukha sa itaas para ang linya ay mula kaliwa pakanan, gaya ng nasa larawan. Tapos gawin ang 6 na move na ito.')]),
    ('Dilaw na mukha', 'Gawing dilaw ang buong mukha sa itaas. Isang pattern lang na may 7 move ang gagawa nito. Ang hawak sa cube ay depende kung ilang corner ang nakaharap na pataas ang dilaw.', [
        ('Walang yellow corner na nakaharap pataas', 'Ikutin ang mukha sa itaas hanggang nasa kaliwang gilid ng front-left corner ang dilaw nito, gaya ng nasa larawan. Gawin ang 7 move na ito at tingnan ulit.'),
        ('Isang yellow corner na nakaharap pataas', 'Ikutin ang mukha sa itaas hanggang nasa front-left ang corner na iyon, gaya ng nasa larawan. Gawin ang 7 move na ito. Baka kailangan mong gawin nang dalawang beses.'),
        ('Dalawang yellow corner na nakaharap pataas', 'Ikutin ang mukha sa itaas hanggang nakaharap sa iyo ang dilaw ng front-left corner, gaya ng nasa larawan. Gawin ang 7 move na ito at tingnan ulit.')]),
    ('Yellow corners', 'Ilipat ang mga corner sa itaas sa tamang puwesto. Maghanap ng dalawang magkaparehong corner sa iisang gilid.', [
        ('May isang gilid na may magkaparehong pair', 'Ikutin ang buong cube para nasa likod ang pair. Gawin ang 9 na move na ito. Tapos ikutin ang mukha sa itaas hanggang tumugma ang mga corner sa mga gilid.'),
        ('Walang magkaparehong pair', 'Gawin ang 9 na move na ito nang isang beses, kahit saang gilid. Pagkatapos, may makikita ka nang magkaparehong pair.')]),
    ('Yellow edges', 'Huling step na! Pagpalit-palitin ang mga edge sa itaas hanggang buo na ang lahat ng gilid.', [
        ('May isang gilid na tapos na', 'Ikutin ang buong cube para nasa likod ang tapos na gilid. Gawin ang 9 na move na ito. Kung hindi pa solved, gawin ulit.'),
        ('Walang gilid na tapos na', 'Gawin ang 9 na move na ito nang isang beses, kahit saang gilid. Pagkatapos, may gilid ka nang tapos.')]),
]
assert [len(c) for _, _, c in BEG_PARTS_FIL] == [len(c) for _, _, c in B.BEG_PARTS]


def steps_fil():
    """(title, intro, [(label, moves, text)]) with the English moves."""
    return [(t, intro, [(l, en[1], d) for (l, d), en in zip(cs, ecs)]) for (t, intro, cs), (_, _, ecs) in zip(BEG_PARTS_FIL, B.BEG_PARTS)]


@guide('guides/how-to-solve-a-rubiks-cube/', 'fil/guides/paano-buuin-ang-rubiks-cube/', 'Paano buuin ang Rubik\'s Cube: madaling beginner method sa 8 step (Tagalog) · cfop.io',
       'Paano mag-solve ng Rubik\'s Cube gamit ang beginner method: 8 simpleng step na may larawan, mula sa daisy hanggang sa huling yellow edges. Walang mahabang listahang ime-memorize. Kayang sundan kahit ng mga bata.',
       'Paano buuin ang Rubik\'s Cube', 'Ang beginner method sa 8 step na may larawan. Dito magsimula kung hindi mo pa nabubuo ang cube kahit minsan.')
def g_beginner(pg):
    o = f'''
<p class="lede">Ang pinakamadaling paraan para buuin ang Rubik's Cube ay ang beginner method. Bubuuin mo ang cube layer by layer, parang bahay mula sa pundasyon: white cross muna, tapos white corners, tapos middle layer, at huli ang dilaw na mukha. 8 step lang ito at ilang maiikling grupo ng moves.</p>
<p>Halos lahat ay nakakabuo sa unang beses sa loob ng wala pang isang oras. Hawakan ang cube na nasa <b>itaas ang dilaw</b> at nasa <b>ilalim ang puti</b> sa buong oras. Hindi mo alam ang mga letra gaya ng {a("R")} at {a("U'")}? Basahin muna ang <a href="{pg.link('fil/guides/cube-notation/')}">paano basahin ang moves</a>. Dalawang minuto lang.</p>
{go_box(pg, 'Gusto mo ng tulong gamit ang sarili mong cube?', 'Tatanungin ka ng guided solve ng cfop.io kung ano ang nakikita mo, magpapakita ng 3D na larawan, at ibibigay lang ang mga move na kailangan mo. Naka-save ang progress mo.', [('Subukan ang guided solve', pg.app('beginner'))])}
<h2>Ang 8 step</h2>
<ol>''' + ''.join(f'<li><a href="#step-{i+1}">{esc(t)}</a></li>' for i, (t, _, _) in enumerate(BEG_PARTS_FIL)) + '</ol>'
    for i, (t, intro, cases) in enumerate(steps_fil()):
        o += f'<h2 id="step-{i+1}">Step {i+1}: {esc(t)}</h2><p>{esc(intro)}</p><div class="cases">'
        for j, (l, mv, d) in enumerate(cases):
            o += case_card(B.img(pg, f'img/beginner/p{i+1}-{j+1}.webp', f'{t}: {l}'), l, esc(d), mv, iso=True)
        o += '</div>'
    o += f'''
<div class="note"><p><b>Nabuo mo na?</b> Congrats! Handa ka nang bumilis. CFOP ang tawag sa method na gamit ng halos lahat ng mabibilis na cuber. Basahin ang <a href="{pg.link('fil/guides/ano-ang-cfop/')}">ano ang CFOP</a> para makita ang susunod na step.</p></div>
<h2>{COMMON_Q}</h2>
<h3>Gaano katagal bago ito matutunan?</h3><p>Halos lahat ay natatapos ang unang solve sa loob ng 30 hanggang 60 minuto gamit ang guide. Pagkatapos ng isang linggong practice, marami na ang nakakabuo nang hindi na tumitingin sa guide, sa loob ng 2 o 3 minuto.</p>
<h3>Kailangan ko bang i-memorize ang maraming move?</h3><p>Hindi. Mga 6 na maikling pattern lang ang gamit ng beginner method, at matututunan mo habang ginagawa. Ang natitira ay pag-ikot lang ng cube para nasa harap ang tamang gilid.</p>
<h3>Paano kung magkamali ako sa gitna?</h3><p>Bumalik sa unang step na hindi pa tapos at ituloy mula roon. Walang nawawala nang tuluyan sa mga nagawa mo.</p>
'''
    return o


g_beginner.howto = ('Paano buuin ang Rubik\'s Cube gamit ang beginner method', 'Rubik\'s Cube 3x3', 'step', steps_fil)


# ---------- algorithms (lahat ng case) ----------
def _alg_faq(items):
    return f'<h2>{COMMON_Q}</h2>' + ''.join(f'<h3>{q}</h3><p>{a_}</p>' for q, a_ in items)


@guide('oll-algorithms/', 'fil/oll-algorithms/', 'OLL algorithms Tagalog: ang 57 case na may larawan + libreng OLL trainer · cfop.io',
       'Ang 57 OLL algorithm ng Rubik\'s Cube, may larawan ang bawat case, naka-grupo ayon sa hugis. Bawat alg ay na-check gamit ang simulator. May kasamang libreng trainer.',
       'OLL algorithms', 'Ang 57 case na may larawan, naka-grupo ayon sa hugis.')
def p_oll(pg):
    cs = [dict(c, _o=c['n']) for c in OLL.values()]
    order = ['Cross (OCLL)', 'Corners done', 'T', 'P', 'C', 'W', 'Square', 'Lightning', 'Fish', 'Knight move', 'Awkward', 'L', 'I', 'Dot']
    names = {'Cross (OCLL)': 'May yellow cross na (OCLL)', 'Corners done': 'Naka-orient na lahat ng corner', 'T': 'Hugis T', 'P': 'Hugis P',
             'C': 'Hugis C', 'W': 'Hugis W', 'Square': 'Square', 'Lightning': 'Kidlat (Lightning)', 'Fish': 'Isda (Fish)', 'Knight move': 'Knight move',
             'Awkward': 'Awkward na hugis', 'L': 'Hugis L', 'I': 'Hugis I (linya)', 'Dot': 'Dot case (walang yellow edge)'}
    ids = {g: 'g-' + g.split()[0].lower() for g in order}
    notes = {'Cross (OCLL)': 'Ito ang 7 case sa step 2 ng <a href="{0}">2-look OLL</a>. Aralin muna ang mga ito.',
             'Corners done': 'Ang mga edge na lang ang kailangang i-orient.',
             'Dot': 'Wala pang dilaw na edge sa itaas. Kadalasan ito ang pinakamahahabang alg, kaya halos lahat ay hinuhuli ang mga ito.'}
    body = f'''
<p class="lede">Ang OLL (Orient the Last Layer) ay ang ikatlong step ng CFOP. Ginagawa nitong dilaw ang buong mukha sa itaas gamit ang iisang algorithm. May 57 OLL case, at may isang algorithm para sa bawat isa sa page na ito.</p>
<p>Nagsisimula ka pa lang sa OLL? Huwag dito magsimula. Aralin muna ang <a href="{pg.link('fil/guides/2-look-oll/')}">2-look OLL</a>: 10 alg lang ang kailangan at kaya nito ang kahit anong case sa dalawang step.</p>
<div class="note"><p><b>Paano basahin ang mga larawan.</b> Makikita mo ang mukha sa itaas mula sa ibabaw, nasa itaas ang dilaw. Ang mga dilaw na kuwadrado ay yellow sticker. Ang maliliit na guhit sa paligid ay yellow sticker sa mga gilid ng top layer. Ikutin ang mukha sa itaas hanggang kamukha na ng larawan ang cube mo, tapos gawin ang alg. Hindi mo alam ang ibig sabihin ng mga letra? Tingnan ang <a href="{pg.link('fil/guides/cube-notation/')}">paano basahin ang moves</a>.</p></div>
<p>Ipinangalan ang mga grupo sa hugis na nabubuo ng mga yellow sticker sa itaas. Pumunta sa: ''' + ', '.join(f'<a href="#{ids[n]}">{esc(names[n])}</a>' for n in order) + '.</p>'
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2 id="{ids[g]}">{esc(names[g])}</h2>'
        if g in notes:
            body += '<p>' + notes[g].format(pg.link('fil/guides/2-look-oll/')) + '</p>'
        body += '<div class="cases">' + ''.join(case_card(oll_svg(c['p'], f'OLL {c["n"]} {c["name"]}'), f'OLL {c["n"]} · {c["name"]}', '', c['alg'], id=f'oll-{c["n"]}') for c in cases) + '</div>'
        if g == 'Cross (OCLL)':
            body += go_box(pg, 'I-practice ang OLL, huwag lang basahin', 'Nagtuturo ang Matuto mode ng ilang case bawat araw at nirerepaso ang bawat isa bago mo makalimutan. Nagbibigay ang Walang limit ng walang katapusang scramble ng mga case na pinili mo.', [('Matuto ng OLL', pg.app('learn')), ('Walang katapusang scramble', pg.app('unl'))])
    body += _alg_faq([('Ilang OLL algorithm mayroon?', 'May 57 OLL case, kaya 57 algorithm. Kapag dilaw na agad ang buong mukha sa itaas, OLL skip ang tawag diyan at hindi mo na kailangan ng alg.'),
                      ('Kailangan ko bang aralin ang 57?', 'Hindi. Kaya ng 2-look OLL ang lahat ng case gamit lang ang 10 alg. Marami ang gumagamit nito hanggang umabot sila ng mga sub-20 segundo, tapos inaaral nila ang full OLL nang paunti-unti.'),
                      ('Aling OLL ang unang aaralin?', 'Magsimula sa 7 case na may yellow cross na, kasi gamit mo rin sila sa 2-look OLL. Tapos aralin ang maiikling case gaya ng OLL 45 (T) at OLL 44 (P), na 6 na move lang.')])
    body += go_box(pg, 'I-practice ang 57', 'Pumili ng kahit anong case sa library at i-practice gamit ang totoong scramble. Libre at walang account.', [('Buksan ang OLL trainer', pg.app('oll')), ('Library', pg.app('library'))])
    return body


@guide('pll-algorithms/', 'fil/pll-algorithms/', 'PLL algorithms Tagalog: ang 21 case na may larawan + libreng PLL trainer · cfop.io',
       'Ang 21 PLL algorithm ng Rubik\'s Cube, mula A perm hanggang Z perm, may larawan at simpleng paraan para makilala ang bawat isa. Na-check gamit ang simulator.',
       'PLL algorithms', 'Ang 21 case na may larawan, naka-grupo ayon sa itsura.')
def p_pll(pg):
    cs = [dict(c, _o=i) for i, c in enumerate(PLLC.values())]
    order = ['Edges only', 'Corners only', 'Adjacent swap', 'Diagonal swap', 'G perms']
    names = {'Edges only': 'Edges lang', 'Corners only': 'Corners lang', 'Adjacent swap': 'Nagpapalit ang dalawang magkatabing corner',
             'Diagonal swap': 'Nagpapalit ang dalawang magkatapat na corner', 'G perms': 'G perms'}
    notes = {'Edges only': 'Nasa puwesto na ang mga corner: may headlights (dalawang magkaparehong corner sticker) sa lahat ng gilid. Mga edge lang ang gumagalaw.',
             'Corners only': 'Nasa puwesto na ang mga edge. Mga corner lang ang gumagalaw.',
             'Adjacent swap': 'May headlights sa isang gilid lang. Nagpapalit ng puwesto ang dalawang corner, at pati ang ilang edge.',
             'Diagonal swap': 'Walang headlights sa kahit anong gilid. Nagpapalit ng puwesto ang dalawang magkatapat na corner, at pati ang ilang edge.',
             'G perms': 'Umiikot nang paikot ang mga corner at edge. Sila ang pinakamahirap makilala, kaya halos lahat ay hinuhuli ang mga ito.'}
    body = f'''
<p class="lede">Ang PLL (Permute the Last Layer) ay ang huling step ng CFOP. Dilaw na ang mukha sa itaas, at inililipat ng PLL ang mga piraso sa itaas sa tamang puwesto para ma-solve ang cube. May 21 PLL case, bawat isa ay may pangalang letra, gaya ng T perm o Ua perm.</p>
<p>Nagsisimula ka pa lang sa PLL? Magsimula sa <a href="{pg.link('fil/guides/2-look-pll/')}">2-look PLL</a>, na kaya ang lahat ng case gamit lang ang 6 na alg. Halos lahat ay inaaral muna ang full PLL bago ang full OLL: mas kaunti ang case at lumalabas ito sa bawat solve.</p>
<div class="note"><p><b>Paano basahin ang mga larawan.</b> Makikita mo ang mukha sa itaas mula sa ibabaw. Ang makukulay na guhit sa paligid ay ang mga sticker sa gilid ng top layer. Ikutin ang mukha sa itaas hanggang kamukha na ng larawan ang cube mo, tapos gawin ang alg. Sa dulo, baka kailangan mong ikutin pa ulit ang mukha sa itaas.</p></div>'''
    for g, cases in B.groups(cs, 'fam', order):
        body += f'<h2>{esc(names[g])}</h2><p>{notes[g]}</p>'
        body += '<div class="cases">' + ''.join(case_card(pll_svg(c['p'], c['name']), c['name'], '', c['alg'], id=c['n'].lower() + '-perm') for c in cases) + '</div>'
        if g == 'Edges only':
            body += go_box(pg, 'I-practice ang PLL, huwag lang basahin', 'Nagtuturo ang Matuto mode ng ilang PLL bawat araw. Nagbibigay ang Walang limit ng walang katapusang scramble ng mga pinili mo.', [('Matuto ng PLL', pg.app('pll-learn')), ('Walang katapusang scramble', pg.app('pll-unl'))])
    body += _alg_faq([('Ilang PLL algorithm mayroon?', 'May 21 PLL case, bawat isa ay may sariling alg. Minsan, pagkatapos ng OLL, solved na ang cube at kailangan mo na lang ikutin ang mukha sa itaas. PLL skip ang tawag diyan.'),
                      ('Aling PLL ang unang aaralin?', 'Una ang 6 ng 2-look PLL: T, Y, Ua, Ub, H at Z. Tapos idagdag ang maiikli at madalas lumabas gaya ng Aa, Ab, Ja at Jb. Ihuli ang mga G perm.'),
                      ('Gaano katagal bago matutunan ang full PLL?', 'Kung 2 o 3 bagong case ang inaaral mo bawat araw at nirerepaso mo ang mga luma, halos lahat ay alam na ang 21 sa loob ng ilang linggo.')])
    body += go_box(pg, 'I-practice ang 21', 'I-practice ang kahit anong PLL gamit ang totoong scramble o i-time ang mga solve mo. Libre at walang account.', [('Buksan ang PLL trainer', pg.app('pll')), ('Library', pg.app('pll-lib'))])
    return body


@guide('f2l-algorithms/', 'fil/f2l-algorithms/', 'F2L algorithms Tagalog: ang 41 case na may larawan + libreng F2L trainer · cfop.io',
       'Ang 41 F2L algorithm ng Rubik\'s Cube, may 3D na larawan ang bawat case at mga alternatibong hindi na kailangang ikutin ang cube. Pati kung paano matuto ng F2L sa pag-intindi.',
       'F2L algorithms', 'Ang 41 case na may larawan, naka-grupo ayon sa kung nasaan ang mga piraso.')
def p_f2l(pg):
    cs = [dict(c, _o=c['n']) for c in F2L.values()]
    order = ['Basic inserts', 'Both on top, white to the side', 'Both on top, white facing up', 'Corner in place, edge in U face',
             'Edge in place, corner in U face', 'Edge and corner in place']
    names = {'Basic inserts': 'Basic inserts', 'Both on top, white to the side': 'Parehong nasa itaas, nakaharap sa gilid ang puti',
             'Both on top, white facing up': 'Parehong nasa itaas, nakaharap pataas ang puti', 'Corner in place, edge in U face': 'Corner nasa slot, edge nasa itaas',
             'Edge in place, corner in U face': 'Edge nasa slot, corner nasa itaas', 'Edge and corner in place': 'Parehong nasa slot'}
    notes = {'Basic inserts': 'Buo na ang pair, o halos buo na. Halos lahat ng ibang case ay nauuwi sa isa sa mga ito, kaya aralin muna sila.',
             'Edge and corner in place': 'Parehong nasa slot ang dalawang piraso, pero mali ang pagkakalagay. Ito ang pinaka-sulit i-memorize.'}
    body = f'''
<p class="lede">Ang F2L (First Two Layers, ang unang dalawang layer) ay ang ikalawang step ng CFOP, kasunod mismo ng cross. Pagsasamahin mo ang isang corner at ang edge nito at ipapasok ang pair sa slot nito, apat na beses. May 41 F2L case, at may isang algorithm para sa bawat isa sa page na ito.</p>
<p>Hindi mo kailangang i-memorize ang 41. Halos lahat ng cuber ay sino-solve ang F2L sa pag-intindi kung paano gumagalaw ang mga piraso, at hinahanap lang nila ang mga case na parang mabagal. Ipinapaliwanag sa <a href="{pg.link('fil/guides/paano-matuto-ng-f2l/')}">paano matuto ng F2L</a> kung paano.</p>
<div class="note"><p><b>Paano basahin ang mga larawan.</b> Bawat case ay nasa front-right slot, nasa ilalim ang cross. Tingnan ang mukha sa itaas at ang front-right corner ng cube mo. Kung nagsisimula ang alg sa {a("y")} o {a("y'")}, ikutin muna ang buong cube. Ang linyang "O kaya" ay ibang paraan, madalas nang hindi iniikot ang cube.</p></div>'''
    for g, cases in B.groups(cs, 'g', order):
        body += f'<h2>{esc(names[g])}</h2>' + (f'<p>{notes[g]}</p>' if g in notes else '')
        body += '<div class="cases">' + ''.join(case_card(f2l_svg(c['d'], c['name']), c['name'], '', c['alg'], iso=True, id=f'f2l-{c["n"]}', or_='O kaya',
                                                          alt=(c['fo'] if c['fo'] != c['alg'] else (c['alts'][0] if c['alts'] else None))) for c in cases) + '</div>'
        if g == 'Basic inserts':
            body += go_box(pg, 'I-practice ang F2L, huwag lang basahin', 'Ipapakita ng cfop.io ang isang case sa kahit anong slot at ikaw ang magso-solve. Walang katapusang scramble at ilang bagong case bawat araw.', [('Matuto ng F2L', pg.app('f2l-learn')), ('Walang katapusang scramble', pg.app('f2l-unl'))])
    body += _alg_faq([('Ilang F2L case mayroon?', 'May 41 F2L case para sa isang slot. Lumalabas ang parehong mga case sa apat na slot, sa ibang gilid lang.'),
                      ('Kailangan ko bang i-memorize ang mga F2L algorithm?', 'Sa umpisa, hindi. Halos lahat ay natututo ng F2L sa pag-intindi kung paano pagsasamahin ang corner at edge, na tinatawag na intuitive F2L. Mag-aral lang ng alg para sa mga case na parang mabagal, gaya ng kapag naipit sa slot ang parehong piraso.'),
                      ('Bakit mabagal ang F2L ko?', 'Kadalasan dahil sa mga hinto, hindi sa pag-ikot. Mag-practice nang mas mabagal ang ikot, at hanapin ang susunod mong pair habang sino-solve mo pa ang kasalukuyan. Look-ahead ang tawag dito.')])
    body += go_box(pg, 'I-practice ang 41', 'Gumagana ang bawat case sa apat na slot. Libre at walang account.', [('Buksan ang F2L trainer', pg.app('f2l')), ('Library', pg.app('f2l-lib'))])
    return body


for _f in (p_oll, p_pll, p_f2l):
    _f.wide = True


# beginner guide first, then the other guides, then the algorithm pages
_first = [g for g in GUIDES if g[1] == 'fil/guides/paano-buuin-ang-rubiks-cube/']
GUIDES[:] = _first + [g for g in GUIDES if g not in _first]

LANG = 'fil'
CRUMB = 'Mga guide'
INDEX_NAME = 'Mga guide ng cfop.io'
LLMS = ('Sa Filipino', 'cfop.io sa Filipino: ang parehong trainer, sa Filipino', 'FAQ')
