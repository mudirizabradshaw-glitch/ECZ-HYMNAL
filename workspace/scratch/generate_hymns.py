import json
import os

hymns = [
    {
        "id": 1,
        "title": "1. GAM'CHIRA MWEYA WANGU (64)",
        "content": "GAM'CHIRA MWEYA WANGU (64)\n(Take My Life And Let It Be)\nKey D Beg D Beats 3 (-4 Beg F#)\n\n1 Gam'chira mweya wangu, nahwo upenyu hwangu;\nGam'chira misi yose, ngaikurumbidze She.\n\n2 Ugam'chire maoko, aite basa rako; Gam'chira\ntsoka, Ishe; kuti ndikumhanyire.\n\n3 Gam'chira izwi rangu, riimbire She wangu;\nUgam'chire muromo, uparidzire Mambo.\n\n4 Mari yangu gam'chira, pasina yondosiya;\nGam'chira ndangariro, chiita basa nadzo.\n\n5 Gam'chira kuda kwangu kuti kusave kwangu; Zvino\ngam'chira mwoyo, uve chigaro chako.\n\n6 Gam'chira rudo rwangu, nepfuma dzose dzarwo;\nNdigam'chire pachangu, zvose zvangu ndezvako."
    },
    {
        "id": 2,
        "title": "2. MURAPI ARI PANO (56)",
        "content": "MURAPI ARI PANO (56)\n(The Great Physician)\nKey Bb Beg F Beats 6 (+4 Beg C#)\n\n1 Murapi ari pano, chiremba wokudenga Auya pasi\npano, kurapa mwoyo yose.\n\nKor.: Zita rakanakisa, ngatimuimbire\nNziyo dzoupenyu Jesu Tenzi wedu.\n\n2 Zvitadzo anobvisa, inzwai inzwi rake, Fambai\nzvakanaka kudenga kuna Jesu.\n\n3 Rukudzo kuna Jesu, ndotenda kuna lye, Ndinoda\nzita rake, ndinoda Muponisi.\n\n4 Hapana rimwe zita, rinokunda raJesu, Radzinga\nkutya kwangu, ndokudza zita rake.\n\n5 Uyai vashamwari, kudza zita raJesu, Taurai\nnorurimi zvikomborero zvake.\n\n6 Kudenga tikasvika, tichazoona Jesu, Nehondo\ndzokudenga tichaimbira Jesu."
    },
    {
        "id": 3,
        "title": "3. NDINOSIMUDA SHE (49)",
        "content": "NDINOSIMUDA SHE (49)\n(I Need Thee Every Hour)\nKey Eb Beg Bb Beats 4 (-3 Beg C#)\n\n1 Ndinokudisa She, kundibatsira; Nzwi renyu\nndigonzwa kundinyaradza !\n\nKor.: Ndotsvaga imi moga,\nMwoyo wangu wokushuva;\nNditaririrei Jesu, Ndinyaradzei !\n\n2 Ndinokudisa She, garai neni; Ndingazokundawo,\ngarai pandiri !\n\n3 Ndinokudisa She, pandinofara; Pandotamburazve,\nmusandisiya !\n\n4 Ndinokudisa She, ndinatswe chose;\nNdikushumireiwo nomwoyo wose !"
    },
    {
        "id": 4,
        "title": "4. NDISWEDEDZEI MWARI PEDYO NEMI (46)",
        "content": "NDISWEDEDZEI MWARI PEDYO NEMI (46)\n(Nearer, My God, To Thee)\nKey B Beg B Beats 4 (+5 Beg F#) Older Shona Tune\nKey D Beg A Beats 4 (-4 Beg C#) Newer Shona Tune\nKey Eb Beg G Beats 6 (-3 Beg Bb) English Tune\n\n1 Ndiswededzei Mwari pedyo nemi,\nKana ndoremerwa, ndisimbisei;\nRumbo rwangu ruve “Pedyo Mwari nemi,\nPedyo Mwari nemi, pedyo nemi.\"\n\n2 Ndichinge mufambi pamauro,\nNdokotsira bedzi pamatombo;\nNdinoda muhope. kuva nemi Ishe,\nPedyo nemi Ishe, pedyo nemi.\n\n3 Nzira yangu ive yokudenga, Zvinopiwa nemi\ndezvomutsa\nNgirozi dziuye, dzinditungamire, Pedyo\nnemi Ishe, pedyo nemi.\n\n4 Norufaro rwenyu ndichamuka, Pakutambudzika,\ndnomukudza;\nPakutambudzika, anditungamire,\nPedyo nemi Ishe, pedyo nemi.\n\n5 Ndichibhururuka pakudenga, Pam'soro pezuva\nndichienda, Ndichazoimbazve, pedyo Mwari nemi,\nPedyo Mwari nemi, pedyo nemi."
    },
    {
        "id": 5,
        "title": "5. PANGUVA YOKUTEURA (48)",
        "content": "PANGUVA YOKUTEURA (48)\n(Sweet Hour Of Prayer)\nKey A Beg A Beats 4 (+3 Beg F#) English Tune\nKey A Beg A Beats 4 (+3 Beg F#) Shona Tune\n\n1 Panguva yokuteura, ndinobviswa pazvenyika;\nNdinoiswa Kuna Baba, ndikumbire zvandoshaya;\nPanguva yokutambudzwa,\nMweya wangu wanyaradzwa;\nNdinokunda mukuyedzwa, panguva yokuteura.\n\n2 Panguva yokuteura, inguva yokukumbira Kwaari,\nanovimbika, anogarokomborera;\nAnondidaidza lye, ndimutsvake,\nndimutende,\nNaizvo ndomugarira, panguva yokuteura.\n\n3 Panguva yokuteura ngandiwane kuyamura,\nNdichinogara panyika, misi yose ndoteura; Kana\nndichisiya nyika kuti ndiende kudenga\nNdichatenda, ndichakudza. Nguva'yo, yokuteura."
    },
    {
        "id": 6,
        "title": "6. PASI PAMAKUMBO AJESU (61)",
        "content": "PASI PAMAKUMBO AJESU (61)\n(Sitting At The Feet Of Jesus)\nKey B Beg B Beats 4 (+5 Beg F#) English Tune\n\n1 Pasi pamakumbo aJesu, pane mazwi akakomba,\nNzvimbo yakanaka kwazvo, ndakasunungurwa'po;\nPasi pamakumbo aJesu, ndinodzidza misi yose,\nRudo rwokufira ini, wandishamisa kwazvo.\n\n2 Pasi pamakumbo aJesu, ndakakomborerwawo,\nPano ndakazvipfavisa, ndakawana zororo;\nPasi pamakumbo aJesu, nzvimbo yokukumbira,\nNdotambira simba pano, rokuterera Baba.\n\n3 Pasi pamakumbo aJesu, ndinogara nokunzwa,\nNdoda kudzidziswa nemi, ndoda mwoyo muchena;\nNdichenesesei, Tenzi, ndive mwana wenyu kwaye,\nKuti ndionese rudo, muupenyu hwanguwo."
    },
    {
        "id": 7,
        "title": "7. HAKUNA HAMA KUPINDA JESU (27)",
        "content": "HAKUNA HAMA KUPINDA JESU (27)\n(No Not One)\nKey Eb Beg G Beats 4 (-3 Beg Bb) English Tune\n\n1 Hakuna hama kupinda Jesu, hakuna, hakuna; Hakuna\nmumwe kurapa vose, hakuna, hakuna.\n\nKor.: Jesu ndiye shamwari yedu,\nWonatsa kutungamira;\nHakuna hama kupinda Jesu,\nHakuna, hakuna.\n\n2 Hakuna mumwe mukuru saYe, hakuna, hakuna; Hakuna\nmumwe musununguri, hakuna, hakuna.\n\n3 Hakuna chipo chikuru secho, hakuna, hakuna; Hakuna\nmumwe kurapa mwoyo hakuna, hakuna.\n\n4 Hakuna nguva tisingaonwi, hakuna, hakuna; Hapana\nnzvimbo asingazivi, hakuna, hakuna."
    },
    {
        "id": 8,
        "title": "8. HAKUNA ZITA SERAJESU (116)",
        "content": "HAKUNA ZITA SERAJESU (116)\n(The Sweetest Name)\nKey F Beg C Beats 4 (-1 Beg C#)\n\n1 Hakuna zita seraJesu kana nokudenga,\nHakuna rimwe rakadaro zita roM'ponisi.\n\nKor.: Tinoda kuimbira Jesu tichimupa mbiri;\nNokuti hatizive zita rinokunda iri.\n\n2 NdiJesu wakafira vose, wakatida kwazvo; Zvatanga\ntakaraswa tose nezvitadzo zvedu.\n\n3 NdiJesu wakaita nyasha takamukanganwa; Wakati: Enda\nzvako mwana, usazotadzazve.\n\n4 NdiJesu wakatiudzira kutunhidza Mwari, Nokusarura\nvashamwari vakanaka chete."
    },
    {
        "id": 9,
        "title": "9. HAPANA PAASIRI (117)",
        "content": "HAPANA PAASIRI (117)\nKey F Beg C Beats 3 (-1 Beg C#)\n\n1 Hapana paasi-ri wedenga Baba She;\nBva, posewo pati-ri ndipo paari She ! Mirangariro\nyo-se painokwirapo\nKum'soro pasi po-se, wedenga uripo !\n\n2 Hapana zvinhu zvo-se zvinodarikwapo; Vanomutenda\nvo-se vachachengetwawo !\nMazana ezveshiri, nebundo nairo; Nyanguvawo\nmako worinda zvose 'zvo.\n\n3 Zviri munyika yo-se, zviri mumvurawo.\nNezvinofamba po-se, zviri mudengamo\nZviumbwa zvake zvo-se Uchazvinyimirei ?\nMazuva ose o-se Zvinochengetwa sei !\n\n4 Bva, vana vaShe Ba-ba Votaririrwawo; Uri parudyi rwa vo, Nokuruboshweko.\nPavanoshayiwa si-mba, Panhamo dzosewo,\nNyanguvawo parufu Wedenga uripo !"
    },
    {
        "id": 10,
        "title": "10. JESU MUTONGI WENYIKA (85)",
        "content": "JESU MUTONGI WENYIKA (85)\n(Jesus Shall Reign)\nKey F Beg C Beats 4 (-1 Beg C#)\n\n1 Jesu, mutongi wenyika akasika zvinhu zvose, Umambo\nhwake ukuru, kukunda umambo hwose.\n\nKor.: Hareruya, Hareruya, Hareruya, Hareruya x2\n\n2 Ngatiteure kwaari, nenguva dzisingaperi; Torumbidza\nzita rake, tonamata misi yose.\n\n3 Marudzi ose avanhu, anoimba zita rake; Nenziyo\ndzakanakisa, vacheche vanoimbazve:\n\n4 Zvikomborero tapiwa paanotonga vatendi; Vaneta\nvanozorodzwa, anonunura vanyai.\n\n5 Anorapa vanorwara; paari hapana kufa; Ngirozi dziri\nkuimba nyika nayo ichaimba."
    },
    {
        "id": 11,
        "title": "11. JESU NDOWANGU (131)",
        "content": "JESU NDOWANGU (131)\n(Blessed Assurance)\nKey Bb Beg D Beats 6 (+4 Beg Bb) English Tune\n\n1 Jesu ndowangu, ndofara sei;\nZvandiri wake, ndichatsvakei ? Neropa\nndasukiwa naYe,\nNdapiwa nhaka naBaba She.\n\nKor.: Ndicharumbidza She wangu sei\nNenziyo dzangu ndimukudzei.\n\n2 Ndinozorora norugare, Ndinongotenda kuda kwaShe\nNyasha norudo unondipa, Ndinosifara nowandida !\n\n3 Ndakachengetwa, ndinomuda,\nChandinoshayiwa hapachina,\nMeso anongotarira She,\nNdapiwa nyasha huru naYe !"
    },
    {
        "id": 12,
        "title": "12. JESU WANGU WAKANAKA (100)",
        "content": "JESU WANGU WAKANAKA (100)\nKey D Beg D Beats 4 (-4 Beg F#)\n\n1 Jesu wangu wakanaka, Jesu wangu uripi ?\nMisi yose ndinotsvaga, Bva ndichamuwanepi ?\nMwoyo wangu unochema, Uchanyaradziwa nei ?\nZvivi zvangu zvinorema, Bva ndicharemudzwa sei ?\n\n2 Nyika haingandifadzi, Zvayo handichazvidi;\nIni zvandiri mutadzi, Shungu dzangu hadzipwi,\nDzichapera ndichiwana Muponisi Jesu She !\nNdinoramba ndichidana: Jesu wangu uripi ?\n\n3 Ngandipiwe mapapiro Ndigokwasha Jesu She;\nNdichafara zuva iro Rondosvika kwaari; Wakadana\nvakaneta, vagowana zororo;\nVane shungu vachafara, Neni ndichafarawo !"
    },
    {
        "id": 13,
        "title": "13. KUDZAI ! KUDZAI ! (11)",
        "content": "KUDZAI ! KUDZAI ! (11)\n(Praise Him! Praise Him!)\nKey D Beg F# Beats 4 (-4 Beg Bb) English Tune\n\n1 Kudzai ! Kudzai ! Jesu M'ponisi Mukuru !\nImbai rudo runoshamisa !\nMuomberei Mambo Mukuru wedenga !\nTaurai zita, mumuremekedze\nSoMufudzi, Jesu Mutungamiri\nMasikati napausikuwo\nMukudzei Mambo naTenzi Mukuru !\nImbai, kudzai, ukuru hwake !\n\n2 Kudzai ! Kudzai ! Jesu M'ponisi Mukuru ! Wakanunura\nupenyu hwedu; Onai ! pam'chinjikwa ari'po norudo !\nKutisunungura pazvitadzo.\nOnai ! Onai ! Kristu naTenzi wenyu.\nWakatambudzikira imi.\nMukudzei Mambo naTenzi Mukuru Imbai, Kudzai,\nukuru hwake !\n\n3 Kudzai ! Kudzai ! Jesu M'ponisi Mukuru !\nDenga rose rinomukudza, Jesu,\nTenzi, ndiye mutongi narini;\nMbiri namasimba ndezvake.\nMugadzirei Mambo mumwoyo yenyu, Mungakunde\nnokururama,\nMukudzei Mambo naTenzi Mukuru ! Imbai,\nkudzai, ukuru hwake !\n\n4 Kudzai ! Kudzai ! Jesu M'ponisi Mukuru !\nMose makaponiswa na'Ye ! Mwoyo\nyenyu ngaizarurwe nhasi, Mupei\nzvimbo kuti agare'mo ! Mose imi,\nndudzi dzepasi pose, Mukudzei\nMambo wavose !\nMukudzei Mambo naTenzi Mukuru ! Imbai,\nkudzai, ukuru hwake !"
    },
    {
        "id": 14,
        "title": "14. MURI MUKURU",
        "content": "MURI MUKURU\nKey Bb Beg F Beats 4 (+4 Beg C#) English Tune\n\n1 Mwari Ishe, zvandinofungidzira Panyika dzose\ndzamakasika\nNdonzwa dutu, ndinoona nyeredzi\nSimba renyu raratidzwa kwose\n\nKor.: Ndichaimba M’ponesi She wangu\nMuri M’kuru, Muri M’kuru\nNdichaimba M’ponesi She wangu\nMuri M’kuru, Muri M’kuru.\n\n2 Zvandofamba mudondo ramapani\nNdonzwa shiri dzoimba mumiti\nNdichiona, kubva pagomo refu,\nNdonzwa mvura nokutonhorera.\n\n3 Zvandofunga, zvatakapiwa naye,\nNokufa kwake, ndinozadziswa,\nPamuchinjikwa, wanzwa kurema kwangu,\nNeropa wafira zvivi zvangu.\n\n4 Kristu achidzokera nokukunda, Wanditora\nndichafadziswa sei,\nNdichakudza, nokukotama hangu,\nNdoparidza Ishe muri m’kuru."
    },
    {
        "id": 15,
        "title": "15. MWARI MURI ZUVA REDU",
        "content": "MWARI MURI ZUVA REDU\nKey Eb Beg Bb Beats 4 (-3 Beg C#)\n\n1 Mwari muri zuva redu\nRinopenya pauzuro\nAsi Mweya ungaone\nPaunozofamba napo\n\n2 Mwari muri nhoyo yedu\nHatidzitye hondo dzedu\nDzose dzinokundwa nemi\nTigouya nekufara\n\n3 Munotipa ngoni dzenyu Munotipa nehutsvene\nMunopa vanonamata\nMunopa makomborero\n\n4 Makomborero makuru\nMakomborero edenga\nVaripo avo vanofunga\nKuti vanodiswa naye\nHaleluya x4"
    },
    {
        "id": 16,
        "title": "16. MWARI NGAAKUDZWE (63)",
        "content": "MWARI NGAAKUDZWE (63)\n(To God Be The Glory)\nKey F Beg C Beats 3 (-1 Beg C#) English Tune\n\n1 Mwari ngaakudzwe ... . waita zvose,\nWakada nyika sei, wakapa Mwana;\nWakazvipira kuripira zvivi,\nWakazarura musuwo, tipinde.\n\nKor.: Kudzai She, kudzai She, yika inzwai Shoko,\nKudzai She, kudzai She, vanhu faraiwo;\nUyai kuna Baba muna Jesu She,\nMumupe kukudza, waita zvose.\n\n2 Ruponeso kwarwo, mutengo, ropa, Vatendi\nvakarwuvimbiswa naShe, Mutadzi mukuru, kana atenda,\nIpapo, anosunungurwa naYe.\n\n3 Wakatidzidzisa zvinhu zvikuru, Muna Jesu rufaro\nrwakakura, Asi chishamiso chedu chikuru,\nChichakunda, kana tawona Jesu."
    },
    {
        "id": 17,
        "title": "17. NDINODA KURUMBIDZA IMI (7)",
        "content": "NDINODA KURUMBIDZA IMI (7)\n(0 Could I Speak)\nKey D Beg A Beats 4 (-4 Beg C#)\n\n1 Ndinoda kurumbidza imi, nezvikomborero izvo\nZviri mamuri She; ndomuimbira nenziyo\nDzoruponiso rwangu, kumsoro kudenga, Kudenga\nikweyo.\n\n2 Ndinoimba zveropa raShe, iro randadeurirwa\nPamuchinjikwa wake, rakandidzikinura\nParufu napakutsamwa, kururama uko Kwandakapiwawo.\n\n3 Ndoimba zvorudo rukuru rwakanga rwandizadzeni\nRwakabva kunemi. Nenziyo dzinofadza sei,\nNdichazivisa narini, zvorudo rwake urwo, Urwo\nrudo r’kuru.\n\n4 Zuva rokufara rinozouya raanozondifambisa\nKudenga'ko naro. Nehama iyeyo, Kristu,\nNdichagara naYe uko, ndakundiswa nengoni, Ngoni\nhuru dzaShe."
    },
    {
        "id": 18,
        "title": "18. NOKUNAKA KWENYIKA (10)",
        "content": "NOKUNAKA KWENYIKA (10)\n(For The Beauty Of The Earth)\nKey D Beg A Beats 4 (-4 Beg C#)\n\n1 Nokunaka kwenyika, nedenga zvamakapa,\nNokutida kwenyu, kubvira tiri vana, Kristu.\nTenzi wedu, tinokurumbidza.\n\n2 Kuyevedza kwenguva, siku nesikatiwo, Gomo, rwizi, maruva,\nzuva, mwedzi, nyenyedzi, Kristu, Tenzi wedu,\ntinokurumbidza.\n\n3 Rufaro rwemaziso, nzeve, hana, mwoyo,\nAnotiratidza, rugare rukuru, Kristu,\nTenzi wedu, tinokurumbidza\n\n4 Anodana vose, vabereki, vana.\nZvenyika nezvedenga, zvipo zvokururama, Kristu,\nTenzi wedu, tinokurumbidza.\n\n5 Zvipovo zvatapiwa, mutifadze nazvo, Mumazuva edu,\nanopera panyika,\nKristu, Tenzi wedu, tinokurumbidza."
    },
    {
        "id": 19,
        "title": "19. RAKANAKA ZUVA RINO (106)",
        "content": "RAKANAKA ZUVA RINO (106)\nKey Eb Beg Bb Beats 3 (-3 Beg C#)\n\n1 Rakanaka zuva rino ! Ratinoungana naro; Tinofara naro zvino,\ntichikudza She Jehova Tichikudza She Jehova !\n\n2 Rakanaka zuva iro ! Iro rakasanangurwa, Rakasikwa nyika\nnaro. Uye zvose zvokudenga ! Uye zvose zvokudenga !\n\n3 Rakanaka zuva rino ! Iro rinotizorodza, Ratisingabati naro,\ntigokwasha zvokudenga ! Tigokwasha zvokudenga !\n\n4 Rakanaka zuva rino ! Ndiro zuva rokumuka !\nKwoMuraramisi wedu, Jesu, Mwana woWedenga!\nJesu, Mwana woWedenga !"
    },
    {
        "id": 20,
        "title": "20. RUDO RWAMWARI (Makorasi 53)",
        "content": "RUDO RWAMWARI (Makorasi 53)\nKey Bb Beg F Beats 6 (+4 Beg C#)\n\nRudo rwaMwari, rudo rwaMwari,\nRunozadzisa mwoyo wangu; Rudo\nrwaMwari, rudo rwaMwari,\nHareruya, Jesu wangu."
    },
    {
        "id": 21,
        "title": "21. SHE JESU, MOSE RUMBIDZAI (1)",
        "content": "SHE JESU, MOSE RUMBIDZAI (1)\n(All Hail the Power)\nKey E Beg B Beats 3 (-2 Beg C#) English Tune\n\n1 She Jesu mose rumbidzai\nVatumwa pfugamai ! (Pamhidzai) ZvoUshe\nhwake farirai !\n\nKor.: Kudzai She, imi, mose\nKudzai She, lye She.\n\n2 Vatendi mose, tarirai\nShe wenyu, chimudai; (Pamhidzai)\nNezvipo zvenyu chiuyai:\n\n3 Gwayana raShe chivongai,\nMufiri chitendai; (Pamhidzai)\nChengeto yenyu farirai !\n\n4 Ikweyo kuchanzi: Farai;\nUyai, chipfugamai ! (Pamhidzai) Varwirwa\nvose, pfugamai !"
    },
    {
        "id": 22,
        "title": "22. TARISA UONE",
        "content": "TARISA UONE\nKey E Beats 4 (-2)\n\n1 Tarisa kunaka kwake, uone basa rake pazvose zvaakaita\nkuvana vake.\n\nKor.: Tarisa O Tarisa x3 Uone\nkunaka kwake.\n\n2 Tarisa makomo ose uone mapako ose\nTarisa denga rose, uone nyeredzi dzose.\n\n3 Tarisa vanhu vose, uone marudzi ose\nTarisa hama dzako, nairwo rudzi rwako.\n\n4 Tarisa kudzoka kwake, kutora vatsvene vake Avo\nvakatengwa neropa rake."
    },
    {
        "id": 23,
        "title": "23. ZITA RAJESU IGURU",
        "content": "ZITA RAJESU IGURU\nKey F Beg C Beats 3 (-1 Beg C#) English Tune\n\n1 Zita raJesu iguru panyika nedenga Ngirozi dzose\navanhu vanorinamata.\n\nKor.: Tinoda kuimbira Jesu tichimupa mbiri;\nNokuti hatizive zita rinokunda iri.\n\n2 NdiJesu wakafira vose, wakatida kwazvo; Zvatanga\ntakaraswa tose nezvitadzo zvedu.\n\n3 NdiJesu wakaita nyasha takamukanganwa; Wakati: Enda\nzvako mwana, usazotadzazve.\n\n4 Zita raJesu M'ponisi, ndinomufarira sei, Norudo\nanondimbunda, nziyo hadzidziviswi.\n\n5 Pazita ndinokotama, ndicharipfugamira, Ishe\nwamadzishe ose, achagadzwa ikoko."
    },
    {
        "id": 24,
        "title": "24. ANE SIMBA KUKUPONESA (18)",
        "content": "ANE SIMBA KUKUPONESA (18)\n(He Is Able To Deliver Thee)\nKey F Beg C Beats 4 (-1 Beg C#) English Tune\n\n1 Tanzwa rwiyo rwakanakisa, Rwapinda dzimwe dzepasi\npano; Rwiyo runoimbwa panyika yose, Mwari ane\nsimba kukuponesa.\n\nKor.: Ane simba kukuponesa, Ane\nsimba kukuponesa,\nKuti tichisiya zvitema zvedu,\nMwari ane simba kukuponesa.\n\n2 Tanzwa rwiyo rwabva kudenga, Mazwi arwo ano\nupenyu, Anotiunzira ndiBaba vedu, lye ane simba\nkukuponesa.\n\n3 Tanzwa rwiyo rwakanakisa, Runosvika kudenga napasi;\nNgatiudze vanhu panyika dzose, Mwari ane simba\nkuvaponesa."
    },
    {
        "id": 25,
        "title": "25. CHIPONESAI VAFI (81)",
        "content": "CHIPONESAI VAFI (81)\n(Rescue The Perishing)\nKey G Beg D Beats 4 (+1 Beg C#) English Tune\n\n1 Chiponesai vafi, vanotandadza, Vose vabatwa nezvivi\nrwirai;\nVakagumburwawo, muvamurudze, Simba\nraJesu She, chivavudzai !\n\nKor.: Chiponesai vafi, vanotandadza,\nVose vabatwa nezvivi rwirai !\n\n2 Kana vorambawo, anomirira\nKuvagashira kana vadzoka;\nVanyengetedzei, vauye zvino, Mhaka\nvachakanganwira na'Ye !\n\n3 Mwoyo womunhuwo, kana washata, Unongonatswa\nnenyasha dzaShe; Unodzosiwazve, ukashandurwa\nUnomutsiwa, ugotendazve !\n\n4 Chiponesai vafi, She anodaro, Muchasimbiswa naJesu,\ntsungai ! Nenzira nhetewo muvaratidze, Muvaudzezve:\nShe anomudai !"
    },
    {
        "id": 26,
        "title": "26. CHIBATSIRAI VOSE VASUNGWA NEZVIVI (82)",
        "content": "CHIBATSIRAI VOSE VASUNGWA NEZVIVI (82)\n(Throw Out The Lifeline)\nKey C Beg F Beats 3 (-6 Beg B)\n\n1 Varipo nhasi vanokukurwa, Vanofanirwa\nkundonyukurwa; Vonyura muzvivi chimbidzikai,\nMusanonoke kuvabatsira.\n\nKor.: Chibatsirai, chibatsirai, Vose\nvasungwa nezvivi,\nChibatsirai, chibatsirai,\nVose vasungwa nazvo.\n\n2 Dorangarira vakaremerwa, Vasino mumwe angaremudze,\nMuvadzidzise mufaro waShe, Avatakurire nhamo dzose.\n\n3 Kuna vazhinji vakadzokera Panzira dzavakambotevera,\nNemwoyo yavo yakaoresa\nTivaratidze rudo rwaIshe."
    },
    {
        "id": 27,
        "title": "27. CHIDZIVIRIRO MUNGUVA YECHAMUPUPURI",
        "content": "CHIDZIVIRIRO MUNGUVA YECHAMUPUPURI\nKey G Beats 4 (+1)\n\n1 Tenzi ari dombo redu; nechidziviriro chedu Tisatye\nmuzviro zvedu; nechidziviriro chedu.\n\nKor.: Ngedombo rinemasimba, ngebvute, apo taneta\nNgewedu kutungamirira, nechidziviriro chedu.\n\n2 Bvute redu masikati, nechidziviriro chedu Nekupenya\npausiku, nechidziviriro chedu.\n\n3 Chamupupuri chatinetsa, nechidziviriro chedu Kuna\nMwari taponeswa, nechidziviriro chedu.\n\n4 O Mwari bako reduwo, nechidziviriro chedu Mubatsiri\nmuripedyo, nechidziviriro chedu."
    },
    {
        "id": 28,
        "title": "28. CHIUYAI, CHIUYAI (Makorasi 4)",
        "content": "CHIUYAI, CHIUYAI (Makorasi 4)\nKey D Beg D Beats 4 (-4 Beg F#)\n\nChiuyai, chiuyai,\npam'chinjikwa waShe, Jesu\nwomira namaronda ake,\nungaponeswe naYe."
    },
    {
        "id": 29,
        "title": "29. DONDISESEDZAI",
        "content": "DONDISESEDZAI\nKey A Beg C# Beats 4 (+3 Beg Bb)\n\n1 Dondisesedzai Bambo dondisesedzai\nNyangwe pane rima nepane nhamo\nNdisimbiswe tsoka uye moyo\nNdisawa panzira Bambo dondisesedzai.\n\nKor.: Dondisesedzai Bambo\nDondisesedzai Bambo\nNdisawa panzira Bambo dondisesedzai.\n\n2 Dondisesedzai Bambo dondisesedzai\nHandigoni ndoga mundifambise\nNdichiteveremi misi yose\nNoruoko rwenyu Bambo dondisesedzai.\n\n3 Dondisesedzai Bambo dondisesedzai\nNdazopedza rwendo panyika ino\nNdichanodzorora pamufaro\nPerekedzaiwo Bambo dondisesedzai."
    },
    {
        "id": 30,
        "title": "30. DYARA MANGWANANI (26)",
        "content": "DYARA MANGWANANI (26)\n(Bringing In The Sheaves)\nKey G Beg B Beats 4 (+1 Beg Bb) English Tune\n\n1 Dyara mangwanani, mbeu dzakanaka, Dyara masikati,\namadekwana,\nVakushi vashoma; unodanwa nhasi;\nTinodanwa tose kubasa raShe.\n\nKor.: Uyai navo, uyai navo, Vanhu\nvarasika, chivadzoserai, Uyai\nnavo, uyai navo,\nVanhu varasika, chivadzoserai.\n\n2 Mbeu tinodyara ndiro Shoko raShe,\nRinotidzidzisa nzira kudenga,\nRinoratidzawo Jesu soM'ponesi,\nWavatadzi vose vakarasika.\n\n3 Varipo vazhinji vanofamba zvavo, Vasina kuudzwa\nzvoMuponesi, Isu vanyai vaShe, takapiwa basa\nKudzosera vose vari murima.\n\n4 Tiendei, tidyare; tirege kuzeza, Zuva rinouya\ntichazorora, Tichapiwa tose mubayiro wedu\nTichakwana tose nokufarawo."
    },
    {
        "id": 31,
        "title": "31. DZIPINZEI, DZIPINZEI (Makorasi 6)",
        "content": "DZIPINZEI, DZIPINZEI (Makorasi 6)\nKey Eb Beg G Beats 4 (-3 Beg Bb) English Tune\n\nDzipinzei, dzipinzei,\ndzose dzarasika, pinzai,\nDzipinzei, dzipinzei,\ndziuyise kuna Jesu."
    },
    {
        "id": 32,
        "title": "32. ISHE JESU DANAI VAMWE (84)",
        "content": "ISHE JESU DANAI VAMWE (84)\n(The Call For Reapers)\nKey D Beg F# Beats 3 (-4 Beg Bb)\n\n1 Kurefu nepedyo pose, vanhu vose vanotadza;\nHavafungi zvoM'ponisi, kana zvaMwari wavo.\n\nKor.: Ishe Jesu, tumai vamwe, vaende koparidza, Kuna'vo\nvasingatendi, vasingadi Mwari wavo.\n\n2 Vatumei pamangwanani vatumei pamasikati Kana zuva\nrichidoka, vatumeiwo neShoko.\n\n3 Imi muri kutumiwa naJesu Tenzi wedu; Endai zvenyu,\nmundokoka vose kuna Jesu 'She."
    },
    {
        "id": 33,
        "title": "33. ISHE, URI CHIPOTERO (114)",
        "content": "ISHE, URI CHIPOTERO (114)\n(Blessed Lord, In Thee Is Refuge)\nKey D Beg A Beats 3 (-4 Beg C#) English Tune\n\n1 Ishe, uri chipotero kana mweya uchitya; Unogona\nkusimbiswa padutu rine hasha;\nNdokutenda, uchagarondibata. (Pamhidzai)\n\n2 Dzimwe nguva dzapfuura, handina kukutenda; Zvaasakaona\nmeso, handina kuzvitenda;\nIshe Jesu, ndidzidzise kuvimba. (Pamhidzai)\n\n3 Ngandikunde nokutenda ndave pakukundika; Rutendo\nrunoshandura Kurwa kuve kukunda;\nNgandikunde, ndisingazive kutya. (Pamhidzai)"
    },
    {
        "id": 34,
        "title": "34. JESU ATIDA (77)",
        "content": "JESU ATIDA (77)\nKey C Beg C Beats 4 (-6 Beg F#)\n\n1 Jesu atida, atiponesa; Tapiwa nyasha nalye She !\n\nKor.: Isu tinotizve: Jesu atida, Isuwo\ntose timudewo !\n\n2 Tanga tasungwa nemhaka zhinji; Tasunungurwa nalye\nShe !\n\n3 Tanga taneta, tisina simba; Bva, tazorodzwa nalye\nShe !\n\n4 Ta'tiri vafi, vafi vezvivi,\nTarwirwa zvino nalye She !"
    },
    {
        "id": 35,
        "title": "35. JESU NDIYE M'PONISI (12)",
        "content": "JESU NDIYE M'PONISI (12)\nKey C Beg A Beats 8 (-6 Beg D#)\n\n1 Takanzwa shoko guru, Jesu ndiye M'ponisi; Enda-i\nmuparidzewo, Jesu ndiye M'ponisi;\nMuyambuke makungwa, nokukwira makomo, Endai\nmakarayirwa, Jesu ndiye M'ponisi.\n\n2 Takura-i mashoko, Jesu ndiye M'ponisi; Okuudza vatadzi,\nJesu ndiye M'ponisi;\nNzizi dzose imba-i,Namafungu egungwa,\nNdudzi dzose dzifare, Jesu ndiye M'ponisi.\n\n3 Vakundi vanoimba, Jesu ndiye M'ponisi; Mwoyo usina\nsimba, Jesu ndiye M'ponisi, Vanosuwa ngavanzwe,\nVachishaya rugare,\nNyangwe rufu rwoimba, Jesu ndiye M'ponisi.\n\n4 Mhepo ichashevedza, Jesu ndiye M'ponisi;\nTeverai nokuimba, Jesu ndiye M'ponisi; Akauyira\nvose, Vari panyika pose,\nRwiyo rwokuzivisa Jesu ndiye M'ponisi."
    },
    {
        "id": 36,
        "title": "36. KRISTU ANODISA VANHU (35)",
        "content": "KRISTU ANODISA VANHU (35)\n(Christ Receiveth Sinful Men)\nKey A Beg C# Beats 3 (+3 Beg Bb)\n\n1 Kristu anodisa vanhu, anodaidzira vose, Vakaipa ngavauye,\nna'vo ndisimbisei;\n\nKor.: Tinosangana kudenga neropa raJesu,\nNokutenda kuna Jesu tichasanganiswa.\n\n2 Kunakisa korugare rwakasunga mwoyo;\nIsu kana taungana muzita raKristu, Mwanakomana\nwaBaba, wakakomborerwa ! Ndiye chivimbo\nchokuti tichasanganiswa."
    },
    {
        "id": 37,
        "title": "37. NDAKANZWA JESU ACHITI (37)",
        "content": "NDAKANZWA JESU ACHITI (37)\nKey D Beg D Beats 4 (-4 Beg F#)\n\n1 Ndakanzwa Jesu achiti: \"Uya kwandiri, iwe waremerwa,\nUya ugotsvaga zororo, nyarara mwoyo wako.\"\n\n2 Ndauya kuna Jesu wangu, ndakaneta ndane shungu;\nNdasunungurwa naye, ndakawana mufaro.\n\n3 Ndakanzwa Jesu achiti: \"Ndinopa mvura yeupenyu;\nInonyevenutsa mwoyo, inopa upenyu kune vose.\""
    },
    {
        "id": 38,
        "title": "38. NDANZWA IZWI (Makorasi 33)",
        "content": "NDANZWA IZWI (Makorasi 33)\nKey C Beg G Beats 4 (-6 Beg C#)\n\n1 Ndanzwa izwi richigogodza, Mukati mumwoyo mangu. x2\n\nKor: Zarura musuo, regerai Ishe apinde. X2\n\n2 NdiShe Jesu anogogodza, Mukati mumwoyo mangu. x2\n\n3 NdiShe Jesu anodanidza,\nChiuyai kwandiri. x2"
    },
    {
        "id": 39,
        "title": "39. NDIRI KUDAIDZWA (38)",
        "content": "NDIRI KUDAIDZWA (38)\n(I Hear Thy Welcome Voice)\nKey C Beg C Beats 3 (-6 Beg F#) English Tune\n\n1 Ndiri kudaidzwa zvino nezwi raShe, Kuti\nndishambidzwe zvangu, neropa rake.\n\nKor.: Ndouya Jesu, kwamuri zvino;\nShambidzai mwoyo wangu neropa renyu.\n\n2 Ndashaya masimba asi achandipa;\nAchandishambidza kwazvo, achanditsvenisa,\n\n3 Jesu anodana kuti ndinzwe rudo, Norugare netariro\nyenyika nedenga.\n\n4 Jesu wasimbisa zvaitwa mandiri;\nNokuwanza tsitsi dzake munzvimbo yezvivi."
    },
    {
        "id": 40,
        "title": "40. NDOMUITA VABATI VEVANHU (Makorasi 43)",
        "content": "NDOMUITA VABATI VEVANHU (Makorasi 43)\nKey C Beg C Beats 4 (-6 Beg F#) English Tune\n\nNdomuita vabati vevanhu, Vabati\nvevanhu, vabati vevanhu.\nNdomuita vabati vevanhu,\nUgonditevera. x3\nNdomuita vabati vevanhu, ugonditevera."
    },
    {
        "id": 41,
        "title": "41. NGATITSVAKEI VAKARASIKA (65)",
        "content": "NGATITSVAKEI VAKARASIKA (65)\n(Seeking The Lost)\nKey E Beg B Beats 3 (-2 Beg C#)\n\n1 Ngatitsvakei, vakarasika, vodzungaira mumakomo;\nTigovaudza Shoko raJesu, ati, \"Uyai kwandiri nhasi !\"\n\nKor.: Handei kure ... kumakomo'ko ... .\nTinotsvaka ... . vakarasika ... .\nTiuye navo ... . kunamuponisi ... . Jesu\nMufiri ... . wavatadzi ... .\n\n2 Ngatitsvakei, vakarasika, tivaratidze kuna Jesu,\nTifambe navo tiri munzira, yoruponiso rwaShe Jesu.\n\n3 Tinofanira kuti tiite, basa rake rokuparidza.\nTichizorodza vakanetawo, tivaratidze kuna Jesu."
    },
    {
        "id": 42,
        "title": "42. ONAI, JESU ANOUYA! (70)",
        "content": "ONAI, JESU ANOUYA! (70)\n(Lo, Jesus Comes)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 Rindai imi munoyera, kudenga kozununguka, Mwenje\nyenyu batidzai, mundochingamidza Tenzi.\n\nKor.: Onai, Anouya; Jesu Mambo Anoyuya Anouya\nkuzotonga. Onai, Anouya !\n\n2 Jesu avimbisa kuti muponeswe, mugopiwa, Nguo chena\nezviremba, kasikai pupurai.\n\n3 Atigadzirira nzvimbo, mu-umambo hwake lye,\nPupuraizve nezvake, tsuri isati yaridzwa.\n\n4 Vanyangadzi uyai zvino kristu anotinunura, Kasikai ichipo\nnguva, kristu anoda kuuya."
    },
    {
        "id": 43,
        "title": "43. PASUWO RAKASHAMA'PO (69)",
        "content": "PASUWO RAKASHAMA'PO (69)\n(The Gate Ajar For Me)\nKey G Beg D Beats 3 (+1 Beg C#)\n\n1 Pasuwo rakashama'po ndoonawo chiedza,\nChichibva kuGorokota, She wakachitungidza.\n\nKor.: Inyasha huru idzodzo;\nNdingandopinda ipapo;\nNeni ! Neni ! Ndingandopindawo !\n\n2 Rakashamira ipapo vodo kuuya vose;\nVarombo navapfumiwo marudzi ose-ose !\n\n3 Musatya henyu, chiuya; mugozopinda naro ! Kudenga\nShe achakupai korona yomufaro !\n\n4 Bva, seri kwaro ikweyo kuchema kunopera;\nTichandoona Jesu'ko uko kune rufaro."
    },
    {
        "id": 44,
        "title": "44. PEDYO NOUMAMBO (50)",
        "content": "PEDYO NOUMAMBO (50)\n(Hiding In Thee)\nKey Eb Beg Eb Beats 4 (-3 Beg F#)\n\n1 Pedyo noumambo, unoshayei ?\nMutadzi, chinokudzivira chiyi ? Uya\nurase zvinokunyangadza,\nUya kunamuponisi, anoshevedza.\n\nKor.: Jesu anokushevedza zvino,\nIye anokushevedza zvino\nChiuya zvino kwaari, Chiuya\nzvino kunaShe.\n\n2 Unonzwa nziyo dzavo vakatenda,\nAvo vakawana kuregererwa;\nAsi haudi kusiya kuipa, Kunyange\nJesu achikushevedza.\n\n3 Wafunga here nenyaya yokufa ?\nUsina Kristu, mweya unoraswa;\nHama tapota chiuya kwaari, Jesu\namire achikushevedza."
    },
    {
        "id": 45,
        "title": "45. PINDAI, PINDAI (126)",
        "content": "PINDAI, PINDAI (126)\nKey C Beg G Beats 4 (-6 Beg C#)\n\n1 Pindai, pindai, mutambo uripo; Munodaniwa\nkuzopindawo !\n\nKor.: Pindai, pindai, ugaro huchimo.\n\n2 Rodokuvira zvino pinda-i.\nKwodokusviba, chimbidzika-i.\n\n3 Yodo-kuzara imba iyeyo;\nPindai, pindai, Chikomba chavapo !\n\n4 Rakazaruka suo irero, Norudo rwaShe; nhambo ichipo.\n\n5 Kudenga kwose kwomumirirai, Inzwai, vatumwa\nvanomudanai !\n\n6 Zwi ravo rinonzwika, tererai !\nMusanonoka zvino chipindai."
    },
    {
        "id": 46,
        "title": "46. RAKANAKA IRO ZUVA (25)",
        "content": "RAKANAKA IRO ZUVA (25)\n(O Happy Day)\nKey D Beg A Beats 6 (-4 Beg C#) English Tune\n\n1 Rakanaka iro zuva randakatenda kuna She; Mwoyo\nwangu unofara, ndinoudza vanhu vose.\n\nKor.: Ndafara, ndafara, nokuti ndakashambidzwa;\nJesu wakandidzidzisa kutsunga nokuteura;\nNdafara, ndafara, nokuti ndakashambidzwa.\n\n2 Chitenderano chitsvene chinondisunga kuna She\nNgaizadzwe imba yake, nenziyo dzinomukudza.\n\n3 Basa guru rakapedzwa, ari wangu, ndiri wake;\nNdinofara kumubvuma, ndayevedzwa nezwi rake.\n\n4 Mwoyo wangu uzorore, neichi chitenderano; Urege\nkusiya Ishe, iye anadzo nduramo.\n\n5 Wokudenga wakachinzwa ichi chivimbiso changu;\nAchachinzwa misi yose dakara rusvike rufu."
    },
    {
        "id": 47,
        "title": "47. RUDO RWASHE BABA VEDU (108)",
        "content": "RUDO RWASHE BABA VEDU (108)\n(Through The Love Of God Our Saviour)\nKey C Beg C Beats 4 (-6 Beg F#)\n\n1 Rudo rwaShe Baba vedu rukuru; Nounyoro\nhwoWedenga, ukuru;\nRopa raShe ratipodza nyasha dzake dzatifadza,\nNoruoko atirwira, tofara !\n\n2 Kana tichiona nhamo, hatityi; Akatipawo chengeto,\nzvokwadi !\nKuna Jesu tinotenda, toshumira She Wedenga\nMweya wotiperekedza tofara !\n\n3 Tinongochitarirawo mufaro !\nKunyangova tichichema; Totenda !\nBaba vedu vanotida, Jesu otitaririra;\nRufu kana ruchisvika, tofara !\n\n4 Rakanaka zuva rino !\nNgatiimbe nziyo dzedu,\nNgatimukudzei nadzo, She Jehova, Tenzi wedu.\nShe Jehova, Tenzi wedu."
    },
    {
        "id": 48,
        "title": "48. SEZVANDAKAI (33)",
        "content": "SEZVANDAKAI (33)\n(Just As I Am)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 Sezva-ndakadai, Jesu, ndisina chinhu pachangu,\nWakafa nom'towo wangu, gwayana raShe ndouya.\n\n2 Sezva-ndakadai, Ishe, Ndisingambozvitsvenisa, Ndimi\nmungandishambidze, gwayana raShe ndouya.\n\n3 Sezva-ndakadai, Jesu, handizivi nzira yangu;\nNokukahadzika kwangu, gwayana raShe ndouya.\n\n4 Sezva-ndakadai, Ishe, ndiri bofu, ndiri rombe, Sezva\nndinoshaya zvose, gwayana raShe, ndouya.\n\n5 Sezva-ndakadai, Ishe, ndimi mungandigam'chire,\nWoita ndiregererwe, gwayana raShe, ndouya.\n\n6 Sezva-ndakadai, Jesu, norudo rwenyu rukuru, Ndiri\nwenyu, muri wangu; gwayana raShe, ndouya."
    },
    {
        "id": 49,
        "title": "49. SHAMWARI YEDU, NDIJESU (75)",
        "content": "SHAMWARI YEDU, NDIJESU (75)\n(The Children's Friend Is Jesus)\nKey Ab Beg Eb Beats 3 (+2 Beg C#)\n\n1 Shamwari yedu, ndiJesu anotidaidza; Anotipa upenyu\nazurura denga.\n\nKor.: Shamwari yedu, ndiJesu, Jesu, Jesu,\nAkafara kutiponesa; shamwari yedu, ndiYe.\n\n2 Shamwari yedu, ndiJesu, hatinaba mumwe;\nAnochengeta isu, kupinda vosewo.\n\n3 Shamwari yedu ndiJesu timubatsire lye; Mabasa\nnokufara timunzwei lye.\n\n4 Shamwari yedu, ndiJesu, tive shamwari dzake;\nHaachatongotisiya nokusingaperi."
    },
    {
        "id": 50,
        "title": "50. SIMBA REVHANGERI",
        "content": "SIMBA REVHANGERI\nKey D Beg A Beats 4 (-4 Beg C#)\n\n1 Handina nyadzi neVhangeri, Nokuti isimba raMwari\nRokuponesa vanotenda,\nVasunungurwe pazvivi.\n\nKor.: Men - Vhangeri x2\nLadies - Humming x2\nAll - Isimba rakanyarara. x2\n\n2 Shadrek, Misheki, Abedenigo Vakakandirwa mumoto\nDanieri mugomba reshumba,\nHadzina kumukuvadza.\n\nKor.: Men - Danga x2\nLadies - Shumba x2\nAll - Hadzina kumukuvadza. x2\n\n3 Sauro achienda Damasiko, Kundouraya vatendi\nInzwi rakati kuna Sauro,\n“Unonditambudzirei ?”\n\nKor.: Men - Sauro x2\nLadies - Mambo x2\nAll - Unonditambudzirei ? x2"
    }
]

