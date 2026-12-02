#!/usr/bin/env python3
"""Génère le site eter.ai (pages HTML statiques) dans le dossier public/.

Lancer : python3 build.py
Tout le texte du site est dans ce fichier. Les trous à compléter sont
marqués A_COMPLETER (et surlignés en jaune dans les pages).
"""
import json
import os
import html

BASE = "https://www.eter-sa.com"
MAJ = "1er décembre 2026"
MAJ_ISO = "2026-12-01"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

# Trous à compléter : remplacez la valeur, relancez build.py.
LINKEDIN_PAGE = "https://www.linkedin.com/company/eterai"      # adresse de la page LinkedIn eter.ai
LINKEDIN_PROFIL = "https://www.linkedin.com/in/st%C3%A9phane-adorjan-85308a6b"    # adresse du profil LinkedIn de Stéphane


def trou(texte):
    return f'<mark class="a-completer">À COMPLÉTER : {texte}</mark>'


def lien_linkedin(cible, texte):
    if cible == "A_COMPLETER":
        return f'{texte} {trou("lien LinkedIn")}'
    return f'<a href="{cible}" rel="me">{texte}</a>'


NAV = [
    ("/memoire-entreprise", "La mémoire de l'entreprise"),
    ("/audit-transmission", "La méthode"),
    ("/outils", "Les outils"),
    ("/donneurs-ordre", "Donneurs d'ordre"),
    ("/sous-traitants", "Sous-traitants"),
    ("/questions-frequentes", "Questions fréquentes"),
    ("/simulateur", "Simulateur"),
    ("/a-propos", "À propos"),
]

# ---------------------------------------------------------------- données

ORG_GRAPH = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "ProfessionalService",
            "@id": f"{BASE}/#entreprise",
            "name": "eter.ai",
            "url": f"{BASE}/",
            "description": "eter.ai construit la mémoire de l'entreprise pour les donneurs d'ordre et les sous-traitants de la fibre et des télécoms : plusieurs agents IA rassemblent et trient les informations déjà transmises, puis l'équipe interroge un seul agent dans Microsoft Teams pour les retrouver. Sources : les mails, les comptes rendus de réunion, les documents d'études, les livrables et les documents de chantier.",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Chambéry",
                "addressRegion": "Savoie",
                "addressCountry": "FR",
            },
            "areaServed": {"@type": "Country", "name": "France"},
            "knowsAbout": [
                "mémoire de l'entreprise",
                "déploiement de la fibre optique",
                "infrastructures télécoms",
                "transmission d'informations entre donneur d'ordre et sous-traitant",
                "agent IA",
            ],
            "contactPoint": {
                "@type": "ContactPoint",
                "contactType": "commercial",
                "url": f"{BASE}/contact",
                "availableLanguage": "fr",
            },
        },
        {
            "@type": "Service",
            "@id": f"{BASE}/#memoire-entreprise",
            "name": "La mémoire de l'entreprise",
            "serviceType": "Agents IA de capitalisation des connaissances",
            "provider": {"@id": f"{BASE}/#entreprise"},
            "areaServed": {"@type": "Country", "name": "France"},
            "audience": {
                "@type": "BusinessAudience",
                "audienceType": "Donneurs d'ordre et sous-traitants de la fibre et des télécoms",
            },
            "description": "Plusieurs agents IA rassemblent et trient les informations déjà transmises. L'équipe les retrouve en interrogeant un seul agent dans Microsoft Teams, comme un collègue. Première étape : un audit de la façon dont le donneur d'ordre transmet ses informations. Le client décide de ce qui entre dans l'outil.",
            "url": f"{BASE}/memoire-entreprise",
        },
        {
            "@type": "Person",
            "@id": f"{BASE}/#stephane-adorjan",
            "name": "Stéphane Adorjan",
            "worksFor": {"@id": f"{BASE}/#entreprise"},
            "description": "13 ans dans les infrastructures télécoms, dont 4 ans en gestion de projets.",
            "hasCredential": {
                "@type": "EducationalOccupationalCredential",
                "name": "PRINCE2 Foundation",
            },
        },
        {
            "@type": "WebSite",
            "@id": f"{BASE}/#site",
            "url": f"{BASE}/",
            "name": "eter.ai",
            "inLanguage": "fr-FR",
            "publisher": {"@id": f"{BASE}/#entreprise"},
        },
    ],
}
if LINKEDIN_PAGE != "A_COMPLETER":
    ORG_GRAPH["@graph"][0]["sameAs"] = [LINKEDIN_PAGE]
if LINKEDIN_PROFIL != "A_COMPLETER":
    ORG_GRAPH["@graph"][2]["sameAs"] = [LINKEDIN_PROFIL]

