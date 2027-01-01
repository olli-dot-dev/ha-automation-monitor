# Automation Monitor

<p align="center">
  <img src="custom_components/automation_monitor/brand/icon.png" width="96" alt="Automation Monitor logotipoa">
</p>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/v/release/olli-dot-dev/ha-automation-monitor)](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
![Maintenance](https://img.shields.io/maintenance/yes/2027.svg)

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | **Euskara**

Home Assistant-erako integrazio pertsonalizatu arina (HACS), bi sentsore
egituraturekin: batak huts egindako automatizazio-exekuzioak detektatzen
ditu trazaren datuetatik abiatuta; besteak, aldez aurretik, zure
automatizazio/script/eszenek erabiltzen dituzten eta `unavailable`
egoeran geratzen diren entitateak markatzen ditu. Trazan oinarritutako
sentsoreak ezin du horrelako hutsegiterik batere ikusi (ikus Erabilgarri
ez dauden entitate lotuen detekzioa). Horrez gain: Konponketak ataleko
arazo aukerakoak, sentsore bakoitzerako bereiz aktibatzeko modukoak
(ikus Konponketak ataleko arazoak), Jarduera/Erregistroko historia
bientzat, lehenespenez aktibatuta (ikus Erregistroa), eta aginte-panel
txartel prest bat, eremu eta iragazki konfiguragarriekin (ikus
Aginte-paneleko txartela). Horretaz gain, ez da daturik gordetzen. Helburua
detekzioa eta datuen erakusketa egituratua da; datuak zuk zeuk ere
erakuts ditzakezu edo haien arabera jardun (beherago dauden Markdown
txantiloiak erabiltzen dituen Markdown txartel bat, `auto-entities`,
zure automatizazioak, ...).

<img src="assets/card-overview.png" width="460" alt="Aginte-paneleko txartela, huts egindako automatizazioekin eta erabilgarri ez dauden entitate lotuekin">

Bertsio-oharrak [CHANGELOG.md](CHANGELOG.md) fitxategian daude
(ingelesez).

[Watchman](https://github.com/dummylabs/thewatchman)-en osagarria da;
hark zure konfigurazioan falta diren entitate/zerbitzuak *estatikoki*
egiaztatzen ditu. Automation Monitor-ek beste erdia estaltzen du:
*exekuzio-garaiko* erroreak, automatizazio bat benetan exekutatzen
denean.

## Hitz gutxitan

Automatizazio batekin bi gauza desberdin joan daitezke gaizki, eta
integrazio honek biak zaintzen ditu:

1. **«Exekutatu da, eta hautsi egin da.»** Zure automatizazioa benetan
   abiarazi da, eta barruan zerbaitek huts egin du (argi batek ez du
   erantzun, urrats batek errore bat jaurti du). Autoaren giltza biratu
   eta motorra eztulka entzutea bezala.
   → **`sensor.failed_automations`**-ek zaintzen du.
2. **«Dagoeneko hautsita dago, aukeraren zain.»** Zure automatizazioak
   *erabiltzen* duen argi, etengailu edo beste gailu bat deskonektatuta
   dago, baina oraindik ez du automatizaziorik hura erabiltzen saiatu,
   beraz *oraindik* ez du ezerk huts egin. Aparkatutako auto baten
   gurpil zulatua bezala: dagoeneko hondatuta, baina oraindik ez zara
   gidatzera atera konturatzeko.
   → **`sensor.linked_entities_unavailable`**-ek zaintzen du.

Bakoitza sentsore bereizia da, eta erabat modu independentean dabiltza:
erabili bat bakarrik edo biak batera:

| Sentsorea | Zer detektatzen du | Adibidea |
| --- | --- | --- |
| `sensor.failed_automations` | Automatizazio bat exekutatu da eta barruan zerbaitek errorea eman du | Script-urrats batek huts egiten duen zerbitzu bati deitzen dio |
| `sensor.linked_entities_unavailable` | Automatizazio batek *erabiliko* lukeen gailu bat deskonektatuta dago, automatizazioa exekutatu den ala ez | Zigbee argi bat saretik erortzen da |

Biek datuak ematen dituzte (zerrenda bat duen sentsore bat), ez
konponketa bat. Integrazio honek ez du inoiz ezer aldatzen zure etxean:
behatu eta jakinarazi besterik ez du egiten. Jakinarazpen horrekin zer
egin (jakinarazpen bat, aginte-panel bat, ondorengo automatizazio bat)
zure esku dago erabat.

**Zer ezin duen egin:** akats bat harrapatu gorde *aurretik* (gaizki
idatzitako gailu-izen bat, existitzen ez den ezarpen bat). Hori
konfigurazio-egiaztapena da, eta HAren Ezarpenak → Sistema →
Konponketak atalak (edo Watchman-ek, bereiz) ondo egiten du jada.
Integrazio honek zerbait benetan gaizki joan denean edo dagoeneko
hautsita dagoenean bakarrik ematen du abisua.

## Zergatik ez erabili besterik gabe Watchman / HAren Konponketak?

Biek arazoak bilatzen dituzte zu haiekin topo egin *aurretik*, baina
konfigurazio-akats **estatikoak** soilik (gaizki idatzitako
zerbitzu-izen bat, falta den entitate bat), hau da,
[Watchman](https://github.com/dummylabs/thewatchman)-ek estaltzen duen
kategoria bera. Automation Monitor beste erdiaz arduratzen da:
**exekuzio-garaian** bakarrik agertzen diren arazoak, konfigurazio
guztiz baliozkoarekin: uneko egoeraren arabera `None` ematen duen
txantiloi bat, nahita jarritako `stop: ... error: true` bat, bere
backend-aren arazoengatik huts egiten duen hodeiko integrazio bat.
Konparazio osoa, integrazio honen Konponketak ataleko arazo aukerakoak
(ikus Konponketak ataleko arazoak behean) HAren arazo estatikoetatik
nola bereizten diren barne,
[TECHNICAL.md](TECHNICAL.md#why-not-just-use-watchman--has-built-in-repairs)
fitxategian dago (ingelesez).

## Eskakizunak

- Home Assistant 2024.1 edo berriagoa
- Marketplace bidez instalatzeko: Home Assistant 2026.11 edo berriagoa
  (barneratuta), edo [HACS](https://hacs.xyz/) bertsio zaharragoetan;
  eskuzko instalaziorako ez da behar

## Instalazioa

### Marketplace (Home Assistant 2026.11 eta berriagoak)

2026.11 bertsiotik, HACS Home Assistant-en barneratuta dago
**Marketplace** izenarekin.

[![Ireki zure Home Assistant instantzia eta biltegi bat Marketplace-n.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=olli-dot-dev&repository=ha-automation-monitor&category=integration)

Automation Monitor Marketplace-n dago, ez da biltegi pertsonalizaturik
behar. Egin klik goiko ikurrean, edo bilatu eskuz:

1. Joan **Ezarpenak → Marketplace** atalera
2. Bilatu **Automation Monitor**
3. Ireki eta egin klik **Instalatu** botoian

Home Assistant-ek **Ezarpenak → Sistema → Konponketak** atalean
berrabiarazteko eskatzen badu, berrabiarazi behin.

2026.11 baino lehenagoko Home Assistant-en HACSekin: ireki **HACS**,
bilatu **Automation Monitor**, deskargatu eta berrabiarazi.

### Eskuz

1. Kopiatu `custom_components/automation_monitor` karpeta zure HAren `config/custom_components/` direktoriora
2. Berrabiarazi Home Assistant

## Konfigurazio hasiera

Instalatu eta berrabiarazi ondoren:

1. Joan **Ezarpenak → Gailuak eta zerbitzuak → + Gehitu integrazioa** atalera
2. Bilatu **Automation Monitor** eta egin klik
3. Berretsi; ez da konfiguraziorik behar aktibatzeko

`sensor.failed_automations` eta `sensor.linked_entities_unavailable`
berehala agertzen dira. Geroago ezarpenen bat aldatzeko, ireki
integrazioaren sarrera eta egin klik **Konfiguratu** botoian (ikus
Konfigurazioa).

## Aginte-paneleko txartela

Integrazioak bere aginte-paneleko txartela dakar eta automatikoki
kargatzen du: ez dago deskarga bereizirik, ezta eskuz gehitu beharreko
aginte-panel baliabiderik ere. Instalatu edo eguneratu ondoren, kargatu
berriro nabigatzailea behin (txartelak integrazioaren bertsio bera du).

Gehitu **Editatu aginte-panela → Gehitu txartela → Automation Monitor**
bidez, edo YAMLn:

```yaml
type: custom:automation-monitor-card
```

Bi zerrendak erakusten ditu (huts egindako automatizazioak, erabilgarri
ez dauden entitate lotuak), sentsore bakoitzeko kontagailu bat
goiburuan, pausatutako etiketak (ikus Baldintzapeko monitorizazioa) eta
«dena ondo» mezu labur bat jakinarazteko ezer ez dagoenean. Sarrera bat
ukitzean automatizazioaren editorea (huts egindako automatizazioa) edo
gailuaren orria (erabilgarri ez dagoen entitatea) irekitzen da.

Dena editore bisualean edo YAMLn konfigura daiteke:

<img src="assets/card-editor.png" width="420" alt="Txartelaren editore bisuala, Iragazkiak atala zabalduta">

Aukera guztiak hautazkoak dira:

| Aukera | Lehenetsia | Deskribapena |
| --- | --- | --- |
| `title` | `Automation Monitor` | Txartelaren izenburua; `""` balioak ezkutatu egiten du |
| `sections` | `[failed, linked]` | Zein zerrenda erakutsi, ordena honetan |
| `failed_fields` | `[last_error_time, error_message]` | Huts egindako automatizazio bakoitzeko lerroak, izenaren azpian: `entity_id`, `error_step`, `last_error_time`, `error_message`, `consecutive_failures` artean edozein |
| `linked_fields` | `[unavailable_since, referenced_by]` | Erabilgarri ez dagoen entitate bakoitzeko lerroak: `entity_id`, `state`, `unavailable_since`, `referenced_by` artean edozein |
| `sort` | `newest` | `newest` (berrienak lehenik), `oldest` (zaharrenak lehenik) edo `name` |
| `time_format` | `relative` | `relative` («duela 5 minutu») edo `absolute` |
| `max_items` | `0` | Zerrenda bakoitzeko gehienezko sarrerak, `0` = guztiak |
| `tap_action` | `default` | `default` (editorea/gailuaren orria), `more_info` edo `none` |
| `show_search` | `false` | Bilaketa-eremua txartelean, idatzi ahala iragazten du |
| `show_paused_labels` | `true` | Erakutsi pausatutako baldintzapeko etiketak |
| `show_reset_button` | `false` | Berrezartzeko botoia huts egindako automatizazio bakoitzeko (`automation_monitor.reset` deitzen du) |
| `hide_if_empty` | `false` | Ezkutatu txartel osoa jakinarazteko ezer ez dagoenean |
| `empty_message` | - | Testu propioa «dena ondo» mezuaren ordez |
| `failed_entity` / `linked_entity` | `sensor.failed_automations` / `sensor.linked_entities_unavailable` | Sentsoreak berrizendatu badituzu bakarrik |

**Iragazkiak**: guztiak ETA bidez konbinatzen dira; entitate-ereduak
entity_id-ak dira, `*` komodin gisa, zerrenda gisa edo komaz bereizita:

| Aukera | Noiz aplikatzen da | Deskribapena |
| --- | --- | --- |
| `include_entities` | biak | Entitate hauek bakarrik (automatizazioa, edo erabilgarri ez dagoen entitatea) |
| `exclude_entities` | biak | Ezkutatu entitate hauek |
| `labels` | biak | Etiketa hauetako bat gutxienez duten sarrerak bakarrik (etiketa-IDak; entitatea edo haren gailua) |
| `exclude_labels` | biak | Ezkutatu etiketa hauetakoren bat duten sarrerak |
| `search` | biak | Testu-iragazki finkoa izenean, entity_id-an eta errore-testuan / erabiltzen duten automatizazioetan |
| `error_contains` | huts egindakoak | Errore-mezuak testu hauetakoren bat duten hutsegiteak bakarrik |
| `min_consecutive_failures` | huts egindakoak | Gutxienez hainbeste hutsegite jarraian dituztenak bakarrik |
| `min_unavailable_minutes` | lotuak | Gutxienez denbora horretan erabilgarri egon ez diren entitateak bakarrik |
| `referenced_by` | lotuak | Bat datozen automatizazio/script/eszenek erabiltzen dituzten entitateak bakarrik |

Zerrenda bakarrera mugatutako txartel bat, bat datozen
automatizazioetara iragazita, eremu guztiekin, ordu absolutuekin eta
bilaketa-eremuarekin:

<img src="assets/card-filtered.png" width="460" alt="Iragazitako txartela, huts egindako automatizazio batekin, eremu guztiekin eta bilaketa-eremuarekin">

Adibidea: etxeko eremu bakoitzeko txartel bat, denbora batez hondatuta
dagoena bakarrik, dena ondo dagoenean ezkutatuta:

```yaml
type: custom:automation-monitor-card
title: Lorategia
include_entities: automation.lorategia_*, switch.lorategia_*
min_unavailable_minutes: 60
failed_fields: [error_step, last_error_time, error_message]
show_reset_button: true
hide_if_empty: true
```

Txartelaren testuak ingelesez eta alemanez daude, zure profilaren
hizkuntzaren arabera; beste hizkuntzetan txartela ingelesez agertzen
da.

## Erabilera

Instalatu ondoren, bi sentsoreak modu pasiboan dabiltza: egunerokoan ez
da ezer eskuz abiarazi behar:

- **`sensor.failed_automations`**-ek une honetan huts egiten ari diren
  automatizazioak islatzen ditu bere `automations` atributuan; ikus
  Aginte-paneleko txartela goian, edo Gomendatutako
  jakinarazpen-automatizazioa / Markdown txartelen txantiloiak behean, aginte-panel
  batean edo jakinarazpen gisa erakusteko modu prestak ikusteko
- **Abiarazle independente bat baino gehiago dituen automatizazio
  bateratu bat** (adib. `choose:` baten bidez presentziari, urruneko
  kontrolari eta eguzkiaren posizioari bereiz erantzuten dion
  automatizazio bat) hainbat aldiz ager daiteke aldi berean
  `automations` zerrendan: une honetan huts egiten ari den abiarazle
  bakoitzeko sarrera bat, ez automatizazio bakoitzeko bat. *Beste*
  abiarazle batean exekuzio arrakastatsu batek ez du jada beste
  abiarazle baten oraindik jarraitutako hutsegitea ezabatzen, entity_id
  bera partekatzen dutelako bakarrik
- **`sensor.linked_entities_unavailable`**-ek bere `entities` atributuan
  islatzen ditu zure automatizazio/script/eszenek erabiltzen dituzten eta
  konfiguratutako atalasea baino denbora gehiagoz eskuraezin dauden
  entitateak
- **Baldintzapeko monitorizazioarekin**, bi sentsoreek une honetan
  pausatuta dauden etiketak ere zerrendatzen dituzte beren
  `paused_labels` atributuan (ikus Konfigurazioa → Baldintzapeko
  monitorizazioa)
- Deitu `automation_monitor.reset` zerbitzuari trabatutako
  hutsegite-sarrera bat (edo gehiago) ezabatzeko, berrabiarazte baten edo
  exekuzio arrakastatsu berri baten zain egon gabe (ikus Ekintzak)
- Deitu `automation_monitor.rebuild_linked_entities` zerbitzuari script
  baten edukia editatu eta berehala, aldaketa berehala jasotzeko,
  aldizkako segurtasun-berreraikitzearen zain egon gabe (ikus Ekintzak)
- **Home Assistant berrabiarazteak bi sentsoreak berrezartzen ditu**: ez
  dago iraunkortasunik berrabiarazteen artean, nahita.
  `sensor.failed_automations` hutsik hasten da (abiarazte berri bati
  bakarrik erantzuten dio, ez lehendik hautsita zegoenari).
  `sensor.linked_entities_unavailable`-en kasuan, egunetan hondatuta
  dagoen gailu batek atalase osoa *berriro* itxaron behar izaten du
  berrabiarazi ondoren, entitate gehienek beren integraziotik
  denbora-zigilu berria jasotzen baitute HA abiaraztean.

## Hutsegiteen sailkapena

Benetako exekuzio-erroreak bakarrik hartzen dira «huts egindakotzat»:
HAren trazaren `script_execution` emaitza irakurtzen da, ez erregistroko
testuak alderatuz. Exekuzioaren erdian betetzen ez den `condition:`
ekintza bat *ez* da hutsegitea (nahi den portaera); `stop: ... error:
true` bat, kudeatu gabeko salbuespen bat edo benetako errore bat
irensteko `continue_on_error: true` erabili duen urrats bat, aldiz,
*bai*. `script_execution` balioen taula osoa eta bakoitzaren arrazoia
[TECHNICAL.md](TECHNICAL.md#failure-classification) fitxategian daude
(ingelesez), baita hori asmatzeko zergatik behar izan ziren benetako
probak ere: trazaren datuetatik bakarrik «nahitako gelditzea» eta
«benetako etetea» bereizteko lehen saiakera okerra izan zen.

Exekuzio bat hutsegite gisa sailkatzeak ez du esan nahi berehala
markatzen denik: bigarren ezarpen independente batek, elkarren segidako
hutsegiteen atalaseak (lehenespenez 1, hau da, lehen hutsegitean
markatu), erabakitzen du automatizazio batek zenbat hutsegite *jarraian*
behar dituen `sensor.failed_automations`-ek benetan jakinarazi aurretik,
eta entitate bakoitzeko salbuespen aukerako bat dago gailu bereziki
ezegonkorretarako. Ikus Konfigurazioa.

Hirugarren mekanismo bereizi bat: **kontuan hartzen ez diren
errore-testuak** (Ezarpen orokorrak), hutsegite baten errore-mezuarekin
alderatzen diren testu-zati zerrenda bat. Horietakoren batek bat
egiten badu, exekuzio hori inoiz gertatu ez balitz bezala tratatzen da
(kontagailuan aldaketarik ez, markatu gabe), benetako hutsegitea izan
arren. Erabilgarria errore zehatz eta ezagun baterako, noizbehinka
agertzen dena (adib. gailu jakin baten konexio-errore iragankor bat),
isilarazi nahi duzuna automatizazio horrek huts egiteko dituen *beste*
modu guztien zaintza galdu gabe; automatizazio osoa baztertzea (ikus
Konfigurazioa → Automatizazioak) edo entitate/gailu osoa baztertzea
(ikus Konfigurazioa → Entitateak) ez bezala.

HAren traza-APIa erabiltzen du erregistroko mezuak aztertu beharrean
(hauskorra: testu librea, hizkuntzaren araberakoa, HA bertsioen artean
aldatzen da); nola inplementatuta dagoen eta HAren etorkizuneko bertsio
batean huts egiten badu zer egiaztatu lehenik
[TECHNICAL.md](TECHNICAL.md#data-source) fitxategian dago (ingelesez).

## Erabilgarri ez dauden entitate lotuen detekzioa

Bigarren sentsore independente bat, goiko trazan oinarritutako
sentsoreak batere ikus ezin duen hutsegite-mota baterako: une honetan
`unavailable` dagoen entitate bati (adib. erantzuten ez duen Zigbee/
Wi-Fi gailu bati) zuzendutako zerbitzu-dei bat isilean saltatzen du
HAren zerbitzu-banaketak, trazan errorerik, erregistroan abisurik edo
beste inolako seinalerik gabe. Horregatik, sentsore honek aldez aurretik
jarduten du, automatizazio bat exekutatu eta huts egin arte itxaron
beharrean: zure automatizazio, script eta eszenek erabiltzen dituzten
entitate guztiak aurkitzen ditu, haien egoera zaintzen du eta atalase
konfiguragarri bat (lehenespenez 15 minutu) baino denbora gehiagoz
etengabe `unavailable` daudenak markatzen ditu (**ez** `unknown`; hori
askotan zilegia da, adib. berrabiarazi eta berehala).

Entitateak zehazki nola ebazten diren (gailu/eremu helburuen bidez
ere), erreferentzia-mapa nola mantentzen den eguneratuta eta beheko
Konfigurazioko aukera bakoitzaren arrazoia
[TECHNICAL.md](TECHNICAL.md#linked-entity-unavailability-detection-mechanism)
fitxategian daude (ingelesez).

## Konfigurazioa

Egin klik **Konfiguratu** botoian integrazioaren sarreran (Ezarpenak →
Gailuak eta zerbitzuak → Automation Monitor) lau sarrera dituen menu bat
irekitzeko (Ezarpen orokorrak, Entitateak, Automatizazioak,
Baldintzapeko monitorizazioa):

![Aukeren menua: Ezarpen orokorrak, Entitateak, Automatizazioak](assets/options-menu.png)

### Ezarpen orokorrak

Argi eta garbi entitateari edo automatizazioari dagozkion ezarpenak ez
direnak: `linked_entities_unavailable`-en atalasea (ikus Erabilgarri ez
dauden entitate lotuen detekzioa), baztertutako etiketak (*bi*
sentsoreei eragiten diete aldi berean; behean azaltzen da nola
bereizten den entitate/automatizazio mailako ezarpenetatik), sentsore
bakoitzeko Konponketak ataleko arazo bat irekiko den ala ez (ikus
Konponketak ataleko arazoak), elkarren segidako hutsegiteen atalase
orokorra eta kontuan hartzen ez diren errore-testuak (bietarako, ikus
Hutsegiteen sailkapena).

![Ezarpen orokorren pantaila](assets/options-general.png)

### Entitateak

Entitate mailako ezarpenak: hemen aukeratzen dira eta balioak bigarren
pantaila batean sartzen dira, HAren hautatzaileek ez baitute elementu
bakarrik «entitatea + zenbakia» konbinaziorako:

![Entitateen ezarpenen pantaila](assets/options-entities.png)

- **Kontuan hartzen ez diren entitateak**: `sensor.linked_entities_unavailable`
  sentsoreari soilik eragiten dio (ikus Erabilgarri ez dauden entitate
  lotuen detekzioa)
- **Elkarren segidako hutsegiteen atalase propioa duten entitateak**:
  `sensor.failed_automations` sentsoreari soilik eragiten dio: Ezarpen
  orokorretako balio orokorra ordezten du entitate zehatz hori
  erabiltzen duten automatizazioetarako; erabilgarria gailu ezegonkor
  jakin baterako (adib. Zigbee sareko puntu ahul bat), automatizazio
  guztien atalasea igo gabe. Bat etortzeko xehetasunak eta salbuespen
  bat baino gehiago daudenean zer gertatzen den
  [TECHNICAL.md](TECHNICAL.md#per-entity-streak-threshold-override)
  fitxategian daude (ingelesez).

### Automatizazioak

Automatizazio mailako ezarpenak, goiko Entitateak atalaren egitura
berarekin (lehenik aukeratu, gero xehetasun-pantaila):

![Automatizazioen ezarpenen pantaila](assets/options-automations.png)

- **Saltatu desaktibatuta dauden automatizazioak**:
  `sensor.linked_entities_unavailable` sentsoreari soilik eragiten dio
  (ikus Erabilgarri ez dauden entitate lotuen detekzioa)
- **Sentsore bakoitzeko bazterketa propioa duten automatizazioak**:
  aukeratu hemen automatizazioak, eta gero hurrengo pantailan adierazi
  bakoitza zein sentsoretatik baztertu behar den. Baztertutako etiketa
  batek ez bezala (Ezarpen orokorrak, beti *bi* sentsoreetatik
  baztertzen du), honela automatizazio bat sentsore bakarretik baztertu
  daiteke: adib. ezegonkorra dela dakizun automatizazio bat
  `sensor.failed_automations`-etik baztertuta, haren entitateak
  `sensor.linked_entities_unavailable`-ek zaintzen jarraitzen duen
  bitartean (beste automatizazio batzuek entitate berberak erabil
  ditzakete).

### Baldintzapeko monitorizazioa

Etiketak, zeinen automatizazio/entitate/gailuak **sentsore batek egoera
zehatz bat duen bitartean soilik** monitorizatzen diren: aukeratu hemen
etiketak, eta gero hurrengo pantailan sartu bakoitzaren sentsorea eta
egoera(k).

Ohiko kasua: etxetik ateratzean hainbat entxufe adimendun itzaltzen
dira. Horietako baten atzean dagoen gailu bat erabiltzen zuen
automatizazio oro (HomePod-ak, ...) huts egindako gisa agertzen zen, eta
gailuak berak erabilgarri ez bezala, benetan ezer hautsita ez egon
arren. Jarri «Presentziaren araberakoa» bezalako etiketa bat
automatizazio horiei (eta/edo gailuei), lotu adib.
`binary_sensor.home_occupied` = `on` baldintzari, eta ez dira
egiaztatzen etxean inor ez dagoen bitartean.

Etiketa baten baldintza betetzen **ez** den bitartean, etiketa hori duen
guztia baztertutako etiketa bat bezala tratatzen da (Ezarpen orokorrak),
bi sentsoreetan:

- **Etiketa duen automatizazioa**: bere exekuzioak ez dira sailkatzen
  (`sensor.failed_automations`), eta ez da
  `sensor.linked_entities_unavailable`-en iturri gisa erabiltzen. Dagoeneko
  jarraitutako hutsegiteak ezabatu egiten dira baldintza betetzeari
  uzten dion unean; adib. presentzia «kanpoan» egoerara aldatu baino
  segundo batzuk lehenago entxufea itzaltzeak eragindako hutsegite bat.
- **Etiketa duen entitatea edo gailua**: ez du
  `sensor.linked_entities_unavailable`-ek zaintzen.

Etiketa bakoitzak bere sentsorea eta egoera(k) ditu, beraz etiketa
desberdinak sentsore desberdinei lot dakizkieke, adib.:

| Etiketa | Sentsorea | Monitorizatzen da ... bitartean |
| --- | --- | --- |
| Presentziaren araberakoa | `binary_sensor.home_occupied` | `on` |
| Bulegoa | `binary_sensor.office_occupied` | `on` |
| Oporretako etxea | `person.alex` | `home`, `holiday_home` |

Xehetasunak:

- **Egoerak** egoera gordinak dira, ez bistaratutakoak/itzulitakoak
  (`on`/`off`, `home`/`not_home`, ...). Bat baino gehiago jar daitezke,
  komaz bereizita; baldintza betetzen da sentsorea horietako edozeinetan
  badago.
- Objektu berean **baldintzapeko etiketa bat baino gehiago**: haien
  baldintza *guztiak* betetzen diren bitartean bakarrik monitorizatzen
  da.
- **Sentsorea erabilgarri ez, ezezaguna edo falta bada**: monitorizazioak
  aktibo jarraitzen du (fail-open), presentzia-sentsore hondatu batek
  monitorizazioa isilean betiko desaktibatu ez dezan.
- **Itxaronaldia** (lehenespenez 5 minutu, 0 balioak desaktibatzen du):
  baldintza berriro betetzen denean, `sensor.failed_automations`-ek
  etiketa duten automatizazioei ez die kasurik egiten denbora horretan;
  «etxera iritsi» gertaera berak berriz pizten dituen gailuek une bat
  behar dute abiarazteko, eta haiek erabiltzen dituzten
  iritsiera-automatizazioek huts egingo lukete justu tarte horretan. *Betetzen ez*
  izatetik *betetzen* izatera benetako aldaketa dagoenean bakarrik
  hasten da; ez sentsorea baimendutako bi egoeren artean aldatzen
  denean (adib. `home` → `holiday_home`), ezta Home Assistant
  berrabiarazi ondoren ere.
  `sensor.linked_entities_unavailable`-en kasuan, ohiko erabilgarritasun
  ezaren atalaseak egiten du lan bera: monitorizazioa berrekin zen
  unetik kontatzen du, ez gailuaren (agian orduak daramatza erabilgarri
  gabe) azken egoera-aldaketatik.
- Automatizazio/entitate/gailu batean etiketa aldatzeak hurrengo
  exekuzioan (huts egindako automatizazioak) edo erreferentzia-maparen
  hurrengo berreraikitzean (entitate lotuak, ikus Ekintzak) du eragina,
  baztertutako etiketekin bezala.
- **Zer dagoen pausatuta ikusteko**: bi sentsoreek `paused_labels`
  atributua dute, une honetan monitorizatzen ez diren baldintzapeko
  etiketen izenekin (zerrenda hutsa dena egiaztatzen denean).
  `sensor.failed_automations`-en kasuan, oraindik itxaronaldian dauden
  etiketak ere sartzen dira, eta itxaronaldia amaitzean bere kabuz
  eguneratzen da. Erabilgarria «0 hutsegite» eta «0 hutsegite, baina
  etxearen zati bat ez da egiaztatzen ari» bereizteko, adib. Markdown
  txartel batean:

  ```jinja
  {% set paused = state_attr('sensor.failed_automations', 'paused_labels') %}
  {% if paused %}Pausatuta: {{ paused | join(', ') }}{% endif %}
  ```
- **Erregistroa**: monitorizazioa pausatu delako desagertzen den
  hutsegite edo erabilgarri ez dagoen entitate bat «no longer monitored
  for now (conditional monitoring paused)» gisa idazten da, ez
  «recovered»/«became available again» gisa; ez baita benetan ezer
  konpondu (ikus Erregistroa).

## Konponketak ataleko arazoak

Bi etengailu independente Ezarpen orokorretan (ikus Konfigurazioa),
lehenespenez desaktibatuta: bata `sensor.failed_automations`-erako,
bestea `sensor.linked_entities_unavailable`-erako. Aktibatu bat, biak
edo bat ere ez; ez diote elkarri eragiten.

**Ezarpenak → Sistema → Konponketak** atalean agertzen dira,
administratzaileek bakarrik ikus ditzakete, ordezkatu zuten jakinarazpen
iraunkorrak (kanpaia) ez bezala (HAren osagai horrek ez du
erabiltzaile/administratzaileen araberako helburuatzerik batere;
zergatik zen hori nahikoa garrantzitsua mekanismo zaharra erabat
uzteko, ikus [TECHNICAL.md](TECHNICAL.md#repairs-issues-internals),
ingelesez).

![Konponketen ikuspegia: Automation Monitor-ek jakinarazitako arazo ireki bat](assets/repairs-overview.png)

Arazo bat une honetan huts egindako automatizazio / erabilgarri ez
dagoen entitate lotu bakoitzeko, ez jakinarazpen zaharraren moduko
txartel bateratu bat. Konponketak orriak arazo bat baino gehiago
erakusteko duen moduarekin bat dator: banan-banan baztertu daitezkeen
lerro bereizi gisa:

- Automatizazio/entitate bat markatzen den unean sortzen da, ondorengo
  hutsegite bakoitzean bere lekuan eguneratzen da
  (errore-mezu/denbora-zigilu berria; issue_id-a ez da aldatzen, beraz lerro bera da, ez
  pilatzen den beste bat), eta automatikoki ezabatzen da konpontzen
  denean: exekuzio arrakastatsu bat, entitatea berriro erabilgarri egotea,
  edo `reset` ekintzak ezabatzea (ikus Ekintzak). Baldintzapeko
  monitorizazioak automatizazioa/entitatea pausatzen duenean ere ezabatzen
  da (ikus Konfigurazioa → Baldintzapeko monitorizazioa).
- Arazo bat irekitzean xehetasun guztiak ikusten dira, automatizazioaren
  editorerako esteka klikagarri bat barne (edo, entitate lotu baten
  kasuan, bere gailuaren orrirako) eta, entitate lotu baten kasuan, zein
  automatizaziok/scriptek erabiltzen duten:

  ![Konponketak ataleko arazo baten xehetasuna, automatizazioaren editorerako esteka klikagarriarekin](assets/repairs-detail.png)

- Etengailu bat desaktibatzeak sentsore horren arazo ireki guztiak
  berehala ezabatzen ditu, batzuk irekita egon arren.
- *Edozein* aukera gordetzeak (zerikusirik ez duen bat bada ere, atalasea
  adibidez) **ez** ditu ezabatzen oraindik egiazkoak diren arazo irekiak:
  sinkronizazio bakoitzak bere sentsorearen aurrizkia duten arazoak
  bakarrik ukitzen ditu, eta sentsoreak une horretan jakinarazten
  duenarekin alderatzen du, dena ezabatu eta hasieratik hasi beharrean.
- **Arazo batean «Ez ikusi» (Ignore)** sakatzeak Konponketen zerrenda
  nagusitik ezkutatzen du ezer ezabatu gabe, eta, espero litekeenaren
  aurka, ezkutatuta *jarraitzen* du arazo bera behin eta berriz
  eguneratzen denean ere (errore-mezu/denbora-zigilu berria hutsegite
  bakoitzean). Arazoa benetan ezabatu eta geroago berriro sortzen
  denean bakarrik agertzen da berriro; hau da, automatizazioa/entitatea
  benetan gutxienez behin berreskuratu behar da berriro huts egin
  aurretik. HAren iturburu-kodearen aurka nola egiaztatu zen ikusteko,
  ikus
  [TECHNICAL.md](TECHNICAL.md#what-ignorierenignore-on-an-issue-actually-does)
  (ingelesez).

Larritasuna beti `warning` da (ez `critical`): begiratu bat merezi duen
benetako arazoa, baina HA bera erori ez duena. Detekzioa bakarrik,
sentsoreak bezala: ez da konponketa-prozesurik eskaintzen; arazoak
sentsoreak jada jarraitzen duen arazo berera bakarrik seinalatzen du.
Erabili editorerako esteka, konpondu automatizazioa/gailua, eta arazoa
bere kabuz desagertuko da konpondutakoan.

Administratzaileentzako ikuspegi azkar gisa pentsatuta dago, nahi baduzu
beti aktibo, ez telefonorako push abisu gisa. Horretarako, ikus
Gomendatutako jakinarazpen-automatizazioa behean; etengailu hauekin
batera erabil dezakezu (ez dute gatazkarik: batak Konponketak atalean
sarrera bat irekitzen du, besteak push jakinarazpen bakarra bidaltzen du
hutsegite berri bakoitzeko).

## Erregistroa

Bi sentsoreek sarrera bat idazten dute HAren **Ezarpenak → Jarduera**
orri barneratuan (HAren bertsio zaharragoetan **Erregistroa**; alboko
barrako sarrera frontend-aren bertsio berriago batean berrizendatu zen,
baina azpiko orriak eta URLak `logbook` izaten jarraitzen dute),
markatu/konpondu arteko benetako *trantsizio* bakoitzeko behin, ez
dagoeneko irekita dagoen arazo baten eguneratze errepikatu bakoitzean,
benetako historia bezala irakur dadin eta ez zarata bezala:

- `sensor.failed_automations`: «**\<izena\>** failed: \<errore-mezua\>» /
  «**\<izena\>** recovered»
- `sensor.linked_entities_unavailable`: «**\<izena\>** became unavailable
  (referenced by an automation/script/scene)» / «**\<izena\>** became
  available again»

Sarrera bat baldintzapeko monitorizazioak pausatu duelako bakarrik
desagertzen bada (ikus Konfigurazioa → Baldintzapeko monitorizazioa),
sarrerak «no longer monitored for now (conditional monitoring paused)»
dio horren ordez, eta dagokion
`automation_monitor_failure_resolved`/
`automation_monitor_linked_entity_available` gertaerak
`reason: monitoring_paused` darama (bestela `reason: resolved`); horrela,
gertaera horiei entzuten dieten zure automatizazioek bi kasuak bereiz
ditzakete.

Lehenespenez aktibatuta eta goiko Konponketak ataleko arazoen
etengailuetatik independentea (Ezarpen orokorrak): jarduera-historia
izan dezakezu Konponketak ataleko arazorik gabe, edo alderantziz. Ez da
konfiguraziorik behar, HAren `automation_triggered` erregistro-sarrera
barneratuekin bezala.

## Hizkuntza

Ingelesa, alemana, frantsesa, gaztelania eta euskara
(`en`/`de`/`fr`/`es`/`eu`) oraingoz; alemana gehitu zen lehenik,
(orduan ingelesez bakarrik zeuden) jakinarazpenak jarraitzea zaila
egiten zitzaion erabiltzaile alemaniar hiztun batek eskatuta. HAren
sistemako hizkuntzari jarraitzen dio automatikoki (Ezarpenak → Sistema
→ Orokorra → Hizkuntza, `hass.config.language`): ez dago ezer
konfiguratzeko. Beste edozein hizkuntzatarako ingelesa erabiltzen da.

Entitate-izenak, aukeren elkarrizketa-koadroa eta Konponketak ataleko
arazoen izenburu eta deskribapenak HAren itzulpen-sistema barneratutik
pasatzen dira guztiak; ez dago ezer berezirik, nahiz eta arazoen testua
exekuzio-garaian sortzen den benetako datuetatik (errore-mezua,
denbora-zigilua, esteka) inprimaki-testu finkotik beharrean. Nola
funtzionatzen duen eta lehenagoko etxeko irtenbide bat zergatik ordezkatu
zuen ikusteko, ikus [TECHNICAL.md](TECHNICAL.md#language-mechanism)
(ingelesez). Entitate/automatizazioen *izenak* eta errore-mezuak berak
ez dira inoiz itzultzen (zure datuak dira, edo beste integrazio baten
errore-testua).

Beste hizkuntza bat gehitzeko: sortu `translations/<lang>.json`,
`translations/en.json` eredutzat hartuta; entitate-izenak, aukeren
elkarrizketa-koadroa eta Konponketak ataleko arazoen testua batera
estaltzen ditu, eguneratu beharreko mekanismo bereizirik gabe.

## Ekintzak

`automation_monitor.reset` zerbitzuak une honetan jarraitutako
hutsegiteak ezabatzen ditu, berrabiarazte baten edo automatizazio
bakoitza berriro ondo ibiltzearen zain egon gabe; gainera, elkarren
segidako hutsegiteen kontagailua zerora berrezartzen du (ikus
Konfigurazioa / Hutsegiteen sailkapena), hurrengo hutsegitean berehala
berriro marka ez dadin:

- Helbururik gabe: une honetan jarraitutako hutsegite guztiak ezabatzen
  ditu.
- `entity_id: automation.xyz`: automatizazio horren sarrera guztiak
  ezabatzen ditu, baldin badaude; abiarazle independente bat baino
  gehiago dituen automatizazio bateratu batek (ikus Erabilera goian)
  hainbat izan ditzake aldi berean.

`automation_monitor.rebuild_linked_entities` zerbitzuak entitate lotuen
sentsoreak erabiltzen duen automatizazio/script/eszena → erabilitako
entitatea mapa berehala berreraikitzen du, 20 minuturo egiten den
aldizkako segurtasun-berreraikitzearen zain egon gabe. Helburu eta
eremurik gabe; erabilgarria script edo eszena baten edukia editatu eta
berehala (zergatik behar duten bereziki scriptek eta eszenek, ikus
Erabilgarri ez dauden entitate lotuen detekzioa).

## Eguneratzea

HACS bidez instalatuta (gomendatua, ikus Instalazioa)? HACSek bere
eguneratze-entitatea sortzen du kudeatzen duen biltegi bakoitzerako,
pertsonalizatuak barne; bilatu `update.automation_monitor_update`
antzeko entitate bat (izen zehatza alda daiteke), bertsio berria
benetan instala dezakeena, proiektu honek lehen zekarren GitHub
kontsultatzen zuen etxeko entitateak ez bezala (v0.9.0 bertsioan kendu
zen hain zuzen horregatik; ikus CHANGELOG). HACS panelean bertan ere
begira dezakezu.

Eskuz instalatuta (HACS gabe)? Ez dago eguneratzeen detekzio
automatikorik batere: jarraitu
[bertsioen orria](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
edo [CHANGELOG.md](CHANGELOG.md), eta errepikatu eskuzko instalazioaren
urratsak bertsio berriarekin eguneratu nahi duzunean.

## Gomendatutako jakinarazpen-automatizazioa (dokumentazioa bakarrik, ez da integrazioaren zati)

Push jakinarazpen bat nahi duzu telefonoan, Konponketak ataleko arazoen
etengailu barneratuen ordez (edo haiekin batera; ikus Konponketak
ataleko arazoak goian)? Erabili hau: Konponketak ataleko arazo bat
administratzaileek bakarrik ikusten dute eta Ezarpenak → Sistema →
Konponketak atalean dago, ez da push gisa iristen telefonora.
Hutsegiteen kopurua *handitzen* denean bakarrik abiarazten da (benetan
berria den hutsegite bat), ez egoera-idazketa bakoitzean, ezta
kopurua berrezarpen batengatik edo berriro ondo egindako saiakera
batengatik jaisten denean ere. `automations` zerrenda bere aurreko
balioarekin alderatzen du, jakinarazpenak sarrera berriak bakarrik izan
ditzan, hainbat hutsegite eguneratze berean iritsi arren.

```yaml
triggers:
  - trigger: state
    entity_id: sensor.failed_automations
condition: >
  {{ trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}
actions:
  - variables:
      previous_ids: >
        {{ trigger.from_state.attributes.automations
           | default([]) | map(attribute='entity_id') | list }}
      new_failures: >
        {{ trigger.to_state.attributes.automations
           | rejectattr('entity_id', 'in', previous_ids) | list }}
  - repeat:
      for_each: "{{ new_failures }}"
      sequence:
        - action: notify.notify  # ordeztu zure jakinarazpen-helburuarekin, adib. notify.mobile_app_zure_telefonoa
          data:
            title: "Automatizazioak huts egin du: {{ repeat.item.name }}"
            message: >
              {{ repeat.item.error_message }}
              ({{ repeat.item.error_step }}, {{ repeat.item.last_error_time }})
mode: queued
```

Ordeztu `notify.notify` jakinarazpen-helburu zehatz batekin (adib.
`notify.mobile_app_zure_telefonoa`). `mode: queued`, segidan iristen
diren hutsegiteek bakoitzak bere jakinarazpena jaso dezan, elkar
bertan behera utzi gabe.

## Markdown txartelen txantiloiak (dokumentazioa bakarrik, ez da integrazioaren zati)

Goiko Aginte-paneleko txartelaren alternatiba bat: txantiloiak dituzten
Markdown txartel sinpleak, bistaratzea zuk zeuk eraiki nahi baduzu.
Datu berberak erakusten dituzte.

```yaml
type: markdown
content: >
  {% for a in state_attr('sensor.failed_automations', 'automations') %}
  **{{ a.name }}** - {{ a.last_error_time }}
  {{ a.error_message }}

  {% endfor %}
```

Aldaera zehatzago bat, komunitateko kide ArnaudFeld-ek partekatua
([smarterkram.de foroa](https://community.smarterkram.de/t/automation-monitor-neue-hacs-integration-fuer-fehlgeschlagene-automationen/551/8),
alemanez): uneko hutsegite-kopurua duen izenburu bat, huts egindako
automatizazio bakoitzeko bloke bat (izena, entity_id, errore-urratsa,
formatutako denbora-zigilua, errore-mezua) eta arrakasta-mezu bat
jakinarazteko ezer ez dagoenean (testuak alemanez, egokitu itzazu):

```yaml
type: markdown
content: >
  {% set monitor_entity = 'sensor.failed_automations' %}
  {% set failed_list = state_attr(monitor_entity, 'automations') %}
  {% if failed_list is defined and failed_list and failed_list | length > 0 %}
    # 🚨 Fehlgeschlagene Automatisierungen ({{ failed_list | length }})

    {% for item in failed_list %}
      ### ❌ {{ item.name }}
      * **Entität:** `{{ item.entity_id }}`
      * **Fehler-Schritt:** `{{ item.error_step }}`
      * **Zeitpunkt:** {{ as_timestamp(item.last_error_time) | timestamp_custom('%d.%m.%Y um %H:%M Uhr') }}

      > **Fehlermeldung:**
      > `{{ item.error_message }}`

      ---
    {% endfor %}
  {% else %}
    # ✅ Automatisierungs-Monitor

    🎉 **Alles super!** Aktuell wurden keine fehlerhaften Automatisierungen erfasst.
  {% endif %}
```

Eredu bera entitate lotuen sentsorerako, bere `entities` atributua
erabiliz:

```yaml
type: markdown
content: >
  {% for e in state_attr('sensor.linked_entities_unavailable', 'entities') %}
  **{{ e.name }}** - erabilgarri ez noiztik: {{ e.unavailable_since }}
  Erabiltzen dutenak: {{ e.referenced_by | join(', ') }}

  {% endfor %}
```

## Laguntzea

Inplementazio-oharrak eta kode honetako erabaki ez-agerikoen atzean
dagoen HAren barne-portaeraren egiaztapena
[TECHNICAL.md](TECHNICAL.md) fitxategian daude (ingelesez).

1. Egin biltegiaren fork bat
2. Jarri `custom_components/automation_monitor` zure HAren `config/custom_components/` karpetan
3. Berrabiarazi Home Assistant edozein `.py` fitxategi aldatu ondoren;
   integrazioa Ezarpenak → Gailuak eta zerbitzuak ataletik berriro
   kargatzea **ez** da nahikoa, berriro kargatzeak jada inportatutako
   modulua berriro exekutatzen baitu, diskotik berriro irakurri
   beharrean
4. Exekutatu `pytest` (lehenik `pip install -r requirements_test.txt` behar izanez gero) PR bat ireki aurretik
5. Ireki pull request bat

## Lizentzia

[MIT](LICENSE)
