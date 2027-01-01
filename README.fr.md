# Automation Monitor

<p align="center">
  <img src="custom_components/automation_monitor/brand/icon.png" width="96" alt="Logo Automation Monitor">
</p>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/v/release/olli-dot-dev/ha-automation-monitor)](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
![Maintenance](https://img.shields.io/maintenance/yes/2027.svg)

[English](README.md) | [Deutsch](README.de.md) | **Français** | [Español](README.es.md) | [Euskara](README.eu.md)

Une intégration personnalisée légère pour Home Assistant (HACS) avec deux
capteurs structurés : l'un détecte les exécutions d'automatisations en
échec à partir des données de trace, l'autre signale de manière proactive
les entités utilisées par vos automatisations/scripts/scènes qui restent
`unavailable` - un type de panne que le capteur basé sur les traces ne
peut pas voir du tout (voir Détection des entités liées indisponibles).
Des alertes de réparation optionnelles, activables séparément pour chaque
capteur (voir Alertes de réparation), un historique dans le
journal/l'activité pour les deux, activé par défaut (voir Journal), et
une carte de tableau de bord prête à l'emploi avec champs et filtres
configurables (voir Carte de tableau de bord) - aucune conservation de
données au-delà. L'accent est mis sur la détection et l'exposition
structurée des données ; vous pouvez tout aussi bien les afficher ou y
réagir vous-même (une carte Markdown avec les modèles Markdown plus bas,
`auto-entities`, vos propres automatisations, ...).

<img src="assets/card-overview.png" width="460" alt="Carte de tableau de bord avec des automatisations en échec et des entités liées indisponibles">

Les notes de version sont dans [CHANGELOG.md](CHANGELOG.md) (en anglais).

Complémentaire de [Watchman](https://github.com/dummylabs/thewatchman),
qui vérifie *statiquement* les entités/services manquants dans votre
configuration. Automation Monitor couvre l'autre moitié : les erreurs
*à l'exécution*, quand une automatisation tourne réellement.

## En clair

Deux choses différentes peuvent mal tourner avec une automatisation, et
cette intégration surveille les deux :

1. **« Elle a tourné, et elle a planté. »** Votre automatisation s'est
   bien déclenchée, et quelque chose a échoué à l'intérieur (une lumière
   n'a pas répondu, une étape a levé une erreur). Comme tourner la clé
   d'une voiture et entendre le moteur tousser.
   → surveillé par **`sensor.failed_automations`**.
2. **« Elle est déjà cassée, il ne manque que l'occasion. »** Une
   lumière, un interrupteur ou un autre appareil que votre automatisation
   *utilise* est hors ligne - mais aucune automatisation n'a encore
   essayé de s'en servir, donc rien n'a *encore* échoué. Comme un pneu
   crevé sur une voiture garée : déjà en panne, vous n'avez simplement
   pas encore roulé pour vous en rendre compte.
   → surveillé par **`sensor.linked_entities_unavailable`**.

Chacun est un capteur distinct, et ils fonctionnent de façon totalement
indépendante - utilisez-en un seul ou les deux ensemble :

| Capteur | Détecte | Exemple |
| --- | --- | --- |
| `sensor.failed_automations` | Une automatisation a tourné et une erreur s'y est produite | Une étape de script appelle un service qui échoue |
| `sensor.linked_entities_unavailable` | Un appareil qu'une automatisation *utiliserait* est hors ligne, qu'elle ait tourné ou non | Une lumière Zigbee quitte le réseau |

Les deux fournissent des données (un capteur avec une liste), pas une
réparation. Cette intégration ne modifie jamais rien chez vous - elle
observe et rapporte seulement. Ce que vous faites de ce rapport (une
notification, un tableau de bord, une automatisation de suivi) ne
dépend que de vous.

**Ce qu'elle ne peut pas faire :** détecter une erreur *avant* que vous
n'enregistriez (un nom d'appareil mal tapé, un paramètre inexistant) -
c'est une vérification de configuration, et Paramètres → Système →
Réparations de HA (ou Watchman, séparément) le fait déjà bien. Cette
intégration ne se manifeste qu'une fois que quelque chose a réellement
mal tourné, ou est déjà en panne.

## Pourquoi pas simplement Watchman / les réparations intégrées de HA ?

Les deux détectent des problèmes *avant* que vous ne tombiez dessus,
mais seulement les erreurs de configuration **statiques** (un nom de
service mal tapé, une entité manquante) - la même catégorie que couvre
[Watchman](https://github.com/dummylabs/thewatchman). Automation Monitor
s'occupe de l'autre moitié : les problèmes qui n'apparaissent **qu'à
l'exécution**, avec une configuration parfaitement valide - un template
qui tombe sur `None` selon l'état courant, un `stop: ... error: true`
volontaire, une intégration cloud qui échoue à cause de son propre
backend. La comparaison complète, y compris en quoi les alertes de
réparation optionnelles de cette intégration (voir Alertes de
réparation ci-dessous) diffèrent des alertes statiques de HA, se trouve
dans
[TECHNICAL.md](TECHNICAL.md#why-not-just-use-watchman--has-built-in-repairs)
(en anglais).

## Prérequis

- Home Assistant 2024.1 ou plus récent
- Pour l'installation via le Marketplace : Home Assistant 2026.11 ou plus
  récent (intégré), ou [HACS](https://hacs.xyz/) sur les versions plus
  anciennes ; inutile pour une installation manuelle

## Installation

### Marketplace (Home Assistant 2026.11 et plus récent)

Depuis 2026.11, HACS est intégré à Home Assistant sous le nom de
**Marketplace**.

[![Ouvrez votre instance Home Assistant et un dépôt dans le Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=olli-dot-dev&repository=ha-automation-monitor&category=integration)

Automation Monitor est référencé dans le Marketplace, aucun dépôt
personnalisé n'est nécessaire. Cliquez sur le badge ci-dessus, ou
cherchez-le à la main :

1. Allez dans **Paramètres → Marketplace**
2. Cherchez **Automation Monitor**
3. Ouvrez-le et cliquez sur **Installer**

Si Home Assistant demande un redémarrage sous **Paramètres → Système →
Réparations**, redémarrez une fois.

Sur Home Assistant antérieur à 2026.11 avec HACS : ouvrez **HACS**,
cherchez **Automation Monitor**, téléchargez, redémarrez.

### Manuelle

1. Copiez le dossier `custom_components/automation_monitor` dans le répertoire `config/custom_components/` de votre HA
2. Redémarrez Home Assistant

## Mise en place

Après l'installation et le redémarrage :

1. Allez dans **Paramètres → Appareils et services → + Ajouter une intégration**
2. Cherchez **Automation Monitor** et cliquez dessus
3. Confirmez - aucune configuration n'est nécessaire pour l'activer

`sensor.failed_automations` et `sensor.linked_entities_unavailable`
apparaissent immédiatement. Pour modifier un réglage plus tard, ouvrez
l'entrée de l'intégration et cliquez sur **Configurer** (voir
Configuration).

## Carte de tableau de bord

L'intégration fournit sa propre carte de tableau de bord et la charge
automatiquement - pas de téléchargement séparé, pas de ressource de
tableau de bord à ajouter à la main. Après une installation ou une mise
à jour, rechargez une fois le navigateur (la carte a la même version que
l'intégration).

Ajoutez-la via **Modifier le tableau de bord → Ajouter une carte →
Automation Monitor**, ou en YAML :

```yaml
type: custom:automation-monitor-card
```

Elle affiche les deux listes (automatisations en échec, entités liées
indisponibles), un badge de comptage par capteur dans l'en-tête, les
labels en pause (voir Surveillance conditionnelle) et un court message
« tout va bien » quand il n'y a rien à signaler. Toucher une entrée
ouvre l'éditeur d'automatisation (automatisation en échec) ou la page de
l'appareil (entité indisponible).

Tout se règle dans l'éditeur visuel ou en YAML :

<img src="assets/card-editor.png" width="420" alt="Éditeur visuel de la carte avec la section Filtres dépliée">

Toutes les options sont facultatives :

| Option | Défaut | Description |
| --- | --- | --- |
| `title` | `Automation Monitor` | Titre de la carte ; `""` le masque |
| `sections` | `[failed, linked]` | Listes à afficher, dans cet ordre |
| `failed_fields` | `[last_error_time, error_message]` | Lignes par automatisation en échec, sous son nom : au choix parmi `entity_id`, `error_step`, `last_error_time`, `error_message`, `consecutive_failures` |
| `linked_fields` | `[unavailable_since, referenced_by]` | Lignes par entité indisponible : au choix parmi `entity_id`, `state`, `unavailable_since`, `referenced_by` |
| `sort` | `newest` | `newest` (plus récentes d'abord), `oldest` (plus anciennes d'abord) ou `name` |
| `time_format` | `relative` | `relative` (« il y a 5 minutes ») ou `absolute` |
| `max_items` | `0` | Nombre max. d'entrées par liste, `0` = toutes |
| `tap_action` | `default` | `default` (éditeur/page de l'appareil), `more_info` ou `none` |
| `show_search` | `false` | Champ de recherche dans la carte, filtre pendant la saisie |
| `show_paused_labels` | `true` | Afficher les labels conditionnels en pause |
| `show_reset_button` | `false` | Bouton de réinitialisation par automatisation en échec (appelle `automation_monitor.reset`) |
| `hide_if_empty` | `false` | Masquer toute la carte quand il n'y a rien à signaler |
| `empty_message` | - | Texte personnalisé à la place du message « tout va bien » |
| `failed_entity` / `linked_entity` | `sensor.failed_automations` / `sensor.linked_entities_unavailable` | Seulement si vous avez renommé les capteurs |

**Filtres** - tous combinés par ET ; les motifs d'entités sont des
entity_ids avec `*` comme joker, sous forme de liste ou séparés par des
virgules :

| Option | S'applique à | Description |
| --- | --- | --- |
| `include_entities` | les deux | Uniquement ces entités (l'automatisation, ou l'entité indisponible) |
| `exclude_entities` | les deux | Masquer ces entités |
| `labels` | les deux | Uniquement les entrées avec au moins un de ces labels (IDs de label ; entité ou son appareil) |
| `exclude_labels` | les deux | Masquer les entrées portant un de ces labels |
| `search` | les deux | Filtre de texte fixe sur le nom, l'entity_id et le texte d'erreur / les automatisations utilisatrices |
| `error_contains` | échecs | Uniquement les échecs dont le message d'erreur contient un de ces textes |
| `min_consecutive_failures` | échecs | Uniquement les échecs avec au moins ce nombre d'échecs consécutifs |
| `min_unavailable_minutes` | liées | Uniquement les entités indisponibles depuis au moins ce temps |
| `referenced_by` | liées | Uniquement les entités utilisées par des automatisations/scripts/scènes correspondants |

Une carte limitée à une seule liste, filtrée sur les automatisations
correspondantes, avec tous les champs, les heures absolues et le champ
de recherche :

<img src="assets/card-filtered.png" width="460" alt="Carte filtrée affichant une automatisation en échec avec tous les champs et un champ de recherche">

Exemple - une carte par zone de la maison, seulement ce qui est en panne
depuis un moment, masquée quand tout va bien :

```yaml
type: custom:automation-monitor-card
title: Jardin
include_entities: automation.jardin_*, switch.jardin_*
min_unavailable_minutes: 60
failed_fields: [error_step, last_error_time, error_message]
show_reset_button: true
hide_if_empty: true
```

Les textes de la carte existent en anglais et en allemand, selon la
langue de votre profil ; pour les autres langues, la carte s'affiche en
anglais.

## Utilisation

Une fois installés, les deux capteurs fonctionnent de manière passive -
rien à déclencher à la main au quotidien :

- **`sensor.failed_automations`** reflète les automatisations actuellement
  en échec dans son attribut `automations` ; voir Carte de tableau de
  bord ci-dessus, ou Automatisation de notification recommandée /
  Modèles de carte Markdown ci-dessous, pour des façons prêtes à l'emploi
  de l'afficher sur un tableau de bord ou en notification
- **Une automatisation regroupée avec plusieurs déclencheurs
  indépendants** (par ex. une automatisation qui réagit séparément à la
  présence, à une télécommande et à la position du soleil via un
  `choose:`) peut apparaître plusieurs fois en même temps dans
  `automations` - une entrée par déclencheur actuellement en échec, pas
  une par automatisation. Une exécution réussie sur un *autre*
  déclencheur n'efface plus l'échec encore suivi d'un déclencheur sans
  rapport simplement parce qu'ils partagent le même entity_id
- **`sensor.linked_entities_unavailable`** reflète dans son attribut
  `entities` les entités utilisées par vos automatisations/scripts/scènes
  qui sont injoignables au-delà du seuil configuré
- Avec la **surveillance conditionnelle**, les deux capteurs listent
  aussi les labels actuellement en pause dans leur attribut
  `paused_labels` (voir Configuration → Surveillance conditionnelle)
- Appelez `automation_monitor.reset` pour effacer une ou plusieurs
  entrées d'échec bloquées sans attendre un redémarrage ou une nouvelle
  exécution réussie (voir Actions)
- Appelez `automation_monitor.rebuild_linked_entities` juste après avoir
  modifié le contenu d'un script, pour prendre en compte le changement
  immédiatement au lieu d'attendre la reconstruction périodique de
  sécurité (voir Actions)
- **Un redémarrage de Home Assistant réinitialise les deux capteurs** -
  aucune persistance entre redémarrages, c'est voulu.
  `sensor.failed_automations` repart vide (il ne réagit qu'à un nouveau
  déclenchement, pas à ce qui était déjà cassé avant). Pour
  `sensor.linked_entities_unavailable`, un appareil en panne depuis des
  jours doit en général attendre *à nouveau* le seuil complet après un
  redémarrage, car la plupart des entités reçoivent un horodatage frais
  de leur intégration au démarrage de HA.

## Classification des échecs

Seules les vraies erreurs d'exécution comptent comme « échec » - lues
dans le résultat `script_execution` de la trace HA, pas par comparaison
de texte dans les journaux. Une action `condition:` non remplie en cours
d'exécution n'est *pas* un échec (comportement voulu) ; un
`stop: ... error: true`, une exception non gérée, ou une étape qui a
utilisé `continue_on_error: true` pour avaler une vraie erreur, en sont.
Voir [TECHNICAL.md](TECHNICAL.md#failure-classification) (en anglais)
pour le tableau complet des valeurs de `script_execution` et la
justification de chacune - y compris pourquoi il a fallu des tests réels
pour y arriver, car une première tentative de distinguer « arrêt
voulu » et « vrai abandon » à partir des seules données de trace s'est
révélée fausse.

Classer une exécution comme échec ne la signale pas forcément tout de
suite : un deuxième réglage indépendant - le seuil d'échecs consécutifs
(par défaut 1, donc signalement dès le premier échec) - détermine
combien d'échecs *consécutifs* une automatisation doit avoir avant que
`sensor.failed_automations` ne la signale vraiment, avec une exception
optionnelle par entité pour les appareils particulièrement capricieux.
Voir Configuration.

Un troisième mécanisme, séparé : les **textes d'erreur ignorés**
(Réglages généraux) - une liste de fragments de texte comparés au
message d'erreur d'un échec. Si l'un d'eux correspond, l'exécution est
traitée comme si elle n'avait jamais eu lieu (pas de changement du
compteur, pas de signalement) - même s'il s'agit d'un vrai échec. Utile
pour une erreur précise et connue, intermittente (par ex. une erreur de
connexion passagère d'un appareil donné), que vous voulez faire taire
sans perdre la surveillance de toutes les *autres* façons dont cette
automatisation pourrait échouer, contrairement à l'exclusion de toute
l'automatisation (voir Configuration → Automatisations) ou de toute une
entité/tout un appareil (voir Configuration → Entités).

Utilise l'API de trace de HA plutôt que d'analyser les messages des
journaux (fragile - texte libre, dépendant de la langue, change d'une
version de HA à l'autre) - voir [TECHNICAL.md](TECHNICAL.md#data-source)
(en anglais) pour la mise en œuvre et ce qu'il faut vérifier en premier
si cela ne fonctionne plus avec une future version de HA.

## Détection des entités liées indisponibles

Un deuxième capteur indépendant pour un type de panne que le capteur
basé sur les traces ci-dessus ne peut pas voir du tout : un appel de
service ciblant une entité actuellement `unavailable` (par ex. un
appareil Zigbee/Wi-Fi qui ne répond pas) est ignoré en silence par la
distribution des services de HA, sans erreur de trace, avertissement
dans les journaux ni autre signal. Ce capteur adopte donc une approche
proactive au lieu d'attendre qu'une automatisation tourne et échoue : il
trouve toutes les entités utilisées par vos automatisations, scripts et
scènes, surveille leur état et signale celles qui sont `unavailable` de
façon continue (**pas** `unknown` - souvent légitime, par ex. juste après
un redémarrage) au-delà d'un seuil configurable (15 minutes par défaut).

Voir
[TECHNICAL.md](TECHNICAL.md#linked-entity-unavailability-detection-mechanism)
(en anglais) pour la résolution exacte des entités (y compris via des
cibles appareil/zone), la façon dont la correspondance reste à jour, et
la justification de chaque option de Configuration ci-dessous.

## Configuration

Cliquez sur **Configurer** dans l'entrée de l'intégration (Paramètres →
Appareils et services → Automation Monitor) pour ouvrir un menu à quatre
entrées (Réglages généraux, Entités, Automatisations, Surveillance
conditionnelle) :

![Menu des options : Réglages généraux, Entités, Automatisations](assets/options-menu.png)

### Réglages généraux

Les réglages qui ne concernent pas clairement une entité ou une
automatisation : le seuil de `linked_entities_unavailable` (voir
Détection des entités liées indisponibles), les labels exclus
(s'appliquent aux *deux* capteurs à la fois - voir plus bas en quoi cela
diffère des réglages par entité/automatisation), l'ouverture ou non
d'une alerte de réparation par capteur (voir Alertes de réparation), le
seuil global d'échecs consécutifs et les textes d'erreur ignorés (pour
ces deux derniers, voir Classification des échecs).

![Écran des réglages généraux](assets/options-general.png)

### Entités

Réglages au niveau des entités - choisies ici, valeurs saisies sur un
deuxième écran, car les sélecteurs de HA n'ont pas d'élément unique pour
« entité + nombre » :

![Écran des réglages des entités](assets/options-entities.png)

- **Entités ignorées** - ne concerne que
  `sensor.linked_entities_unavailable` (voir Détection des entités liées
  indisponibles)
- **Entités avec un seuil d'échecs consécutifs individuel** - ne concerne
  que `sensor.failed_automations` : remplace la valeur globale des
  Réglages généraux pour les automatisations qui utilisent cette entité
  précise - utile pour un appareil capricieux particulier (par ex. un
  maillon faible du réseau Zigbee) sans relever le seuil pour toutes les
  automatisations. Voir
  [TECHNICAL.md](TECHNICAL.md#per-entity-streak-threshold-override)
  (en anglais) pour les détails de correspondance et ce qui se passe
  avec plusieurs exceptions.

### Automatisations

Réglages au niveau des automatisations, même principe que pour les
Entités ci-dessus (sélection, puis écran de détail) :

![Écran des réglages des automatisations](assets/options-automations.png)

- **Ignorer les automatisations désactivées** - ne concerne que
  `sensor.linked_entities_unavailable` (voir Détection des entités liées
  indisponibles)
- **Automatisations avec exclusion individuelle par capteur** - choisissez
  ici les automatisations, puis indiquez sur l'écran suivant de quel(s)
  capteur(s) chacune doit être exclue. Contrairement à un label exclu
  (Réglages généraux, exclut toujours des *deux* capteurs), une
  automatisation peut ainsi être exclue d'un seul - par ex. une
  automatisation réputée capricieuse exclue de
  `sensor.failed_automations`, tandis que les entités qu'elle utilise
  restent suivies par `sensor.linked_entities_unavailable` (d'autres
  automatisations peuvent utiliser les mêmes entités).

### Surveillance conditionnelle

Des labels dont les automatisations/entités/appareils ne sont surveillés
**que tant qu'un capteur a un état donné** - choisissez les labels ici,
puis saisissez pour chacun le capteur et le(s) état(s) sur l'écran
suivant.

Cas typique : en quittant la maison, plusieurs prises connectées sont
coupées. Chaque automatisation utilisant un appareil derrière l'une
d'elles (HomePods, ...) apparaissait en échec, et les appareils
eux-mêmes comme indisponibles, alors que rien n'était vraiment cassé.
Mettez un label comme « Dépend de la présence » sur ces automatisations
(et/ou les appareils), liez-le par ex. à
`binary_sensor.home_occupied` = `on`, et ils ne sont tout simplement pas
vérifiés tant que personne n'est à la maison.

Tant que la condition d'un label n'est **pas** remplie, tout ce qui
porte ce label est traité exactement comme un label exclu (Réglages
généraux), pour les deux capteurs :

- **Automatisation avec le label** : ses exécutions ne sont pas
  classifiées (`sensor.failed_automations`), et elle ne sert pas de
  source pour `sensor.linked_entities_unavailable`. Les échecs déjà
  suivis sont effacés dès que la condition n'est plus remplie - par ex.
  un échec causé par la prise coupée quelques secondes avant que la
  présence ne passe à « absent ».
- **Entité ou appareil avec le label** : n'est pas suivi par
  `sensor.linked_entities_unavailable`.

Chaque label a son propre capteur et son/ses état(s), donc différents
labels peuvent être liés à différents capteurs, par ex. :

| Label | Capteur | Surveillé tant que |
| --- | --- | --- |
| Dépend de la présence | `binary_sensor.home_occupied` | `on` |
| Bureau | `binary_sensor.office_occupied` | `on` |
| Maison de vacances | `person.alex` | `home`, `holiday_home` |

Détails :

- Les **états** sont des états bruts, pas ceux affichés/traduits
  (`on`/`off`, `home`/`not_home`, ...). Plusieurs sont possibles,
  séparés par des virgules - la condition est remplie si le capteur est
  dans l'un d'eux.
- **Plusieurs labels conditionnels** sur un même objet : il n'est
  surveillé que tant que *toutes* leurs conditions sont remplies.
- **Capteur indisponible, inconnu ou absent** : la surveillance reste
  active (fail-open), pour qu'un capteur de présence défaillant ne puisse
  pas désactiver la surveillance en silence pour de bon.
- **Délai de grâce** (5 minutes par défaut, 0 le désactive) : une fois la
  condition de nouveau remplie, `sensor.failed_automations` ignore encore
  les automatisations portant le label pendant ce temps - les appareils
  rallumés par le même événement « arrivé à la maison » ont besoin d'un
  moment pour démarrer, et les automatisations d'arrivée qui les
  utilisent échoueraient justement dans cette fenêtre. Il ne démarre que
  lors d'un vrai passage de *non remplie* à *remplie* - pas quand le
  capteur passe d'un état autorisé à un autre (par ex. `home` →
  `holiday_home`), et pas après un redémarrage de Home Assistant.
  Pour `sensor.linked_entities_unavailable`, le seuil d'indisponibilité
  habituel joue le même rôle : il compte à partir du moment où la
  surveillance a repris, pas à partir du dernier changement d'état de
  l'appareil (peut-être indisponible depuis des heures).
- Modifier un label sur une automatisation/entité/un appareil prend effet
  à la prochaine exécution (automatisations en échec) ou à la prochaine
  reconstruction de la correspondance (entités liées, voir Actions) -
  comme pour les labels exclus.
- **Voir ce qui est en pause** : les deux capteurs ont un attribut
  `paused_labels` - les noms des labels conditionnels actuellement non
  surveillés (liste vide quand tout est vérifié). Pour
  `sensor.failed_automations`, cela inclut les labels encore dans le
  délai de grâce, et la liste se met à jour d'elle-même à la fin du
  délai. Pratique pour distinguer « 0 échec » de « 0 échec, mais une
  partie de la maison n'est pas vérifiée », par ex. dans une carte
  Markdown :

  ```jinja
  {% set paused = state_attr('sensor.failed_automations', 'paused_labels') %}
  {% if paused %}En pause : {{ paused | join(', ') }}{% endif %}
  ```
- **Journal** : un échec ou une entité indisponible retiré parce que sa
  surveillance a été mise en pause est inscrit comme « no longer
  monitored for now (conditional monitoring paused) », et non comme
  « recovered »/« became available again » - rien n'a réellement été
  réparé (voir Journal).

## Alertes de réparation

Deux interrupteurs indépendants dans les Réglages généraux (voir
Configuration), désactivés par défaut : un pour
`sensor.failed_automations`, un pour
`sensor.linked_entities_unavailable`. Activez l'un, les deux ou aucun -
ils ne s'influencent pas.

Apparaissent sous **Paramètres → Système → Réparations** - réservé aux
administrateurs, contrairement à la notification persistante (cloche)
qu'elles ont remplacée (ce composant HA ne connaît aucun ciblage par
utilisateur/administrateur - voir
[TECHNICAL.md](TECHNICAL.md#repairs-issues-internals), en anglais, pour
savoir pourquoi c'était assez important pour abandonner complètement
l'ancien mécanisme).

![Vue des réparations : une alerte ouverte signalée par Automation Monitor](assets/repairs-overview.png)

Une alerte par automatisation actuellement en échec / entité liée
actuellement indisponible - pas une carte regroupée comme avec
l'ancienne notification. Cela correspond à la façon dont la page
Réparations présente déjà plusieurs alertes, sous forme de lignes
séparées que l'on peut masquer individuellement :

- Créée dès qu'une automatisation/entité est signalée, mise à jour sur
  place à chaque échec suivant (nouveau message d'erreur/horodatage -
  l'issue_id reste le même, c'est donc la même ligne, pas une nouvelle
  qui s'accumule), et supprimée automatiquement une fois le problème
  résolu : une exécution réussie, l'entité de nouveau disponible, ou
  l'action `reset` qui l'efface (voir Actions). Également supprimée
  quand la surveillance conditionnelle met l'automatisation/l'entité en
  pause (voir Configuration → Surveillance conditionnelle).
- Ouvrir une alerte montre tous les détails, y compris un lien cliquable
  directement vers l'éditeur d'automatisation (ou, pour une entité liée,
  vers la page de son appareil) et, pour une entité liée, quelles
  automatisations/quels scripts l'utilisent :

  ![Détail d'une alerte de réparation, avec un lien cliquable vers l'éditeur d'automatisation](assets/repairs-detail.png)

- Désactiver un interrupteur efface immédiatement toutes les alertes
  ouvertes de ce capteur, même si certaines étaient ouvertes.
- Enregistrer *n'importe quelle* option (même sans rapport, comme le
  seuil) n'efface **pas** les alertes déjà ouvertes qui restent
  d'actualité - chaque synchronisation ne touche que les alertes
  portant le préfixe de son propre capteur, en comparant avec ce que le
  capteur signale actuellement, au lieu de tout effacer et de repartir
  de zéro.
- **« Ignorer » sur une alerte** la masque de la liste principale des
  réparations sans rien supprimer, et - contrairement à ce qu'on pourrait
  attendre - elle *reste* masquée même lors des mises à jour répétées du
  même problème (nouveau message d'erreur/horodatage à chaque nouvel
  échec). Elle ne réapparaît qu'une fois l'alerte réellement supprimée
  puis recréée, c'est-à-dire que l'automatisation/l'entité doit
  vraiment se rétablir au moins une fois avant d'échouer à nouveau. Voir
  [TECHNICAL.md](TECHNICAL.md#what-ignorierenignore-on-an-issue-actually-does)
  (en anglais) pour la vérification dans le code source de HA.

La gravité est toujours `warning` (pas `critical`) - un vrai problème
qui mérite un coup d'œil, mais rien qui ait fait tomber HA lui-même.
Détection uniquement, comme les capteurs : aucun processus de réparation
n'est proposé, l'alerte pointe simplement vers le même problème que le
capteur suit déjà - utilisez le lien vers l'éditeur, corrigez
l'automatisation/l'appareil, et l'alerte disparaît d'elle-même une fois
le problème résolu.

C'est pensé comme une vue admin rapide, toujours active si vous le
souhaitez, pas comme une alerte push sur votre téléphone - pour cela,
voir Automatisation de notification recommandée ci-dessous, que vous
pouvez utiliser en parallèle de ces interrupteurs (ils ne sont pas en
conflit ; l'un ouvre une entrée dans les réparations, l'autre envoie une
notification push unique par nouvel échec).

## Journal

Les deux capteurs inscrivent une entrée sur la page intégrée
**Paramètres → Activité** de HA (appelée **Journal** dans les anciennes
versions de HA - l'entrée de la barre latérale a été renommée dans une
version plus récente du frontend ; la page et l'URL sous-jacentes
s'appellent toujours `logbook`), une fois par véritable *transition*
signalement/résolution - pas à chaque mise à jour répétée d'une alerte
déjà ouverte, pour que cela se lise comme un vrai historique et non
comme du bruit :

- `sensor.failed_automations` : « **\<nom\>** failed: \<message d'erreur\> » /
  « **\<nom\>** recovered »
- `sensor.linked_entities_unavailable` : « **\<nom\>** became unavailable
  (referenced by an automation/script/scene) » / « **\<nom\>** became
  available again »

Si une entrée disparaît uniquement parce que la surveillance
conditionnelle l'a mise en pause (voir Configuration → Surveillance
conditionnelle), l'entrée indique à la place « no longer monitored for
now (conditional monitoring paused) », et l'événement
`automation_monitor_failure_resolved`/
`automation_monitor_linked_entity_available` correspondant contient
`reason: monitoring_paused` (sinon `reason: resolved`) - vos propres
automatisations qui écoutent ces événements peuvent donc distinguer les
deux cas.

Activé par défaut et indépendant des interrupteurs des alertes de
réparation ci-dessus (Réglages généraux) - vous pouvez avoir l'historique
d'activité sans alertes de réparation, ou l'inverse. Aucune
configuration, comme pour les entrées de journal `automation_triggered`
intégrées à HA.

## Langue

Anglais, allemand, français, espagnol et basque
(`en`/`de`/`fr`/`es`/`eu`) pour l'instant - l'allemand a été ajouté en
premier, à la demande d'un utilisateur germanophone qui trouvait les
notifications (alors uniquement en anglais) difficiles à suivre. Suit
automatiquement la langue système de HA (Paramètres → Système → Général
→ Langue, `hass.config.language`) - rien à configurer. Bascule sur
l'anglais pour toute autre langue.

Les noms d'entités, la boîte de dialogue des options, ainsi que les
titres et descriptions des alertes de réparation passent tous par le
système de traduction intégré de HA - rien de particulier ici, même si
le texte des alertes est généré à l'exécution à partir de données
réelles (message d'erreur, horodatage, lien) plutôt que d'un texte de
formulaire fixe. Voir [TECHNICAL.md](TECHNICAL.md#language-mechanism)
(en anglais) pour le fonctionnement et pourquoi cela a remplacé une
approche maison antérieure. Les *noms* d'entités/d'automatisations et
les messages d'erreur eux-mêmes ne sont jamais traduits (ce sont vos
propres données, ou le texte d'erreur d'une autre intégration).

Ajouter une langue : créez `translations/<lang>.json` sur le modèle de
`translations/en.json` - cela couvre ensemble les noms d'entités, la
boîte de dialogue des options et le texte des alertes de réparation,
sans mécanisme séparé à mettre à jour.

## Actions

`automation_monitor.reset` efface les échecs actuellement suivis sans
attendre un redémarrage ni que chaque automatisation réussisse à
nouveau - remet aussi à zéro son compteur d'échecs consécutifs (voir
Configuration / Classification des échecs), pour qu'elle ne soit pas
immédiatement re-signalée au prochain échec :

- Sans cible : efface tous les échecs actuellement suivis.
- `entity_id: automation.xyz` : efface toutes les entrées de cette
  automatisation, s'il y en a - une automatisation regroupée avec
  plusieurs déclencheurs indépendants (voir Utilisation ci-dessus) peut
  en avoir plusieurs à la fois.

`automation_monitor.rebuild_linked_entities` reconstruit immédiatement la
correspondance automatisation/script/scène → entité utilisée qu'emploie
le capteur des entités liées, au lieu d'attendre la reconstruction
périodique de sécurité toutes les 20 minutes. Sans cible ni champ -
utile juste après avoir modifié le contenu d'un script ou d'une scène
(voir Détection des entités liées indisponibles pour comprendre pourquoi
les scripts et les scènes en ont particulièrement besoin).

## Mise à jour

Installé via HACS (recommandé, voir Installation) ? HACS crée sa propre
entité de mise à jour pour chaque dépôt qu'il gère, dépôts personnalisés
compris - cherchez une entité du genre
`update.automation_monitor_update` (le nom exact peut varier), qui peut
réellement installer la nouvelle version, contrairement à une entité
maison interrogeant GitHub que ce projet fournissait autrefois (supprimée
en v0.9.0 précisément pour cette raison - voir CHANGELOG). Vous pouvez
aussi simplement regarder dans le panneau HACS.

Installé manuellement (sans HACS) ? Il n'y a aucune détection
automatique des mises à jour - surveillez la
[page des versions](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
ou [CHANGELOG.md](CHANGELOG.md), et répétez les étapes de l'installation
manuelle avec la nouvelle version quand vous voulez mettre à jour.

## Automatisation de notification recommandée (documentation uniquement, ne fait pas partie de l'intégration)

Vous voulez une notification push sur votre téléphone au lieu (ou en
plus) des interrupteurs d'alertes de réparation intégrés (voir Alertes
de réparation ci-dessus) ? Utilisez ceci - une alerte de réparation est
réservée aux administrateurs et se trouve dans Paramètres → Système →
Réparations, elle n'arrive pas en push sur votre téléphone. Ne se
déclenche que quand le nombre d'échecs *augmente* (un échec vraiment
nouveau), pas à chaque écriture d'état ni quand le nombre baisse après
une réinitialisation ou une nouvelle tentative réussie. Compare la liste
`automations` à sa valeur précédente pour que la notification ne
contienne que les entrées nouvellement ajoutées, même si plusieurs
échecs arrivent dans la même mise à jour.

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
        - action: notify.notify  # à remplacer par votre cible de notification, par ex. notify.mobile_app_votre_telephone
          data:
            title: "Échec de l'automatisation : {{ repeat.item.name }}"
            message: >
              {{ repeat.item.error_message }}
              ({{ repeat.item.error_step }}, {{ repeat.item.last_error_time }})
mode: queued
```

Remplacez `notify.notify` par une cible de notification précise (par ex.
`notify.mobile_app_votre_telephone`). `mode: queued` pour que des échecs
arrivant coup sur coup reçoivent chacun leur propre notification au
lieu de s'annuler les uns les autres.

## Modèles de carte Markdown (documentation uniquement, ne fait pas partie de l'intégration)

Une alternative à la Carte de tableau de bord ci-dessus : de simples
cartes Markdown avec des templates, si vous préférez construire
l'affichage vous-même. Elles montrent les mêmes données.

```yaml
type: markdown
content: >
  {% for a in state_attr('sensor.failed_automations', 'automations') %}
  **{{ a.name }}** - {{ a.last_error_time }}
  {{ a.error_message }}

  {% endfor %}
```

Une variante plus détaillée, partagée par le membre de la communauté
ArnaudFeld
([forum smarterkram.de](https://community.smarterkram.de/t/automation-monitor-neue-hacs-integration-fuer-fehlgeschlagene-automationen/551/8),
en allemand) - un titre avec le nombre actuel d'échecs, un bloc par
automatisation en échec (nom, entity_id, étape en erreur, horodatage
formaté, message d'erreur), et un message de succès quand il n'y a rien
à signaler (textes en allemand, à adapter) :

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

Même principe pour le capteur des entités liées, avec son attribut
`entities` :

```yaml
type: markdown
content: >
  {% for e in state_attr('sensor.linked_entities_unavailable', 'entities') %}
  **{{ e.name }}** - indisponible depuis {{ e.unavailable_since }}
  Utilisée par : {{ e.referenced_by | join(', ') }}

  {% endfor %}
```

## Contribuer

Voir [TECHNICAL.md](TECHNICAL.md) (en anglais) pour les notes
d'implémentation et la vérification du comportement interne de HA
derrière les choix non évidents de ce code.

1. Forkez le dépôt
2. Placez `custom_components/automation_monitor` dans le `config/custom_components/` de votre HA
3. Redémarrez Home Assistant après toute modification d'un fichier
   `.py` - recharger l'intégration depuis Paramètres → Appareils et
   services ne suffit **pas**, car un rechargement réexécute le module déjà importé au
   lieu de le relire depuis le disque
4. Lancez `pytest` (d'abord `pip install -r requirements_test.txt` si nécessaire) avant d'ouvrir une PR
5. Ouvrez une pull request

## Licence

[MIT](LICENSE)