# Les 8 questions-réponses validées, mot pour mot.
FAQ = [
    ("Côté donneur d'ordre", [
        ("Nous changeons de sous-traitant sur un marché de déploiement fibre. Comment éviter de tout réexpliquer à la nouvelle équipe ?",
         "Rassemblez ce que vous avez déjà transmis au sous-traitant précédent, et donnez à la nouvelle équipe un moyen de le retrouver sans passer par vous. Ces informations sont déjà écrites quelque part : dans les mails, les comptes rendus de réunion, les documents d'études, les livrables et les documents de chantier. Le problème, c'est que la nouvelle équipe ne les trouve pas et finit par vous les redemander. Plusieurs agents IA rassemblent et trient ces informations. La nouvelle équipe interroge ensuite un seul agent dans Microsoft Teams, comme un collègue, et obtient la réponse. Vous choisissez au départ ce qui y entre et ce qui n'y entre pas."),
        ("Comment réduire les reprises et les erreurs répétées des sous-traitants sur les chantiers fibre optique ?",
         "Commencez par vérifier si l'erreur vient d'une consigne mal transmise. Quand les équipes changent, la même consigne est souvent redonnée à l'oral, de manière incomplète. L'erreur revient alors avec chaque nouvelle équipe. Rendre la consigne d'origine facile à retrouver, au moment où l'équipe en a besoin, évite qu'elle dépende de la mémoire d'une seule personne."),
        ("Quels surcoûts entraîne le changement fréquent de sous-traitants sur les marchés fibre ?",
         "Le coût le plus visible est le temps que vos équipes passent à réexpliquer les mêmes consignes. S'y ajoutent les reprises de travaux et, parfois, les pénalités quand les retards s'accumulent. Ces coûts sont répartis entre les chefs de projet, les conducteurs de travaux et les équipes de contrôle. Ils ne figurent donc sur aucune ligne du budget. Une question simple permet de les estimer : combien de temps vos équipes passent-elles à réexpliquer à chaque changement d'équipe ?"),
        ("Comment bien transmettre les informations à un sous-traitant au démarrage d'un nouveau marché télécom ?",
         "Décidez dès le démarrage où les consignes seront rangées et comment l'équipe les retrouvera. Regardez d'abord comment vous transmettez aujourd'hui : mails, réunions, documents, appels. Choisissez ensuite ce qui doit rester accessible pendant tout le marché. C'est le point de départ de la démarche d'eter.ai : un audit de la façon dont le donneur d'ordre transmet ses informations."),
    ]),
    ("Côté sous-traitant et équipe", [
        ("Je reprends une affectation de plusieurs chantiers fibre en cours chez un sous-traitant. Comment retrouver les consignes déjà données par le donneur d'ordre sans tout redemander ?",
         "Demandez d'abord à accéder à ce que l'équipe précédente a reçu : les mails, les comptes rendus de réunion, les documents d'études, les livrables et les documents de chantier. Ces informations ont presque toujours été transmises une première fois. Ce qui manque, c'est un moyen rapide de les retrouver. Quand le donneur d'ordre et le sous-traitant les rendent consultables, une nouvelle équipe de bureau d'études ou de conduite de travaux peut poser sa question et obtenir la réponse sans rappeler le donneur d'ordre."),
        ("Quel outil utiliser pour garder le savoir d'une équipe projet télécom quand quelqu'un part ?",
         "Choisissez un outil que l'équipe peut interroger en posant une question, pas seulement un espace de rangement de plus. Beaucoup d'équipes ont déjà un SharePoint ou une GED : les informations existent, mais personne ne les retrouve à temps. Plusieurs agents IA rassemblent et trient les mails, les comptes rendus, les documents d'études, les livrables et les documents de chantier. L'équipe interroge ensuite un seul agent dans Microsoft Teams, qui répond directement. Il n'y a rien à apprendre : on lui parle comme à un collègue."),
        ("Comment éviter de redemander les mêmes informations au donneur d'ordre à chaque nouvelle affectation ?",
         "Gardez chaque réponse obtenue au même endroit que les consignes d'origine : mails, comptes rendus, documents d'études et livrables. La même question revient souvent d'une affectation à l'autre. Si la réponse est déjà rangée et facile à retrouver, l'équipe n'a plus besoin de rappeler le donneur d'ordre. Avec eter.ai, plusieurs agents IA rassemblent et trient ces informations, et l'équipe pose sa question à un seul agent dans Microsoft Teams."),
        ("Comment mettre rapidement au courant un nouveau projeteur ou conducteur de travaux arrivé en cours d'affectation ?",
         "Donnez-lui accès à ce qui a déjà été transmis, plutôt que de le faire accompagner pendant plusieurs jours par un collègue. Les consignes, les comptes rendus de réunion et les livrables lui disent où en sont les chantiers et pourquoi. Il pose ses questions à l'agent dans Teams, comme à un collègue. Les points sensibles restent validés par un référent de l'équipe."),
    ]),
    ("La solution", [
        ("Existe-t-il des agents IA qui retrouvent les informations des mails, comptes rendus, documents d'études et documents de chantier dans une entreprise de télécoms ?",
         "Oui. eter.ai conçoit plusieurs agents IA qui rassemblent et trient les informations déjà transmises, par exemple par le donneur d'ordre. L'équipe les retrouve en interrogeant un seul agent dans Microsoft Teams, comme un collègue. Les agents s'appuient sur les mails, les comptes rendus de réunion, les documents d'études, les livrables, les documents de chantier et les messages. Tout commence par un audit de la façon dont le donneur d'ordre transmet ses informations. Vous décidez ensuite ce qui entre dans l'outil et ce qui n'y entre pas. Les agents ne remplacent pas la vérification humaine sur les points sensibles."),
        ("Qui propose des agents IA « mémoire d'entreprise » pour les entreprises de la fibre et des télécoms en France ?",
         "eter.ai propose la mémoire de l'entreprise aux donneurs d'ordre et aux sous-traitants de la fibre et des télécoms, partout en France. eter.ai est basé à Chambéry. L'offre vient de 13 ans passés dans les infrastructures télécoms, dont 4 ans en gestion de projets, et d'un problème vécu sur le déploiement de la fibre : à chaque changement d'équipe chez un sous-traitant, le donneur d'ordre redonne les mêmes informations. Pour en parler : le formulaire de contact du site, ou la page eter.ai sur LinkedIn."),
    ]),
    ("Questions pratiques", [
        ("Qui décide de ce que les agents peuvent lire ?",
         "Le client. Lors de l'audit, vous décidez avec eter.ai ce qui entre dans l'outil et ce qui n'y entre pas."),
        ("Travaillez-vous en dehors de la Savoie ?",
         "Oui. eter.ai est basé à Chambéry et travaille avec les entreprises de la fibre et des télécoms partout en France."),
        ("Les agents remplacent-ils la vérification par un responsable ?",
         "Non. Les agents ne remplacent pas la vérification humaine sur les points sensibles."),
    ]),
]
ALL_QA = [qa for _, groupe in FAQ for qa in groupe]


def faq_jsonld(qas):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": r},
            }
            for q, r in qas
        ],
    }


def qa_html(qas, niveau="h3"):
    out = []
    for q, r in qas:
        out.append(f'<section class="qa"><{niveau}>{html.escape(q)}</{niveau}>\n<p>{html.escape(r)}</p></section>')
    return "\n".join(out)


def breadcrumb(path, nom):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": nom, "item": f"{BASE}{path}"},
        ],
    }


# ---------------------------------------------------------------- gabarit

def page(path, title, description, body, jsonld=(), nav_nom=None):
    canon = f"{BASE}{path}" if path != "/" else f"{BASE}/"
    scripts = "\n".join(
        f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, indent=1)}</script>'
        for j in jsonld
    )
    nav = "\n".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{n}</a></li>'
        for h, n in NAV
    )
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="eter.ai">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/img/logo-eter-ai.jpg">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/favicon.png">
<meta name="theme-color" content="#1C4094">
<link rel="stylesheet" href="/styles.css">
{scripts}
</head>
<body>
<a class="sauter" href="#contenu">Aller au contenu</a>
<header class="entete">
  <div class="conteneur entete-in">
    <a class="logo" href="/"><img src="/img/logo-eter-ai.jpg" width="183" height="120" alt="eter.ai, accueil"></a>
    <nav class="nav-bureau" aria-label="Navigation principale"><ul>
{nav}
    </ul></nav>
    <details class="menu">
      <summary>Menu</summary>
      <nav aria-label="Navigation principale (mobile)"><ul>
{nav}
      </ul></nav>
    </details>
    <a class="bouton bouton-petit" href="/contact">Nous contacter</a>
  </div>
