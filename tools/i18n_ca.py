"""Catalan (Valencian forms) translations for the IGFAE-style site, used by build.py.

How it works:
  - UI:        short interface strings (nav, buttons, labels), one key per string.
  - TEXT:      English text fragment from classic/cv.html or classic/publications.html -> Catalan.
               Matching is on the whitespace-normalised text of each text node.
  - KEEP:      fragments intentionally left in English (talk/paper/thesis titles, proper names).
  - PAPERS:    per-paper Catalan summary ("blurb") and figure caption, keyed by slug.
  - JOURNAL:   substring replacements for journal/status strings.
build.py prints every fragment that is in neither TEXT nor KEEP, so new CV lines are not missed.
"""

UI = {
    "lang": "ca", "lang_name": "Català",
    "nav_research": "Recerca", "nav_papers": "Articles", "nav_talks": "Xarrades",
    "nav_about": "Sobre mi", "nav_contact": "Contacte", "nav_cv": "CV", "menu": "Menú",
    "theme_dark": "Fosc", "theme_light": "Clar", "theme_title": "Canvia el tema de color",
    "where_bar": "Universitat d'Alacant · Física teòrica d'astropartícules",
    "brand_sub": "Matèria fosca i neutrins",
    "get_in_touch": "Parlem.", "office": "Despatx",
    "office_addr": "Facultat de Ciències, Universitat d'Alacant, Ctra. de Sant Vicent del Raspeig s/n, 03690 Sant Vicent del Raspeig",
    "updated": "Última actualització: novembre de 2026",
    "home": "Inici", "papers": "Articles", "cv": "CV",
    "what_about": "De què tracta", "more_papers": "Més articles",
    "all_papers_back": "← Tots els articles", "all_papers_btn": "Tots els articles →",
    "journal_version": "Versió de la revista ↗",
    "papers_title": "Articles", "papers_meta_desc": "Articles de Jorge Terol Calvo sobre matèria fosca, axions i neutrins.",
    "n_papers": "{n} articles", "topics_aria": "Temes",
    "cv_title": "Currículum", "cv_meta_desc": "Currículum de Jorge Terol Calvo.",
    "cv_lede": "Investigador postdoctoral en física teòrica d'astropartícules a la Universitat d'Alacant. "
               "Els articles tenen <a href=\"publications.html\">la seua pròpia pàgina</a>.",
    "download_pdf": "Descarrega el PDF (en anglés) ↓", "papers_btn": "Articles →", "cv_sections_aria": "Seccions del CV",
    "under_review": "En revisió",
    "kind_seminar": "Seminari", "kind_conference": "Congrés", "kind_workshop": "Workshop",
}

# CV "when" column: English month abbreviations -> Catalan abbreviations
MONTHS = {"Jan": "gen.", "Feb": "febr.", "Mar": "març", "Apr": "abr.", "May": "maig", "Jun": "juny",
          "Jul": "jul.", "Aug": "ag.", "Sep": "set.", "Oct": "oct.", "Nov": "nov.", "Dec": "des."}

# Short labels for the CV jump bar, keyed by the English section title
CV_SHORT = {"Positions": "Llocs", "Education": "Formació", "Research visits": "Estades",
            "Invited seminars": "Seminaris", "Conference talks": "Xarrades", "Grants and awards": "Beques",
            "Teaching and supervision": "Docència", "Service and outreach": "Servei", "Tools and languages": "Eines"}

