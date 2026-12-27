// Walking route. One item per walk; stops are places from data.js and yeni.js, in walking order.
// k: short name for the map menu ; z: time of day ; a: intro ; f: [place in SOKAK, photo index]
// d: stops. i: place id ; t: how to get there ; b: what to look at ; y: places right next to it (no number)
//    p: point on the street, when the place's own dot is off the line
//    v: index of the verse line (default 0) ; e:1 verse from the place's second poem ; g:0 left out of the Google Maps link
//    u: corner points [lon, lat] that keep the line on the streets named in t ; duz:1 straight last stretch (garden, stairs)
const ROTA=[
{k:'Sol yaka',n:'Sol yakanın kahveleri',z:'Sabah',f:['bahce',3],
 a:'Montparnasse’tan Notre-Dame’a. Yolda şairin Fransızca okuduğu bulvar, öğrenci kahveleri ve şiirlerin dönüp durduğu nehir var. Luxembourg Bahçesi akşama kalmadan kapanır, bu yüzden sabah çık.',
 d:[
 {i:'dupont',y:['tiryaki'],t:'Montparnasse-Bienvenüe metrosundan çık, boulevard du Montparnasse ile rue du Départ’ın köşesine gel.',b:'Köşedeki 68 ve 70 numaralara. Dupont’un yerinde bugün bir et lokantası ile bir Starbucks var. Tiryaki Köpek’in iki adayından biri aynı bulvarda, altı yedi dakika batıda.'},
 {i:'raspail',y:['placide'],t:'Rue de Rennes’den aşağı in, boulevard Raspail’e gelince sağa dön.',u:[[2.327849,48.848116]],b:'101 numaradaki Alliance Française’e. İlhan burada Fransızca okudu, Hannelise ve Fu Hi Çen adlı şiirlerini yazdığı insanlarla burada tanıştı.'},
 {i:'bahce',t:'Rue de Fleurus’ten doğuya yürü. Sokak bahçenin kapısında biter.',b:'Havuza ve oyuncak yelkenlilere. Bahçenin kartındaki eski fotoğrafta da aynı havuz ve bir yelkenli var.',u:[[2.332449,48.847035]],duz:1},
 {i:'luxembourg',g:0,t:'Bahçeyi boydan boya geç, doğu kapısından boulevard Saint-Michel’e çık.',b:'Rue Gay-Lussac’ın köşesindeki istasyon merdivenlerine. Dizedeki çiçekçinin kaydı bulunamadı, sokağın dirseği yerinde duruyor.',duz:1},
 {i:'mahieu',t:'Bulvarda birkaç adım kuzeye, rue Soufflot’nun köşesine.',b:'Rue Soufflot’nun ucundaki Panthéon’a. Kahvenin yerinde bugün McDonald’s var.'},
 {i:'magots',t:'Bahçenin kuzeyinden rue de Vaugirard’a, oradan sağa, rue Bonaparte’a gir. Place Saint-Sulpice’i geçip Saint-Germain-des-Prés’ye kadar in.',b:'Kilisenin çan kulesine ve karşısındaki terasa. Dize buradan nehre kadar bir yol çiziyor, sıradaki iki durak o yol.',u:[[2.334117,48.848988],[2.333826,48.850628],[2.333693,48.852669]]},
 {i:'bonaparte',p:[2.334016,48.8556],t:'Rue Bonaparte’tan Seine’e doğru in.',b:'Vitrinlere. Şair bazı geceler Margot ile burada dolaşırdı.'},
 {i:'kitapci',t:'Sokak rıhtımda biter. Sağa dön, Institut’nün önünden quai de Conti’ye geç.',b:'Yeşil kutuların içine. Kaptan burada Villon’un şiirlerini bulmuştu.'},
 {i:'seine',e:1,y:['samaritaine'],t:'Pont-Neuf’e çık. IV. Henri heykelinin arkasındaki merdiven Vert-Galant burnuna iner.',b:'Suyun rengine, sonra sağ yakaya: ışıkları Kaptan’ın ocağına düşen La Samaritaine köprünün başında. Seine çok yükselince burun su altında kalır, o zaman köprüden bak.'},
 {i:'ecluse',t:'Sol yakaya dön, quai des Grands-Augustins boyunca doğuya yürü. 15 numara.',b:'Kapıya. Dizedeki gemici feneri burada asılıydı, bugün yerinde bir şarap barı var.'},
 {i:'stmichel',g:0,y:['depart'],t:'Rıhtımın sonu place Saint-Michel.',b:'Çeşmeye ve kahvelere. Hangisi olduğunu şiir söylemiyor. Depart kahvesi büyük olasılıkla meydandaki Le Départ, mola için iyi bir aday.'},
 {i:'orfevres',t:'Pont Saint-Michel’i geç, sola dön.',b:'Adliye sarayının nehre bakan cephesine. 36 numara Paris adli polisinin eski merkezi.'},
 {i:'notredame',v:1,t:'Geri dön, adanın güney kıyısından katedralin önüne yürü.',b:'Kulelere, ama önce dinle. Şairin yeniden yaşamak istediği 1949 kışının sesi bu çanlar.'},
 ]},
{k:'Sağ yaka',n:'Kaptan’ın mahallesi',z:'Öğleden sonra',f:['toutvabien',0],
 a:'Châtelet’den kuzeye, Kaptan’ın oteline. Dümdüz bir bulvar, arkasında halk caddeleri, sonunda kilisenin arkasındaki sokak.',
 d:[
 {i:'vieux',v:1,y:['metro'],t:'Place du Châtelet, 1 numara. Notre-Dame’dan geliyorsan adanın içinden Pont-au-Change’a çık, köprünün öbür ucu meydan.',b:'Çeşmeli meydana ve iki tiyatroya, mümkünse kahvenin içinden. Kahve hâlâ açık.'},
 {i:'stjacques',t:'Meydandan doğuya, rue de Rivoli yönünde birkaç adım.',b:'Yukarı. Kilisesi yıkılmış, kulesi kalmış. Dizede yağmur ona doğru yağıyor.'},
 {i:'sebastopol',t:'Meydana dön, boulevard de Sébastopol’dan kuzeye yürü.',b:'Bulvarın iki ucuna. Yağmurun geldiğini uzaktan görecek kadar düz.'},
 {i:'toutvabien',t:'Bulvarın sonuna kadar yürü, boulevard Saint-Denis’den sola dön. 15 numara.',b:'Monoprix’nin tabelasına. Kaptan’ın mısralarını yazdığı kahve gitti, adı şubede kaldı.'},
 {i:'julien',t:'Porte Saint-Denis’nin yanından rue du Faubourg Saint-Denis’ye gir. 16 numara.',b:'Kapıya, sonra içerideki salona. Çorba içilecek yer burası, artık Bouillon Julien adıyla.'},
 {i:'faubourg',t:'Caddeden yukarı devam et.',b:'Tezgâhlara, sonra arkana: takın kemeri caddenin dibini kapatır.'},
 {i:'jarry',g:0,t:'Aynı caddede kuzeye, sağda kısa bir sokak.',b:'Sokağın kısalığına. “Biraz Paris”teki sokağın burası olduğu bir varsayım, yol üstünde kaldığı için rotada.'},
 {i:'garest',e:1,t:'Rue Jarry’den boulevard de Strasbourg’a çık, sola dön. Bulvar garın önünde biter.',b:'Garın cephesine. Hava karardıysa neonlara.'},
 {i:'svp',y:['lafayette'],t:'Boulevard de Magenta’yı geç, rue de Chabrol’den batıya yürü. Sokak rue La Fayette’e, kilisenin altına çıkar.',b:'Çift kuleye. Kaptan’ı her gece uykusundan uyandıran saat kulesinin burası olup olmadığı bilinmiyor.'},
 {i:'otel',e:1,t:'Kilisenin arkasına dolan, batıdaki sokaklardan rue de Maubeuge’e geç.',b:'Pencerelere. Otelin adı ve numarası bilinmiyor, yalnızca sokağı ve kiliseye yakınlığı biliniyor.'},
 ]},
{k:'Tepe ve üç meydan',n:'Tepe ve üç meydan',z:'Akşam',f:['sacre',0],
 a:'Şairin geceleri dolaştığı taraflar. “Bulvardia”yı Mırç’la Barbès ve Rochechouart taraflarında dolaştığı bir geceden dönünce yazmış. Pigalle, Blanche ve Clichy de aynı cadde üzerinde.',
 d:[
 {i:'barbes',t:'Barbès-Rochechouart metrosu. Otelden geliyorsan rue de Maubeuge’ün sonuna kadar yürü, sola dön.',b:'Viyadüğün altındaki kalabalığa. La donna bu istasyonda kaybolur.'},
 {i:'sacre',t:'Boulevard de Rochechouart’dan batıya, sonra rue de Steinkerque’ten yukarı. Merdivenler ya da füniküler.',b:'Önce kubbelere, sonra merdivenlerin başından şehre. Önceki iki yürüyüş aşağıda kaldı.',u:[[2.344386,48.883049],[2.344135,48.884431]],duz:1},
 {i:'utrillo',t:'Place du Tertre’in yanından rue du Mont-Cenis’ye gir, basamaklardan rue Saint-Vincent’a in, sola dön.',b:'Sokak lambalarına, çitlere, yokuşun bittiği yere. Utrillo’nun hangi sokağı olduğu bilinmiyor, bu yüzden tek bir köşe arama.',u:[[2.341434,48.887136],[2.341915,48.888368],[2.34093,48.888443]],duz:1},
 {i:'pigalle',t:'Rue des Saules’den yukarı, tepenin öbür yüzünden Abbesses’e in. Rue Houdon meydana çıkar.',u:[[2.33882,48.884613],[2.339122,48.883937]],b:'Neonlara ve gece kulüplerinin kapılarına. Dizede gelen, Mulhouse’lu bir kadın.'},
 {i:'cyrano',y:['blanche'],t:'Boulevard de Clichy’den batıya. Meydan Moulin Rouge’un önü, kahve 82 numaradaydı.',b:'Moulin Rouge’un butiğine. Şiirde beklenen kahve oradaydı.'},
 {i:'clichy',t:'Aynı bulvarın sonuna kadar.',b:'Ortadaki anıta ve asfalta vuran ışıklara. Üç meydan burada biter.'},
 ]},
{k:'Seine boyu',n:'Seine boyunca Lyon Garı’na',z:'Vaktin kalırsa',f:['seine',0],
 a:'Bir dizenin tarif ettiği yürüyüş: Mırç’la iki tek atıp nehir boyunca Lyon Garı’na kadar. Şiir nereden başladıklarını söylemiyor, biz Notre-Dame’dan başlatıyoruz.',
 d:[
 {i:'notredame',t:'Katedralin arkasından sol yakaya geç.',b:'Nehirden görünen arka cepheye.'},
 {i:'austerlitz',v:1,t:'Quai de la Tournelle ve quai Saint-Bernard boyunca, su hep solunda.',b:'Garın uzun çatısına. “Kaptan”da kadın Bordeaux’ya buradan uğurlanır. O trenler artık Montparnasse’tan kalkıyor.'},
 {i:'lyon',t:'Pont Charles-de-Gaulle’den sağ yakaya geç. O yıllarda bu köprü yoktu.',b:'Saat kulesine. Marsilya trenlerinin garı. Dizedeki yürüyüş de burada bitiyor.',u:[[2.367837,48.841914]]},
 ]},
];