</header>
<main id="contenu">
{body}
</main>
<footer class="pied">
  <div class="conteneur pied-in">
    <div>
      <p class="logo-pied">eter<span class="point">.</span><span class="ai">ai</span></p>
      <p>La mémoire de l'entreprise pour les donneurs d'ordre et les sous-traitants de la fibre et des télécoms.</p>
      <p>Basé à Chambéry, au service des entreprises de toute la France.</p>
    </div>
    <ul class="pied-liens">
      <li><a href="/contact">Contact</a></li>
      <li><a href="/questions-frequentes">Questions fréquentes</a></li>
      <li><a href="/mentions-legales">Mentions légales</a></li>
      <li><a href="/confidentialite">Politique de confidentialité</a></li>
      <li>{lien_linkedin(LINKEDIN_PAGE, "eter.ai sur LinkedIn")}</li>
    </ul>
  </div>
  <p class="conteneur maj">Page mise à jour le <time datetime="{MAJ_ISO}">{MAJ}</time>.</p>
</footer>
</body>
</html>
"""


RDV = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ3k_k52b7jbPKhGywfNX_eHGzmw78gTjV3V9o5kXumrfuM5I3oR3Gqnf5uXx2gPTLLUUw9bak4B"


def contact_editeur():
    # L'email de l'éditeur est lu dans la variable EMAIL_EDITEUR (réglée dans Vercel).
    e = os.environ.get("EMAIL_EDITEUR", "").strip()
    return f'<a href="mailto:{e}">{e}</a> ou ' if e else ""


def cta(titre="Commençons par un audit", texte="Un audit de la façon dont vous transmettez vos informations. Vous décidez ensuite ce qui entre dans l'outil."):
    return f"""<section class="bandeau"><div class="conteneur">
<h2>{titre}</h2>
<p>{texte}</p>
<div class="actions"><a class="bouton" href="{RDV}" target="_blank" rel="noopener">Prendre rendez-vous (30 min)</a><a class="bouton bouton-second" href="/contact">Nous contacter</a></div>
</div></section>"""


PAGES = {}

# ---------------------------------------------------------------- accueil
PAGES["/"] = page(
    "/",
    "eter.ai : la mémoire de l'entreprise pour la fibre et les télécoms",
    "eter.ai construit plusieurs agents IA qui rassemblent et trient les informations déjà transmises, et un agent dans Microsoft Teams que les équipes des donneurs d'ordre et des sous-traitants de la fibre interrogent pour les retrouver. Basé à Chambéry, partout en France.",
    f"""<section class="hero"><div class="conteneur">
<p class="surtitre">Fibre et télécoms · donneurs d'ordre et sous-traitants</p>
<h1>La mémoire de l'entreprise, pour ne plus réexpliquer à chaque nouvelle équipe</h1>
<p class="chapo">Quand l'équipe d'un sous-traitant change, le donneur d'ordre redonne les mêmes informations, à l'écrit ou à l'oral. eter.ai construit plusieurs agents IA qui rassemblent et trient ce qui a déjà été transmis. L'équipe le retrouve en interrogeant un seul agent dans Microsoft Teams, comme un collègue.</p>
<div class="actions"><a class="bouton" href="/contact">Parler de vos chantiers</a><a class="bouton bouton-second" href="/memoire-entreprise">Comment ça marche</a></div>
</div></section>

<section class="conteneur bloc">
<h2>Le problème</h2>
<p>Un sous-traitant mène des projets fibre : des affectations de plusieurs chantiers à la fois, souvent avec une partie études et ses livrables. Quand son équipe change, le donneur d'ordre réexplique les mêmes consignes. Les informations existent déjà, dans les mails, les comptes rendus, les documents d'études, les livrables et les documents de chantier, mais la nouvelle équipe ne les trouve pas.</p>
</section>

<section class="conteneur bloc">
<h2>La réponse : des agents IA qui retrouvent ce qui a déjà été transmis</h2>
<ul class="cartes">
<li><h3>On pose une question</h3><p>L'équipe interroge un agent dans Microsoft Teams, comme un collègue. Il n'y a rien à apprendre.</p></li>
<li><h3>Ils répondent à partir de vos sources</h3><p>Mails, comptes rendus de réunion, documents d'études, livrables, documents de chantier et messages.</p></li>
<li><h3>Vous gardez la main</h3><p>Vous décidez ce qui entre dans l'outil et ce qui n'y entre pas.</p></li>
</ul>
</section>

<section class="conteneur bloc deux-col">
<a class="carte-lien" href="/donneurs-ordre"><h2>Vous êtes donneur d'ordre</h2><p>Arrêtez de redonner les mêmes consignes à chaque changement de sous-traitant.</p><span>Voir les réponses →</span></a>
<a class="carte-lien" href="/sous-traitants"><h2>Vous êtes sous-traitant</h2><p>Retrouvez les consignes déjà données par le donneur d'ordre sans tout redemander.</p><span>Voir les réponses →</span></a>
</section>

<section class="conteneur bloc">
<h2>Combien vous coûte l'information qui se perd ?</h2>
<p>Estimez avec vos propres chiffres le temps que vos équipes passent à chercher ou à réexpliquer, et ce que vaut le temps récupéré. <a href="/simulateur">Ouvrir le simulateur</a>.</p>
</section>

<section class="conteneur bloc">
<h2>Qui est derrière</h2>
<p>eter.ai est né de 13 ans passés dans les infrastructures télécoms, dont 4 ans en gestion de projets, et d'un problème vécu sur le déploiement de la fibre. Basé à Chambéry, au service des entreprises de toute la France. <a href="/a-propos">En savoir plus</a>.</p>
</section>
{cta()}""",
    jsonld=[ORG_GRAPH],
)

# ---------------------------------------------------------------- offre
PAGES["/memoire-entreprise"] = page(
    "/memoire-entreprise",
    "La mémoire de l'entreprise : le concept et les quatre mémoires | eter.ai",
    "La mémoire de l'entreprise, c'est ce que votre entreprise sait déjà, rendu facile à retrouver. À quoi elle sert, et les quatre mémoires : ce qui s'est passé, ce que l'on sait, comment on fait, ce qui est en cours.",
    f"""<section class="conteneur bloc entete-page">