TEXT = {
    # --- CV section titles ---
    "Positions": "Llocs de treball",
    "Education": "Formació",
    "Research visits": "Estades de recerca",
    "Invited seminars": "Seminaris convidats",
    "Conference talks": "Xarrades en congressos",
    "Grants and awards": "Beques i premis",
    "Teaching and supervision": "Docència i supervisió",
    "Service and outreach": "Servei i divulgació",
    "Tools and languages": "Eines i idiomes",
    # --- positions ---
    "Postdoctoral researcher": "Investigador postdoctoral",
    "Universitat d'Alacant, Spain": "Universitat d'Alacant, Espanya",
    "Relativistic Astrophysics and Theoretical Physics group, Facultat de Ciències.":
        "Grup d'Astrofísica Relativista i Física Teòrica, Facultat de Ciències.",
    "INFN Sezione di Torino, Italy": "INFN Sezione di Torino, Itàlia",
    "Theoretical astroparticle physics group.": "Grup de física teòrica d'astropartícules.",
    "PhD researcher, FPI fellow": "Investigador predoctoral, becari FPI",
    "Instituto de Astrofísica de Canarias, Spain": "Instituto de Astrofísica de Canarias, Espanya",
    "Research assistant": "Assistent de recerca",
    "IFIC (CSIC–UV), València, Spain — AHEP group": "IFIC (CSIC–UV), València, Espanya — grup AHEP",
    # --- education ---
    "PhD in Astrophysics": "Doctorat en Astrofísica",
    "Advisor: Jorge Martín Camalich.": "Director: Jorge Martín Camalich.",
    "MSc in Advanced Physics (Theoretical Physics)": "Màster en Física Avançada (Física Teòrica)",
    "Advisors: Mariam Tórtola and Avelino Vicente.": "Directors: Mariam Tórtola i Avelino Vicente.",
    "BSc in Physics": "Grau en Física",
    "Universitat de València; one year at JGU Mainz (Erasmus+)":
        "Universitat de València; un any a la JGU de Magúncia (Erasmus+)",
    # --- research visits ---
    "Fermilab, Batavia IL, USA": "Fermilab, Batavia (Illinois), EUA",
    "Theory and Particle Astrophysics groups — with Dan Hooper":
        "Grups de Teoria i d'Astrofísica de Partícules — amb Dan Hooper",
    "LAPTh, Annecy, France": "LAPTh, Annecy, França",
    "With Francesca Calore, on an EuCAPT exchange grant":
        "Amb Francesca Calore, gràcies a una beca d'intercanvi d'EuCAPT",
    "KIT, Karlsruhe, Germany": "KIT, Karlsruhe, Alemanya",
    "Theoretical Astroparticle Physics — with Thomas Schwetz-Mangold":
        "Física Teòrica d'Astropartícules — amb Thomas Schwetz-Mangold",
    "JGU Mainz, Germany": "JGU, Magúncia, Alemanya",
    "PRISMA+ Cluster of Excellence internship": "Pràctiques al clúster d'excel·lència PRISMA+",
    # --- seminars ---
    "Linked entries go to the seminar or event page.":
        "Les entrades enllaçades porten a la pàgina del seminari o de l'esdeveniment.",
    "DeCAF Seminar": "Seminari DeCAF",
    "Upcoming, 9 December": "Pròximament, 9 de desembre",
    "LPPC Seminar, Harvard University": "Seminari del LPPC, Universitat Harvard",
    "High Energy/Cosmology Theory Seminar, UW–Madison": "Seminari de teoria d'altes energies i cosmologia, UW–Madison",
    "UNDARK Seminar, IAC, La Laguna": "Seminari UNDARK, IAC, La Laguna",
    "Physics Department Seminar, Universitat d'Alacant": "Seminari del Departament de Física, Universitat d'Alacant",
    "LPSC Seminar": "Seminari del LPSC",
    "IFIC Topical Seminar": "Seminari temàtic de l'IFIC",
    "ICCUB Seminar": "Seminari de l'ICCUB",
    "Theory Seminar": "Seminari de teoria",
    "Particle and Astroparticle Theory Seminar": "Seminari de teoria de partícules i astropartícules",
    "BSM Seminar": "Seminari BSM",
    "Gravitículas seminar": "Seminari Gravitículas",
    "Pontificia Universidad Católica de Chile, Santiago (online)":
        "Pontificia Universidad Católica de Chile, Santiago (en línia)",
    # --- conference talks ---
    "Linked entries go to the contribution or event page.":
        "Les entrades enllaçades porten a la pàgina de la contribució o de l'esdeveniment.",
    "2nd UNDARK Workshop": "2n Workshop UNDARK",
    "INFN TAsP meeting": "Reunió TAsP de l'INFN",
    ", Zaragoza": ", Saragossa",
    ", Bologna": ", Bolonya",
    ", Lisbon": ", Lisboa",
    "Plus three posters, one of which won the best poster prize at the Third EuCAPT Annual Symposium at CERN, awarded among roughly fifty entries.":
        "A més, tres pòsters, un dels quals va guanyar el premi al millor pòster al Third EuCAPT Annual Symposium "
        "del CERN, entre una cinquantena de candidatures.",
    # --- grants ---
    "COST CA21106 Short-Term Scientific Mission grant": "Beca de missió científica de curta durada (STSM) de la COST CA21106",
    "Visit to IFT and UAM, Spain": "Estada a l'IFT i la UAM, Espanya",
    "Best poster prize": "Premi al millor pòster",
    "EuCAPT exchange travel grant": "Beca de viatge d'intercanvi d'EuCAPT",
    "Visit to LAPTh, France": "Estada al LAPTh, França",
    "FPI PhD fellowship, grant PRE2019-89992": "Beca predoctoral FPI, ajuda PRE2019-89992",
    "Spanish Ministry of Science and Innovation": "Ministeri de Ciència i Innovació d'Espanya",
    "PRISMA+ internship programme": "Programa de pràctiques PRISMA+",
    "JGU Mainz": "JGU, Magúncia",
    # --- teaching ---
    "COST CA21106 4th Training School, Corfu": "4a Escola de Formació de la COST CA21106, Corfú",
    "Lecturer, Scientific Computation: Statistics (20 h, first-year BSc Physics)":
        "Professor de Computació Científica: Estadística (20 h, primer curs del grau en Física)",
    "Supervised a summer BSc student on axion–photon oscillations":
        "Supervisió d'un estudiant de grau en pràctiques d'estiu sobre oscil·lacions axió–fotó",
    "Problem classes (6 h), TAE 2022 PhD school on high energy physics":
        "Classes de problemes (6 h), escola de doctorat TAE 2022 de física d'altes energies",
    # --- service and outreach ---
    "Current": "Actualment",
    "Member of the Outreach Task Force": "Membre de l'Outreach Task Force (grup de divulgació)",
    "Referee for Physical Review Letters and Physical Review D": "Revisor per a Physical Review Letters i Physical Review D",
    "Seminar organiser, Astroparticle Theory Group": "Organitzador de seminaris, Grup de Teoria d'Astropartícules",
    "Elected PhD student representative, Gender Equality Committee":
        "Representant electe dels doctorands, Comissió d'Igualtat de Gènere",
    "Guide at the Teide Observatory open doors day": "Guia a la jornada de portes obertes de l'Observatori del Teide",
    "Organised a visit by IFIC researchers Ivania Maturana Ávila and Valentina De Romeri to my former high school, with a talk on physics careers":
        "Vaig organitzar la visita de les investigadores de l'IFIC Ivania Maturana Ávila i Valentina De Romeri "
        "al meu antic institut, amb una xarrada sobre carreres en física",
    "For the International Day of Women and Girls in Science (11 February), organised a visit by IFIC researchers Ivania Maturana Ávila and Valentina De Romeri to my former high school to present their research and careers":
        "Amb motiu del Dia Internacional de la Dona i la Xiqueta en la Ciència (11 de febrer), vaig organitzar la "
        "visita de les investigadores de l'IFIC Ivania Maturana Ávila i Valentina De Romeri al meu antic institut "
        "per a presentar la seua recerca i les seues carreres",
    "Talk on the physics degree and research careers for students of my former high school":
        "Xarrada sobre el grau en física i les carreres investigadores per a l'alumnat del meu antic institut",
    "Public talk, “Cazadores de neutrinos: El Nobel de Física 2026 bajo el hielo del Polo Sur”, on the 2026 Nobel Prize in Physics (F. Halzen, IceCube)":
        "Xarrada divulgativa, «Cazadores de neutrinos: El Nobel de Física 2026 bajo el hielo del Polo Sur», sobre "
        "el Premi Nobel de Física 2026 (F. Halzen, IceCube)",
    "RSEF Alicante and RSEF student group, Universitat d'Alacant":
        "RSEF Alacant i grup d'estudiants de la RSEF, Universitat d'Alacant",
    "Public outreach talk": "Xarrada de divulgació",
    # --- tools and languages ---
    "I work mostly in Python and Mathematica, with some Fortran. Day to day that means MadGraph5_aMC@NLO, Pythia 8, FeynRules, SARAH, FeynCalc and DRAGON, the eROSITA eSASS software for X-ray data, plus the usual NumPy / SciPy / Matplotlib, a bit of ROOT, and HPC clusters. Code I can share is on":
        "Treballe sobretot amb Python i Mathematica, i una mica de Fortran. En el dia a dia això vol dir "
        "MadGraph5_aMC@NLO, Pythia 8, FeynRules, SARAH, FeynCalc i DRAGON, el programari eSASS d'eROSITA per a "
        "dades de raigs X, a més de les habituals NumPy / SciPy / Matplotlib, una mica de ROOT i clústers de "
        "computació (HPC). El codi que puc compartir és a",
    "Catalan is my native language and I speak Spanish at native level. I use English (B2 certified) for everything professional. I can hold a conversation in German and Italian (B1); my French (A2) is still a work in progress.":
        "El català és la meua llengua materna i parle castellà amb nivell natiu. Utilitze l'anglés (certificat B2) "
        "per a tot l'àmbit professional. Puc mantindre una conversa en alemany i italià (B1); el meu francés (A2) "
        "encara és una tasca pendent.",
    "Member of the COST Action CA21106 “COSMIC WISPers” (2022–2026), the UNDARK Widening ERA project (since 2024), and EuCAPT, including its Outreach Task Force.":
        "Membre de l'Acció COST CA21106 «COSMIC WISPers» (2022–2026), del projecte Widening ERA UNDARK "
        "(des de 2024) i d'EuCAPT, inclosa la seua Outreach Task Force.",

    # --- papers page ---
    "Ten published, one under review, one new preprint, around 420 citations. Everything is on the arXiv. Grouped by topic below, most recent first within each group; the complete lists are on":
        "Deu publicats, un en revisió, una prepublicació nova i unes 420 cites. Tot està a l'arXiv. A continuació, agrupats per temes i, "
        "dins de cada grup, del més recent al més antic; les llistes completes són a",
    "and": "i",
    "Axions and ultralight dark matter": "Axions i matèria fosca ultralleugera",
    "Dark matter and the Standard Model": "La matèria fosca i el Model Estàndard",
    "Neutrino physics": "Física de neutrins",
    "under review": "en revisió",
    "preprint": "prepublicació",
    "The same collisions also make neutral pions, and so TeV–PeV gamma rays from the inner Galaxy. Comparing with LHAASO, H.E.S.S. and HAWC data improves on the neutrino limits by one to more than two orders of magnitude.":
        "Les mateixes col·lisions també produïxen pions neutres i, per tant, raigs gamma de TeV–PeV des de la "
        "Galàxia interior. La comparació amb dades de LHAASO, H.E.S.S. i HAWC millora els límits de neutrins entre "
        "un i més de dos ordres de magnitud.",
    "A search for the X-ray line a decaying sterile neutrino or axion-like particle would leave in eROSITA data. No line is found, which sets limits on masses from 2 to 18 keV.":
        "Busquem en les dades d'eROSITA la línia de raigs X que deixaria la desintegració d'un neutrí estèril o "
        "d'una partícula semblant a l'axió. No en trobem cap, i això fixa límits per a masses d'entre 2 i 18 keV.",
    "How deep a near-infrared all-sky survey can go in the search for decaying axion-like particles.":
        "Fins on pot arribar un cartografiat de tot el cel en l'infraroig proper en la busca de partícules "
        "semblants a l'axió que es desintegren.",
    "Ultralight axion dark matter would slowly rotate the polarisation of pulsar light. The EPTA data shows no such effect, which constrains the coupling.":
        "La matèria fosca d'axions ultralleugers faria girar lentament la polarització de la llum dels púlsars. "
        "Les dades de l'EPTA no mostren aquest efecte, i això limita l'acoblament.",
    "The first version of the pulsar polarimetry search, combining PPTA timing data with QUIJOTE observations.":
        "La primera versió de la busca amb polarimetria de púlsars, que combina dades de temporització de PPTA "
        "amb observacions de QUIJOTE.",
    "Cosmic rays colliding with halo dark matter produce neutrinos. Computing that flux and recasting public ANTARES data gives some of the strongest bounds on keV–GeV dark matter.":
        "Els raigs còsmics que xoquen amb la matèria fosca del halo produïxen neutrins. Calcular aquest flux i "
        "reinterpretar dades públiques d'ANTARES dona alguns dels límits més forts sobre matèria fosca d'entre "
        "keV i GeV.",
    "What the most energetic neutrino ever detected, KM3-230213A, implies about scattering between dark matter and neutrinos.":
        "Què implica el neutrí més energètic mai detectat, KM3-230213A, sobre la dispersió entre matèria fosca "
        "i neutrins.",
    "A large community review of dark sector searches at kaon and hyperon facilities. I contributed the dark photon results derived from our supernova cooling analysis.":
        "Una gran revisió col·lectiva de les busques de sectors foscos en instal·lacions de kaons i hiperons. Vaig "
        "contribuir-hi amb els resultats sobre fotons foscos derivats de la nostra anàlisi del refredament de "
        "supernoves.",
    "A supernova that cools too quickly would indicate that something invisible is carrying energy away. The first such bounds on dark sectors coupled to flavour.":
        "Una supernova que es refreda massa ràpidament indicaria que alguna cosa invisible s'emporta energia. "
        "Els primers límits d'aquest tipus sobre sectors foscos acoblats al sabor.",
    "Cosmology requires neutrinos to be light; laboratory experiments may yet find them heavier. A model in which both can hold.":
        "La cosmologia exigix que els neutrins siguen lleugers; els experiments de laboratori encara podrien "
        "trobar-los més pesants. Un model en què es complixen totes dues coses.",
    "Whether a single model can account for both the muon and electron magnetic moment anomalies while also generating neutrino masses.":
        "Si un sol model pot explicar alhora les anomalies dels moments magnètics del muó i de l'electró i, "
        "a més, generar les masses dels neutrins.",
    "My first paper: low-energy neutrino experiments turn out to constrain high-energy new physics about as well as colliders do.":
        "El meu primer article: els experiments de neutrins de baixa energia resulten limitar la nova física "
        "d'alta energia gairebé tan bé com els col·lisionadors.",
}

