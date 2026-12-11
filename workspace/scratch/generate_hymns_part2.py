import json

hymns_part2 = [
  {
    "id": 81,
    "title": "81 VIMBA NA'SHE (29)",
    "content": "(Trust And Obey)\nKey C Beg C Beats 3 (-6 Beg F#) English Tune\n\n1 Tichifamba isu, neizwi raJesu, Anovhenekera panzira;\nTichiita kuda kwaJesu, wakatida, Anogara nesu nesimba.\n\nKor.: Vimba naShe, ngatimuterere, Tichafara\nmisi yose, Tichivimba naYe.\n\n2 Kana tingaone mimvuri, makore, Zvichabviswa noUso\nhwake; Hapana kuchema, hapana kutyiswa, Kana\ntichivimba naIshe.\n\n3 Hapana mutoro, namatambudziko,\nZvisina mubayiro wazvo\nHakuna kusuwa, hapana\nM'chinjikwa, Zvose zvina makomborero.\n\n4 Hatizivi rudo, rufaro rwaMambo,\nTisingazvipire kuna She; Nyasha waratidza,\nrufaro watipa, Ndorwavo vanovimba naYe.\n\n5 Nomukuwadzana, naYe munzira;\nTichafamba naYe munzira;\nTichamuterera, tichamutevera Hatichazotya,\ntichivimba."
  },
  {
    "id": 82,
    "title": "82 WAGADZIRA NZVIMBO YOMUPONISI ? (36)",
    "content": "WAGADZIRA NZVIMBO YOMUPONISI ? (36)\n(Have You Any Room For Jesus?)\nKey G Beg D Beats 4 (+1 Beg C#) English Tune\n\n1 Wagadzira nhasi here, nzvimbo yoMuponisi ?\nAkabvisa zvivi zvako, anokumirirawo.\n\nKor.: Hongu ndine nzvimbo Jesu ! Mambo\nwemadzimambo ! Ndazarura\nmwoyo wangu, Kutambira Jesu 'She.\n\n2 Mwari wakatisikira kuva nzvimbo yokugara;\nAnotuma Mweya Mutsvene kuti agare nesu.\n\n3 Une nzvimbo yoM'ponisi, uyo wakakununura; Zvose\nzvako zvawarasa, akauya kutsvaga.\n\n4 Ipa mwoyo wako wose, ari kukumirira, Nyasha\ndzake dzinopera, uri kunonokerei ?"
  },
  {
    "id": 83,
    "title": "83 ZVAKANAKA KUDA JESU (57)",
    "content": "ZVAKANAKA KUDA JESU (57)\n('Tis So Sweet To Trust In Jesus)\nKey D Beg F# Beats 4 (-4 Beg Bb) English Tune\n\n1 Zvakanaka kuda Jesu, muponisi weidi, Muchengeti\neshamwari. Tinomuda kwazvo.\n\nKor.: Jesu, Jesu, mudikani, tinofara naiye;\nJesu, Jesu, wakanaka, tinomuda kwazvo.\n\n2 Zvakanaka kuda Jesu, nokuvimba naiye; Nokutenda\nizwi rake, rinotipfumisa.\n\n3 Zvakanaka kuda Jesu, uyo anotida, Tivimbe neropa\nake, rinotichenesa.\n\n4 Zvakanaka kuda Jesu, nokumuombera; Akatipa\nmwoyo mitsva, rudo norufaro.\n\n5 Zvakanaka kuda Jesu, Tenzi wedu kwaye; Zvino tine\nmubatsiri nokusingaperi."
  },
  {
    "id": 84,
    "title": "84 FAMBA NAJESU (Makorasi 7)",
    "content": "FAMBA NAJESU (Makorasi 7)\nKey D Beg A Beats 4 (-4 Beg C#)\n\nFamba naJesu, mazuva ose,\npanzira dzose. Famba naJesu,\nfamba naJesu oga."
  },
  {
    "id": 85,
    "title": "85 FAMBA NENI (Makorasi 8)",
    "content": "FAMBA NENI (Makorasi 8)\nKey D Beg D Beats 6 (-4 Beg F#)\n\nFamba neni,\nM'ponisi, famba neni, M'ponisi, Murwendo\nrwangu kudenga, famba neni M'ponisi."
  },
  {
    "id": 86,
    "title": "86 HAMA DZANGU DZAVATENDI (22)",
    "content": "HAMA DZANGU DZAVATENDI (22)\n(Hold The Fort)\nKey D Beg D Beats 2 (-4 Beg F#) English Tune\n\n1 Hama dzangu dzavatendi, musanete-ba,\nNgatishinge zvirokwazvo, tisakundiwe.\n\nKor.: Tiri vanhu vakadini? Hatineti-ba, Tinomira\ntakasimba, hatineti-ba.\n\n2 Hama dzangu ngatirinde, tichengete'su; Titeure\nkuna Baba, ndiMwari wedu.\n\n3 Hama dzangu tine nzira tisaishore, Inoenda kuna\nBaba, tinodaidzwa.\n\n4 Hama dzangu kune nzvimbo kwatichagara,\nNgatifambe zvakanaka, tichikudza 'She."
  },
  {
    "id": 87,
    "title": "87 ISHE MUPENYU",
    "content": "ISHE MUPENYU\nKey G Beg D Beats 4 (+1 Beg C#)\n\n1 Handizivi chimwe chinhu Handiendi dzimwe\nzvimbo\nBva ndoziva chinhu chimwe\nShe mupenyu, ndinomunzwa, ndinomuda.\n\nKor.: She mupenyu mandiriwo Waponesa, wabatsira,\nhasi uno\nRudo rwake rwanunura\nShe mupenyu, ndinomunzwa, ndinomuda.\n\n2 Handizivi wakanzwa sei Sezvo Jesu akamuka\nBva ndoziva chimwe chinhu\nShe mupenyu, ndinomunzwa, ndinomuda.\n\n3 Vamwe vanhu vangatuke Vamwe vangarambe Jesu\nBva ndoziva chinhu chimwe\nShe mupenyu, ndinomunzwa, ndinomuda."
  },
  {
    "id": 88,
    "title": "88 ISHE NDINOZVIPIRA (124)",
    "content": "ISHE NDINOZVIPIRA (124)\n(Dear Lord I Do Surrender)\nKey D Beg A Beats 4 (-4 Beg C#)\n\n1 Ishe, ndinozvipira pachangu kwauri, Nguva nendangariro\ndzaibatwa neni;\nNdanzwa kudaidzira kwenyika, nokwako, Nditume\nkuponisa, nditumei, ndiripo.\n\nKor.: Ndiripo, She, nditumei, Ndiripo, She,\nditumei,\nNdinozvipira kukushandirai; Ndiripo, She,\nditumei.\n\n2 Kare handakakuda, Ndakazvidza bedzi;\nAsi, ndakatarisa Vanhu varasiki.\nZvino handingasiye Mweya yavatadzi,\nVashandiri vashoma, Mabasa mazhinji.\n\n3 Inzwai, Mwari weDenga zvivimbiso zvangu, Kwauri\ndozvipira noupenyu hwangu. Kunyange ndichizvidzwa,\neshamwari dzangu, Ndinokupa muviri, diramhamba\nrangu."
  },
  {
    "id": 89,
    "title": "89 JESU, MANDIBAYIRWA (107)",
    "content": "JESU, MANDIBAYIRWA (107)\n(Rock Of Ages)\nKey D Beg D Beats 3 (-4 Beg F#)\n\n1 Jesu, mandibayirwa, munemi ndovanda;\nRopa rateurwa, rondidzikinura;\nNdikanganwirei, She ! Zvivi ndizvibviswe !\n(Pamhidzai)\n\n2 Ndokoniwa chose mirayiro yose;\nKana ndikatsunga Ndikashingaira, Mhaka\nhadziripwi, Asi noMufiri.\n(Pamhidzai)\n\n3 Ndinoshayiwa zvose, nguvo, simba, njere; Zvose\ndokumbira, ndichigwadamira, Ndichinamatira,\nChinjikano yoga.\n(Pamhidzai)\n\n4 Ndichi pasi pano, Kukasvika rufu; Pakugurwa uko\nNdichengete, Jesu !\nImi, mandibayirwa, Munemi ndovanda.\n(Pamhidzai)"
  },
  {
    "id": 90,
    "title": "90 JESU MURI RUDO DIKO (19)",
    "content": "JESU MURI RUDO DIKO (19)\n(Love Divine)\nKey G Beg D Beats 4 (+1 Beg C#) English Tune\n\n1 Jesu muri rudo diko makadzika pasi pano,\nNokusunungura isu, tanga tiri varaswi. Takadiwa\nzvirokwazvo, muUmambo hwenyu She, Zvino basa redu\nepano, ngarionese rudo.\n\n2 Mwari mune mwoyochena, munodisa vanhu vose.\nHamuregi kuvadisa, munovada vose.\nZvino tinomukumbira, bvisai zvose zvakaipa,\nNharo, shungu, kuba, nhema, kuti tifanane'mi.\n\n3 Tinomukumbira Baba, mweya wakachena dzikai.\nPindai mumwoyo yedu, tizarurirei imi.\nPindai, garai umo nhasi, nokusingaperi-peri, Toda kuva\nvanhu venyu, kumufadza misi yose.\n\n4 Makatiitira nyasha, makatiyananisa.\nNdizvo, nesu, tinozvida, kuriita basa renyu. Nyika yedu\nine rima, tigadzirirei, Jesu,\nTichifamba naro izwi, kuhama dzedu kwose."
  },
  {
    "id": 91,
    "title": "91 JESU, TAUNGANA PANO (98)",
    "content": "JESU, TAUNGANA PANO (98)\nKey C Beg C Beats 3 (-6 Beg F#)\n\n1 Jesu, taungana pano kumutenda mangwana'no !\nMutifadze paungano, muve pedyo nesu She !\n\n2 Zvino rima rakaenda, tinotenda matirinda;\nMutimutse, muchipinda nechiedza chenyu, She !\n\n3 Tipei mwoyo yakanaka, mutikanganwire mhaka;\nMutinzweiwo, tichitsvaga nyasha dzenyu huru, She !\n\n4 Simbisai maoko edu, tichibata basa redu;\nChinatsaiwo nzira dzedu nomufaro wenyu She !\n\n5 Muchengete vanhu venyu, tigotenda shoko renyu,\nTichifamba nzira dzenyu, mutipewo rugare, She !"
  },
  {
    "id": 92,
    "title": "92 KUKOSHA KWESHOKO RENYU",
    "content": "KUKOSHA KWESHOKO RENYU\nKey D Beg A Beats 3 (-4 Beg C#)\n\n1 Kukosha kweshoko renyu Mwari, kunondishamisa\nkwazvo. Ndichiverenga misi yose, Ndinowana\nbatsiro huru.\n\nKor.: O Mwari ndibatsirei,\nKuriverenga mazuva ose.\nChokwadi rinoshamisa,\nNdinowana batsiro huru.\n\n2 Kunyange nemunhamo huru,\nNdiwana kunyaradzwa.\nKunyange mumanyangadzo, Ndinowana\nbatsiro huru.\n\n3 Vazhinji vanoriramba, Kana nokuriverenga. Asika\nhazvishanduri, Mhiko ya Mwari wedu.\n\n4 Rakandiponesa ini, Kana newe ringakuponese.\nChinodiwa kuti utende, Zvarinotaura."
  },
  {
    "id": 93,
    "title": "93 KUVIMBA NGUVA DZOSE (62)",
    "content": "KUVIMBA NGUVA DZOSE (62)\n(Trusting Jesus)\nKey C Beg C Beats 6 (-6 Beg F#)\n\n1 Ndovimba nguva dzose, mumatambudzo ose,\nKunyange mukutsamwa, naJesu ndinovimba.\n\nKor.: Kuvimba nguva dzose kuvimba misi yose,\nKunozvinoitika, naJesu ndinovimba.\n\n2 Mweya wake wopenya mumwoyo une rima: Naye\nhandichazowa, naJesu ndinovimba.\n\n3 Munzira ndinovimba, murima ndoteura, Munjodzi\ndomudana, naJesu ndinovimba.\n\n4 M'upenyu ndovimba, murufu ndichavimba;\nKudenga ndichapinda, naJesu ndinovimba."
  },
  {
    "id": 94,
    "title": "94 MAMBO WEBHABIRONI WAKAFA NEKUZVIKUDZA",
    "content": "MAMBO WEBHABIRONI WAKAFA NEKUZVIKUDZA\nKey F Beg C Beats 4 (-1 Beg C#)\n\n1 Mambo weBhabironi, wakaita mutambo\nWekukudza vamwari, vamwari veBhabironi.\n\nKor.: Bherishezari, mambo uyo! (x3)\nWakafa nekuzvikudza, Bherishezari wafirei.\n\n2 Kufara kwezuva iro, Kwakashanduka kuchema, Kuna\nmambo Bherishezari, mambo weBhabironi.\n\n3 Wakatora midziyo, yaibva Jerusarema Mutemberi\nyaMwari, akanwira waini.\n\n4 Akaona ruoko, ruchinyora madziro, Mene, Mene,\nTekere Ufasini! Umambo hwako hwapera!"
  },
  {
    "id": 95,
    "title": "95 MAZWI ORUPONISO (21)",
    "content": "MAZWI ORUPONISO (21)\n(Wonderful Words Of Life)\nKey C Beg E Beats 3 (-6 Beg Bb) English Tune\n\n1 Mazwi akanakisa, imbaizve kwandiri, Ngandione\nkunaka, mazwi oruponiso. Mazwi akanaka, anotipa\nzano.\n\nKor.: Akanaka, oshamisa, mazwi oruponiso;\nAkanaka, oshamisa, mazwi oruponiso.\n\n2 Anopiwa naKristu, mazwi oruponiso;\nInzwai mose vatadzi, mazwi oruponiso. Mazwi\noupenyu, mungapiwe na'Ye.\n\n3 Inzwai mose maShoko, mazwi oruponiso;\nAnokupai rufaro, mazwi oruponiso;\nUngasunungurwe, chipo choM'ponisi."
  },
  {
    "id": 96,
    "title": "96 MBIRI KUNA JESU",
    "content": "MBIRI KUNA JESU\nKey F Beg F Beats 2 (-1 Beg F#)\n\n1 Kwakashaikwa munhu\nWakafanana naJesu\nWakafanana naIshe\nPakunamata\n\n2 Vakapinda mugarden\nReGetsimani\nWakavaraira\nSarai muchinamata\n\n3 Wakachema Jesu\nBaba dai zvaibvira\nMukombe uyu\nNgaupfuure\n\n4 Mbiri kuna Jesu\nMbiri kuna Jesu\nMbiri kuna Baba\nYekunamata"
  },
  {
    "id": 97,
    "title": "97 MITORO YOBVISWA NAJESU (134)",
    "content": "MITORO YOBVISWA NAJESU (134)\n(Burdens Are Lifted At Calvary)\nKey C Beg F Beats 3 (-6 Beg B) English Tune\n\n1 Isu tose tine nhamo, tinotambudzwawo; Mitoro\nyobviswa naJesu, lye ari pedyo.\n\nKor.: Mitoro yobviswa naJesu, naJesu, naJesu, Mitoro\nyobviswa naJesu, lye ari pedyo.\n\n2 Kandirai pamusoro paShe kutya kwenyu kwose;\nMitoro yobviswa naJesu, Iye ari pedyo.\n\n3 Jesu ane simba zvino, Abvise zviviwo:\nMitoro yobviswa naJesu, lye ari pedyo."
  },
  {
    "id": 98,
    "title": "98 M'NYARADZI AUYA (44)",
    "content": "M'NYARADZI AUYA (44)\n(The Comforter Has Come)\nKey F Beg C Beats 3 (-1 Beg C#) English Tune\n\n1 Paridza-i Shoko kuna vanhu vose, Kwose kwose\nkuna vanotambudzika,\nKune ndudzi dzose, Shoko romufaro,\n\"M'nyaradzi auya.\"\n\nKor.: M'nyaradzi auya, Abva kudenga'ko, Mweya\nMutsvenewo chipikirwa chaShe.\nParidza-i Shoko, kuna vanhu vose,\n\"M'nyaradzi auya.\"\n\n2 Kana rnune rima, chiedza chauya, Kutivhenekera,\nkutipa upenyu;\nNdiJesu Kristu She akatitumira,\n\"M'nyaradzi auya.\"\n\n3 Ishe wamadzishe, waswedera pedyo,\nKusunungurawo, vose vakasungwa,\nTichafara navo, vakasunungurwa,\n\"M'nyaradzi auya.\"\n\n4 Hendei, tiparidzei, mashoko anzwike,\nVazhinji vatende; vazhinji vazadzwe,\nKuti vagoziva, simba ratapiwa,\n\"M'nyaradzi auya.\""
  },
  {
    "id": 99,
    "title": "99 MUSHANDIRI WASHE",
    "content": "MUSHANDIRI WASHE\nKey Bb Beg F Beats 4 (+4 Beg C#)\n\n1 Hoyo mushandiri waShe\nNdoda kurairwa nemi. Kuchengeta shoko renyu\nNokuedza kuda kwenyu. Ndisaite kuda kwangu\nNdizadzise kururama.\n\n2 Pfungwa dzangu dzose Ishe Ngadzitungamirwe\nemi.\nBasa rangu rive renyu Ndiro rakwakwana chose.\nNdiro rinofadza Baba Renyu roga rakanaka.\n\n3 Kana mandinzwira ngoni\nKuti ndiitiswe basa. Sarudzai zvamunoda Asi\ngarai mandiri.\nZviito ngazvive zvenyu Zvakanaka zvakakwana.\n\n4 Ndinozviisa kwamuri Ndiri ivhu mundiumbe.\nMundiite hari yenyu Ndikutererei chose. Ndive\nmushandiri wenyu Paupenyu napakufa."
  },
  {
    "id": 100,
    "title": "100 MUTEURO WAMADEKWANA (97)",
    "content": "MUTEURO WAMADEKWANA (97)\n(Saviour Breathe An Evening Blessing)\nKey F Beg C Beats 2 (-1 Beg C#) English Tune\n\n1 Kana ava madekwana, tingavate sei kudai ?\nZvivi zvedu zvinorema, kanganwiro chitipai !\n\n2 Kana zuva rikadoka, meso enyu achi'po; Anoona\nnokurinda, vana venyu variko.\n\n3 Nhamo ingazotivinga, Pfumo ringasvikawo, Bva\nvatumwa vokudenga, vanongochengete'su;\n\n4 Kana rufu rwotidana, tikatorwa narwowo,\nTichamukazve mangwana pakubwinya kwenyu She !"
  },
  {
    "id": 101,
    "title": "101 MUTSAI CHISIMBISAI ! (9)",
    "content": "MUTSAI CHISIMBISAI ! (9)\n(Revive Thy Work, O Lord)\nKey C Beg C Beats 4 (-6 Beg F#)\n\n1 Mutsai, chisimbisai She basa renyu !\nNesimba guru, She, revai Kuvana venyu !\n\nKor.: Mutsai, chisimbisai She basa renyu !\nMuuye She, chitizadzai NoMweya wenyu !\n\n2 Mutsai, chisimbisai She basa renyu !\nNorudo rwenyu chitumai mukati medu.\n\n3 Mutsai, chisimbisai She basa renyu !\nMumwoyo yedu tendesai NeShoko renyu !\n\n4 Mutsai, chisimbisai She basa renyu !\nZvikomborero chinisai pakati pedu !"
  },
  {
    "id": 102,
    "title": "102 NDAFARA KUTI BABA WEDU (78)",
    "content": "NDAFARA KUTI BABA WEDU (78)\n(Jesus Loves Even Me)\nKey D Beg A Beats 6 (-4 Beg C#) English Tune\n\n1 Ndafara kuti Baba wedu, Wareva rudo rwake\nrukuru,\nMurugwaro rwake rwakanaka Ndonzwa kuti\nJesu anondida.\n\nKor.: Ndinofara Jesu wandida,\nAnondida, anondida;\nNdinofara Jesu wandida, ini anondida.\n\n2 Kana ini ndichimukanganwa\nlye anogondiyeuchidza; Zvino\nkwaari ndinodzokera,\nNdonzwa kuti Jesu anondida.\n\n3 Jesu anondida ini kwazvo, Saka wandipa upenyu\nhwake; Kutadza kwangu akakufira;\nNdonzwa kuti Jesu anondida.\n\n4 Mwoyo wangu uno Muyamuri\nNdinotenda Jesu Mununuri; Zvino\ndinogomubatirira,\nNokuti ndonzwa Jesu wandida."
  },
  {
    "id": 103,
    "title": "103 NDIKOMBOREREI ISHE (47)",
    "content": "NDIKOMBOREREI ISHE (47)\n(Even Me)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 Muchikomborera vamwe, musandipfuure, Ishe;\nMwoyo wangu une nyota; She nditonhodzei.\n\nKor.: Ishe wangu, Ishe wangu,\nNdikomborerei She wangu. Ishe\nwangu, Ishe wangu,\nNdikomborerei She wangu.\n\n2 Ndaigara ndakotsira, ndichikuzvidza Ishe;\nNdakabatwa nezvenyika, She ndiregerei.\n\n3 Regai kundipfuura Baba, nyangwe ndiri mutadzi;\nMusandisiye She, asi, She ndinzwirei tsitsi.\n\n4 Mweya wamasimba ose, itai kuti ndione,\nNdiri bofu, ndiYamurei. She ndisimbisei.\n\n5 Rudo rwaMwari rutsvene, ropa roMuponisi, Ngoni\ndzaShe dzisingafi, She zviwanzei muneni."
  },
  {
    "id": 104,
    "title": "104 NDINI CHIBWIZANA (128)",
    "content": "NDINI CHIBWIZANA (128)\nKey Bb Beg F Beats 4 (+4 Beg C#)\n\n1 Ndini chibwiza-na, pana She ndofa-ra,\nWandimbundiki-ra ndini cha-ke !\n\n2 Jesu unondi-da, unondichene-sa, Unondichenge-ta;\ndini cha-ke !\n\n3 Unondifudzawo, unondifambi-sa,\nNokundisimbi-sa! Ndini cha-ke !\n\n4 Unondifambi-sa, ndiye wondifa-dza, Tinogarodana;\nNdini cha-ke !"
  },
  {
    "id": 105,
    "title": "105 NDINOKUDA M'PONISI (60)",
    "content": "NDINOKUDA M'PONISI (60)\n(My Jesus, I Love Thee)\nKey D Beg D Beats 4 (-4 Beg F#) English Tune\n\n1 Ndinokuda M'ponisi, nomwoyo wangu,\nNdasiya zvitadzo, kukutevera, Mununuri\nwakanaka, makandiponesa, Ndinokuda\nkwazvo, Muponisi wangu.\n\n2 Ndinokuda M'ponisi, nesimba rangu,\nNdinoshuva kwazvo kufamba nemi;\nNdofunga kazhinji, zvomuchinjikwa wenyu,\nNdinokuda kwazvo, Muponisi wangu.\n\n3 Muupenyu norufu ndichazokuda,\nKusingaperi nemi ndichazogara; Ndichakudza\nMufiri wakandiraramisa, Ndinokuda kwazvo,\nMuponisi wangu."
  },
  {
    "id": 106,
    "title": "106 NDINOVIMBA NEMI (4)",
    "content": "NDINOVIMBA NEMI (4)\n(My Faith Looks Up To Thee)\nKey C Beg C Beats 4 (-6 Beg F#) English Tune\n\n1 Ndinovimba nemi, Ishe weKarvari,\nMuponisi; inzwai muteuro, bvisai zvivi zvangu, Kuti ndive\newenyu, muteveri.\n\n2 Ndipei ngoni dzenyu, ndisimbiswe naro\nSimba renyu; zvawakandifira,\nNdinoda kumupa rudo runobvira kunge moto.\n\n3 Murima renyika, mukutambudzika, tungamirai; Rima\nricheneswe, kusuwa kubviswe, Ngandisatenderwe\nkurasika.\n\n4 Upenyu hwapera, ndasvika pakufa,\nNdiyamurei; m'ponisi worudo, muburitse kutya, Kudenga\nkumsoro, Ngandipinde."
  },
  {
    "id": 107,
    "title": "107 NDINZWEI ISHE",
    "content": "NDINZWEI ISHE\nKey C Beg F Beats 3 (-6 Beg B)\n\n1 Ishe ndinzwei nekufara\nNdinzwei netsitsi dzenyu Dzamunopa vanhu\nvose.\nNgadziuye mandiri. x3\n\n2 Regai kundisiya Baba\nKana ndiri mutadzi Ndinokuipa\npamoyo.\nAsi uyi mandiri. x3\n\n3 Uyai pano muponesi\nNgandichengetwe nemi Kana\nmuchindishevedza.\nNdichuya kwamuri. x3\n\n4 Mweya mutsvene waMwari\nRegai kundipfuura Handioni ndiri\nbofu.\nTaura inzwi resimba. x3\n\n5 Rudo rwaMwari rukuru\nRopa raIshe Jesu\nNokuwadzana kwoMweya.\nKungavepo kwandiri. x3"
  },
  {
    "id": 108,
    "title": "108 NDITUNGAMIREI JEHOVA (3)",
    "content": "NDITUNGAMIREI JEHOVA (3)\n(Guide Me O Thou Great Jehovah)\nKey C Beg E Beats 4 (-6 Beg Bb)\n\n1 Nditungamirei Jehova, ndichifamba panyika;\nPachangu ndarukutika,\nNdibatei namasimba; Muponisi, Muponisi,\nItai ndipiwe simba. (Pamhidzai)\n\n2 Zarura tsime remvura, mvura yokuponisa; Ndipiwe\nkuvhenekerwa,\nKwomwenje waJehova; Mununuri, Mununuri,\nMuchandidzivirira. (Pamhidzai)\n\n3 Kana ndasvika parufu, buritsai kutya kwangu;\nNgandipinde denga renyu,\nNokubatidzwa kwenyu; ndichaimba,dichaimba\nNziyo dzinokukudzai. (Pamhidzai)"
  },
  {
    "id": 109,
    "title": "109 NDODA KUZIVA ZVAJESU (58)",
    "content": "NDODA KUZIVA ZVAJESU (58)\n(More About Jesus)\nKey F Beg C Beats 3 (-1 Beg C#) English Tune\n\n1 Ndoda kuziva zvaJesu, nenyasha dzake huru\nAkafira ini mutadzi,\nNdokubvisa zvivi zvangu.\n\nKor.: Ndouya kwamuri,Ndouya kwamuri,\nMakafira zvivi zvangu,\nNdimi Muponisi wangu.\n\n2 Ndoda kuziva zvaJesu, nokuda utsvene hwake;\nNdidzidzisei Mweya M'tsvene, Ndiratidzei zvaJesu\nShe.\n\n3 Ndoda kuziva zvaJesu, muShoko rake dzvene; Inzwi\nake rakanaka, Rinondipa rugare.\n\n4 Ndoda kuziva zvaJesu, muchinda worugare;\nPindai, ndinokugashirai Kuti\ndiyanane nemi."
  },
  {
    "id": 110,
    "title": "110 O JESU NDOMUDA (73)",
    "content": "O JESU NDOMUDA (73)\n(O How I Love Jesus)\nKey C Beg G Beats 3 (-6 Beg C#) English Tune\n\n1 Pane zita rakanaka, ndinoda kuimba;\nIzita ratenzi wangu, zita rakanaka.\n\nKor.: O Jesu ndomuda, O Jesu ndomuda, O\nJesu ndomuda, muponisi wangu.\n\n2 Rinotiudza zvorudo rwaJesu Kristu 'She; Wakatifira,\neropa rinotinatsazve.\n\n3 Rinotiudza zvaMwari anotigadzirira,\nNyangwe tofamba murima toona ch'edza chake.\n\n4 Rinotiudza zvomwoyo waJesu Kristu 'She; Unoziva\nsuwo redu, ndokubatsirazve."
  },
  {
    "id": 111,
    "title": "111 PANGUVA YANOAH",
    "content": "PANGUVA YANOAH\nKey C Beg C Beats 4 (-6 Beg F#)\n\n1 Sezvakaita panguva yaNoah,\nIye Noah aishumaira Vhangeri, Vanhu\nvose vakarinzwa vakariramba,\nVakariramba vose.\n\nVaidya, vachisvuta, vachikanganwa Musiki,\nVakange vasingadi kunzwa Vhangeri, Vose\nvakapera kufa.\n\nBass: Nemudzimu, midzimu, midzimu, mudzimu x3\nAll: Vanhu vainamata midzimu, vose\nvaidisisa midzimu Vanhu\nvainamata midzimu, vose\nvakapera kufa.\n\n2 Noah akavaka – vaka ngarava\nNevana vake vose chinyararire Vanhu\nvose Havana kubatsira Noah Vose\nvakapera kufa.\n\nIye Noah kune vanhu vazhinji Iye\nNoah waishumira\nKwamakore mazhinji."
    },
    {
        "id": 112,
        "title": "112. SHE ANONDIFAMBISA (51)",
        "content": "SHE ANONDIFAMBISA (51)\n(He Leadeth Me)\nKey A Beg E Beats 4 (+3 Beg C#) English Tune\n\n1 She anondifambisa ishoko rinofadza ! Pandinoenda\npose aneni misi yose.\n\nKor.: She anondifambisa Ondibata\norudyi;\nNdinoda kusesedzwa Naye\nmutungamiri.\n\n2 Parima napanhamo pachiedza nomufaro, Parwendo\nrwangu rwose aneni misi yose.\n\n3 Ndibate chanza chenyu, ndiite kuda kwenyu,\nNdichingotenda zvose, muneni misi yose.\n\n4 Bva kana ndazopedza basa pano panyika, Handityi\nrufu chose, muneni misi yose."
    },
    {
        "id": 113,
        "title": "113. SHE MUMWOYO MANGU (113)",
        "content": "SHE MUMWOYO MANGU (113)\n(Christ Liveth In Me)\nKey D Beg A Beats 6 (-4 Beg C#) English Tune\n\n1 Ndakanga ndiri kure naShe, ndigere murima;\nChiedza chikandivhenekera, mumwoyo mapinda She.\n\nKor.: She mumwoyo mangu, She mumwoyo mangu, Mwenje\nworuponiso, Ishe mumwoyo mangu.\n\n2 Ndosuwa sei kutodza Ishe ndifanane naye; Ndorangarira\nmisi yose Ishe mumwoyo mangu."
    },
    {
        "id": 114,
        "title": "114. TARIRO YANGU YAMIRA (8)",
        "content": "TARIRO YANGU YAMIRA (8)\n(My Hope is Built)\nKey C Beg G Beats 2 (-6 Beg C#) English Tune\nKey D Beg A Beats 4 (-4 Beg C#) Old Shona\nKey C Beg E Beats 2 (-6 Beg Bb) New Shona\n\n1 Tariro yangu yamira. Paropa raJesu, Ishe;\nHandichavimba nomumwe, ndovimba nezita raShe.\n\nKor.: Kristu ibwe pandimire, Kwose\nkumwe kune jecha,\nKwose kumwe kune jecha.\n\n2 Uso hwake hwapfidigwa, ngoni dzake dzozorodza;\nNapadutu roupenyu, ndabatwa nalshe wangu.\n\n3 Mhiko nevimbiso yake zvinotsiga mumurove;\nNdarasikirwa nazvose, Iye, ndichavimba naYe."
    },
    {
        "id": 115,
        "title": "115. TIPEI RUGARE, TENZI JESU (96)",
        "content": "TIPEI RUGARE, TENZI JESU (96)\n(Saviour Again To Thy Dear Name)\nKey G Beats 3 (+1) English Tune\n\n1 She Jesu Muponisi wedu, Tomuimbira rwiyo rwedu;\nTopararira tichienda; Uyai\nko-zvino kutinatsa.\n\n2 Tipei rugare mumwoyo medu, Toenda zvino kumba\nkwedu;\nMwoyo, muromo, chengetaiwo, Zvotomushumirawo\nzvino.\n\n3 Tipei rugare nousiku,\nTivhenekei rima ribve; Mutirwirei panjodzi\ndzose, Pakuedzwa naparimawo.\n\n4 Tipei rugare, Tenzi Jesu, Misi yose youpenyu hwedu;\nBva musi wamuchatidana,\nMutipe rugare kudenga'ko."
    },
    {
        "id": 116,
        "title": "116. TOFARA SEI ? (127)",
        "content": "TOFARA SEI ? (127)\n(Peace, Perfect Peace)\nKey G Beg D Beats 4 (+1 Beg C#) English Tune\n\n1 Tofara sei munyika yakadai ?\nIropa raShe roti: Zororai !\n\n2 Tofara sei, tichingonetswazve ? Mufaro kwawo\nkubatira She !\n\n3 Tofara sei munhamo dzakadai ?\nIzwi raShe roti: Nyararai !\n\n4 Tofara sei nehama dzisipo ?\nShe uri pedyo navo nesuwo !\n\n5 Tofara sei, tisingazivi'su ?\nToziva Jesu, ndiye She wedu !\n\n6 Tofara sei, norufu ruripo ?\nShe Jesu wakakunda rufuwo !\n\n7 Chimborega! tichandofarapo;\nShe Jesu wotidanira uko."
    },
    {
        "id": 117,
        "title": "117. TORA ZITA RASHE JESU (83)",
        "content": "TORA ZITA RASHE JESU (83)\n(Take The Name Of Jesus With You)\nKey F Beg C Beats 4 (-1 Beg C#) English Tune\n\n1 Tora zita raShe Jesu mwana wokutambura,\nRinokupa runyararo, norufaro rukuru.\n\nKor. Zita rakanakisa, raJesu Tenzi wangu, Zita\nrakanakisa, raJesu Tenzi wangu.\n\n2 Tora zita raShe Jesu uri pakuedzwa; Dana zita iro\ndzvene, simba ucharipiwa.\n\n3 Zita raJesu M'ponisi, ndinomufarira sei, Norudo\nanondimbunda, nziyo hadzidziviswi.\n\n4 Pazita ndinokotama, ndicharipfugamira, Ishe\nwamadzishe ose, achagadzwa ikoko."
    },
    {
        "id": 118,
        "title": "118. TSITSI DZINONDISHAMISA",
        "content": "TSITSI DZINONDISHAMISA\nKey A Beats 3 (+3)\n\n1 Tsitsi dzinondishamisa, dzakandiponesa Ndaraswa\nmuzvivi zvangu Zvino ndaponeswa.\n\n2 Mudambudzo repanyika ndine muponesi\nNetsitsi dzake ndasukwa Zvino ndofara\nsei ?\n\n3 Ishe wakanditsidzira rufaro kudenga Jehovha ndiye\nmuchengeti Paupenyu hwepasi."
    },
    {
        "id": 119,
        "title": "119. ZVIKOMBORERO KWAMURI (2)",
        "content": "ZVIKOMBORERO KWAMURI (2)\n(There Shall Be Showers Of Blessings)\nKey F Beg C Beats 6 (-1 Beg C#) English Tune\n\n1 Zvikomborero kwamuri, izvi chitsidzo chaMwari,\nTichazopiwa masimba, tichazokura mumweya.\n\nKor.: Zvikomborero, zvikomborero zvizhinji,\nZvikomborero tinoda, Zvikomborero zvaMwari.\n\n2 Zvikomborero zvichena, zvinochenesa mumwoyo,\nZvinopfumisa varombo, zvinosimbisa vapwere.\n\n3 Zvikomborero zvedenga, hazvitutsiri urombo,\nHazvitiiti vadadi, zvinobatsira vatendi.\n\n4 Zvikomborero zvizhinji, ngazvitambirwe nhasi\nNgatikumbire Jehova, mupi wezvipo zvose."
    },
    {
        "id": 120,
        "title": "120. ANOUYA, ANOUYA (Makorasi 2)",
        "content": "ANOUYA, ANOUYA (Makorasi 2)\nKey D Beg A Beats 4 (-4 Beg C#) English Tune\n\nAnouya, anouya,\ntichamumbunda nomufaro,\nPamwe nhasi, hatizivi,\ntichazoona 'She Jesu."
    },
    {
        "id": 121,
        "title": "121. BE READY",
        "content": "BE READY\nKey C Beg C Beats 4 (-6 Beg F#)\n\n1 Will your lamps be filled and ready?\nWhen the bridegroom comes. Will they be burning\nbright?\nWhen the bridegroom comes. In that night all\nsolemn night Will they be burning bright?\nWhen the bridegroom comes.\n\nKor.: All be ready x3 When the bridegroom comes.\n\n2 There will be a celebration, When the bridegroom\ncomes.\nDon’t delay the preparation, When the\nbridegroom comes. In that night all solemn\night, Will they be burning bright?\nWhen the bridegroom comes.\n\n3 It will be a time of sorrow, When the bridegroom\ncomes\nIf your oil you hope to borrow,\nWhen the bridegroom comes\nIn that night all solemn night, Will they be burning\nbright?\nWhen the bridegroom comes\n\n4 There will be a joyous meeting, When the\nbridegroom comes.\nAnd a hallelujah meeting When the bridegroom\ncomes. In that night all solemn night, Will they\nbe burning bright?\nWhen the bridegroom comes."
    },
    {
        "id": 122,
        "title": "122. CHIVIMBISO CHAKAKOSHA (67)",
        "content": "CHIVIMBISO CHAKAKOSHA (67)\n(Precious Promise)\nKey G Beg B Beats 4 (+1 Beg Bb)\n\n1 Chivimbiso chakakosha, chakapiwa naMwari,\nKumufambi wakaneta: \"Ndiri mutungamiri.\"\n\nKor.: Ndotungamira, ndotungamira\nNdotungamira neziso rangu;\nNzira yose yokudenga,\nIni ndichakutungamira.\"\n\n2 Kunyange une zviyedzo, shamwari dzichitiza: Bata\nchivimbiso ichi, \"Neziso ndotungamira.\"\n\n3 Kana makore atora tariro nokuvimba, Funga\nchivimbiso ichi: \"Neziso ndotungamira.\"\n\n4 Upenyu hwoda kupera, kana kwasvika kufa;\nMutungamiri odana: \"Neziso ndotungamira.\""
    },
    {
        "id": 123,
        "title": "123. FARIRAI VADIKANWA (39)",
        "content": "FARIRAI VADIKANWA (39)\n(Sing The Wondrous Love Of Jesus)\nKey Ab Beg Eb Beats 4 (+2 Beg C#) English Tune\n\n1 Farirai vadikanwa muna Jesu 'She wedu, Tinodanwa\nzvino pano kudenga kum'soro'ko.\n\nKor.: Zvotopinda kudenga,\nKuona Jesu M'ponisi wedu;\nTichafara tose, tichaimba, Hareruya !\n\n2 Tinopfeka musi uyo zvisimiro zvichena Zvotopinda\nmberi kwaShe kudenga kum'soro'ko.\n\n3 Imi hama makadini munozofamba nesu Toonana\nzuva iro kudenga kum'soro'ko."
    },
    {
        "id": 124,
        "title": "124. HAKUNA NZVIMBO (Makorasi 11)",
        "content": "HAKUNA NZVIMBO (Makorasi 11)\nKey Bb Beg D Beats 4 (+4 Beg Bb)\n\nHakuna nzvimbo, hakuna nzvimbo\nHakuna nzvimbo kudenga;\nHakuna nzvimbo yavakaipa, Hakuna\nzvimbo kudenga.\n\nIriko nzvimbo, iriko nzvimbo, iriko\nzvimbo kudenga; Iriko nzvimbo\nyavakatenda, iriko nzvimbo kudenga."
    },
    {
        "id": 125,
        "title": "125. ISHE KOMBORERA AFRIKA (136)",
        "content": "ISHE KOMBORERA AFRIKA (136)\nKey C Beg C Beats 2 (-6 Beg F#)\n\nIshe, komborera Afrika; Ngarisimudzirwe zita rayo; Inzwa-i\nmiteuro yedu:\nIshe, komborera, isu mhuri yayo.\n\nKor.: Uya Mweya (Uya, uya, komborera) Uya Mweya\n(Uya, uya, komborera) Uya Mweya, Uya Mweya\nwoUtsvene, Ishe komborera, isu mhuri yayo."
    },
    {
        "id": 126,
        "title": "126. JESU SHE MUSANDISIYA (103)",
        "content": "JESU SHE MUSANDISIYA (103)\n(Pass Me Not)\nKey C Beg E Beats 4 (-6 Beg Bb) English Tune\n\n1 Jesu She musandisiya, nyasha mundipei ! Muchivatarira\nvamwe, neni ndinatsei !\n\nKor.: Jesu, Tenzi, chidoswederai; Muchivatarira vamwe,\neni ndinatsei !\n\n2 Zvino ndopfugama Jesu, Ndinokutendai;\nNdinotsvaga nyasha dzenyu, zvino, dondipai !\n\n3 Ndokunamatai, Jesu, Ndokutarirai; Muponese mweya\nwangu, chindibatsirai !\n\n4 Mungandinyaradze moga ndinokuda sei !\nPano pasi nokudenga ndichazotsvagei ?"
    },
    {
        "id": 127,
        "title": "127. KANA DENGA USIRI MUSHA WAKO",
        "content": "KANA DENGA USIRI MUSHA WAKO\nKey Eb Beg Bb Beats 3 (-3 Beg C#)\n\n1 Kana denga usiri musha wako Ruponeso\nungaruwanepiko Hauna tariro kunemumwe Iwe\nunoshuva denga.\n\nKor.: Hauna mumwe musha\nWakanaka sedenga\nKana denga usiri musha wako Ukafa\nunoendepi?\n\n2 Kana uchifungira kuzvifadza Rufaro ucharuwanepiko\nHakuna rufaro kunomumwe Iwe unoshuva\ndenga.\n\n3 Kana denga usiri musha wako Mwoyo wako uri\nkutambudzika Nokuti hauna zororo\nIwe unoshuva denga."
    },
    {
        "id": 128,
        "title": "128. KANA JESU ACHIDZOKA (71)",
        "content": "KANA JESU ACHIDZOKA (71)\n(When He Cometh)\nKey C Beg C Beats 3 (-6 Beg F#) English Tune\n\n1 Kana Jesu achidzoka achaunganidza,\nMabwe ose anokosha, anobwinya sei !\n\nKor.: Sechiedza chezuva anovaima zvikuru, Pakorona\nyaJesu, anobwinya sei !\n\n2 Achashara, achashara, aise kudenga, Mabwe ose\nakanaka, anobwinya sei !\n\n3 Vana vose, vana vose, vanoda She Jesu, Ndiwo\nmabwe akanaka, anobwinya sei !"
    },
    {
        "id": 129,
        "title": "129. MAZITA ANODAIDZWA (24)",
        "content": "MAZITA ANODAIDZWA (24)\n(When The Roll Is Called Up Yonder)\nKey C Beg C Beats 4 (-6 Beg F#) English Tune\n\n1 Apo Tenzi anoridza tsuri yokuguma'yo, Apo nguva\nyepasi yaperawo;\nApo vakanaka vose anounganidzwa'po, Mazita\nanodaidzwa ndiri'ko.\n\nKor.: Mazita anodaidzwa,\nMazita anodaidzwa,\nMazita anodaidzwa,\nAnodaidzwa kudenga ndiri'ko.\n\n2 Pamusiyo wokumuka vakafa muna Kristu, Vanoona\nmbiri huru yake'yo;\nApo vasarudzwi vanosangana kumushako, Mazita\nanodaidzwa ndiri'ko.\n\n3 Tichandounganira apo, tichandokudza zita raShe;\nNyasha dzake tichavongawo, tazopiwa zororo naYe."
    },
    {
        "id": 130,
        "title": "130. MUSIKI ANONYEVERA",
        "content": "MUSIKI ANONYEVERA\nKey D Beg Bb Beats 4 (-4 Beg D)\n\n1 Musiki wedu anonyevera, garai makarindira Marudzi\nese pano pasi, namatai kuMusiki Jehova ndouya,\nJehova ndinosimbira.\n\nKor.: Mwana waMwari, wakaroverwa\nAkatambudzwa pamuchinjikwa\nRudonyi nemutsa\nNhamburiko kuti tigosvika kudenga.\n\n2 Dare riri kurirangemusi wesabata\nRirikuti ngeuyu musi tese tichandosangana.\n\n3 Apo anenge ouya netsuri ichazorira\nNdichafara naye Muponesi, ndogara parudyi rwake.\n\n4 Apo basa rapera, ndinoenda kumusha Ndichamuziva\nMuponesi apo achazouya.\n\n5 Apo achanditungamira, kupinda mazambara\nNdichaimba navose vogarayo kudenga."
    }
]

with open('app/src/main/assets/hymns_part2.json', 'w', encoding='utf-8') as f:
    json.dump(hymns_part2, f, indent=2, ensure_ascii=False)
print("Wrote part 2!")