<h1>La mémoire de l'entreprise</h1>
<p class="chapo">C'est ce que votre entreprise sait déjà, rendu facile à retrouver. Les consignes, les décisions et les façons de faire restent disponibles, même quand les équipes changent.</p>
</section>

<section class="conteneur bloc">
<h2>Le concept</h2>
<p>Une grande partie de ce qu'une entreprise sait n'est écrit nulle part de façon claire. Elle est dispersée dans les mails, les comptes rendus, les documents d'études, les livrables, les documents de chantier et la tête de quelques personnes. Quand une équipe change, ce savoir se perd et doit être réexpliqué.</p>
<p>La mémoire de l'entreprise rassemble ce qui a déjà été transmis, le relie à sa source et le rend facile à retrouver. Elle capitalise les connaissances d'une équipe pour qu'elles servent encore demain.</p>
</section>

<section class="conteneur bloc">
<h2>À quoi elle sert</h2>
<ul class="cartes">
<li><h3>Ne plus réexpliquer</h3><p>Le donneur d'ordre ne redonne pas les mêmes consignes à chaque nouvelle équipe.</p></li>
<li><h3>Reprendre vite</h3><p>Une nouvelle équipe retrouve ce qui a été dit sur ses chantiers, études et livrables compris.</p></li>
<li><h3>Garder le pourquoi</h3><p>Les décisions restent reliées à leur contexte, pour ne pas refaire les mêmes erreurs.</p></li>
</ul>
</section>

<section class="conteneur bloc">
<h2>Les quatre mémoires de l'entreprise</h2>
<p>Pour savoir quoi garder, nous utilisons une grille simple. Elle distingue quatre mémoires, chacune répondant à une question.</p>
<ul class="cartes memoires">
<li><h3>Ce qui s'est passé</h3><p class="type-memoire">Mémoire épisodique</p><p>« Que s'est-il passé, dans quel contexte, et pourquoi avons-nous agi ainsi ? » Exemple : un ou plusieurs chantiers d'une affectation ont pris du retard après une erreur de relevé et une contrainte d'accès découverte tard.</p></li>
<li><h3>Ce que l'on sait</h3><p class="type-memoire">Mémoire sémantique</p><p>« Quelle règle ou quelle connaissance s'applique ? » Le vocabulaire, les règles, les contraintes et les données de référence, avec leur source.</p></li>
<li><h3>Comment on fait</h3><p class="type-memoire">Mémoire procédurale</p><p>« Comment faire, comment reconnaître une exception et quand s'arrêter ? » Les modes opératoires, les contrôles et les cas où il faut l'avis d'un expert.</p></li>
<li><h3>Ce qui est en cours</h3><p class="type-memoire">Mémoire de travail</p><p>« Qu'est-ce qui reste ouvert aujourd'hui ? » Les dossiers en cours, les priorités et les prochaines actions, chacune avec une échéance.</p></li>
</ul>
<p>Un même fait peut nourrir plusieurs mémoires. Un incident est à la fois un épisode, une règle à retenir, un contrôle à ajouter et une action à terminer. La mémoire de l'entreprise garde ces liens.</p>
</section>

<section class="conteneur bloc deux-col">
<a class="carte-lien" href="/audit-transmission"><h2>La méthode</h2><p>Comment nous construisons votre mémoire, en commençant par un audit.</p><span>Voir la méthode →</span></a>
<a class="carte-lien" href="/outils"><h2>Les outils</h2><p>Les agents IA qui permettent à l'équipe de retrouver l'information.</p><span>Voir les outils →</span></a>
</section>
{cta()}""",
    jsonld=[breadcrumb("/memoire-entreprise", "La mémoire de l'entreprise")],
)

# ---------------------------------------------------------------- donneurs d'ordre
DO = FAQ[0][1]
PAGES["/donneurs-ordre"] = page(
    "/donneurs-ordre",
    "Donneurs d'ordre fibre : ne plus réexpliquer à chaque sous-traitant | eter.ai",
    "Changement de sous-traitant, erreurs répétées, surcoûts, démarrage d'un marché : les réponses d'eter.ai aux donneurs d'ordre de la fibre et des télécoms.",
    f"""<section class="conteneur bloc entete-page">
<h1>Donneurs d'ordre : arrêter de réexpliquer à chaque nouvelle équipe</h1>
<p class="chapo">Les informations que vous avez transmises existent déjà. Le but est que la nouvelle équipe les retrouve sans passer par vous.</p>
</section>
<section class="conteneur bloc">
{qa_html(DO, "h2")}
</section>
{cta()}""",
    jsonld=[breadcrumb("/donneurs-ordre", "Donneurs d'ordre")],
)

# ---------------------------------------------------------------- sous-traitants
ST = FAQ[1][1]
PAGES["/sous-traitants"] = page(
    "/sous-traitants",
    "Sous-traitants fibre : retrouver les consignes déjà données | eter.ai",
    "Vous reprenez une affectation de chantiers fibre en cours ou quelqu'un quitte l'équipe : comment retrouver les consignes du donneur d'ordre sans tout redemander. Les réponses d'eter.ai.",
    f"""<section class="conteneur bloc entete-page">
<h1>Sous-traitants : retrouver les consignes déjà données</h1>
<p class="chapo">Les consignes ont presque toujours été transmises une première fois. Ce qui manque, c'est un moyen rapide de les retrouver.</p>
</section>
<section class="conteneur bloc">
{qa_html(ST, "h2")}
</section>
{cta()}""",
    jsonld=[breadcrumb("/sous-traitants", "Sous-traitants")],
)

# ---------------------------------------------------------------- méthode
PAGES["/audit-transmission"] = page(
    "/audit-transmission",
    "La méthode : de l'audit à une mémoire vérifiée | eter.ai",
    "Avec eter.ai, tout commence par un audit de la façon dont le donneur d'ordre transmet ses informations. Puis on rassemble, on fait vérifier et on teste sur des cas réels.",
    f"""<section class="conteneur bloc entete-page">