# Fragments that stay in English on purpose (titles of talks, theses and papers; names; punctuation)
KEEP = {
    "Lighting up sub-GeV dark matter with Galactic cosmic rays: TeV–PeV gamma rays and neutrinos",
    ".", "GitHub", "INSPIRE", "ORCID", "IAC", "EuCAPT", "Benasque", "JGU Mainz",
    "IAC & Universidad de La Laguna, Tenerife", "Universitat de València & IFIC", "Universidad de La Laguna",
    "Dark Matter and Neutrinos at the crossroad of Astrophysics, Cosmology and Particle Physics.",
    "Neutrino Non-Standard Interactions from an Effective Field Theory point of view.",
    "Neutrino masses: experimental bounds and phenomenology.",
    "CCAPP Astroparticle Lunch", ", Ohio State University", ", MPIK Heidelberg", ", KIT TTP Karlsruhe",
    "BLADES Workshop 2026", ", Alacant", ", IAC, La Laguna", "IDM 2026", "Axions in Stockholm",
    "XXXIII Canary Islands Winter School", "@FlipPhysics", ", Paterna", "YTF 2021", ", Durham", "PANIC 2021",
    "TAUP 2021", "Invisibles 2021", ", Madrid", "HEFT 2020", ", Granada", ", UAM, Madrid", ", Grenoble",
    ", València", ", Barcelona", ", Fermilab", "Third EuCAPT Annual Symposium, CERN",
    "IES Vermellar, l'Olleria", "II Encuentro de Bunyol en el Conocimiento",
    "Tutor, “Searching for ALPs with telescopes”",
    # talk titles
    "Searching for ALP dark matter across the spectrum", "Large neutrino masses in concordance with cosmology",
    "Supernova constraints on dark flavoured sectors", "Secondary emission from galactic CR–DM interactions",
    "Constraints to sub-GeV dark matter interactions with galactic neutrino observations",
    "Constraints on sub-GeV dark matter with galactic neutrino observations",
    "Searching for ALP dark matter decay across the spectrum", "Searching for dark-matter waves with pulsar polarimetry",
    "Cosmology-safe large neutrino masses", "High-energy constraints from low-energy neutrino NSI",
    # paper-title fragments split by <sub>
    "(g−2)", "e,μ", "in an extended inverse type-III seesaw model",
}

