#!/usr/bin/env python3
"""Build the French version of the site.

Reads the English pages (index.html, resume.html and the case studies in
work/) and writes their copies under fr/, translating every visible string and
fixing asset paths. Each page has its own list of string pairs (see PAGES).

Run it from the repository root after editing an English page:

    python3 tools/build_fr.py

Every English string listed below must still exist in the English page; if one
was edited, the script stops and names it so the translation can be updated.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://haguichem98-jpg.github.io/Chem.Hagui"

# ---------------------------------------------------------------------------
# Strings shared by both pages (navigation, footer, contact bits)
# ---------------------------------------------------------------------------
COMMON = [
    ('<a class="skip-link" href="#main">Skip to content</a>', '<a class="skip-link" href="#main">Aller au contenu</a>'),
    ('<nav class="nav__links" aria-label="Main">', '<nav class="nav__links" aria-label="Navigation principale">'),
    ('aria-label="Language"', 'aria-label="Langue"'),
    ('aria-label="Toggle dark mode"', 'aria-label="Activer ou désactiver le mode sombre"'),
    ('aria-label="Open menu"', 'aria-label="Ouvrir le menu"'),
    ("<span class=\"status-dot\"></span> Let's talk", '<span class="status-dot"></span> Discutons'),
    ('data-transition="Resume"', 'data-transition="CV"'),
    ('<span>Resume</span>', '<span>CV</span>'),
    ('>Resume</a>', '>CV</a>'),
    ('<h4>Pages</h4>', '<h4>Pages</h4>'),
    ('<li><a class="f-link" href="mailto:haguichem98@gmail.com">Email</a></li>', '<li><a class="f-link" href="mailto:haguichem98@gmail.com">E-mail</a></li>'),
    ('<span class="clock" data-clock>--:--</span> local time', '<span class="clock" data-clock>--:--</span> heure locale'),
    ('Download CV ↓', 'Télécharger le CV ↓'),
    ('<p style="margin-top: 16px; opacity: 0.7; max-width: 340px">Marketing Specialist — performance marketing, lead generation and paid media across European markets.</p>',
     '<p style="margin-top: 16px; opacity: 0.7; max-width: 340px">Spécialiste marketing — marketing de la performance, génération de leads et médias payants sur les marchés européens.</p>'),
    ('Chem Hagui. All rights reserved.', 'Chem Hagui. Tous droits réservés.'),
    ('class="to-top">Back to top', 'class="to-top">Retour en haut'),
    ('class="footer__side" data-transition="Star Catcher">Side project: Star Catcher <span>(built with Claude Code)</span>',
     'class="footer__side" data-transition="Star Catcher">Projet perso : Star Catcher <span>(créé avec Claude Code)</span>'),
    ('alt="Headshot of Chem Hagui"', 'alt="Photo de Chem Hagui"'),
]

# ---------------------------------------------------------------------------
# Portfolio page
# ---------------------------------------------------------------------------
INDEX = [
    ('aria-label="Chem Hagui — home"', 'aria-label="Chem Hagui — accueil"'),
    ('<title>Chem Hagui — Marketing Specialist · Portfolio</title>', '<title>Chem Hagui — Spécialiste Marketing · Portfolio</title>'),
    ('content="Portfolio of Chem Hagui, Marketing Specialist based in Amsterdam. Performance marketing, lead generation and paid media across European markets — case studies for IMI, MASS Analytics and Henkel."',
     'content="Portfolio de Chem Hagui, spécialiste marketing basée à Amsterdam. Marketing de la performance, génération de leads et médias payants sur les marchés européens — études de cas pour IMI, MASS Analytics et Henkel."'),
    ('<meta property="og:title" content="Chem Hagui — Marketing Specialist" />', '<meta property="og:title" content="Chem Hagui — Spécialiste Marketing" />'),
    ('content="Curious by nature, driven by results. Performance marketing, lead generation and paid media across European markets."',
     'content="Curieuse de nature, guidée par les résultats. Marketing de la performance, génération de leads et médias payants sur les marchés européens."'),
    ('<a class="nav__link" href="#about">About</a>', '<a class="nav__link" href="#about">À propos</a>'),
    ('<a class="nav__link" href="#work">Work</a>', '<a class="nav__link" href="#work">Projets</a>'),
    ('<a class="big" href="#about"><span>About</span></a>', '<a class="big" href="#about"><span>À propos</span></a>'),
    ('<a class="big" href="#work"><span><em>Work</em></span></a>', '<a class="big" href="#work"><span><em>Projets</em></span></a>'),
    ('<section class="hero" aria-label="Introduction">', '<section class="hero" aria-label="Présentation">'),
    ('<span class="status-dot"></span> Open to new opportunities · Amsterdam', '<span class="status-dot"></span> Ouverte à de nouvelles opportunités · Amsterdam'),
    ('<h1 class="hero__title" data-split>Marketing that <em>moves <span class="hero__name">numbers.', '<h1 class="hero__title" data-split>Un marketing qui <em>fait bouger les <span class="hero__name">chiffres.'),
    ('<strong>Curious by nature, driven by results.</strong><br />', '<strong>Curieuse de nature, guidée par les résultats.</strong><br />'),
    ('Marketing Specialist building performance marketing, lead generation and paid media that move numbers across European markets. Always learning, always testing, always looking for the next way to do it better.',
     'Spécialiste marketing, je conçois des campagnes de performance, de génération de leads et de médias payants qui font bouger les chiffres sur les marchés européens. Toujours en apprentissage, toujours en test, toujours à la recherche d\'une meilleure façon de faire.'),
    ('              See my work\n', '              Voir mes projets\n'),
    ('              View resume\n', '              Voir le CV\n'),
    ('alt="Portrait of Chem Hagui smiling"', 'alt="Portrait de Chem Hagui souriante"'),
    ('<span><b>3+ yrs</b>performance marketing</span>', '<span><b>3+ ans</b>en marketing de performance</span>'),
    ('<span><b>10+</b>European markets</span>', '<span><b>10+</b>marchés européens</span>'),
    ('<li data-reveal>Performance Marketing</li>', '<li data-reveal>Marketing de performance</li>'),
    ('<li data-reveal>Lead Generation</li>', '<li data-reveal>Génération de leads</li>'),
    ('<li data-reveal>Paid Media</li>', '<li data-reveal>Médias payants</li>'),
    ('<li data-reveal>Marketing Mix Modelling</li>', '<li data-reveal>Marketing Mix Modelling</li>'),
    ('<li data-reveal>CRM &amp; Automation</li>', '<li data-reveal>CRM &amp; automatisation</li>'),
    ('<li data-reveal>Social Media</li>', '<li data-reveal>Réseaux sociaux</li>'),
    ('<li data-reveal>Web Analytics</li>', '<li data-reveal>Web analytics</li>'),
    ('<li data-reveal>Brand Strategy</li>', '<li data-reveal>Stratégie de marque</li>'),
    ('<span class="eyebrow" data-reveal>About me</span>', '<span class="eyebrow" data-reveal>À propos</span>'),
    ("I don't wait to be handed a playbook. <em>I build one.</em>", "Je n'attends pas qu'on me donne un mode d'emploi. <em>Je le construis.</em>"),
    ('<span class="chip">3+ years experience</span>', '<span class="chip">3+ ans d\'expérience</span>'),
    ('<span class="chip">MSc Valedictorian</span>', '<span class="chip">Major de promotion (MSc)</span>'),
    ("I've spent the last 3 years building and running campaigns that actually move numbers. From designing Europe-wide lead generation strategies at IMI across 10+ markets, to building the first paid media strategy at a B2B SaaS company from scratch — I've owned marketing end-to-end, delivered measurable results, and been promoted within a year at every role I've taken. I'm looking for the next place where I can do my best work.",
     "Depuis 3 ans, je conçois et pilote des campagnes qui font réellement bouger les chiffres. De stratégies de génération de leads à l'échelle européenne chez IMI sur plus de 10 marchés, à la toute première stratégie média payante d'une entreprise SaaS B2B, construite de zéro — j'ai porté le marketing de bout en bout, obtenu des résultats mesurables et été promue en moins d'un an à chaque poste occupé. Je cherche le prochain endroit où donner le meilleur de moi-même."),
    ('>Read the full resume\n', '>Lire le CV complet\n'),
    ('<h3 class="stat-card__title">Paid Media &amp; Lead Generation</h3>', '<h3 class="stat-card__title">Médias payants &amp; génération de leads</h3>'),
    ('<p class="stat-card__label">Qualified leads per event across 10+ European markets</p>', '<p class="stat-card__label">Leads qualifiés par événement sur plus de 10 marchés européens</p>'),
    ('<h3 class="stat-card__title">Social Media Management</h3>', '<h3 class="stat-card__title">Gestion des réseaux sociaux</h3>'),
    ('<p class="stat-card__label">Engagement growth across paid &amp; social campaigns</p>', '<p class="stat-card__label">Croissance de l\'engagement sur les campagnes payantes &amp; sociales</p>'),
    ('<h3 class="stat-card__title">CRM &amp; Marketing Automation</h3>', '<h3 class="stat-card__title">CRM &amp; marketing automation</h3>'),
    ("<p class=\"stat-card__label\">Brands' CRM managed</p>", '<p class="stat-card__label">CRM de marques gérés</p>'),
    ('<h3 class="stat-card__title">Analytics &amp; Reporting</h3>', '<h3 class="stat-card__title">Analytics &amp; reporting</h3>'),
    ('<p class="stat-card__label">Markets tracked &amp; reported</p>', '<p class="stat-card__label">Marchés suivis &amp; analysés</p>'),
    ('Selected work · 2022 — 2026', 'Projets choisis · 2022 — 2026'),
    ('Case studies that <em class="accent">moved the numbers</em>', 'Des études de cas qui <em class="accent">ont fait bouger les chiffres</em>'),
    ('Three campaigns, three industries — industrial B2B, SaaS and FMCG. Each one owned end-to-end, from strategy to reporting.',
     'Trois campagnes, trois secteurs — B2B industriel, SaaS et grande consommation. Chacune portée de bout en bout, de la stratégie au reporting.'),
    ('<span class="work-row__title">B2B Lead Generation Campaign</span>', '<span class="work-row__title">Campagne de génération de leads B2B</span>'),
    ('<span class="work-row__title">Multi-Channel Paid Campaign with ROI Impact</span>', '<span class="work-row__title">Campagne payante multicanale à fort ROI</span>'),
    ('<span class="work-row__title">Online Brand Activation</span>', '<span class="work-row__title">Activation de marque en ligne</span>'),
    ('<span>Social</span><span>Search</span>', '<span>Social</span><span>Search</span>'),
    # case-study teasers
    ('aria-label="Case studies"', 'aria-label="Études de cas"'),
    ('<span class="eyebrow">Case study 01</span>', '<span class="eyebrow">Étude de cas 01</span>'),
    ('<span class="eyebrow">Case study 02</span>', '<span class="eyebrow">Étude de cas 02</span>'),
    ('<span class="eyebrow">Case study 03</span>', '<span class="eyebrow">Étude de cas 03</span>'),
    ('<dt>Client</dt>', '<dt>Client</dt>'),
    ('>Read the case study\n', '>Lire l\'étude de cas\n'),
    ('alt="IMI Food and Beverage landing page built from scratch"', 'alt="Landing page Food and Beverage d\'IMI créée de zéro"'),
    ('alt="Paid Ads Strategy framework: campaign elements, channel selection, frequency and scheduling, content revamping"', 'alt="Cadre de la stratégie publicitaire : éléments de campagne, choix des canaux, fréquence et calendrier, refonte des contenus"'),
    ('alt="Persil Deep Clean eCoupon visual: 2 euro discount, mother and child"', 'alt="Visuel e-coupon Persil Deep Clean : 2 euros de réduction, une mère et son enfant"'),
]

# Case-study titles: each appears on the homepage teasers, on its own page
# and as the "Next case study" link of the page before it.
TITLE_IMI = ('B2B Lead Generation <em>Campaign</em>', 'Campagne de génération <em>de leads B2B</em>')
TITLE_MASS = ('Multi-Channel Paid Campaign <em>with ROI Impact</em>', 'Campagne payante multicanale <em>à fort ROI</em>')
TITLE_HENKEL = ('Online Brand <em>Activation</em>', 'Activation de marque <em>en ligne</em>')

# ---------------------------------------------------------------------------
# "Results at a glance" strips: on each case page and its homepage teaser.
# Figures and labels are the ones in that case's Results block.
# ---------------------------------------------------------------------------
GLANCE = [
    ('<p class="glance__title">Results at a glance</p>', '<p class="glance__title">Résultats en un coup d\'œil</p>'),
]
GLANCE_IMI = [
    ('<li><b>60+</b><span>Qualified leads generated</span>', '<li><b>60+</b><span>Leads qualifiés générés</span>'),
    ('<li><b>4.2%</b><span>Landing page conversion rate</span>', '<li><b>4,2 %</b><span>Taux de conversion de la landing page</span>'),
    ('<li><b>85k+</b><span>Campaign impressions</span>', '<li><b>85k+</b><span>Impressions de campagne</span>'),
]
GLANCE_MASS = [
    ('<li><b>+84%</b><span>Demo requests</span>', '<li><b>+84 %</b><span>Demandes de démo</span>'),
    ('<li><b>+164%</b><span>Website users</span>', '<li><b>+164 %</b><span>Utilisateurs du site</span>'),
    ('<li><b>31%</b><span>Demo requests from Paid Search</span>', '<li><b>31 %</b><span>Demandes de démo issues du Search payant</span>'),
]
GLANCE_HENKEL = [
    ('<li><b>40.35%</b><span>VTR</span>', '<li><b>40,35 %</b><span>Taux de visionnage (VTR)</span>'),
    ('<li><b>40.7%</b><span>of NL target audience reached</span>', '<li><b>40,7 %</b><span>de l\'audience cible NL atteinte</span>'),
    ('<li><b>6.99%</b><span>Estimated ad recall lift rate</span>', '<li><b>6,99 %</b><span>Hausse estimée de la mémorisation publicitaire</span>'),
]

# ---------------------------------------------------------------------------
# Contact call-to-action and footer line shared by the homepage and case pages
# ---------------------------------------------------------------------------
CTA = [
    ("<span class=\"eyebrow\">Let's work together</span>", '<span class="eyebrow">Travaillons ensemble</span>'),
    ('Open to new <em>opportunities</em>', 'Ouverte à de nouvelles <em>opportunités</em>'),
    ("Looking for someone who can own a campaign from brief to board-ready results? I'd love to hear about it.",
     "Vous cherchez quelqu'un capable de porter une campagne du brief jusqu'aux résultats présentés en comité de direction ? J'aimerais beaucoup en discuter."),
    ('>View my resume\n', '>Voir mon CV\n'),
    ('>Get in touch\n', '>Me contacter\n'),
    ('<div><small>Address</small><span>Amsterdam, the Netherlands</span></div>', '<div><small>Adresse</small><span>Amsterdam, Pays-Bas</span></div>'),
    ('<small>Email</small>', '<small>E-mail</small>'),
    ('Open to work • Marketing Specialist • ', 'Ouverte aux offres • Spécialiste Marketing • '),
    ("data-transition=\"Contact\">Let's work <em>together</em>", 'data-transition="Contact">Travaillons <em>ensemble</em>'),
]

# ---------------------------------------------------------------------------
# Strings shared by every case-study page (work/*.html)
# ---------------------------------------------------------------------------
CASE = [
    ('aria-label="Chem Hagui — home"', 'aria-label="Chem Hagui — accueil"'),
    ('<a class="nav__link" href="../index.html#about">About</a>', '<a class="nav__link" href="../index.html#about">À propos</a>'),
    ('<a class="nav__link is-active" href="../index.html#work" aria-current="true">Work</a>', '<a class="nav__link is-active" href="../index.html#work" aria-current="true">Projets</a>'),
    ('<a class="big" href="../index.html#about"><span>About</span></a>', '<a class="big" href="../index.html#about"><span>À propos</span></a>'),
    ('<a class="big" href="../index.html#work"><span><em>Work</em></span></a>', '<a class="big" href="../index.html#work"><span><em>Projets</em></span></a>'),
    ('</svg>Back to all work</a>', '</svg>Retour à tous les projets</a>'),
    ('aria-label="Next case study"', 'aria-label="Étude de cas suivante"'),
    ('<span class="eyebrow">Next case study</span>', '<span class="eyebrow">Étude de cas suivante</span>'),
    ('<dt>Client</dt>', '<dt>Client</dt>'),
    ('<h3><span>?</span>The challenge</h3>', '<h3><span>?</span>Le défi</h3>'),
    ('<h3><span>✓</span>What I did</h3>', '<h3><span>✓</span>Mon intervention</h3>'),
    ('<span class="tools__title">Tool stack</span>', '<span class="tools__title">Outils</span>'),
    ('<span>Results</span>', '<span>Résultats</span>'),
]

# ---------------------------------------------------------------------------
# Case study page: work/imi-lead-generation.html
# ---------------------------------------------------------------------------
WORK_IMI = [
    ('B2B Lead Generation Campaign for IMI — Case study · Chem Hagui', 'Campagne de génération de leads B2B pour IMI — Étude de cas · Chem Hagui'),
    ('content="Case study: B2B lead generation campaign for IMI in Food &amp; Beverage (FBNL) — strategy, creative, execution and CRM handoff with LinkedIn Ads, a landing page and Salesforce."',
     'content="Étude de cas : campagne de génération de leads B2B pour IMI dans l\'agroalimentaire &amp; les boissons (FBNL) — stratégie, création, exécution et transfert CRM avec LinkedIn Ads, une landing page et Salesforce."'),
    ('<span class="eyebrow" data-reveal>Case study 01</span>', '<span class="eyebrow" data-reveal>Étude de cas 01</span>'),
    ('<div><dt>Market</dt><dd>Food &amp; Beverage · FBNL</dd></div>', '<div><dt>Marché</dt><dd>Agroalimentaire &amp; boissons · FBNL</dd></div>'),
    ('<div><dt>Scope</dt><dd>Strategy, creative, execution &amp; CRM handoff</dd></div>', '<div><dt>Périmètre</dt><dd>Stratégie, création, exécution &amp; transfert CRM</dd></div>'),
    ('<div><dt>Channels</dt><dd>LinkedIn Ads · Landing page · Salesforce</dd></div>', '<div><dt>Canaux</dt><dd>LinkedIn Ads · Landing page · Salesforce</dd></div>'),
    ("<p>IMI's Food &amp; Beverage vertical had deep product expertise but no structured digital acquisition strategy for the FBNL market. Awareness was limited, inbound demand was inconsistent, and the sales team had no reliable pipeline of marketing-qualified leads.</p>",
     "<p>La division Food &amp; Beverage d'IMI disposait d'une solide expertise produit, mais d'aucune stratégie d'acquisition digitale structurée pour le marché FBNL. La notoriété était limitée, la demande entrante irrégulière et l'équipe commerciale n'avait pas de flux fiable de leads qualifiés par le marketing.</p>"),
    ('<p>The brief was clear: build a campaign that generates qualified demand and delivers it directly into CRM with zero room for a broken handoff.</p>',
     '<p>Le brief était clair : créer une campagne qui génère une demande qualifiée et la transmet directement dans le CRM, sans aucune perte au passage de relais.</p>'),
    ('<p>Owned the campaign end-to-end across strategy, creative, and execution. Started with audience mapping and ICP definition for the FBNL market, then developed all campaign assets: whitepaper, one-pager, brochures, and LinkedIn ad creatives across document, image, and carousel formats.</p>',
     "<p>J'ai porté la campagne de bout en bout : stratégie, création et exécution. J'ai commencé par la cartographie des audiences et la définition de l'ICP pour le marché FBNL, puis développé tous les supports : livre blanc, one-pager, brochures et créations publicitaires LinkedIn aux formats document, image et carrousel.</p>"),
    ('<p>Designed the landing page content and copy from scratch, briefing the development team on structure and visual direction. Set up and managed the full LinkedIn campaign — targeting, bidding, and budget pacing — iterating on both creative and audience segments based on live performance data. All captured leads were structured and uploaded into Salesforce, ensuring a clean, actionable handoff to the sales team.</p>',
     "<p>J'ai conçu de zéro le contenu et les textes de la landing page, en briefant l'équipe de développement sur la structure et la direction visuelle. J'ai paramétré et piloté l'ensemble de la campagne LinkedIn — ciblage, enchères et rythme de dépense — en ajustant créations et segments d'audience selon les performances en temps réel. Tous les leads ont été structurés et importés dans Salesforce, pour un transfert propre et exploitable vers l'équipe commerciale.</p>"),
    ("alt=\"LinkedIn native lead gen form for IMI's whitepaper, pre-filled with prospect data\"", 'alt="Formulaire natif de génération de leads LinkedIn pour le livre blanc d\'IMI, pré-rempli avec les données du prospect"'),
    ('<span class="eyebrow">Lead capture</span>', '<span class="eyebrow">Captation des leads</span>'),
    ('Zero friction, <em class="italic accent">zero manual entry.</em>', 'Zéro friction, <em class="italic accent">zéro saisie manuelle.</em>'),
    ("<p class=\"muted\">Leads were captured directly through LinkedIn's native lead gen forms: pre-filled with prospect data and synced into Salesforce for immediate sales follow-up.</p>",
     '<p class="muted">Les leads étaient captés directement via les formulaires natifs de LinkedIn : pré-remplis avec les données du prospect et synchronisés dans Salesforce pour un suivi commercial immédiat.</p>'),
    ("alt=\"LinkedIn document ad distributing IMI's TruControl MS whitepaper\"", 'alt="Publicité document LinkedIn diffusant le livre blanc TruControl MS d\'IMI"'),
    ('<span class="c1-ads__label">Document ad</span>', '<span class="c1-ads__label">Publicité document</span>'),
    ('alt="LinkedIn single image ad for IMI TruControl MS valve"', 'alt="Publicité image LinkedIn pour la vanne IMI TruControl MS"'),
    ('<span class="c1-ads__label">Single image ad</span>', '<span class="c1-ads__label">Publicité image</span>'),
    ('alt="LinkedIn carousel ad about beverage dispense and limescale"', 'alt="Publicité carrousel LinkedIn sur la distribution de boissons et le calcaire"'),
    ('<span class="c1-ads__label">Carousel ad</span>', '<span class="c1-ads__label">Publicité carrousel</span>'),
    ('Three ad formats were deployed simultaneously: document ads for whitepaper distribution, single image ads for product awareness, and carousel ads for feature storytelling. Each creative was A/B tested against audience segments to identify top-performing combinations and optimise budget allocation in real time.',
     'Trois formats publicitaires ont été déployés simultanément : des publicités document pour diffuser le livre blanc, des publicités image pour la notoriété produit et des carrousels pour raconter les fonctionnalités. Chaque création a été testée en A/B sur différents segments d\'audience afin d\'identifier les meilleures combinaisons et d\'optimiser le budget en temps réel.'),
    ('<span>IMI · Food &amp; Beverage landing page</span>', '<span>IMI · landing page Food &amp; Beverage</span>'),
    ('alt="IMI Food and Beverage landing page built from scratch"', 'alt="Landing page Food and Beverage d\'IMI créée de zéro"'),
    ('alt="Whitepaper download form: Revolutionise Beverage Dispense, overcome the limescale challenge"', 'alt="Formulaire de téléchargement du livre blanc : révolutionner la distribution de boissons face au calcaire"'),
    ('<span class="eyebrow">Conversion hub</span>', '<span class="eyebrow">Hub de conversion</span>'),
    ("The landing page was built from scratch to serve as the campaign's conversion hub: housing the whitepaper download, product information, and a secondary lead capture form for prospects arriving outside of LinkedIn.",
     "La landing page a été créée de zéro pour servir de hub de conversion à la campagne : téléchargement du livre blanc, informations produit et second formulaire de captation pour les prospects arrivant hors de LinkedIn."),
    ('<p class="result__label">Qualified leads generated</p>', '<p class="result__label">Leads qualifiés générés</p>'),
    ('<p class="result__label">Landing page conversion rate</p>', '<p class="result__label">Taux de conversion de la landing page</p>'),
    ('<p class="result__label">Average CTR</p>', '<p class="result__label">CTR moyen</p>'),
    ('<p class="result__label">Campaign impressions</p>', '<p class="result__label">Impressions de campagne</p>'),
    ('<p class="result__label">Budget managed</p>', '<p class="result__label">Budget géré</p>'),
    ('data-count="4.2" data-decimals="1" data-suffix="%">4.2%', 'data-count="4.2" data-decimals="1" data-suffix=" %">4,2 %'),
    ('data-count="0.5" data-decimals="1" data-suffix="%">0.5%', 'data-count="0.5" data-decimals="1" data-suffix=" %">0,5 %'),
    ('data-count="85" data-suffix="k+">85k+', 'data-count="85" data-suffix="k+">85k+'),
    ('data-count="20" data-prefix="€" data-suffix="k">€20k', 'data-count="20" data-suffix=" k€">20 k€'),
]

# ---------------------------------------------------------------------------
# Case study page: work/mass-analytics-paid-media.html
# ---------------------------------------------------------------------------
WORK_MASS = [
    ('Multi-Channel Paid Campaign with ROI Impact for MASS Analytics — Case study · Chem Hagui', 'Campagne payante multicanale à fort ROI pour MASS Analytics — Étude de cas · Chem Hagui'),
    ('content="Case study: MASS Analytics\' first paid media strategy across Google, LinkedIn and YouTube, measured with a Marketing Mix Model (CRISP-DM). B2B SaaS, marketing analytics."',
     'content="Étude de cas : la première stratégie média payante de MASS Analytics sur Google, LinkedIn et YouTube, mesurée avec un Marketing Mix Model (CRISP-DM). SaaS B2B, marketing analytics."'),
    ('<span class="eyebrow" data-reveal>Case study 02</span>', '<span class="eyebrow" data-reveal>Étude de cas 02</span>'),
    ('<div><dt>Industry</dt><dd>B2B SaaS · Marketing analytics</dd></div>', '<div><dt>Secteur</dt><dd>SaaS B2B · Marketing analytics</dd></div>'),
    ('<div><dt>Channels</dt><dd>Google · LinkedIn · YouTube</dd></div>', '<div><dt>Canaux</dt><dd>Google · LinkedIn · YouTube</dd></div>'),
    ('<div><dt>Method</dt><dd>Marketing Mix Modelling (CRISP-DM)</dd></div>', '<div><dt>Méthode</dt><dd>Marketing Mix Modelling (CRISP-DM)</dd></div>'),
    ('<p>MASS Analytics relied entirely on organic efforts and outbound LinkedIn prospecting — inconsistent by nature and impossible to scale. With no structured paid strategy, limited historical data, and no visibility into what was actually driving demo requests, the business had no repeatable acquisition engine.</p>',
     "<p>MASS Analytics reposait entièrement sur l'organique et la prospection sortante sur LinkedIn — irrégulière par nature et impossible à faire passer à l'échelle. Sans stratégie payante structurée, avec peu de données historiques et aucune visibilité sur ce qui générait réellement les demandes de démo, l'entreprise n'avait pas de moteur d'acquisition reproductible.</p>"),
    ('<p>The questions were simple but unanswered: which channels work, does paid media actually affect lead generation, and how do you prove it?</p>',
     '<p>Les questions étaient simples mais sans réponse : quels canaux fonctionnent, les médias payants influencent-ils vraiment la génération de leads, et comment le prouver ?</p>'),
    ("<p>Designed and deployed MASS Analytics' first paid media strategy from the ground up. Started with a full historical and situational analysis — auditing sales prospection performance, website traffic, LinkedIn and YouTube presence — to establish a baseline before a single euro was spent. From there, built a multichannel paid strategy across Google, LinkedIn, and YouTube: defining targeting by industry, segment and location, structuring weekly ad schedules, and revamping content to align with the ICP.</p>",
     "<p>J'ai conçu et déployé de A à Z la première stratégie média payante de MASS Analytics. J'ai commencé par une analyse historique et situationnelle complète — audit de la prospection commerciale, du trafic du site, de la présence LinkedIn et YouTube — pour établir une base de référence avant de dépenser le moindre euro. J'ai ensuite construit une stratégie payante multicanale sur Google, LinkedIn et YouTube : ciblage par secteur, segment et zone géographique, calendrier publicitaire hebdomadaire et refonte des contenus alignée sur l'ICP.</p>"),
    ("<p>To measure true impact beyond surface metrics, I built a Marketing Mix Model using the CRISP-DM methodology, handling data collection, preparation, transformation, and modelling through MASS Analytics' proprietary software MassTer. The model isolated each channel's real contribution to demo requests, separating paid performance from organic baseline.</p>",
     "<p>Pour mesurer l'impact réel au-delà des indicateurs de surface, j'ai construit un Marketing Mix Model selon la méthodologie CRISP-DM — collecte, préparation, transformation et modélisation des données — avec MassTer, le logiciel propriétaire de MASS Analytics. Le modèle a isolé la contribution réelle de chaque canal aux demandes de démo, en séparant la performance payante de la base organique.</p>"),
    ('alt="Paid Ads Strategy framework: campaign elements, channel selection, frequency and scheduling, content revamping"', 'alt="Cadre de la stratégie publicitaire : éléments de campagne, choix des canaux, fréquence et calendrier, refonte des contenus"'),
    ('<span class="eyebrow" data-reveal>Three-step framework</span>', '<span class="eyebrow" data-reveal>Une démarche en trois étapes</span>'),
    ('Every decision was grounded in data — before and after execution.', 'Chaque décision s\'appuyait sur les données — avant comme après l\'exécution.'),
    ('<b>Historical &amp; Situational Analysis</b><span>Audit of sales prospection, website traffic, LinkedIn and YouTube presence to set the baseline.</span>',
     '<b>Analyse historique &amp; situationnelle</b><span>Audit de la prospection commerciale, du trafic du site et de la présence LinkedIn et YouTube pour fixer la base de référence.</span>'),
    ('<b>Paid Ads Strategy</b><span>Targeting by industry, segment and location; weekly ad schedules; content revamped for the ICP.</span>',
     '<b>Stratégie publicitaire</b><span>Ciblage par secteur, segment et zone ; calendrier publicitaire hebdomadaire ; contenus repensés pour l\'ICP.</span>'),
    ("<b>MMM Model</b><span>Isolating each channel's real contribution to demo requests, paid vs. organic baseline.</span>",
     '<b>Modèle MMM</b><span>Isoler la contribution réelle de chaque canal aux demandes de démo, payant vs. base organique.</span>'),
    ('alt="Marketing Mix Model built with CRISP-DM: inputs, MMM tool and outputs"', 'alt="Marketing Mix Model construit avec CRISP-DM : données d\'entrée, outil MMM et résultats"'),
    ('From raw data to a <em class="italic accent">ranked list of KPIs</em>', 'Des données brutes à <em class="italic accent">une liste hiérarchisée de KPI</em>'),
    ('The Marketing Mix Model was built using the CRISP-DM process: a structured, iterative methodology covering data collection, preparation, modelling, and evaluation. Inputs included internal performance data, market research, and competitor data. Outputs delivered a ranked list of KPIs, revenue forecasts, and a channel attribution framework that the business could act on.',
     "Le Marketing Mix Model a été construit selon le processus CRISP-DM : une méthodologie structurée et itérative couvrant la collecte, la préparation, la modélisation et l'évaluation des données. En entrée : données de performance internes, études de marché et données concurrentielles. En sortie : une liste hiérarchisée de KPI, des prévisions de revenus et un cadre d'attribution par canal directement exploitable par l'entreprise."),
    ('alt="Website traffic over time annotated with each marketing activity: LinkedIn ads, webinars, YouTube publications, Google Ads"', 'alt="Trafic du site dans le temps, annoté avec chaque action marketing : publicités LinkedIn, webinaires, vidéos YouTube, Google Ads"'),
    ('The impact of each marketing activity was mapped against website traffic over time — making the contribution of paid campaigns visible against the organic baseline and isolating the true incremental effect of each channel.',
     "L'impact de chaque action marketing a été mis en regard du trafic du site dans le temps — rendant visible la contribution des campagnes payantes face à la base organique et isolant l'effet incrémental réel de chaque canal."),
    ('<p class="result__label">Demo requests</p>', '<p class="result__label">Demandes de démo</p>'),
    ('<p class="result__label">Website users</p>', '<p class="result__label">Utilisateurs du site</p>'),
    ('<p class="result__label">Demo requests from Paid Search</p>', '<p class="result__label">Demandes de démo issues du Search payant</p>'),
    ('<p class="result__label">Demo requests from LinkedIn Ads</p>', '<p class="result__label">Demandes de démo issues de LinkedIn Ads</p>'),
    ('data-prefix="+" data-suffix="%">+84%', 'data-prefix="+" data-suffix=" %">+84 %'),
    ('data-prefix="+" data-suffix="%">+164%', 'data-prefix="+" data-suffix=" %">+164 %'),
    ('data-count="31" data-suffix="%">31%', 'data-count="31" data-suffix=" %">31 %'),
    ('data-count="22" data-suffix="%">22%', 'data-count="22" data-suffix=" %">22 %'),
]

# ---------------------------------------------------------------------------
# Case study page: work/henkel-persil-brand-activation.html
# ---------------------------------------------------------------------------
WORK_HENKEL = [
    ('Online Brand Activation for Henkel · Persil — Case study · Chem Hagui', 'Activation de marque en ligne pour Henkel · Persil — Étude de cas · Chem Hagui'),
    ('content="Case study: online brand activation for Persil (Henkel, FMCG, Benelux) across social, search, eCoupons and influencers, for Dutch- and French-speaking audiences."',
     'content="Étude de cas : activation de marque en ligne pour Persil (Henkel, grande consommation, Benelux) sur les réseaux sociaux, le search, les e-coupons et l\'influence, pour des audiences néerlandophones et francophones."'),
    ('<span class="eyebrow" data-reveal>Case study 03</span>', '<span class="eyebrow" data-reveal>Étude de cas 03</span>'),
    ('data-count="31" data-suffix="%">31%', 'data-count="31" data-suffix=" %">31 %'),
    ('<div><dt>Brand</dt><dd>Persil · FMCG · Benelux</dd></div>', '<div><dt>Marque</dt><dd>Persil · Grande consommation · Benelux</dd></div>'),
    ('<div><dt>Channels</dt><dd>Social · Search · eCoupons · Influencers</dd></div>', '<div><dt>Canaux</dt><dd>Social · Search · e-coupons · Influence</dd></div>'),
    ('<div><dt>Audiences</dt><dd>Dutch &amp; French-speaking</dd></div>', '<div><dt>Audiences</dt><dd>Néerlandophones &amp; francophones</dd></div>'),
    ("<p>Persil is one of Henkel's flagship FMCG brands in the Benelux market: high brand recognition, saturated category, and a consumer base that's increasingly harder to reach through traditional channels alone.</p>",
     "<p>Persil est l'une des marques phares de grande consommation de Henkel au Benelux : une forte notoriété, une catégorie saturée et des consommateurs de plus en plus difficiles à toucher par les seuls canaux traditionnels.</p>"),
    ('<p>The challenge was to maintain brand relevance and drive measurable engagement through a mix of digital campaigns, promotional activations, and content — while keeping performance tightly monitored and budgets within target.</p>',
     "<p>L'enjeu : préserver la pertinence de la marque et générer un engagement mesurable grâce à un mix de campagnes digitales, d'activations promotionnelles et de contenus — tout en suivant de près la performance et en respectant les budgets.</p>"),
    ('<p>Managed end-to-end digital campaign execution for the Persil brand across social media and search, from creative development through to performance analysis. Designed social media campaign assets in Adobe Illustrator, adapting brand guidelines across formats and markets. Ran digital and offline activations simultaneously, including eCoupon promotions and influencer campaigns, tracking their impact on website traffic and conversion through Google Analytics and Google Ads.</p>',
     "<p>J'ai piloté de bout en bout l'exécution des campagnes digitales de Persil sur les réseaux sociaux et le search, du développement créatif à l'analyse de performance. J'ai conçu les visuels sociaux dans Adobe Illustrator en déclinant la charte de marque selon les formats et les marchés. J'ai mené en parallèle des activations digitales et hors ligne, dont des promotions par e-coupons et des campagnes d'influence, en mesurant leur impact sur le trafic et la conversion via Google Analytics et Google Ads.</p>"),
    ('<p>Conducted a structured online analysis of social presence for both Persil and LeChat — pulling historical performance data, mapping it against KPIs, and producing insights to inform and optimise future campaigns. Every creative decision was backed by data, not intuition.</p>',
     "<p>J'ai réalisé une analyse structurée de la présence sociale de Persil et du Chat — extraction des performances historiques, mise en regard des KPI et recommandations pour optimiser les campagnes suivantes. Chaque décision créative reposait sur les données, pas sur l'intuition.</p>"),
    ('alt="Persil Deep Clean eCoupon visual: 2 euro discount, mother and child"', 'alt="Visuel e-coupon Persil Deep Clean : 2 euros de réduction, une mère et son enfant"'),
    ('<span class="eyebrow">Activation tracking</span>', '<span class="eyebrow">Suivi des activations</span>'),
    ('Signal, <em class="italic accent">not noise.</em>', 'Du signal, <em class="italic accent">pas du bruit.</em>'),
    ('eCoupon promotions and influencer activations were tracked through Google Analytics and Google Ads — measuring their direct contribution to website visits, session quality, and conversion behaviour. This allowed for real-time optimisation and a clear read on what was actually driving traffic versus what was generating noise.',
     "Les promotions par e-coupons et les activations d'influence étaient suivies via Google Analytics et Google Ads — en mesurant leur contribution directe aux visites, à la qualité des sessions et au comportement de conversion. De quoi optimiser en temps réel et distinguer clairement ce qui générait du trafic de ce qui ne faisait que du bruit."),
    ('alt="Persil social post: Protégez votre peau"', 'alt="Publication sociale Persil : Protégez votre peau"'),
    ('alt="Persil 4in1 Discs in a laundry basket"', 'alt="Persil 4in1 Discs dans un panier à linge"'),
    ('alt="Persil 4in1 Discs on a washing machine"', 'alt="Persil 4in1 Discs sur une machine à laver"'),
    ('alt="Persil Halloween post in Dutch and French about pumpkin stains"', 'alt="Publication Halloween de Persil en néerlandais et en français sur les taches de citrouille"'),
    ('alt="Persil social post: child eating ice cream"', 'alt="Publication sociale Persil : un enfant mangeant une glace"'),
    ('alt="Persil Hygienic Clean against bad odours"', 'alt="Persil Hygienic Clean contre les mauvaises odeurs"'),
    ('alt="Persil Deep Clean banner: 92% biological ingredients, easy to use, water soluble at 20°"', 'alt="Bannière Persil Deep Clean : 92 % d\'ingrédients biologiques, facile à utiliser, hydrosoluble à 20°"'),
    ('Campaign assets designed in Adobe Illustrator — brand guidelines adapted across formats, platforms and the Dutch- and French-speaking markets.',
     'Visuels de campagne conçus dans Adobe Illustrator — charte de marque déclinée selon les formats, les plateformes et les marchés néerlandophone et francophone.'),
    ('<p class="result__label">VTR</p>', '<p class="result__label">Taux de visionnage (VTR)</p>'),
    ('<p class="result__label">of NL target audience reached</p>', '<p class="result__label">de l\'audience cible NL atteinte</p>'),
    ('<p class="result__label">of FR target audience reached</p>', '<p class="result__label">de l\'audience cible FR atteinte</p>'),
    ('<p class="result__label">Estimated ad recall lift rate</p>', '<p class="result__label">Hausse estimée de la mémorisation publicitaire</p>'),
    ('data-count="1.47" data-decimals="2" data-prefix="€">€1.47', 'data-count="1.47" data-decimals="2" data-suffix=" €">1,47 €'),
    ('data-count="1.75" data-decimals="2" data-prefix="€">€1.75', 'data-count="1.75" data-decimals="2" data-suffix=" €">1,75 €'),
    ('data-count="40.35" data-decimals="2" data-suffix="%">40.35%', 'data-count="40.35" data-decimals="2" data-suffix=" %">40,35 %'),
    ('data-count="40.7" data-decimals="1" data-suffix="%">40.7%', 'data-count="40.7" data-decimals="1" data-suffix=" %">40,7 %'),
    ('data-count="39" data-suffix="%">39%', 'data-count="39" data-suffix=" %">39 %'),
    ('data-count="6.99" data-decimals="2" data-suffix="%">6.99%', 'data-count="6.99" data-decimals="2" data-suffix=" %">6,99 %'),
    ('data-count="26" data-suffix="%">26%', 'data-count="26" data-suffix=" %">26 %'),
]


# ---------------------------------------------------------------------------
# Resume page
# ---------------------------------------------------------------------------
RESUME = [
    ('<title>Resume &amp; Contact — Chem Hagui, Marketing Specialist</title>', '<title>CV &amp; Contact — Chem Hagui, Spécialiste Marketing</title>'),
    ('content="Resume of Chem Hagui, Marketing Specialist in Amsterdam: experience at IMI, ESC Clermont, Henkel and MASS Analytics, education, skills — and a contact form."',
     'content="CV de Chem Hagui, spécialiste marketing à Amsterdam : expériences chez IMI, ESC Clermont, Henkel et MASS Analytics, formation, compétences — et formulaire de contact."'),
    ('<meta property="og:title" content="Chem Hagui — Resume" />', '<meta property="og:title" content="Chem Hagui — CV" />'),
    ('content="Marketing Specialist with 3+ years in performance marketing, lead generation and paid media across European markets."',
     'content="Spécialiste marketing avec plus de 3 ans d\'expérience en marketing de performance, génération de leads et médias payants sur les marchés européens."'),
    ('"jobTitle": "Marketing Specialist"', '"jobTitle": "Spécialiste Marketing"'),
    ('aria-label="Chem Hagui — portfolio"', 'aria-label="Chem Hagui — portfolio"'),
    ('<a class="nav__link" href="#experience">Experience</a>', '<a class="nav__link" href="#experience">Expérience</a>'),
    ('<a class="nav__link" href="#skills">Skills</a>', '<a class="nav__link" href="#skills">Compétences</a>'),
    ('<a class="big" href="#experience"><span><em>Experience</em></span></a>', '<a class="big" href="#experience"><span><em>Expérience</em></span></a>'),
    ('<a class="big" href="#skills"><span>Skills</span></a>', '<a class="big" href="#skills"><span>Compétences</span></a>'),
    ('aria-label="Resume introduction"', 'aria-label="Présentation du CV"'),
    ('<span class="eyebrow" data-reveal>Resume · 2026</span>', '<span class="eyebrow" data-reveal>CV · 2026</span>'),
    ('Marketing that <em>moves numbers.</em>', 'Un marketing qui <em>fait bouger les chiffres.</em>'),
    ("I'm Chem — a Marketing Specialist with 3+ years of experience in performance marketing, lead generation and paid media across European markets, in both B2B and B2C.",
     "Je suis Chem — spécialiste marketing avec plus de 3 ans d'expérience en marketing de performance, génération de leads et médias payants sur les marchés européens, en B2B comme en B2C."),
    ('download data-magnetic="0.25">Download CV', 'download data-magnetic="0.25">Télécharger le CV'),
    ('>Contact me\n', '>Me contacter\n'),
    ('Open to work • Based in Amsterdam • ', 'Ouverte aux offres • Basée à Amsterdam • '),
    ('<span>Years of experience</span>', "<span>Années d'expérience</span>"),
    ('<span>European markets</span>', '<span>Marchés européens</span>'),
    ('<span>Countries worked in</span>', '<span>Pays d\'exercice</span>'),
    ('<span>Languages spoken</span>', '<span>Langues parlées</span>'),
    ('id="summary-title">Summary</span>', 'id="summary-title">Profil</span>'),
    ('Marketing Specialist with a track record of building and scaling successful campaigns from scratch, managing multi-market budgets, and delivering measurable results across B2B and B2C environments. Comfortable owning end-to-end execution and working across cross-functional teams in fast-paced, international settings.',
     "Spécialiste marketing habituée à créer de zéro et faire grandir des campagnes performantes, à gérer des budgets multi-marchés et à obtenir des résultats mesurables en B2B comme en B2C. À l'aise pour piloter l'exécution de bout en bout et travailler avec des équipes transverses dans des environnements internationaux et rapides."),
    ('<span class="eyebrow" data-reveal>Experience</span>', '<span class="eyebrow" data-reveal>Expérience</span>'),
    ("Where I've <em class=\"accent\">made an impact</em>", 'Là où j\'ai <em class="accent">eu un impact</em>'),
    ('From Tunis to Brussels to Amsterdam — four roles, one constant: results you can measure.', 'De Tunis à Bruxelles jusqu\'à Amsterdam — quatre postes, une constante : des résultats mesurables.'),
    ('May 2024 — Present', 'Mai 2024 — Aujourd\'hui'),
    ('Almere, The Netherlands', 'Almere, Pays-Bas'),
    ('<span class="status-dot"></span>Current role', '<span class="status-dot"></span>Poste actuel'),
    ('<p class="job__role">Marketing Specialist <span class="job__promo">↗ Promoted to Social Media Manager</span></p>', '<p class="job__role">Spécialiste Marketing <span class="job__promo">↗ Promue Social Media Manager</span></p>'),
    ('<li>Owned end-to-end marketing campaigns (Paid LinkedIn, Paid Search/Display), delivering <strong>+11% engagement</strong> and <strong>+5% conversion growth</strong> across 10+ markets.</li>',
     '<li>Pilotage de bout en bout de campagnes marketing (LinkedIn payant, Search/Display payant), avec <strong>+11 % d\'engagement</strong> et <strong>+5 % de conversions</strong> sur plus de 10 marchés.</li>'),
    ('<li>Built and led a Europe-wide lead-gen strategy, managing planning, budgeting and execution; recognised internally for strong business impact.</li>',
     '<li>Conception et pilotage d\'une stratégie de génération de leads à l\'échelle européenne (planification, budget, exécution) ; reconnue en interne pour son fort impact business.</li>'),
    ('<li><strong>Promoted to Social Media Manager within 12 months</strong>, taking ownership of regional media planning, brand governance and content strategy across FBNL markets by demonstrating consistent commercial impact.</li>',
     '<li><strong>Promue Social Media Manager en moins de 12 mois</strong>, avec la responsabilité du plan média régional, de la gouvernance de marque et de la stratégie de contenu sur les marchés FBNL, grâce à un impact commercial constant.</li>'),
    ('<li>Led all FBNL events and exhibitions, coordinating agencies and sales teams to deliver <strong>200+ qualified leads per event</strong>.</li>',
     '<li>Pilotage de tous les événements et salons FBNL, en coordonnant agences et équipes commerciales, avec <strong>plus de 200 leads qualifiés par événement</strong>.</li>'),
    ('<li>Worked closely with multicultural, cross-functional teams (Sales, CS, Product) to align marketing with business goals.</li>',
     '<li>Collaboration étroite avec des équipes multiculturelles et transverses (Ventes, Service client, Produit) pour aligner le marketing sur les objectifs business.</li>'),
    ('<span class="kpi"><b>+11%</b> engagement</span>', '<span class="kpi"><b>+11 %</b> engagement</span>'),
    ('<span class="kpi"><b>+5%</b> conversion</span>', '<span class="kpi"><b>+5 %</b> conversions</span>'),
    ('<span class="kpi"><b>200+</b> leads / event</span>', '<span class="kpi"><b>200+</b> leads / événement</span>'),
    ('<span class="kpi"><b>10+</b> markets</span>', '<span class="kpi"><b>10+</b> marchés</span>'),
    ('Nov 2024 — Dec 2024', 'Nov. 2024 — Déc. 2024'),
    ('<h3 class="job__company">ESC School of Business</h3>', '<h3 class="job__company">ESC Clermont Business School</h3>'),
    ('<p class="job__role">Web Analytics Professor</p>', '<p class="job__role">Professeure de Web Analytics</p>'),
    ('<li>Lectured Web Analytics for the MGE Master in Digital Marketing &amp; Communication at Groupe ESC Clermont, an elite <strong>AACSB-accredited</strong> business school (top 5% worldwide).</li>',
     '<li>Enseignement du Web Analytics dans le Master MGE Marketing Digital &amp; Communication du Groupe ESC Clermont, école de commerce d\'excellence <strong>accréditée AACSB</strong> (top 5 % mondial).</li>'),
    ('<li>Delivered an <strong>18-hour module</strong> that equips future marketers with data-driven decision-making skills.</li>',
     '<li>Animation d\'un <strong>module de 18 heures</strong> qui forme les futurs marketeurs à la prise de décision fondée sur les données.</li>'),
    ('<span class="kpi"><b>18h</b> module</span>', '<span class="kpi"><b>18 h</b> de module</span>'),
    ('<span class="kpi"><b>Top 5%</b> AACSB school</span>', '<span class="kpi"><b>Top 5 %</b> école AACSB</span>'),
    ('Jul 2023 — Jan 2024', 'Juil. 2023 — Janv. 2024'),
    ('Brussels, Belgium', 'Bruxelles, Belgique'),
    ('<p class="job__role">Brand Manager</p>', '<p class="job__role">Brand Manager</p>'),
    ('<li>Drove brand strategy and product launches, leveraging market insights and cross-functional coordination to deliver <strong>3+ successful launches</strong> and contribute to <strong>4% market share growth</strong>.</li>',
     '<li>Pilotage de la stratégie de marque et des lancements produits, en s\'appuyant sur les insights marché et la coordination transverse : <strong>plus de 3 lancements réussis</strong> et une contribution à <strong>+4 % de part de marché</strong>.</li>'),
    ('<li>Managed all key Henkel digital platforms (website, app, CRM) and led Benelux campaigns, boosting <strong>digital transactions by 11%</strong> and lifting conversion rates across channels.</li>',
     '<li>Gestion des principales plateformes digitales de Henkel (site, application, CRM) et pilotage des campagnes Benelux : <strong>+11 % de transactions digitales</strong> et des taux de conversion en hausse sur tous les canaux.</li>'),
    ('<li>Delivered high-impact ATL/BTL campaigns and POS activations (QR codes, coupons, contests), improving <strong>engagement by 13%</strong> while keeping budgets consistently within ±2%.</li>',
     '<li>Déploiement de campagnes ATL/BTL à fort impact et d\'activations en point de vente (QR codes, coupons, jeux-concours) : <strong>+13 % d\'engagement</strong>, avec des budgets tenus à ±2 %.</li>'),
    ('<span class="kpi"><b>3+</b> launches</span>', '<span class="kpi"><b>3+</b> lancements</span>'),
    ('<span class="kpi"><b>+4%</b> market share</span>', '<span class="kpi"><b>+4 %</b> part de marché</span>'),
    ('<span class="kpi"><b>+11%</b> digital transactions</span>', '<span class="kpi"><b>+11 %</b> transactions digitales</span>'),
    ('<span class="kpi"><b>+13%</b> engagement</span>', '<span class="kpi"><b>+13 %</b> engagement</span>'),
    ('Jan 2022 — Oct 2022', 'Janv. 2022 — Oct. 2022'),
    ('<p class="job__role">Performance Marketeer</p>', '<p class="job__role">Chargée de marketing de performance</p>'),
    ('<li>Designed and executed high-performing multi-channel paid campaigns (Google Ads, LinkedIn, Meta) using A/B testing and continuous optimisation, driving a <strong>7% lift in lead generation</strong>.</li>',
     '<li>Conception et exécution de campagnes payantes multicanales performantes (Google Ads, LinkedIn, Meta) grâce à l\'A/B testing et à l\'optimisation continue : <strong>+7 % de génération de leads</strong>.</li>'),
    ('<li>Applied <strong>Marketing Mix Modelling with Python</strong> to optimise budget allocation, cutting acquisition costs and boosting paid media efficiency across channels.</li>',
     '<li>Application du <strong>Marketing Mix Modelling avec Python</strong> pour optimiser l\'allocation budgétaire, réduire les coûts d\'acquisition et améliorer l\'efficacité des médias payants.</li>'),
    ('<li>Directed social media and content strategy (blogs, webinars, newsletters), delivering <strong>30% follower growth</strong> and a <strong>7% engagement uplift</strong>, while leading customer events end-to-end, from activation to post-event reporting.</li>',
     '<li>Pilotage de la stratégie social media et de contenu (blogs, webinaires, newsletters) : <strong>+30 % d\'abonnés</strong> et <strong>+7 % d\'engagement</strong>, ainsi que l\'organisation complète d\'événements clients, de l\'activation au bilan.</li>'),
    ('<span class="kpi"><b>+7%</b> lead gen</span>', '<span class="kpi"><b>+7 %</b> leads</span>'),
    ('<span class="kpi"><b>+30%</b> followers</span>', '<span class="kpi"><b>+30 %</b> abonnés</span>'),
    ('<span class="kpi"><b>+84%</b> demo requests</span>', '<span class="kpi"><b>+84 %</b> demandes de démo</span>'),
    ('<span class="eyebrow" data-reveal>Education</span>', '<span class="eyebrow" data-reveal>Formation</span>'),
    ('Grounded in <em class="accent">business &amp; data</em>', 'Ancrée dans <em class="accent">le business &amp; la data</em>'),
    ('</svg>Valedictorian</span>', '</svg>Major de promotion</span>'),
    ('<h3 class="edu-card__deg">MSc. Digital Marketing &amp; International Commerce</h3>', '<h3 class="edu-card__deg">MSc Marketing Digital &amp; Commerce International</h3>'),
    ('<p class="edu-card__place">Clermont-Ferrand, France</p>', '<p class="edu-card__place">Clermont-Ferrand, France</p>'),
    ('<span class="badge badge--soft">Bachelor</span>', '<span class="badge badge--soft">Licence</span>'),
    ('<h3 class="edu-card__deg">BBA Marketing &amp; Business Analytics</h3>', '<h3 class="edu-card__deg">BBA Marketing &amp; Business Analytics</h3>'),
    ('<p class="edu-card__place">Tunis, Tunisia</p>', '<p class="edu-card__place">Tunis, Tunisie</p>'),
    ('<span class="eyebrow" data-reveal>Skills &amp; toolbox</span>', '<span class="eyebrow" data-reveal>Compétences &amp; outils</span>'),
    ('What I <em class="accent">bring to the table</em>', 'Ce que <em class="accent">j\'apporte</em>'),
    ('<li data-reveal>Lead &amp; Demand Generation <span>01</span></li>', '<li data-reveal>Génération de leads &amp; de demande <span>01</span></li>'),
    ('<li data-reveal>CRM Management <span>02</span></li>', '<li data-reveal>Gestion du CRM <span>02</span></li>'),
    ('<li data-reveal>Paid Advertising <span>03</span></li>', '<li data-reveal>Publicité payante <span>03</span></li>'),
    ('<li data-reveal>Web &amp; Social Analytics <span>04</span></li>', '<li data-reveal>Analytics web &amp; social <span>04</span></li>'),
    ('<li data-reveal>Data Management &amp; Analytics <span>05</span></li>', '<li data-reveal>Gestion &amp; analyse de données <span>05</span></li>'),
    ('<li data-reveal>Brand &amp; Content Strategy <span>06</span></li>', '<li data-reveal>Stratégie de marque &amp; de contenu <span>06</span></li>'),
    ('</svg>Paid media</h4>', '</svg>Médias payants</h4>'),
    ('</svg>CRM &amp; automation</h4>', '</svg>CRM &amp; automatisation</h4>'),
    ('</svg>Data &amp; code</h4>', '</svg>Data &amp; code</h4>'),
    ('<span class="tag">Advanced Excel</span>', '<span class="tag">Excel avancé</span>'),
    ('>Languages</h4>', '>Langues</h4>'),
    ('<span>English</span><span>French</span><span>Arabic</span>', '<span>Anglais</span><span>Français</span><span>Arabe</span>'),
    ('<span class="eyebrow" style="color: rgba(255,255,255,.75)">Contact</span>', '<span class="eyebrow" style="color: rgba(255,255,255,.75)">Contact</span>'),
    ("Let's build something <em>that performs.</em>", 'Construisons quelque chose <em>qui performe.</em>'),
    ("Hiring, a project, or just a marketing chat — drop me a message and I'll get back to you.",
     'Un recrutement, un projet ou simplement une discussion marketing — écrivez-moi et je vous répondrai.'),
    ('aria-label="Copy email address"', 'aria-label="Copier l\'adresse e-mail"'),
    ('data-tip="Copied!"', 'data-tip="Copié !"'),
    ('<small>Email</small>', '<small>E-mail</small>'),
    ('<small>Based in</small><span>Amsterdam, the Netherlands</span>', '<small>Basée à</small><span>Amsterdam, Pays-Bas</span>'),
    ('<span class="status-dot"></span> Currently open to new opportunities', '<span class="status-dot"></span> Actuellement ouverte à de nouvelles opportunités'),
    ('<h3 class="form__title">Send a message</h3>', '<h3 class="form__title">Envoyer un message</h3>'),
    ('All fields marked with * are required.', 'Les champs marqués d\'un * sont obligatoires.'),
    ("<legend>What's this about?</legend>", '<legend>Quel est l\'objet de votre message ?</legend>'),
    ('value="Job opportunity" checked /><span>Job opportunity</span>', 'value="Offre d\'emploi" checked /><span>Offre d\'emploi</span>'),
    ('value="Freelance project" /><span>Freelance project</span>', 'value="Mission freelance" /><span>Mission freelance</span>'),
    ('value="Collaboration" /><span>Collaboration</span>', 'value="Collaboration" /><span>Collaboration</span>'),
    ('value="Just saying hi" /><span>Just saying hi</span>', 'value="Simple bonjour" /><span>Simple bonjour</span>'),
    ('<label for="f-name">Your name *</label>', '<label for="f-name">Votre nom *</label>'),
    ('<label for="f-email">Email address *</label>', '<label for="f-email">Adresse e-mail *</label>'),
    ('<label for="f-company">Company (optional)</label>', '<label for="f-company">Entreprise (facultatif)</label>'),
    ('<label for="f-message">Your message *</label>', '<label for="f-message">Votre message *</label>'),
    ('<label for="f-honey">Leave this field empty</label>', '<label for="f-honey">Laissez ce champ vide</label>'),
    ('Your details are only used to reply to your message.', 'Vos informations servent uniquement à vous répondre.'),
    ('                  Send message\n', '                  Envoyer le message\n'),
    ('<h3>Thank you!</h3>', '<h3>Merci !</h3>'),
    ("Your message is on its way. I'll get back to you as soon as I can.", 'Votre message est bien parti. Je vous réponds dès que possible.'),
    ('data-form-again>Send another message</button>', 'data-form-again>Envoyer un autre message</button>'),
    ('data-transition="Portfolio">See my <em>work</em>', 'data-transition="Portfolio">Voir mes <em>projets</em>'),
]


def translate(src, pairs, name):
    missing = []
    for en, fr in pairs:
        if en not in src:
            missing.append(en)
            continue
        src = src.replace(en, fr)
    if missing:
        print(f"\n[{name}] {len(missing)} English string(s) not found — update tools/build_fr.py:")
        for m in missing:
            print("  •", m[:110].replace("\n", "\\n"))
    return src, missing


def localise_paths(html, page):
    """Point assets one level deeper, wire the language switch and metadata.

    `page` is the English page's path from the site root, e.g. "index.html" or
    "work/imi-lead-generation.html". The French copy lives at fr/<page>, one
    folder deeper, so shared files (assets/, star-catcher/) get one more "../".
    Links between pages stay relative and so point at the French pages.
    """
    html = html.replace('<html lang="en"', '<html lang="fr"', 1)
    name = page.rsplit("/", 1)[-1]
    up = "../" * page.count("/")            # "" for root pages, "../" for work/
    # language switch: EN -> the English page, FR is the current page
    html = html.replace(f'<a href="{name}" lang="en" aria-current="true">EN</a>',
                        f'<a href="../{up}{page}" lang="en" hreflang="en" data-transition="English">EN</a>')
    html = html.replace(f'<a href="{up}fr/{page}" lang="fr" hreflang="fr" data-transition="Français">FR</a>',
                        f'<a href="{name}" lang="fr" aria-current="true">FR</a>')
    html = re.sub(r'(href|src|data-preview|data-full)="' + re.escape(up) + r'(assets/|star-catcher/)',
                  lambda m: f'{m.group(1)}="../{up}{m.group(2)}', html)
    slug = "" if page == "index.html" else page
    for tag in ('<meta property="og:url" content="{}" />', '<link rel="canonical" href="{}" />'):
        html = html.replace(tag.format(f"{SITE}/{slug}"), tag.format(f"{SITE}/fr/{slug}"))
    html = html.replace('<meta property="og:type"', '<meta property="og:locale" content="fr_FR" />\n  <meta property="og:type"', 1)
    return html


# English page -> the translation lists it needs (COMMON is added to every page)
PAGES = [
    ("index.html", [INDEX, [TITLE_IMI, TITLE_MASS, TITLE_HENKEL], GLANCE, GLANCE_IMI, GLANCE_MASS, GLANCE_HENKEL, CTA]),
    ("resume.html", [RESUME]),
    ("work/imi-lead-generation.html", [WORK_IMI, GLANCE, GLANCE_IMI, [TITLE_IMI, TITLE_MASS], CASE, CTA]),
    ("work/mass-analytics-paid-media.html", [WORK_MASS, GLANCE, GLANCE_MASS, [TITLE_MASS, TITLE_HENKEL], CASE, CTA]),
    ("work/henkel-persil-brand-activation.html", [WORK_HENKEL, GLANCE, GLANCE_HENKEL, [TITLE_HENKEL, TITLE_IMI], CASE, CTA]),
]


def main():
    problems = 0
    for page, lists in PAGES:
        html = (ROOT / page).read_text(encoding="utf-8")
        for pairs in lists + [COMMON]:
            html, missing = translate(html, pairs, page)
            problems += len(missing)
        html = localise_paths(html, page)
        out = ROOT / "fr" / page
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(f"wrote fr/{page}")
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