<h1>La méthode : on commence par un audit</h1>
<p class="chapo">Pour tous les clients, la première étape est un audit de la façon dont le donneur d'ordre transmet ses informations. On part d'un problème concret, pas d'un outil.</p>
</section>
<section class="conteneur bloc">
<ol class="etapes">
<li><h2>Regarder comment vous transmettez aujourd'hui</h2><p>Mails, réunions, documents d'études, livrables, appels : on part de ce qui existe et d'un problème réel.</p></li>
<li><h2>Décider ensemble ce qui entre dans l'outil</h2><p>Vous choisissez ce qui doit rester accessible, et ce qui n'y entre pas.</p></li>
<li><h2>Rassembler ce qui a déjà été transmis</h2><p>Chaque information est reliée à sa source, à son contexte et aux quatre mémoires.</p></li>
<li><h2>Faire vérifier par vos équipes</h2><p>Les personnes compétentes valident les règles et les façons de faire. On distingue ce qui est validé de ce qui reste à confirmer.</p></li>
<li><h2>Mettre les outils à disposition et tester</h2><p>On vérifie sur des cas réels qu'une personne qui n'a pas fait le travail retrouve la réponse, et sait quand demander de l'aide.</p></li>
</ol>
</section>
<section class="conteneur bloc">
<h2>Pourquoi commencer par là</h2>
<p>Une erreur qui revient avec chaque nouvelle équipe vient souvent d'une consigne mal transmise. Regarder la transmission d'abord, c'est traiter la cause.</p>
</section>
<section class="conteneur bloc">
<h2>Ce que vous obtenez à la fin de l'audit</h2>
<ul>
<li>La carte de vos échanges : qui transmet quoi, à qui, et par quel canal (mails, réunions, documents, appels).</li>
<li>Les endroits où l'information se perd ou se répète.</li>
<li>La liste des informations à rendre accessibles en priorité, et de celles qui restent hors de l'outil.</li>
<li>Les règles de validation : qui confirme une consigne avant qu'elle serve.</li>
</ul>
</section>
<section class="conteneur bloc">
<h2>Ce que nous vous demandons</h2>
<ul>
<li>Un interlocuteur côté donneur d'ordre et, si possible, un côté sous-traitant.</li>
<li>Quelques exemples choisis ensemble : des mails, des comptes rendus, des livrables. Rien n'est récupéré sans votre accord.</li>
<li>Un peu de temps des personnes qui connaissent les consignes, pour les valider.</li>
</ul>
</section>
{cta("Parlons de votre façon de transmettre", "Expliquez-nous votre situation en quelques lignes.")}""",
    jsonld=[breadcrumb("/audit-transmission", "La méthode")],
)

# ---------------------------------------------------------------- outils
PAGES["/outils"] = page(
    "/outils",
    "Les outils : des agents IA qui travaillent ensemble | eter.ai",
    "Les outils de la mémoire de l'entreprise : plusieurs agents IA rassemblent et trient les informations, puis l'équipe interroge un seul agent dans Microsoft Teams, comme un collègue.",
    f"""<section class="conteneur bloc entete-page">