# Journal / status strings (paper pages and papers list): substring -> replacement
JOURNAL = [
    ("Under review as a Letter in", "En revisió com a Letter a"),
    ("under review as a Letter in", "en revisió com a Letter a"),
    ("(Rapid Communication)", "(Comunicació ràpida)"),
    ("Preprint (", "Prepublicació ("),
]

# Per-paper Catalan summary and figure caption (titles stay in English)
PAPERS = {
    "paper-2611-36488": (
        "La cara gamma de les mateixes col·lisions. Quan un raig còsmic es trenca en xocar amb una partícula de "
        "matèria fosca de massa inferior al GeV, produïx pions neutres, i les seues desintegracions donen raigs gamma "
        "de TeV–PeV concentrats cap a la Galàxia interior. Calculem aquesta emissió per a mediadors escalars, "
        "pseudoescalars, vectorials i axials-vectorials i la comparem amb l'emissió galàctica difusa mesurada per "
        "LHAASO, H.E.S.S. i HAWC. Les dades de LHAASO de la Galàxia interior donen els límits més forts, milloren "
        "entre un i més de dos ordres de magnitud els límits de neutrins d'ANTARES i arriben a masses de matèria "
        "fosca d'un keV, on la detecció directa no té sensibilitat.",
        "Límits superiors a la secció eficaç elàstica matèria fosca–protó per a un mediador vectorial de 5 GeV. La "
        "banda blava és el límit de LHAASO a la Galàxia interior, sense (vora superior) i amb (vora inferior) el fons "
        "convencional de raigs còsmics, comparat amb el límit de neutrins d'ANTARES, les busques de monojets, les "
        "desintegracions invisibles de mesons, la detecció directa i la BBN."),
    "paper-2607-05335": (
        "Si la matèria fosca interactua amb la matèria ordinària, els raigs còsmics que es propaguen per la Galàxia ja "
        "hi estan xocant. Per damunt d'una certa transferència de moment, el protó es trenca i produïx una cascada de "
        "partícules del Model Estàndard, entre elles neutrins. Ací calculem per primera vegada aquest flux de neutrins "
        "des del centre galàctic amb un tractament realista de la col·lisió i de l'hadronització, i després "
        "reinterpretem dades públiques d'ANTARES per a buscar-lo. No trobem cap senyal, i això dona alguns dels límits "
        "més forts disponibles sobre matèria fosca d'entre un keV i un GeV.",
        "Exclusió de la secció eficaç elàstica matèria fosca–protó en funció de la massa de la matèria fosca, per a "
        "masses del mediador de 100 MeV (taronja) i 5 GeV (roig). Les corbes contínues són els límits reinterpretats "
        "d'ANTARES; les puntejades i discontínues mostren l'abast d'IceCube, IceCube-Gen2 i KM3NeT. Les regions "
        "ombrejades són restriccions existents."),
    "paper-2603-19109": (
        "Una busca d'emissió monocromàtica de raigs X procedent de la desintegració de matèria fosca al halo del Gran "
        "Núvol de Magalhães, amb dades d'eROSITA-DE DR1 entre 1 i 9 keV. Considerem dos candidats: neutrins estèrils i "
        "partícules semblants a l'axió. No trobem cap evidència d'una línia de matèria fosca, de manera que fixem "
        "límits inferiors a la vida mitjana de la matèria fosca, que restringixen l'angle de mescla actiu–estèril i "
        "l'acoblament ALP–fotó per a masses de 2 a 18 keV. Els límits són més forts per davall de 5 keV.",
        "Límit superior a l'acoblament axió–fotó a partir del Gran Núvol de Magalhães amb eROSITA-DE DR1 (morat), "
        "sobre la regió exclosa prèviament (gris)."),
    "paper-2933174": (
        "KM3NeT va detectar un neutrí d'uns 100 PeV, amb diferència el més energètic mai observat. Va travessar una gran "
        "quantitat de matèria fosca fins a arribar-nos, i si tots dos interactuen hauria d'haver estat dispersat o "
        "absorbit pel camí, de manera que la seua arribada ja és informativa. Calculem què implica, i la restricció "
        "resultant és competitiva amb busques molt més elaborades.",
        "Restricció sobre la secció eficaç matèria fosca–neutrí per unitat de massa de matèria fosca en funció de "
        "l'energia del neutrí, fixada per KM3-230213A, comparada amb límits d'altres fonts i amb la cosmologia."),
    "paper-2860389": (
        "La mateixa línia de desintegració, a longituds d'ona més llargues. SPHEREx cartografia tot el cel en "
        "l'infraroig proper, la banda adequada per a partícules semblants a l'axió d'al voltant d'un eV. Avaluem fins "
        "on pot arribar el cartografiat i quins objectius són més prometedors.",
        "Sensibilitat prevista de SPHEREx a l'acoblament axió–fotó: observacions de camp profund del halo de la Via "
        "Làctia i del Gran Núvol de Magalhães, i un apilament de tot el cel de galàxies esferoïdals nanes, comparades "
        "amb els límits existents."),
    "paper-2855514": (
        "Si la matèria fosca és prou lleugera, es comporta menys com un conjunt de partícules i més com una ona que "
        "omple la galàxia. Un feix polaritzat que travesse aquesta ona veuria oscil·lar lentament el seu angle de "
        "polarització, amb una freqüència fixada per la massa de la matèria fosca. Els púlsars proporcionen feixos "
        "molt polaritzats i dècades de seguiment, així que vam buscar aquesta oscil·lació en les dades de l'European "
        "Pulsar Timing Array.",
        "Límits superiors a l'acoblament axió–fotó en funció de la massa del bosó a partir de la polarimetria de "
        "púlsars de l'EPTA, per a les anàlisis freqüentista i bayesiana, comparats amb CAST, SN1987A, Planck, "
        "BICEP-Keck, MOJAVE i el resultat anterior de PPTA–QUIJOTE."),
    "paper-2211-01729": (
        "Hi ha una tensió antiga en la física de neutrins: la cosmologia exigix que la suma de les masses dels neutrins "
        "siga molt menuda, mentre que experiments de laboratori com KATRIN estan dissenyats per a buscar masses que la "
        "cosmologia sembla haver exclòs. Construïm un model en què es complixen totes dues coses, amb neutrins pesants "
        "hui però efectivament sense massa en l'univers primitiu. L'addenda afig un mecanisme que obri encara més "
        "l'espai de paràmetres.",
        "El mecanisme que amaga la massa dels neutrins a la cosmologia. A dalt, els neutrins s'aniquilen en el "
        "mediador X, que es desintegra en estats foscos sense massa. A baix, les densitats resultants: la densitat de "
        "neutrins actius disminuïx entre la BBN i la recombinació, cosa que relaxa el límit cosmològic sobre la massa."),
    "paper-2201-07805": (
        "Una gran revisió col·lectiva de les busques de nova física en instal·lacions de kaons i hiperons, en bona part "
        "dedicada als sectors foscos. La meua contribució van ser els resultats sobre fotons foscos, derivats de "
        "l'anàlisi del refredament de supernoves del nostre article anterior.",
        "Abast en l'escala de nova física per als operadors de dimensió cinc de fotons foscos sense massa. Les barres "
        "de SN1987A són les restriccions de refredament de supernoves que vaig aportar, comparades amb límits de "
        "col·lisionadors, BBN, estrelles i kaons."),
    "paper-2201-03422": (
        "La primera aplicació del mètode de polarimetria de púlsars, combinant dades de temporització de Parkes amb "
        "observacions de QUIJOTE des de Tenerife. L'anàlisi posterior de l'EPTA va nàixer d'aquest treball.",
        "La matèria fosca d'axions es comporta com una ona que omple la galàxia. La llum polaritzada que ix d'un púlsar "
        "(1) i arriba a un radiotelescopi (2) veu el seu angle de polarització girat per una birefringència depenent "
        "del temps Δφ(t). Il·lustració d'Ève Barlier."),
    "paper-2104-03705": (
        "En aquell moment, tant el moment magnètic de l'electró com el del muó semblaven desviar-se de la predicció del "
        "Model Estàndard, i en direccions oposades. Ens vam preguntar si un sol model podia explicar-ho tot alhora i, a "
        "més, generar les masses dels neutrins, i vam trobar que un seesaw invers de tipus III estès ho aconseguix en "
        "gran part.",
        "Un dels diagrames de bucle amb bosó W que contribuïxen al moment magnètic anòmal dels leptons en el seesaw "
        "invers de tipus III estès, amb l'estat neutre pesant N circulant pel bucle."),
    "paper-2012-11632": (
        "Una supernova de col·lapse de nucli és un laboratori de física de partícules excepcionalment potent. Una "
        "partícula lleugera nova es produiria al nucli calent i escaparia, i refredaria l'estrela més ràpidament del "
        "que permeten les observacions. Vam aplicar aquest argument per primera vegada a sectors foscos acoblats al "
        "sabor dels quarks, i els límits resultants superen els terrestres en un ampli interval.",
        "Lluminositat fosca per a diverses simulacions de SN1987A aproximadament un segon després del rebot, en funció "
        "de la fracció de desintegració de Λ → n X⁰. La regió grisa està exclosa pel límit de lluminositat de neutrins."),
    "paper-1912-09131": (
        "El meu primer article. Els experiments de neutrins treballen a energies molt baixes, i és temptador suposar que "
        "diuen poca cosa sobre la física a l'escala del TeV. Si es fa amb cura en teoria de camps efectiva, resulta que "
        "sí que en diuen: en algunes direccions els límits són tan forts com els dels col·lisionadors.",
        "Escala de nova física explorada per cada operador de la SMEFT: els límits de les interaccions no estàndard de "
        "neutrins (blau) comparats amb els de totes les altres fonts (roig)."),
}