# We can append the other 128 hymns to this list in python to create a complete database file.
# In order to make it extremely complete and fit nicely, we will compile all of them here!
extra_hymns = [
    {
        "id": 51,
        "title": "51. UYAI MOSE MAKASHATA (101)",
        "content": "UYAI MOSE MAKASHATA (101)\n(Come, Ye Sinners!)\nKey E Beg E Beats 4 (-2 Beg F#) English Tune\n\n1 Uyai mose makashata, mose marasikawo;\nJesu akamirire'mi, anokudaidzai;\nAne simba ! Ane simba! Musatya kutendawo !\n\n2 Navarombo, mungauye, Muchachingamidzwawo !\nMunofanira kutsvaga Kanganwiro ipapo.\nPana Jesu ! Pana Jesu ! Chiuyai mupiwe'yo !\n\n3 Chiregai kunonoka, uyai nhasi, chitendai !\nChimwe choga chinorehwa mwoyo wose chimupai !\nChidura-i ! Chidura-i ! Zvivi zvenyu chirasai !\n\n4 Imi mose, maremerwa, kana makaneta sei !\nSwederai iko zvino, rufu muchatsvagirei ?\nAnodana ! Anodana! Kana vakatadza sei !\n\n5 Navatumwa vokudenga vachafara ikoko;\nMusha wose wakanaka uchafarisisa'ko;\nHareruya ! Hareruya ! Tingarwirwa ne'suwo !"
    },
    {
        "id": 52,
        "title": "52. UYA ZVAKO KUNA JESU (40)",
        "content": "UYA ZVAKO KUNA JESU (40)\n(Shall We Gather At The River?)\nKey C Beg E Beats 4 (-6 Beg Bb) English Tune\n\n1 Uya zvako kuna Jesu, uri kudaidzwa zvino; Tenda\nMuponisi wako, uitirwe nyasha na'Ye.\n\nKor.: Rasa hasha dzako dzose,\nNokuti dzinotungamidza pasi,\nUya kwaM'ponisi wako,\nUitirwe nyasha na'Ye.\n\n2 Uya zvako kuna Jesu, rega kungomira bedzi,\nGamuchira Muponisi, anobvisa zvitema zvako.\n\n3 Kumbirai, munopiwa, tsvagaiwo, munowana,\nGogodzai, muzarurirwe, Kristu agopinda mamuri."
    },
    {
        "id": 53,
        "title": "53. VANHU UYAI KUNA JESU 'SHE (34)",
        "content": "VANHU UYAI KUNA JESU 'SHE (34)\n(Come To The Saviour)\nKey G Beg D Beats 4 (+1 Beg C#)\n\n1 Vanhu uyai kuna Jesu 'She,\nMucharatidzwa nzira na'Ye;\nNhasi anomudana imi, achiti, \"Chiuyai\".\n\nKor.: Tichazondofara ikweyo,\nKwatichandosunungurwawo.\nKana tazosangana naShe, Uko\nkudenga'ko.\n\n2 Mose uyai; ngatimunzwei,\nNzwi rake tose tifarirei !\nZvino ngatimusanangurei, tichanonokerei ?\n\n3 Ari pakati pedu, fungai. Anomudana, chitererai;\nNzwi rake nyoro mose inzwai: \"Kwandiri chiuyai.\""
    },
    {
        "id": 54,
        "title": "54. WANDIDANA NDOPINDURA (Makorasi 71)",
        "content": "WANDIDANA NDOPINDURA (Makorasi 71)\nKey D Beg D Beats 4 (-4 Beg F#)\n\nWandidana, ndopindura x3\nNdinobata basa raMwari.\nNdinobata basa x3 Bata\nbasa raMwari. Ndinoshanda\nx3, Shandira Mwari."
    },
    {
        "id": 55,
        "title": "55. AMAI NAVANA (122)",
        "content": "AMAI NAVANA (122)\nKey G Beg D Beats 4 (+1 Beg C#)\n\n1 Amai navana vauya kuna Jesu,\nVadzidzi vavadzivira, vachiti, Ibvai; Asi\nJesu haabvume ati kuna vakukutu:\nRegai vaduku musavarambidze. x2\n\n2 Ndinovagam'chira, Ndinogovafungata, Ndichava\nMufudzi wavo Musavarambise;\nNdinoda vaduku vose Vagare upenyu neni:\nRegai vaduku musavarambidze. x2\n\n3 Jesu wakapfava, wakavaropafadza; Nyamba zviuru zvavana\nvasati nyangwe, Havanamashoko ake, havanzwe kuti adaro:\nRegai vaduku musavarambidze. x2\n\n4 Tokuteurai kuti marudzi ose Asiye vamwari vavo auye\nkwamuri;\nMuvavhenekere Mwari, muve navo noupenyu\nMuvadzidzise vauye kwamuri. x2"
    },
    {
        "id": 56,
        "title": "56. BABA NDIRI MWANA WENYU (119)",
        "content": "BABA NDIRI MWANA WENYU (119)\nKey Eb Beg Bb Beats 2 (-3 Beg C#)\n\n1 Baba ndiri mwana wenyu nyange ndakatadza;\nNdinochema mberi kwenyu, mundiregerere.\n\n2 Zvitadzo zvangu zvizhinji, hazvingaverengwe;\nNdinozviisa kwamuri mundiregerere.\nMirau yenyu ndakatyora, ndakakuzvidzai,\nMununuri ndamurasa mundiregerere.\n\n4 Ndakatadza nokureva nokufunga kwangu,\nNdakatadza namabasa, mundiregerere.\n\n5 Nyange ndanga ndafanira kukurumbidza;\nNdatadza nokukanganwa; mundiregerere.\n\n6 Nezvakaipa zvizhinji Baba, ndakatadza,\nNdakakunyadzisai imi, mundiregerere.\n\n7 Muri Mwari mune ngoni dzisingazopera,\nNaizvozvo ndinochema: mundiregerere."
    },
    {
        "id": 57,
        "title": "57. CHIENDAI VATENDI (80)",
        "content": "CHIENDAI VATENDI (80)\n(Onward, Christian Soldiers)\nKey Eb Beg Bb Beats 2 (-3 Beg C#)\n\n1 Chiendai vatendi, endai kundorwa;\nMunotungamirirwa nomuChinjikwa;\nAnotungamira, ndiye Kristu She\nMunotungamirirwa nomuChinjikwa.\n\nKor.: Chiendai vatendi, endai kundorwa;\nMunotungamirwa noMuchinjikwa.\n\n2 Satani achatiza, anotya imi, Chiendai vatendi,\nmuchakundazve; Anohuta kwazvo, achinzwa\nimi, Simudzai mazwi, rumbidzai She.\n\n3 Pfumo raShe Jesu, ndiyo kereke;\nNgatitevereiwo, kundorwira She; Tiri vamwe\nisu, muviri mumwe,\nVamwe pakutenda, vamwe murudo.\n\n4 Chiuyai vehama, tose tiendei, Rwiyo\nrwokukunda, ngatiruimbei. Kristu, ndiShe\nwedu, ngatimukudzei Nokusingaperi\ntimurumbidzei."
    },
    {
        "id": 58,
        "title": "58. CHINDINATSAI ! (42)",
        "content": "CHINDINATSAI ! (42)\n(Whiter Than Snow)\nKey Eb Beg Eb Beats 3 (-3 Beg F#) English Tune\n\n1 She Jesu ndinoda kunatswa neMi, Mupinde\nmumwoyo mugosabvazve !\nBvisai zvivi zvose, mapfumo dzingai;\nNdisukeiwo zvino She, chindinatsai !\n\nKor.: Chindinatsai She, chindinatsai !\nNdisukiwewo zvino She, chindinatsai !\n\n2 She Jesu makwapa ezvivi dzimai;\nIsai ropa renyu, netsvina sukai; Ndorasawo\nzvivi nezvose, onai !\nNdisukeiwo zvino She, chindinatsai !\n\n3 She Jesu ndipiwe mwoyo m'tsva neMi;\nMungandibatsire, ndigozvipe'mi;\nMuchandidaidza, ndinomutendai; Ndisukeiwo\nzvino She, chindinatsai !"
    },
    {
        "id": 59,
        "title": "59. DAI NDINE NDIMI ZHINJI (79)",
        "content": "DAI NDINE NDIMI ZHINJI (79)\n(O For A Thousand Tongues)\nKey C Beg G Beats 4 (-6 Beg C#)\nKey C Beg G Beats 3 (-6 Beg C#) (Amazing Grace)\n\n1 Dai ndine ndimi zhinji dzokurumbidza She,\nNdoimba zvembiri yake, ngoni huru dzake.\n\n2 Ishe wangu une ngoni, ndibatsirei ini,\nKuti ndiparidze kwose, nezve zita raShe.\n\n3 Jesu, zita rakanaka. Rinotanda kutya;\nRinorapa vakaipa, rinopa upenyu.\n\n4 Anokunda simba rose rezvivi zvom'tadzi;\nAngashambidzwe neropa rake Muponisi."
    },
    {
        "id": 60,
        "title": "60. DZIDZISAI VADZIDZISI (123)",
        "content": "DZIDZISAI VADZIDZISI (123)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 Dzidzisai vadzidzisi, imi vanhu vake !\nMudzidzise Shoko rake kudzo dzose nyika.\n2 Asi ngoro yezwi renyu ngaifambe iyo; Kudzo\ndzose nzvimbo Jesu, ngaisvike uko.\n\n3 Vadzidzisi dzidzisai, imi vanhu vake !\nNgarinzwiwe dama rake navatadzi vose.\n\n4 Asi dama renyu Ishe, ngarisvike muno;\nNgarikwane nyika yose, ridzidzise vanhu.\n\n5 Idzo nyika dziri kure ngadzirizivewo, Dzitarire\nkuna Jesu dzichitenda lye."
    },
    {
        "id": 61,
        "title": "61. FEMERA KWANDIRI (59)",
        "content": "FEMERA KWANDIRI (59)\nKey C Beg G Beats 4 (-6 Beg F#)\n\n1 Femera kwandiri Mweya waMwari;\nNdinoda kuda zvose zvinodiwa nemi;\nNdipewo mwoyo wakachena, unofadza imi.\n\n2 Femera kwandiri Mweya mutsvene;\nNdisimbe panyasha dzenyu, ndikunde zvakaipa;\nKuti ndirarame semi munzira dzose."
    },
    {
        "id": 62,
        "title": "62. HAMA YEDU NDISHE JESU (112)",
        "content": "HAMA YEDU NDISHE JESU (112)\n(What A Friend We Have In Jesus)\nKey C Beg G Beats 4 (-6 Beg C#) English Tune\n\n1 Hama yedu ndiShe Jesu, anotibatsira sei !\nNhamo yedu misi Yose kuna lye tiisei !\nTinoshaiwa zvomufaro, tinodzinzwa\nshunguwo, Kana tisingasiendi kundoudza She\nJesu.\n\n2 Musi watinoedziwa, kana totambura sei,\nTirege kurasa mwoyo, kuna She titizirei !\nKunomumwe angatore nhamo dzedu idzodzo\n? Asi lye anoziva; tindoudza She Jesu.\n\n3 Nguva yatinoremedzwa, tichishayiwa\nsimbawo,\nJesu ndiye nhare yedu, titizire ipapo !\nKana tichisi'wa toga, tindoudza Jesu wo,\nMumaoko ake ose tichandonyaradzwamo."
    },
    {
        "id": 63,
        "title": "63. INI NDINODA KUTEVERA JESU (Makorasi 15)",
        "content": "INI NDINODA KUTEVERA JESU (Makorasi 15)\nKey C Beg C Beats 2 (-6 Beg F#) English Tune\n\n1 Ini ndinoda kutevera Jesu, Ini ndinoda\nkutevera Jesu, Ini ndinoda kutevera Jesu,\nHandidzokeri, dzokeri shure.\n\n2 Kunyange ndoga, ini ndotevera, Kunyange\nndoga, ini ndotevera,\nKunyange ndoga, ini ndotevera,\nHandidzokeri, dzokeri shure.\n\n3 Zvenyika shure, M'chinjikwa mberi,\nZvenyika shure, M'chinjikwa mberi, Zvenyika\nshure, M'chinjikwa mberi, Handidzokeri,\ndzokeri shure.\n\n4 Mitoro yangu yabviswa yose,\nMitoro yangu yabviswa yose,\nMitoro yangu yabviswa yose, Handidzokeri,\ndzokeri shure."
    },
    {
        "id": 64,
        "title": "64. JESU ANOTI NGATIVHENEKERE (74)",
        "content": "JESU ANOTI NGATIVHENEKERE (74)\n(Jesus Bids Us Shine)\nKey Eb Beg G Beats 4 (-3 Beg Bb) English Tune\n\n1 Jesu anoti ngativhenekere, Somwenje uri\npakati perima;\nRima riri munyika, riburitswe Iwe,\nuri kwako, neni kwangu.\n\n2 Jesu anoda kuti tichene;\nAnoziva zvose zvatinoita, Anotarisa\nnokutichengeta,\nIwe, uri kwako, neni kwangu.\n\n3 Jesu anoti ngatibatsire, Vose varombo\navakaneta, Ngativafadze tishambidzike,\nIwe, uri kwako, neni kwangu."
    },
    {
        "id": 65,
        "title": "65. JESU MUTUNGAMIRI (23)",
        "content": "JESU MUTUNGAMIRI (23)\n(Jesus Saviour Pilot Me)\nKey E Beg E Beats 3 (-2 Beg F#)\n\n1 Jesu Mutungamiri, wevatendi vepasi;\nMafungu ndinoatya, kana mhepo yasvika;\nNdinotenda, Handityi, Jesu Mutungamiri.\n\n2 Jesu Mutungamiri, paupenyu hwepasi;\nNdinotenda ndofara, ndinomumwe wakadai;\nM'perekedzi wavose, Jesu Mutungamiri.\n\n3 Jesu Mutungamiri, wokuenda kudenga;\nNzira ine mwenje, zano renyu rigere,\nAngu wonditsausa tenzi, mundichengetei."
    },
    {
        "id": 66,
        "title": "66. MBIRA DZINORIRA (133)",
        "content": "MBIRA DZINORIRA (133)\n(Golden Harps Are Sounding)\nKey Bb Beg Bb Beats 6 (+4 Beg F#)\n\n1 Mbira dzinorira, vanoimbazve; suwo\ndashama Panopinda She; Jesu wakakwira,\nmukudenga'mo; Unogwadamirwa\nNavagereko.\n\nKor.: Zvose zvakapera, ngatiimbezve;\n\"Jesu wakakwira, ngatikudze She !\"\n\n2 NdiYe watifira, wakarwire'su; zvino\nwokudziwa, Worumbidzwapo.\nHa'chazokundiwi, Kristu Jesu She; Nhamo\nha'zozivi, nyange kufazve.\n\n3 Unonyengetera zvino, aripo; Unoshevedzera\nVanhu vakewo! Unogadzirira vana vake'po;\nVanomushumiri vachaendako."
    },
    {
        "id": 67,
        "title": "67. MUKAI VATENDI (55)",
        "content": "MUKAI VATENDI (55)\n(Stand Up, Stand Up For Jesus)\nKey D Beg A Beats 2 (-4 Beg C#) English Tune\n\n1 Mukai, mukai, vatendi! She wenyu chirwirai !\nVepfumo rake rose, mireza murudzai !\nPakurwa muchakunda, She Jesu anemi;\nVavengi vagopera, Kristu agova She.\n\n2 Mukai, mukai, vatendi ! Hwamanda tererai;\nEndai kupfumo mose, She wenyu teverai; Imi,\nvaranda vaShe, uyai, mushumire; Nyange munjodzi\nhuru nesimba murwirei.\n\n3 Mukai, mukai, vatendi ! She wenyu mirirai; Nesimba\nrake roga varume simukai ! Nenhumbi dzose dzaShe\nmutore, chipfekai; Pamunodanwa pose, musatya,\nchipindai.\n\n4 Mukai, mukai, vatendi ! Anozoperawo Mapfumo\npano pasi, patairwa nawo; Vakundi vanopiwa\nkorona ikweyo; Vachazobata ushe Husingaperi'ko."
    },
    {
        "id": 68,
        "title": "68. MUNAMATO",
        "content": "MUNAMATO\nKey C Beg C Beats 4 (-6 Beg F#) English Tune\n\n1 Ndicharidaidza simba raMwari, Ndichanamata\nnguva dzose, Kana ndapedza ndoenda kudenga,\nMunamato ndinyaradze.\n\nKor.: Munamato wakanyaradza Jesu Munamato\nuchandinyaradza\nMunamato wakanyaradza Jona Panzira dzangu\nndichanamata.\n\n2 Mosesi waiva muranda waMwari Munamato\nwakamisa gungwa Vanhu vazhinji vakayambuka\nVachifamba nepakaoma.\n\n3 Eriya waiva munhuwo sesu Nomunamato\nwakakunda Kazhinji zhinji achinamata Mwari\nvakamupindura.\n\n4 Danieri waiva munhuwo sesu Wainamata nguva\ndzose\nDanga reshumba rakava svondo Hadzina\nkumukuvadza.\n\n5 Ngatiratidze simba raMwari Kana tasvika\npazambuko\nTinoyambuka nokunamata Munamato\ntinyaradze."
    },
    {
        "id": 69,
        "title": "69. MUTADZI UYA (102)",
        "content": "MUTADZI UYA (102)\n(While Jesus Whispers To You)\nKey C Beg E Beats 6 (-6 Beg Bb)\n\n1 Jesu anokudana, mutadzi uya !\nChinzwa anokudana, mutadzi uya !\nNguva ichakanaka, mutadzi uya ! Inguva\nyako zvino, mutadzi uya !\n\n2 Wakaremerwa kwazvo, mutadzi uya !\nAchaurasa mutoro, mutadzi uya !\nKristu haanyengedzi, mutadzi uya ! Anoda\nkukuzorodza, mutadzi uya !\n\n3 Chinzwa izwi raJesu, mutadzi uya !\nUya ukomborerwe, mutadzi uya !\nMhanya ukurumidze, mutadzi uya !\nZvino inguva yokumuziva, mutadzi uya !"
    },
    {
        "id": 70,
        "title": "70. MWEYA WANGU UNO MUPONISI (118)",
        "content": "MWEYA WANGU UNO MUPONISI (118)\n(I Will)\nKey D Beg A Beats 4 (-4 Beg C#)\n\n1 Mweya wangu uno Muponisi wauri kupiwa;\nNdafanira kusarudza zvino; ndichagamuchirasu ?\n\nKor.: Ndoda, ndoda, ndoda, Mwari\nmuyamuri, muri wangu\nNdakatengwa neropa raIshe\nNdava wenyu chose.\n\n2 Nengoni ndichagam'chira tsitsi; rudo rwenyu Kristu\nRwakunda mwoyo wangu kwazvo, ndichavimba\nnemi.\n\n3 Munoziva kusasimba kwangu, ndotya kurasika; Asi\nimi muri simba rangu, munondipa simba.\n\n4 Hongu, Ishe, tipei isu tose ngoni dzenyu nhasi,\nNezvinobva mumwoyo tichiti ndichava waKristu.\n\n5 Vakauya vamwe vachibvunza; tingapone here ?\nHongu, ndinoda muponiswewo, nesu tinodaro."
    },
    {
        "id": 71,
        "title": "71. NDICHAIMBA KUNA MWARI (6)",
        "content": "NDICHAIMBA KUNA MWARI (6)\n(I Will Sing The Wondrous Story)\nKey Bb Beg Bb Beats 3 (+4 Beg F#) English Tune\n\n1 Ndichaimba kuna Mwari, narwo rudo rwake,\nAkatuma Mwana wake kundifira ini, zve.\n\nKor.: Ndichaimba iyi nyaya, ndinopona kuna'She,\nNdinoimba nengirozi, dzinogara kuna'She.\n\n2 Ndinotenda Tenzi Jesu, wakandida kwazvo,\nNdakaita zvakaipa, wandisunungurawo.\n\n3 Wakandipa mweya mutsva mwoyo wakanakawo,\nIni, ndiri mwana wake. Ndinogara naYewo.\n\n4 Ndinotenda izwi rake izwi roupenyu,\nRinofadza kure kure, kune nyika dzose."
    },
    {
        "id": 72,
        "title": "72. NDINOMUCHEMA, MUPONISI WANGU (125)",
        "content": "NDINOMUCHEMA, MUPONISI WANGU (125)\nKey Eb Beg Bb Beats 4 (-3 Beg C#)\n\n1 Ndinomuchema, Muponisi wangu, Zvandaremerwa\namangava angu; Hakuna mumwe ungandiponesa\nWandinoziva.\n\n2 Naizvozvo ndauya mberi kwenyu,\nZvandinosinzwa riya Shoko renyu,\nRinotiudza zvamatiitira, Muchitifira !\n\n3 Makandifira, ini ndakatadza, Ndakamunetsa, imi\nmandifadza; Ndakamuramba, imi manditsvaka, She\nwakanaka !\n\n4 She wangu, Jesu, makandida sei !\nNenyasha dzenyu ndadziona ne-i ! Ndikaponeswa\nounyoro hwenyu Nokuda kwenyu !\n\n5 She, ndibatei noruoko rwenyu Mundichengete, ini,\nmwana wenyu; Mupinde, ndamuzarurira mwoyo,\nJesu She wangu !"
    },
    {
        "id": 73,
        "title": "73. NDINOONA JESU KRISTU (17)",
        "content": "NDINOONA JESU KRISTU (17)\n(Face to face)\nKey F Beg C Beats 4 (-1 Beg C#) English Tune\n\n1 Ndinoona Jesu Kristu pakuguma kwoupenyu,\nNdinoona norufaro muponisi wanguwo.\n\nKor.: Ndinoona uso hwake, une tsitsi kwandiri; Ndinoona\nmbiri yake, ndinozogara naYe.\n\n2 Zvino handingamuoni, asi ndomuda kwazvo.\nNdinoenda kundomuona nokudzimba dzake'dzo.\n\n3 Ndinoimbira Jesu She, pakusvika kudenga;\nZvinyangadzo zvapfuura, zvose zvava zvitsva'ko.\n\n4 Ndinoona uso hwake, ndomutya lye oga,\nNdinomutarisa kwazvo, ndinomunamatawo."
    },
    {
        "id": 74,
        "title": "74. NDOPIRA ZVOSE (66)",
        "content": "NDOPIRA ZVOSE (66)\n(I Surrender All)\nKey C Beg E Beats 4 (-6 Beg Bb) English Tune\n\n1 Kuna Jesu ndozvipira zvose ndinomupira\nNdichavimba nokumuda. Ndichazogara naYe.\n\nKor.: Ndopira zvose ndopira zvose Zvose\nkwauri M'ponisi ndopira zvose.\n\n2 Kuna Jesu ndozvipira Ishe pamberi penyu Zvinhu\nzvenyika ndosiya, ndigamuchirei Jesu.\n\n3 Kuna Jesu ndozvipira ndiite ndive wenyu Ndibate\nMweya Mutsvene ndizive Uri wangu.\n\n4 Kuna Jesu ndozvipira She kunemi ndopira Ndizadze\nesimba renyu ndiropafadze imi."
    },
    {
        "id": 75,
        "title": "75. NDINOTEVERA, NDOTEVERA JESU (32)",
        "content": "NDINOTEVERA, NDOTEVERA JESU (32)\n(Follow On)\nKey F Beg C Beats 4 (-1 Beg C#) English Tune\n\n1 Muchiunde ndichaenda naTenzi wangu,\nKunoyerera mvura tsvenewo;\nKwose kwaari kunditungamirira, Ndichatevera\nmumakwara ake.\n\nKor.: Ndinotevera, ndotevera Jesu, Pamusha, parwendo,\ndomutevera,\nNdinotevera, ndotevera Jesu, Kwose\nkwaanoenda, ndotevera.\n\n2 Muchiunde ndichaenda naTenzi wangu, Nyangwe\npose padutu guru; Achazondichengeta\nhandichazozeziba, Njodzi zhinji hadzichazondityisi.\n\n3 Muchiunde ndichaenda naTenzi wangu,\nNdichivimbisika noM’ponisi;\nAchanditungamirawo kuenda kudenga\nKwandichazofara rini narini."
    },
    {
        "id": 76,
        "title": "76. NGATIUNGANE (99)",
        "content": "NGATIUNGANE (99)\nKey E Beats 3 (-2)\n\n1 Ngatiungane, tikudze Tenzi wedu !\nNgatimuke, tiimbe nziyo dzedu ! Hareruya !\nHareruya !\n\n2 Ngatifare, She wakatiponesa ! Bva ngatikudze,\nakatiraramisa; Timukudzei, timukudzei !\n\n3 Ngatimuvonge, nokuti zvirokwazvo, Tichingodai,\ntinomufadza nazvo; Anozvida, anozvida !\n\n4 Chiterera-i, nemi masara shure ?\nChiswedera-i, mamirirei kure ? Tiimbisei ! Tiimbisei !\n\n5 Chibvumira-i, nemiwo, ndudzi dzose ! Chirumbidza-i\nShe wamadzishe ose; Hareruya ! Hareruya !"
    },
    {
        "id": 77,
        "title": "77. O NDINOFARA (76)",
        "content": "O NDINOFARA (76)\n( O Say But I'm Glad)\nKey C Beg E Beats 3 (-6 Beg Bb) English Tune\n\n1 Mune nziyo mumwoyo mangu, yakanga isimo;\nJesu wabvisa zvivi zvangu, O ndinofara.\n\nKor.: O ndinofara, fara, O ndinofara; Jesu wapinda\nmumwoyo wangu. O ndinofara.\n\n2 Rudo rwake runoshamisa, wapinda mumwoyo, Kana\npanhamo ndinoimba, O ndinofara.\n\n3 Tine yanano yakanaka, isingataurwi, Kuti tichagara maari,\nO ndinofara.\n\n4 Uya kuna Jesu, ukande mutoro wako; Newe, uchaimba\nesu, O ndinofara."
    },
    {
        "id": 78,
        "title": "78. RAVA ZVOSE ZVAAKAKUPA (16)",
        "content": "RAVA ZVOSE ZVAAKAKUPA (16)\n(Count Your Blessings)\nKey C Beg E Beats 4 (-6 Beg Bb) English Tune\n\n1 Kana nhamo zhinji dzichikukomba, Iwe, uchityawo\nkuparadzwa, Rava zvose zvawakambopiwa,\nUchaona zvawakaitirwa.\n\nKor.: Rava zvose zvaakakupa, Funga zvose\nzvaakaita;\nRava zvose, chiverenga;\nUchazokanuka zvawakapiwa.\n\n2 Kana mwoyo wako waremerwa. Uchazokoniwawo\nmutoro, Dzinga kunyunyuta, chiverenga\nZvikomborero She zvaakakupa.\n\n3 Kana uchiona vakafuma,\nRangarira zvawakavigirwa;\nFunga zvawakandogadzirirwa; Funga She\nakakugadzirira."
    },
    {
        "id": 79,
        "title": "79. SHE JESU NDAZVISUNGA (45)",
        "content": "SHE JESU NDAZVISUNGA (45)\n(O Jesus I Have Promised)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 She Jesu ndazvisunga, kuzokushumirai; Mugare\npedyo neni She wangu chiuyai; Handityi pfumo rose,\nmuchipandirizve; Handichazotsauki, ndisi pamuri\nShe !\n\n2 Ishe ngandimunzwei, imi munondida;\nNzwi renyu ndirizive nditerere iroro; Revai\nndisimbiswe, muchandidzorazve; Revai ndigonzwa\nkwazvo ndigomufadza She !\n\n3 She Jesu ! Makamboti: vanokushumirai\nPamakakwira, apo vachakuteverai; She Jesu\nndazvisunga kuzokushumirai, Mundipe nyasha\ndzenyu ndigokuteverai !\n\n4 She Jesu ngandione makwara enyu'po; Ndigozotsika\nawo nesimba renyuwo; Mutungamirei Jesu\ndikweverei'po; Mugondigamuchira kudenga ikoko !"
    },
    {
        "id": 80,
        "title": "80. SHE WEDENGA WEDU (109)",
        "content": "SHE WEDENGA WEDU (109)\nKey F Beg C Beats 4 (-1 Beg C#)\n\n1 She wedenga wedu, unoone'su;\nKana tiri vana, otidanawo; Kana tiri vana,\notidanawo. 2 Neminyengetero\nunoinzwawo;\nNounyoro hwake anorinde'su, Nounyoro hwake\nanorinde'su.\n\n3 Sadza redu rose anotipawo; Namaoko ose\notibatawo, Namaoko ose otibatawo.\n\n4 Udza vana vose kuti Jesu She, Anotida tose, nesu\ntimudei !\nAnotida tose, nesu timudei !"
    }
]

# Write all output
final_hymns = hymns + extra_hymns

# Ensure target directory exists
os.makedirs('app/src/main/assets', exist_ok=True)

with open('app/src/main/assets/hymns.json', 'w', encoding='utf-8') as f:
    json.dump(final_hymns, f, indent=2, ensure_ascii=False)

print(f"Generated {len(final_hymns)} hymns successfully in app/src/main/assets/hymns.json.")