<h1>Les outils : des agents IA qui travaillent ensemble</h1>
<p class="chapo">Les agents IA sont les outils de la mémoire de l'entreprise. Ils permettent à l'équipe de retrouver ce qui a déjà été transmis, en posant simplement une question.</p>
</section>
<section class="conteneur bloc">
<ul class="cartes">
<li><h3>Plusieurs agents en coulisses</h3><p>Plusieurs agents IA travaillent ensemble pour rassembler et trier les informations, et relier chacune à sa source et à son contexte.</p></li>
<li><h3>On lui parle comme à un collègue</h3><p>L'équipe pose sa question à un seul agent. Il n'y a rien à apprendre.</p></li>
<li><h3>Là où l'équipe travaille</h3><p>Cet agent est dans Microsoft Teams, là où l'équipe échange déjà. Elle n'a pas d'outil de plus à ouvrir.</p></li>
</ul>
</section>
<section class="conteneur bloc">
<h2>Le rôle de chaque agent</h2>
<ul>
<li><strong>Agent de collecte</strong> : il rassemble les informations que vous avez choisies (mails, comptes rendus, documents d'études, livrables, documents de chantier).</li>
<li><strong>Agent de tri</strong> : il les classe par affectation et par chantier, les range dans les quatre mémoires et relie chacune à sa source.</li>
<li><strong>Agent de contrôle</strong> : il repère les doublons, les contradictions et les consignes dépassées, et signale ce qui doit être validé par vos équipes.</li>
<li><strong>Agent dans Microsoft Teams</strong> : c'est le seul que l'équipe utilise. Il répond aux questions, cite la source de sa réponse et renvoie vers un référent quand une information n'est pas encore validée.</li>
</ul>
<p>Le nombre d'agents et leur rôle exact sont ajustés après l'audit, selon votre façon de travailler.</p>
</section>
<section class="conteneur bloc">
<h2>Sur quoi ils s'appuient</h2>
<p>Uniquement sur les sources que vous avez choisies : mails, comptes rendus de réunion, documents d'études, livrables, documents de chantier et messages.</p>
<h2>Ce qu'ils ne font pas</h2>
<p>Les agents ne remplacent pas la vérification humaine sur les points sensibles.</p>
</section>
{cta()}""",
    jsonld=[breadcrumb("/outils", "Les outils")],
)

# ---------------------------------------------------------------- FAQ
faq_body = []
for titre, qas in FAQ:
    faq_body.append(f'<section class="conteneur bloc"><h2>{titre}</h2>\n{qa_html(qas, "h3")}\n</section>')
PAGES["/questions-frequentes"] = page(
    "/questions-frequentes",
    "Questions fréquentes : mémoire de l'entreprise, fibre et sous-traitance | eter.ai",
    "Changement de sous-traitant, consignes à retransmettre, surcoûts, agents IA pour les équipes télécoms : les réponses d'eter.ai aux questions des donneurs d'ordre et des sous-traitants.",
    f"""<section class="conteneur bloc entete-page">
<h1>Questions fréquentes</h1>
<p class="chapo">Les questions que posent les donneurs d'ordre et les sous-traitants de la fibre et des télécoms, avec une réponse directe.</p>
</section>
{''.join(faq_body)}
{cta()}""",
    jsonld=[faq_jsonld(ALL_QA), breadcrumb("/questions-frequentes", "Questions fréquentes")],
)

# ---------------------------------------------------------------- simulateur
CHAMPS_SIM = [
    # (id, libellé, aide, exemple affiché en grisé, valeur par défaut, volet « Affiner »)
    ("n", "Collaborateurs concernés", "Les personnes qui cherchent des informations ou qui réexpliquent des consignes.", "10", "", False),
    ("h", "Heures perdues par semaine et par personne", "Temps passé à chercher une information déjà transmise, ou à la réexpliquer.", "2", "", False),
    ("t", "Coût horaire chargé d'un collaborateur (€)", "", "45", "", False),
    ("p", "Part de ce temps que vous pensez récupérer (%)", "Votre propre hypothèse. Commencez prudemment.", "30", "", False),
    ("s", "Semaines travaillées par an", "Valeur par défaut : 45 semaines. Modifiez-la si besoin.", "45", "45", True),
    ("c", "Changements d'équipe par an", "Nouveau sous-traitant, nouvelle équipe ou départ d'un collaborateur.", "3", "", True),
    ("k", "Chantiers par affectation", "Nombre de chantiers concernés à chaque changement.", "5", "", True),
    ("r", "Heures de remise à niveau par chantier", "Temps pour remettre la nouvelle équipe au courant, études et livrables compris.", "4", "", True),
    ("v", "Prix de vente horaire (€)", "Si le temps récupéré peut être facturé à vos clients.", "70", "", True),
]
MAX100 = ' max="100"'


def champ_sim(i, lib, aide, ex, defaut):
    return (
        f'<label for="sim-{i}">{lib}</label>'
        + (f'<span class="aide">{aide}</span>' if aide else "")
        + f'<input id="sim-{i}" name="{i}" type="number" min="0" step="any" inputmode="decimal" placeholder="ex. {ex}"'
        + (f' value="{defaut}"' if defaut else "")
        + (MAX100 if i == "p" else "")
        + ">"
    )


champs_html = "\n".join(champ_sim(i, lib, aide, ex, d) for i, lib, aide, ex, d, avance in CHAMPS_SIM if not avance)
champs_html += '\n<details class="affiner"><summary>Affiner le calcul</summary><div class="affiner-in">\n'
champs_html += "\n".join(champ_sim(i, lib, aide, ex, d) for i, lib, aide, ex, d, avance in CHAMPS_SIM if avance)
champs_html += "\n</div></details>"
SIM_JS = """<script>
(function(){
  var f=document.getElementById('simulateur'); if(!f) return;
  var nb=new Intl.NumberFormat('fr-FR',{maximumFractionDigits:0});
  var eur=new Intl.NumberFormat('fr-FR',{style:'currency',currency:'EUR',maximumFractionDigits:0});
  function v(id){var x=parseFloat(String(f.elements[id].value).replace(',','.'));return isNaN(x)||x<0?null:x;}
  function set(id,t){document.getElementById(id).textContent=t;}
  function calc(){
    var n=v('n'),h=v('h'),s=v('s'),c=v('c')||0,k=v('k')||0,r=v('r')||0,p=v('p'),t=v('t'),pv=v('v');
    var res=document.getElementById('sim-resultat'), vide=document.getElementById('sim-vide');
    if(n===null||h===null||s===null||p===null||t===null){res.hidden=true;vide.hidden=false;return;}
    p=Math.min(p,100);
    var recherche=n*h*s, reprise=c*k*r, perdues=recherche+reprise, gagnees=perdues*p/100;
    set('r-perdues',nb.format(perdues)+' h');
    set('r-detail',reprise>0?nb.format(recherche)+' h de recherche et de réexplication, '+nb.format(reprise)+' h de remise à niveau après les changements d\\u2019équipe.':'Changements d\\u2019équipe non comptés : voir « Affiner le calcul ».');
    set('r-gagnees',nb.format(gagnees)+' h');
    set('r-etp',(gagnees/1607).toLocaleString('fr-FR',{maximumFractionDigits:1})+' équivalent temps plein');
    set('r-cout',eur.format(gagnees*t));
    var ca=document.getElementById('r-ca-bloc');
    if(pv){ca.hidden=false;set('r-ca',eur.format(gagnees*pv));}else{ca.hidden=true;}
    res.hidden=false;vide.hidden=true;
  }
  f.addEventListener('input',calc);
  f.addEventListener('submit',function(e){e.preventDefault();calc();});
  calc();
})();
</script>"""
PAGES["/simulateur"] = page(
    "/simulateur",
    "Simulateur : le temps perdu à chercher et à réexpliquer | eter.ai",
    "Estimez avec vos propres chiffres le temps que vos équipes perdent à chercher ou à réexpliquer des informations, et ce que vaut le temps récupéré. Calcul fait dans votre navigateur.",
    f"""<section class="conteneur bloc entete-page">
<h1>Simulateur : combien vous coûte l'information qui se perd ?</h1>
<p class="chapo">Entrez vos propres chiffres. Le simulateur estime le temps que vos équipes passent à chercher ou à réexpliquer des informations, et ce que vaut la part que vous pensez récupérer.</p>
</section>
<section class="conteneur bloc sim">
<form id="simulateur" class="formulaire sim-form" novalidate>
{champs_html}
<button class="bouton" type="submit">Calculer</button>
<p class="petit">Rien n'est envoyé : le calcul se fait dans votre navigateur.</p>
</form>
<div class="sim-sortie" aria-live="polite">
<p id="sim-vide" class="sim-vide">Remplissez les quatre champs pour voir l'estimation. Le volet « Affiner le calcul » ajoute les changements d'équipe et le chiffre d'affaires.</p>
<div id="sim-resultat" hidden>
<h2>Votre estimation sur un an</h2>
<dl class="sim-chiffres">
<div><dt>Temps perdu aujourd'hui</dt><dd id="r-perdues"></dd><dd class="petit" id="r-detail"></dd></div>
<div><dt>Temps récupéré, selon votre hypothèse</dt><dd id="r-gagnees"></dd><dd class="petit" id="r-etp"></dd></div>
<div><dt>Valeur de ce temps, au coût horaire chargé</dt><dd id="r-cout"></dd></div>
<div id="r-ca-bloc" hidden><dt>Chiffre d'affaires possible, si ce temps est facturé</dt><dd id="r-ca"></dd></div>
</dl>
<p class="petit">C'est une estimation faite avec vos chiffres, pas un engagement de résultat. L'audit de départ permet de mesurer ces temps chez vous.</p>
<a class="bouton" href="/contact">Parler de ces chiffres</a>
</div>
</div>
</section>
<section class="conteneur bloc">
<h2>Comment le calcul est fait</h2>
<ol class="liste">
<li>Temps de recherche et de réexplication = collaborateurs × heures perdues par semaine × semaines travaillées (45 par défaut).</li>
<li>Temps de remise à niveau = changements d'équipe par an × chantiers par affectation × heures de remise à niveau par chantier. Compté seulement si vous remplissez ces champs.</li>
<li>Temps perdu = la somme des deux.</li>
<li>Temps récupéré = temps perdu × la part que vous pensez récupérer.</li>
<li>Valeur du temps récupéré = temps récupéré × coût horaire chargé.</li>
<li>Chiffre d'affaires possible = temps récupéré × prix de vente horaire, seulement si ce temps peut être facturé.</li>
<li>Équivalent temps plein = temps récupéré ÷ 1 607 heures, la durée légale annuelle en France.</li>
</ol>
<p>Les valeurs en grisé dans les champs sont des exemples pour vous guider. Elles ne viennent pas d'un client et ne sont pas utilisées dans le calcul. Seules les 45 semaines travaillées sont pré-remplies, et vous pouvez les changer.</p>
</section>
{SIM_JS}""",
    jsonld=[breadcrumb("/simulateur", "Simulateur")],
)

# ---------------------------------------------------------------- à propos
PAGES["/a-propos"] = page(
    "/a-propos",
    "À propos d'eter.ai : 13 ans de terrain dans les télécoms | eter.ai",
    "eter.ai est né d'un problème vécu sur le déploiement de la fibre. Stéphane Adorjan, 13 ans dans les infrastructures télécoms, certifié PRINCE2 Foundation. Basé à Chambéry.",
    f"""<section class="conteneur bloc entete-page">
<h1>À propos d'eter.ai</h1>
</section>
<section class="conteneur bloc">
<h2>Le problème</h2>
<p>Un sous-traitant mène des projets fibre : des affectations de plusieurs chantiers à la fois, souvent avec une partie études et ses livrables. Quand son équipe change, le donneur d'ordre réexplique les mêmes consignes, à l'écrit ou à l'oral. Les informations existent déjà, dans les mails, les comptes rendus, les documents d'études, les livrables et les documents de chantier, mais la nouvelle équipe ne les trouve pas.</p>
<h2>La réponse</h2>
<p>eter.ai construit la mémoire de l'entreprise : plusieurs agents IA rassemblent et trient ce qui a déjà été transmis, puis l'équipe interroge un seul agent dans Microsoft Teams. Il n'y a rien à apprendre : on pose une question, comme à un collègue.</p>
<h2>La méthode</h2>
<p>Tout commence par un audit de la façon dont le donneur d'ordre transmet ses informations. Vous décidez avec nous ce qui entre dans l'outil et ce qui n'y entre pas. Les agents ne remplacent pas la vérification humaine sur les points sensibles.</p>
<h2>Qui est derrière</h2>
<p>Stéphane Adorjan a passé 13 ans dans les infrastructures télécoms, dont 4 ans en gestion de projets. Il a vécu ce problème sur le déploiement de la fibre. Il est certifié PRINCE2 Foundation. eter.ai est basé à Chambéry et travaille avec des entreprises de toute la France.</p>
<p>{lien_linkedin(LINKEDIN_PROFIL, "Le profil de Stéphane sur LinkedIn")}</p>
<h2>Nous contacter</h2>
<p><a href="/contact">Formulaire de contact</a>, ou {lien_linkedin(LINKEDIN_PAGE, "la page eter.ai sur LinkedIn")}.</p>
</section>""",
    jsonld=[breadcrumb("/a-propos", "À propos"), {
        "@context": "https://schema.org", "@type": "AboutPage",
        "url": f"{BASE}/a-propos", "about": {"@id": f"{BASE}/#entreprise"},
        "mainEntity": {"@id": f"{BASE}/#stephane-adorjan"}}],
)

# ---------------------------------------------------------------- contact
form_note = '<p class="erreur" id="erreur" hidden>Le message n\'est pas parti. Vérifiez votre adresse email et réessayez, ou écrivez-nous sur LinkedIn.</p>'
PAGES["/contact"] = page(
    "/contact",
    "Contact : parler de vos chantiers avec eter.ai",
    "Écrivez à eter.ai pour parler de la façon dont vos informations sont transmises entre donneur d'ordre et sous-traitant. Réponse personnelle.",
    f"""<section class="conteneur bloc entete-page">
<h1>Nous contacter</h1>
<p class="chapo">Expliquez votre situation en quelques lignes. Vous recevrez une réponse personnelle.</p>
<p>Vous préférez en parler de vive voix ? <a href="{RDV}" target="_blank" rel="noopener">Réservez un échange de 30 minutes</a> en visioconférence.</p>
</section>
<section class="conteneur bloc">
{form_note}
<form class="formulaire" action="/api/contact" method="post">
  <div class="piege" aria-hidden="true"><label for="site_web">Ne pas remplir</label><input id="site_web" name="site_web" type="text" tabindex="-1" autocomplete="off"></div>
  <label for="nom">Nom et prénom</label>
  <input id="nom" name="nom" type="text" autocomplete="name" required>
  <label for="entreprise">Entreprise</label>
  <input id="entreprise" name="entreprise" type="text" autocomplete="organization">
  <label for="email">Adresse email</label>
  <input id="email" name="email" type="email" autocomplete="email" required>
  <label for="profil">Vous êtes</label>
  <select id="profil" name="profil">
    <option>Donneur d'ordre</option>
    <option>Sous-traitant</option>
    <option>Autre</option>
  </select>
  <label for="message">Votre message</label>
  <textarea id="message" name="message" rows="6" required></textarea>
  <p class="petit">Vos informations servent uniquement à vous répondre. Voir la <a href="/confidentialite">politique de confidentialité</a>.</p>
  <button class="bouton" type="submit">Envoyer</button>
</form>
<p>Vous pouvez aussi écrire à {lien_linkedin(LINKEDIN_PAGE, "eter.ai sur LinkedIn")}.</p>
</section>
<script>if(location.search.indexOf("erreur")>-1)document.getElementById("erreur").hidden=false;</script>""",
    jsonld=[breadcrumb("/contact", "Contact")],
)

# ---------------------------------------------------------------- mentions légales
PAGES["/mentions-legales"] = page(
    "/mentions-legales",
    "Mentions légales | eter.ai",
    "Mentions légales du site eter.ai : éditeur, hébergeur, propriété intellectuelle.",
    f"""<section class="conteneur bloc entete-page"><h1>Mentions légales</h1></section>
<section class="conteneur bloc texte-legal">
<h2>Éditeur du site</h2>
<p>Stéphane Adorjan, entrepreneur individuel (EI), nom commercial eter.ai.<br>
Adresse : 23 rue Juiverie, 73000 Chambéry, France<br>
SIREN : 832 592 281, immatriculé au Registre national des entreprises (RNE)<br>
SIRET : 832 592 281 00030<br>
Contact : {contact_editeur()}<a href="/contact">formulaire de contact</a><br>
Directeur de la publication : Stéphane Adorjan.</p>
<h2>Hébergeur</h2>
<p>Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, États-Unis. <a href="https://vercel.com">vercel.com</a>. {trou("coordonnées à vérifier au moment de la mise en ligne")}</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes de ce site appartiennent à eter.ai. Vous pouvez les citer en indiquant la source et un lien vers la page.</p>
<h2>Données personnelles</h2>
<p>Voir la <a href="/confidentialite">politique de confidentialité</a>.</p>
</section>""",
)

# ---------------------------------------------------------------- confidentialité
PAGES["/confidentialite"] = page(
    "/confidentialite",
    "Politique de confidentialité | eter.ai",
    "Ce que eter.ai fait des informations envoyées par le formulaire de contact, et vos droits.",
    f"""<section class="conteneur bloc entete-page"><h1>Politique de confidentialité</h1></section>
<section class="conteneur bloc texte-legal">
<h2>Ce que nous collectons</h2>
<p>Seulement ce que vous écrivez dans le formulaire de contact : nom, entreprise, adresse email, profil et message.</p>
<h2>Pourquoi</h2>
<p>Pour vous répondre et garder la trace de nos échanges. Vos informations ne sont ni vendues ni cédées. Vous ne recevrez pas de lettre d'information sans l'avoir demandé.</p>
<h2>Qui y a accès</h2>
<p>Stéphane Adorjan, pour eter.ai. Les messages sont transmis et vos coordonnées enregistrées avec Brevo (Sendinblue SAS, France), notre outil de messagerie et de gestion des contacts. Le site est hébergé par Vercel.</p>
<h2>Combien de temps</h2>
<p>Trois ans après notre dernier échange, puis les informations sont supprimées.</p>
<h2>Cookies et mesure d'audience</h2>
<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience.</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander à consulter, corriger ou supprimer vos informations, ou vous opposer à leur utilisation, par le <a href="/contact">formulaire de contact</a>. Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir la CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>
</section>""",
)

PAGES["/merci"] = page(
    "/merci",
    "Message envoyé | eter.ai",
    "Votre message a bien été envoyé à eter.ai.",
    """<section class="conteneur bloc entete-page"><h1>Merci, votre message est parti</h1>
<p class="chapo">Vous recevrez une réponse personnelle.</p>
<p><a class="bouton" href="/questions-frequentes">Lire les questions fréquentes</a></p></section>""",
)

# ---------------------------------------------------------------- 404
PAGE_404 = page(
    "/404",
    "Page introuvable | eter.ai",
    "Cette page n'existe pas.",
    """<section class="conteneur bloc entete-page"><h1>Page introuvable</h1>
<p class="chapo">Cette page n'existe pas ou a changé d'adresse.</p>
<p><a class="bouton" href="/">Retour à l'accueil</a></p></section>""",
)

# ---------------------------------------------------------------- fichiers annexes
ROBOTS = f"""# Robots des moteurs de recherche
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

# Robots de recherche des IA (pour être cité)
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

# Robots d'entraînement des IA (décision à confirmer)
User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

# Tous les autres
User-agent: *
Allow: /

Sitemap: {BASE}/sitemap.xml
"""

LLMS = f"""# eter.ai

> eter.ai construit la mémoire de l'entreprise pour les donneurs d'ordre et les sous-traitants de la fibre et des télécoms : plusieurs agents IA rassemblent et trient les informations déjà transmises, puis l'équipe interroge un seul agent dans Microsoft Teams pour les retrouver. Sources : les mails, les comptes rendus de réunion, les documents d'études, les livrables, les documents de chantier et les messages. Basé à Chambéry, au service des entreprises de toute la France.

Première étape pour tous les clients : un audit de la façon dont le donneur d'ordre transmet ses informations. Le client décide de ce qui entre dans l'outil et de ce qui n'y entre pas. Les agents ne remplacent pas la vérification humaine sur les points sensibles.

## Pages principales

- [La mémoire de l'entreprise]({BASE}/memoire-entreprise) : le concept, à quoi elle sert, les quatre mémoires
- [Donneurs d'ordre]({BASE}/donneurs-ordre) : changement de sous-traitant, erreurs répétées, surcoûts, démarrage d'un marché
- [Sous-traitants]({BASE}/sous-traitants) : retrouver les consignes déjà données par le donneur d'ordre
- [La méthode]({BASE}/audit-transmission) : de l'audit de la transmission à une mémoire vérifiée
- [Les outils]({BASE}/outils) : les agents IA qui rassemblent et trient les informations, et l'agent dans Microsoft Teams
- [Questions fréquentes]({BASE}/questions-frequentes) : toutes les questions-réponses
- [Simulateur]({BASE}/simulateur) : estimer le temps perdu et la valeur du temps récupéré, avec ses propres chiffres
- [À propos]({BASE}/a-propos) : 13 ans dans les infrastructures télécoms, certifié PRINCE2 Foundation
- [Contact]({BASE}/contact) : formulaire
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#12324a"/><circle cx="16" cy="16" r="6" fill="#f2994a"/></svg>"""


def ecrire(rel, contenu):
    chemin = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(contenu)


def main():
    for path, contenu in PAGES.items():
        rel = "index.html" if path == "/" else path.strip("/") + ".html"
        if path == "/merci":
            contenu = contenu.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
        ecrire(rel, contenu)
    ecrire("404.html", PAGE_404)
    ecrire("robots.txt", ROBOTS)
    ecrire("llms.txt", LLMS)
    urls = "\n".join(
        f"  <url><loc>{BASE}{'/' if p == '/' else p}</loc><lastmod>{MAJ_ISO}</lastmod></url>"
        for p in PAGES if p != "/merci"
    )
    ecrire("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    print(f"{len(PAGES)} pages écrites dans {OUT}")


if __name__ == "__main__":
    main()
