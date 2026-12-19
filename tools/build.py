"""Genera index.html (IT) ed en/index.html (EN) da un unico template.
Uso: python tools/build.py (dalla radice del sito)    (testi nei dizionari T['it'] e T['en'])"""
import os

SEC = ['chi-siamo', 'servizi', 'tech-stack', 'metodologia', 'progetti', 'contatti']
ACC = {'chi-siamo': '#0066CC', 'servizi': '#059669', 'tech-stack': '#009999',
       'metodologia': '#00D2FF', 'progetti': '#1D4ED8', 'contatti': '#00D2FF'}

def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def tags(items): return '<div class="tags">' + ''.join(f'<span>{i}</span>' for i in items) + '</div>'

T = {}
T['it'] = dict(
    lang='it', base='', other='en/index.html', other_label='EN', home='./',
    title='Open Byte Engineering | Ingegneria del Software Industriale',
    desc="Partner strategico per costruttori di macchine (OEM) e system integrator: sviluppo PLC/Motion Control, convergenza IT/OT, standardizzazione e cybersecurity industriale (Cyber Resilience Act, IEC 62443).",
    skip='Vai al contenuto', contact='Contatti', menu='Menu',
    nav=['Chi siamo', 'Servizi', 'Tech stack', 'Metodologia', 'Progetti', 'Contatti'],
    h1='Ingegneria del <em>Software Industriale</em>',
    lead='Partner strategico per costruttori di macchine (OEM) e system integrator: sviluppo PLC/Motion Control, convergenza IT/OT e cybersecurity industriale, dal codice di macchina al cloud.',
    pipe_label='Dal campo al cloud', pipe=[('campo', 'Automazione', 'PLC · Motion · Profinet · TIA Portal · CODESYS'), ('edge', 'Edge', 'Docker · Edge AI · OPC-UA · Web HMI'), ('cloud', 'Cloud', 'IIoT · CRA · IEC 62443')],
    scroll='Scorri', bg_label='Sfondo', bgs=[('chiaro', 'Chiaro'), ('notte', 'Notte'), ('rete', 'Rete')],
    nums=[('15', '+', 'anni di esperienza sul campo'), ('70', '%', 'riduzione dei tempi on-site'), ('projects', '', 'progetti realizzati'), ('countries', '', 'paesi di destinazione')],
    about_e='Chi siamo & Vision', about_h='Efficienza, flessibilità, controllo: il software industriale pronto a evolvere.',
    about_s='Oltre 15 anni di esperienza vissuti sul campo al servizio dei costruttori di macchine e integratori di sistemi, per trasformare il codice di macchina da costo/rischio a risorsa strategica.',
    about_p="Fondata da due ingegneri con un background consolidato tra multinazionali della tecnologia (Siemens, Gefran) e primari gruppi OEM internazionali, Open Byte Engineering nasce per risolvere i problemi storici dell'automazione industriale:",
    problems=['Codice disorganizzato, frammentato e privo di documentazione.', 'Ritardi imprevisti e forte stress nei collaudi di cantiere.', 'Dipendenza esclusiva dai singoli "eroi del codice" aziendali.', "Complessità nell'adeguamento alle normative in evoluzione."],
    siemens="Collaborazione stretta e continuativa con il reparto tecnico di Siemens Italia: restiamo allineati allo stato dell'arte dei prodotti e applichiamo sul campo le best practice del principale leader dell'automazione.",
    values=[('Software Engineering rigoroso', 'Paradigmi informatici moderni (modularità, versionamento Git, Security by Design) applicati al mondo OT.'),
            ('Efficienza del team di sviluppo', 'Standard e librerie che riducono lo stress da cantiere e azzerano il caos operativo.'),
            ('Zero vendor lock-in', 'Codice pulito, documentato e simulabile, con totale indipendenza per il cliente.'),
            ('Evoluzione continua', 'Aggiornamento permanente e nativo sulle tecnologie emergenti.'),
            ('Risultati misurabili', 'Simulazione preventiva 100% in-house prima del montaggio: -70% sui tempi on-site e consegne puntuali senza imprevisti.')],
    svc_e='Aree di intervento', svc_h='Ingegneria & Consulenza Software',
    svc_s="Tre aree complementari, ritagliate sulle diverse esigenze dell'ufficio tecnico: dallo sviluppo e cantiere, alla standardizzazione, ai progetti R&D chiavi in mano.",
    svc=[('ops', 'Operatività & Cantiere', 'Progettazione SW & Commissioning On-Site', "Coprire i picchi di lavoro o gestire interamente lo sviluppo e l'avviamento della macchina.",
          ['Sviluppo software multi-vendor per PLC, HMI, SCADA e Motion Control (Siemens, CODESYS, Gefran, Beckhoff).', 'Simulazione preventiva in-house (Virtual Commissioning).', 'Messa in servizio diretta sul campo, con test di collaudo e ottimizzazione dei cicli macchina.']),
         ('proc', 'Processi & Formazione', 'Consulenza, Standardizzazione & Compliance', 'Far crescere la struttura interna del cliente, elevando la qualità del codice e mettendolo in regola con le normative.',
          ['Audit e standardizzazione del codice tramite architetture modulari.', 'Introduzione di strumenti di versionamento moderni (Git/GitLab).', 'Mentoring continuo del team interno.', 'Consulenza per l\'applicazione delle norme armonizzate derivate dal Cyber Resilience Act (CRA) e dallo standard IEC 62443.']),
         ('rd', 'Innovazione & R&D', 'Progetti R&D chiavi in mano', 'Gestire in modalità "chiavi in mano" l\'innovazione tecnologica e la modernizzazione di sistemi obsoleti.',
          ['Porting e migrazione completa da piattaforme legacy a nuove architetture (es. da WinCC Comfort a WinCC Unified).', 'Convergenza IT/OT: gateway IIoT, Edge AI, nodi Docker, microservizi in C# e Python.', 'Strumenti e metodologie di progettazione "state of the art".'])],
    tech_e='Tech stack & Domain expertise', tech_h='La nostra matrice tecnologica',
    tech_s='Uno stack multi-vendor organizzato per layer architetturale: dal campo al cloud, dalla sicurezza di rete alla progettazione elettrica.',
    layers=[
        ('campo', 'LAYER 01', 'Campo / PLC', [
            ('Siemens Ecosystem', ['S7-1500/1200', 'TIA Portal V18-V21+', 'STEP 7', 'Safety Integrated', 'SIMATIC AX']),
            ('SCADA / HMI', ['WinCC Unified', 'WinCC Comfort/Advanced', 'Web HMI']),
            ('Motion', ['Sinamics S120/G120', 'Simotion', 'S7-1500T (PLCopen)']),
            ('Multi-vendor & bus di campo', ['CODESYS', 'Beckhoff TwinCAT', 'Gefran', 'Profinet (Engineer certificato)', 'Profibus', 'EtherNet/IP', 'IO-Link'])], ''),
        ('edge', 'LAYER 02', 'Edge / IT', [
            ('Convergenza IT/OT', ['C#', 'Python', 'TypeScript', 'JavaScript', 'HTML5', 'SQL', 'C++']),
            ('Edge & container', ['Docker', 'Linux a bordo macchina', 'Microservizi Edge AI']),
            ('IIoT & Web HMI', ['OPC-UA (Native & Secure)', 'Modbus TCP', 'REST API', 'React / Node.js'])], ''),
        ('cloud', 'LAYER 03', 'Cloud / Cybersecurity', [
            ('Normative & standard', ['Cyber Resilience Act (CRA)', 'Regolamento Macchine 2023/1230', 'ISA-88', 'OMAC / PackML', 'IEC 61131-3'])],
         'Security by Design (CRA, IEC 62443): requisiti di sicurezza cibernetica direttamente nel codice PLC/HMI, inclusa la gestione nativa degli accessi e dei profili utente. Flussi dati verso supervisori di fabbrica e rete aziendale gestiti in modo sicuro e protocollato.'),
        ('cad', 'LAYER 04', 'CAD / Tools', [
            ('CAD elettrico', ['EPLAN Electric P8', 'SPAC', 'AutoCAD 2D/3D', 'EXEL Integra']),
            ('DevOps & Virtual Testing', ['Git / GitLab', 'VS Code per automazione', 'Simulazione preventiva della logica'])], '')],
    met_e='Metodologia operativa', met_h='Il metodo "Zero-Risk Commissioning"',
    met_s='Capovolgiamo il modello tradizionale: la logica di processo e gli imprevisti si collaudano al 100% in-house tramite simulazione preventiva, prima del montaggio meccanico.',
    old_h='Processo tradizionale', new_h='Zero-Risk Commissioning',
    old=[('Sviluppo in ufficio', 'Codice scritto senza validazione preventiva del comportamento reale della macchina.'), ('Trasferta in cantiere', 'Prima verifica reale della logica direttamente sulla macchina fisica.'),
         ('Debug on-site sotto pressione', 'Errori e imprevisti gestiti in tempo reale, con rischio di fermi e danni meccanici.'), ('Commissioning prolungato', 'Tempi lunghi e imprevedibili, costi di trasferta elevati.')],
    new=[('Audit & Architettura', 'Analisi delle specifiche, definizione degli standard e requisiti di sicurezza.'), ('Sviluppo modulare', 'Scrittura del codice con tracciamento Git e architettura basata su librerie riutilizzabili.'),
         ('Simulazione 100% in-house', 'Collaudo virtuale di tutta la logica e gestione anomalie su modelli di test, prima della spedizione.'), ('Commissioning rapido', '<em>-70% tempi on-site.</em> In cantiere si verificano solo gli I/O.')],
    ben=[('Vantaggi operativi misurabili', ['<b>Riduzione trasferte:</b> taglio drastico dei costi e dei tempi di permanenza sul campo.', '<b>Integrità meccanica:</b> azzeramento del rischio di collisioni dovute a bug del software.']),
         ('Tracciabilità & manutenibilità', ['<b>Versionamento Git:</b> ogni modifica è tracciata, revocabile e documentata.', '<b>Codice pulito:</b> interfacce chiare per facilitare la ricerca guasti ai manutentori.'])],
    prj_e='Track record progetti', prj_h='Esperienza sul campo, progetto per progetto',
    prj_s="Know-how nei settori dell'automazione industriale, converting, pietra naturale, intralogistica e Siemens Special Projects.",
    search='Cerca progetto, dettagli o paese...', all_label='Tutti',
    cats=dict(conv='Converting', stone='Pietra naturale', elec='Progettazione elettrica', intra='Intralogistica', siemens='Siemens Special Projects'),
    L=dict(challenge='Sfida', solution='Soluzione', details='Dettagli', country='Paese di destinazione', none='Nessun progetto trovato per questa ricerca.', all='Mostra tutti i progetti', less='Mostra meno'),
    ct_e='Contatti', ct_h='Pronto a trasformare la tua ingegneria software?',
    ct_s="Elimina i blocchi di cantiere, standardizza il codice del tuo ufficio tecnico e adegua i tuoi impianti alle direttive europee sulla cybersecurity.",
    ct_btn='Richiedi un audit gratuito', mail_subj='Richiesta audit gratuito',
    info=[('Web & Media', 'www.open-byte.it<br>LinkedIn: Open Byte Engineering'), ('Contatti diretti', 'info@open-byte.it'), ('Specializzazione', 'Ecosistema Siemens<br>Percorso Siemens Certified Programmer')],
    rights='© Open Byte Engineering — All Rights Reserved', privacy='Privacy Policy',
)
T['en'] = dict(
    lang='en', base='../', other='../index.html', other_label='IT', home='./',
    title='Open Byte Engineering | Industrial Software Engineering',
    desc='Strategic partner for machine builders (OEMs) and system integrators: PLC/Motion Control development, IT/OT convergence, standardisation and industrial cybersecurity (Cyber Resilience Act, IEC 62443).',
    skip='Skip to content', contact='Contact', menu='Menu',
    nav=['About us', 'Services', 'Tech stack', 'Methodology', 'Projects', 'Contact'],
    h1='<em>Industrial Software</em> Engineering',
    lead='Strategic partner for machine builders (OEMs) and system integrators: PLC/Motion Control development, IT/OT convergence and industrial cybersecurity, from machine code to the cloud.',
    pipe_label='From field to cloud', pipe=[('campo', 'Automation', 'PLC · Motion · Profinet · TIA Portal · CODESYS'), ('edge', 'Edge', 'Docker · Edge AI · OPC-UA · Web HMI'), ('cloud', 'Cloud', 'IIoT · CRA · IEC 62443')],
    scroll='Scroll', bg_label='Background', bgs=[('chiaro', 'Light'), ('notte', 'Night'), ('rete', 'Network')],
    nums=[('15', '+', 'years of field experience'), ('70', '%', 'reduction in on-site time'), ('projects', '', 'projects delivered'), ('countries', '', 'destination countries')],
    about_e='About us & Vision', about_h='Efficiency, flexibility, control: industrial software ready to evolve.',
    about_s='Over 15 years of hands-on experience serving machine builders and system integrators, turning machine code from a cost/risk into a strategic asset.',
    about_p='Founded by two engineers with a solid background across technology multinationals (Siemens, Gefran) and leading international OEM groups, Open Byte Engineering was created to solve the historic problems of industrial automation:',
    problems=['Disorganised, fragmented code with no documentation.', 'Unexpected delays and heavy stress during on-site commissioning.', 'Exclusive dependence on individual in-house "code heroes".', 'Complexity in keeping up with evolving regulations.'],
    siemens='Close, ongoing collaboration with the technical department of Siemens Italia: we stay aligned with the state of the art of the products and apply in the field the best practices of the leading automation vendor.',
    values=[('Rigorous Software Engineering', 'Modern software paradigms (modularity, Git versioning, Security by Design) applied to the OT world.'),
            ('Development-team efficiency', 'Standards and libraries that reduce on-site stress and remove operational chaos.'),
            ('Zero vendor lock-in', 'Clean, documented and simulatable code, with full independence for the customer.'),
            ('Continuous evolution', 'Permanent, native updates on emerging technologies.'),
            ('Measurable results', '100% in-house preventive simulation before assembly: -70% on-site time and on-time delivery without surprises.')],
    svc_e='Areas of intervention', svc_h='Software Engineering & Consulting',
    svc_s="Three complementary areas tailored to the different needs of the technical department: from development and commissioning, to standardisation, to turnkey R&D projects.",
    svc=[('ops', 'Operations & Commissioning', 'Software Design & On-Site Commissioning', 'Cover workload peaks or fully manage the development and start-up of the machine.',
          ['Multi-vendor software development for PLC, HMI, SCADA and Motion Control (Siemens, CODESYS, Gefran, Beckhoff).', 'Preventive in-house simulation (Virtual Commissioning).', 'Direct on-site commissioning, with acceptance tests and machine-cycle optimisation.']),
         ('proc', 'Processes & Training', 'Consulting, Standardisation & Compliance', "Grow the customer's internal structure, raising code quality and bringing it into line with regulations.",
          ['Code audit and standardisation through modular architectures.', 'Introduction of modern version-control tools (Git/GitLab).', 'Continuous mentoring of the internal team.', 'Consulting on applying the harmonised standards derived from the Cyber Resilience Act (CRA) and the IEC 62443 standard.']),
         ('rd', 'Innovation & R&D', 'Turnkey R&D Projects', 'Manage technological innovation and the modernisation of obsolete systems on a turnkey basis.',
          ['Porting and full migration from legacy platforms to new architectures (e.g. from WinCC Comfort to WinCC Unified).', 'IT/OT convergence: IIoT gateways, Edge AI, Docker nodes, C# and Python microservices.', '"State of the art" design tools and methodologies.'])],
    tech_e='Tech stack & Domain expertise', tech_h='Our technology matrix',
    tech_s='A multi-vendor stack organised by architectural layer: from the field to the cloud, from network security to electrical design.',
    layers=[
        ('campo', 'LAYER 01', 'Field / PLC', [
            ('Siemens Ecosystem', ['S7-1500/1200', 'TIA Portal V18-V21+', 'STEP 7', 'Safety Integrated', 'SIMATIC AX']),
            ('SCADA / HMI', ['WinCC Unified', 'WinCC Comfort/Advanced', 'Web HMI']),
            ('Motion', ['Sinamics S120/G120', 'Simotion', 'S7-1500T (PLCopen)']),
            ('Multi-vendor & fieldbus', ['CODESYS', 'Beckhoff TwinCAT', 'Gefran', 'Profinet (Certified Engineer)', 'Profibus', 'EtherNet/IP', 'IO-Link'])], ''),
        ('edge', 'LAYER 02', 'Edge / IT', [
            ('IT/OT convergence', ['C#', 'Python', 'TypeScript', 'JavaScript', 'HTML5', 'SQL', 'C++']),
            ('Edge & containers', ['Docker', 'On-machine Linux', 'Edge AI microservices']),
            ('IIoT & Web HMI', ['OPC-UA (Native & Secure)', 'Modbus TCP', 'REST API', 'React / Node.js'])], ''),
        ('cloud', 'LAYER 03', 'Cloud / Cybersecurity', [
            ('Regulations & standards', ['Cyber Resilience Act (CRA)', 'Machinery Regulation 2023/1230', 'ISA-88', 'OMAC / PackML', 'IEC 61131-3'])],
         'Security by Design (CRA, IEC 62443): cybersecurity requirements implemented directly in the PLC/HMI code, including native management of access and user profiles. Data flows to plant supervisors and the corporate network handled in a secure, protocol-based way.'),
        ('cad', 'LAYER 04', 'CAD / Tools', [
            ('Electrical CAD', ['EPLAN Electric P8', 'SPAC', 'AutoCAD 2D/3D', 'EXEL Integra']),
            ('DevOps & Virtual Testing', ['Git / GitLab', 'VS Code for automation', 'Preventive logic simulation'])], '')],
    met_e='Operating methodology', met_h='The "Zero-Risk Commissioning" method',
    met_s='We flip the traditional model: process logic and edge cases are 100% tested in-house through preventive simulation, before mechanical assembly.',
    old_h='Traditional process', new_h='Zero-Risk Commissioning',
    old=[('Development in the office', "Code written without prior validation of the machine's real behaviour."), ('Trip to the site', 'First real check of the logic directly on the physical machine.'),
         ('On-site debugging under pressure', 'Errors and surprises handled in real time, with risk of downtime and mechanical damage.'), ('Prolonged commissioning', 'Long, unpredictable times and high travel costs.')],
    new=[('Audit & Architecture', 'Requirements analysis, definition of standards and safety requirements.'), ('Modular development', 'Code written with Git tracking and an architecture based on reusable libraries.'),
         ('100% in-house simulation', 'Virtual testing of all logic and anomaly handling on test models, before shipping.'), ('Rapid commissioning', '<em>-70% on-site time.</em> Only the I/O is verified on site.')],
    ben=[('Measurable operational benefits', ['<b>Fewer trips:</b> drastic cut in costs and time spent in the field.', '<b>Mechanical integrity:</b> zero risk of collisions caused by software bugs.']),
         ('Traceability & maintainability', ['<b>Git versioning:</b> every change is tracked, reversible and documented.', '<b>Clean code:</b> clear interfaces that make troubleshooting easier for maintenance staff.'])],
    prj_e='Project track record', prj_h='Field experience, project by project',
    prj_s='Know-how across industrial automation, converting, natural stone, intralogistics and Siemens Special Projects.',
    search='Search project, details or country...', all_label='All',
    cats=dict(conv='Converting', stone='Natural stone', elec='Electrical design', intra='Intralogistics', siemens='Siemens Special Projects'),
    L=dict(challenge='Challenge', solution='Solution', details='Details', country='Destination country', none='No project found for this search.', all='Show all projects', less='Show less'),
    ct_e='Contact', ct_h='Ready to transform your software engineering?',
    ct_s="Eliminate on-site bottlenecks, standardise your technical department's code and bring your plants in line with European cybersecurity directives.",
    ct_btn='Request a free audit', mail_subj='Free audit request',
    info=[('Web & Media', 'www.open-byte.it<br>LinkedIn: Open Byte Engineering'), ('Direct contact', 'info@open-byte.it'), ('Specialisation', 'Siemens ecosystem<br>Siemens Certified Programmer track')],
    rights='© Open Byte Engineering — All Rights Reserved', privacy='Privacy Policy',
)


PRIV = {}
PRIV['it'] = dict(title='Privacy Policy', sub='Informativa sul trattamento dei dati personali ai sensi del Regolamento (UE) 2016/679 (GDPR).', upd='Ultimo aggiornamento: 18/12/2026', close='Chiudi',
 body="""
<h3>1. Titolare del trattamento</h3>
<p>Il Titolare del trattamento è <strong>Giovan Battista Surdi</strong>, indirizzo email info@open-byte.it, di seguito "Titolare" o "Open Byte Engineering".</p>
<h3>2. Natura del sito e dati trattati</h3>
<p>Questo sito web è un sito statico di presentazione aziendale. Non sono presenti moduli di contatto, aree riservate, account utente, sistemi di newsletter, cookie, strumenti di analisi statistica o di profilazione, né script di terze parti che raccolgono dati personali.</p>
<p>Il Titolare non raccoglie né tratta attivamente dati personali degli utenti tramite il presente sito.</p>
<h3>3. Garanzie Contrattuali, Conformità GDPR e Perimetro Certificato</h3>
<p>Open Byte Engineering non utilizza mai account AI gratuiti o ad uso consumer. Tutti gli strumenti cloud impiegati sono contrattualizzati a livello aziendale/commerciale (Anthropic Claude Team / Commercial Terms), perimetro espressamente coperto dai seguenti accordi e certificazioni internazionali del sub-fornitore:</p>
<ul>
<li><strong>Contratto Commerciale e DPA (Art. 28 GDPR):</strong> il trattamento avviene sotto Commercial Terms (divieto contrattuale di utilizzo dei dati per addestramento) e Data Processing Addendum sottoscritto da Open Byte Engineering.</li>
<li><strong>Certificazioni dell'infrastruttura utilizzata:</strong> il perimetro dei servizi commerciali utilizzati da Open Byte Engineering è sottoposto ad audit periodici indipendenti e certificato secondo gli standard internazionali:
<ul>
<li>Certificato ISO/IEC 27001:2022 – Sicurezza delle Informazioni</li>
<li>Certificato ISO/IEC 42001:2023 – Governance Sistemi AI</li>
<li>Report Pubblico SOC 3 / Audit SOC 2 Type II</li>
<li>Verifica pubblica: <a href="https://trust.anthropic.com/resources" target="_blank" rel="noopener">Anthropic Trust Center</a></li>
</ul></li>
</ul>
<p>Su richiesta del Committente o in sede di audit, Open Byte Engineering rende disponibile evidenza documentale delle procedure di anonimizzazione preventiva applicate e della configurazione aziendale degli ambienti utilizzati.</p>
<h3>4. Dati trattati dal fornitore di hosting</h3>
<p>Per il solo fatto di funzionare, come qualsiasi sito web, questo sito genera nei log del server di hosting alcuni dati tecnici (es. indirizzo IP, tipo di browser, data e ora della richiesta), raccolti automaticamente dal fornitore del servizio di hosting GitHub, Inc. per finalità di sicurezza e corretto funzionamento tecnico dell'infrastruttura. Tali dati non sono trattati né consultati attivamente dal Titolare per finalità di profilazione o marketing.</p>
<h3>5. Cookie</h3>
<p>Questo sito non utilizza cookie di alcun tipo (né tecnici, né analitici, né di profilazione) e non installa alcuna tecnologia di tracciamento sul dispositivo dell'utente.</p>
<h3>6. Contatti diretti (email)</h3>
<p>Il sito non contiene moduli e non raccoglie né trasmette alcun dato: i pulsanti e i link di contatto presenti nella pagina si limitano a chiedere al sistema operativo dell'utente di aprire il proprio programma di posta elettronica, con il destinatario (info@open-byte.it) e, in alcuni casi, l'oggetto già impostati. Il messaggio è scritto e inviato dall'utente tramite il proprio programma o provider di posta, al di fuori del sito.</p>
<p>Qualora l'utente decida di inviare il messaggio, i dati personali che sceglie di comunicare (es. nome, indirizzo email, contenuto del messaggio) sono trattati dal Titolare esclusivamente per rispondere alla richiesta, sulla base dell'esecuzione di misure precontrattuali su richiesta dell'interessato (art. 6.1.b GDPR) o del legittimo interesse a evadere la richiesta stessa, e sono conservati per il tempo strettamente necessario a gestire la comunicazione.</p>
<h3>7. Diritti dell'interessato</h3>
<p>Poiché il sito, come indicato al punto 2, non raccoglie dati personali dai semplici visitatori, i diritti seguenti trovano applicazione concreta solo nei confronti di chi ha scelto di contattare volontariamente il Titolare (punto 6). Chi lo ha fatto ha diritto di richiedere in qualsiasi momento:</p>
<ul>
<li><strong>Accesso</strong> ai dati personali forniti tramite il contatto (art. 15 GDPR).</li>
<li><strong>Rettifica</strong> di dati inesatti o incompleti (art. 16 GDPR).</li>
<li><strong>Cancellazione</strong> dei dati, nei casi previsti dalla legge (art. 17 GDPR).</li>
<li><strong>Limitazione</strong> del trattamento (art. 18 GDPR).</li>
<li><strong>Opposizione</strong> al trattamento (art. 21 GDPR).</li>
<li><strong>Reclamo</strong> all'Autorità Garante per la protezione dei dati personali (www.garanteprivacy.it), qualora ritenga che il trattamento violi il GDPR.</li>
</ul>
<p>Le richieste possono essere inviate a: <a href="mailto:info@open-byte.it">info@open-byte.it</a></p>
<h3>8. Modifiche alla presente informativa</h3>
<p>Il Titolare si riserva il diritto di modificare o aggiornare la presente informativa in qualsiasi momento, in particolare qualora vengano introdotte nuove funzionalità sul sito (es. modulo di contatto, cookie, strumenti di analisi). Si invita l'utente a consultare periodicamente questa pagina.</p>
""")
PRIV['en'] = dict(title='Privacy Policy', sub='Notice on the processing of personal data pursuant to Regulation (EU) 2016/679 (GDPR). Courtesy translation: the Italian version prevails.', upd='Last updated: 18/12/2026', close='Close',
 body="""
<h3>1. Data controller</h3>
<p>The data controller is <strong>Giovan Battista Surdi</strong>, email address info@open-byte.it, hereinafter the "Controller" or "Open Byte Engineering".</p>
<h3>2. Nature of the site and data processed</h3>
<p>This website is a static company presentation site. It has no contact forms, restricted areas, user accounts, newsletter systems, cookies, statistical analysis or profiling tools, nor third-party scripts that collect personal data.</p>
<p>The Controller does not actively collect or process users' personal data through this site.</p>
<h3>3. Contractual Guarantees, GDPR Compliance and Certified Scope</h3>
<p>Open Byte Engineering never uses free or consumer AI accounts. All the cloud tools used are contracted at business/commercial level (Anthropic Claude Team / Commercial Terms), a scope expressly covered by the following international agreements and certifications of the sub-processor:</p>
<ul>
<li><strong>Commercial Agreement and DPA (Art. 28 GDPR):</strong> processing takes place under the Commercial Terms (contractual prohibition on using data for training) and a Data Processing Addendum signed by Open Byte Engineering.</li>
<li><strong>Certifications of the infrastructure used:</strong> the scope of the commercial services used by Open Byte Engineering is subject to periodic independent audits and certified under international standards:
<ul>
<li>ISO/IEC 27001:2022 certificate – Information Security</li>
<li>ISO/IEC 42001:2023 certificate – AI Systems Governance</li>
<li>Public SOC 3 report / SOC 2 Type II audit</li>
<li>Public verification: <a href="https://trust.anthropic.com/resources" target="_blank" rel="noopener">Anthropic Trust Center</a></li>
</ul></li>
</ul>
<p>Upon the Client's request or during an audit, Open Byte Engineering makes available documentary evidence of the preventive anonymisation procedures applied and of the company configuration of the environments used.</p>
<h3>4. Data processed by the hosting provider</h3>
<p>Simply by operating, like any website, this site generates some technical data in the hosting server logs (e.g. IP address, browser type, date and time of the request), collected automatically by the hosting service provider GitHub, Inc. for security purposes and for the correct technical operation of the infrastructure. This data is neither processed nor actively consulted by the Controller for profiling or marketing purposes.</p>
<h3>5. Cookies</h3>
<p>This site does not use cookies of any kind (technical, analytical or profiling) and does not install any tracking technology on the user's device.</p>
<h3>6. Direct contacts (email)</h3>
<p>The site contains no forms and does not collect or transmit any data: the contact buttons and links on the page merely ask the user's operating system to open the user's own email program, with the recipient (info@open-byte.it) and, in some cases, the subject already filled in. The message is written and sent by the user through their own email program or provider, outside the site.</p>
<p>If the user decides to send the message, any personal data they choose to provide (e.g. name, email address, message content) is processed by the Controller solely to answer the request, on the basis of the performance of pre-contractual measures at the data subject's request (Art. 6.1.b GDPR) or of the legitimate interest in handling the request itself, and is kept for the time strictly necessary to manage the communication.</p>
<h3>7. Data subject rights</h3>
<p>Since the site, as stated in point 2, does not collect personal data from mere visitors, the following rights apply in practice only to those who have voluntarily chosen to contact the Controller (point 6). Anyone who has done so has the right to request at any time:</p>
<ul>
<li><strong>Access</strong> to the personal data provided through the contact (Art. 15 GDPR).</li>
<li><strong>Rectification</strong> of inaccurate or incomplete data (Art. 16 GDPR).</li>
<li><strong>Erasure</strong> of the data, in the cases provided for by law (Art. 17 GDPR).</li>
<li><strong>Restriction</strong> of processing (Art. 18 GDPR).</li>
<li><strong>Objection</strong> to processing (Art. 21 GDPR).</li>
<li><strong>Complaint</strong> to the Italian Data Protection Authority (www.garanteprivacy.it), if they believe the processing violates the GDPR.</li>
</ul>
<p>Requests can be sent to: <a href="mailto:info@open-byte.it">info@open-byte.it</a></p>
<h3>8. Changes to this notice</h3>
<p>The Controller reserves the right to modify or update this notice at any time, in particular if new features are introduced on the site (e.g. contact form, cookies, analytics tools). Users are invited to consult this page periodically.</p>
""")

def page(t):
    b = t['base']
    nav = ''.join(f'<a href="#{s}" style="--c:{ACC[s]}"><span>{i+1:02d}</span>{n}</a>' for i, (s, n) in enumerate(zip(SEC, t['nav'])))
    dots = ''.join(f'<a href="#{s}" aria-label="{n}"></a>' for s, n in zip(SEC, t['nav']))
    nums = ''.join(
        f'<div class="num rv" style="--i:{i}"><b><span data-count="{v}">0</span><i>{sfx}</i></b><span>{lab}</span></div>'
        for i, (v, sfx, lab) in enumerate(t['nums']))
    nums = nums.replace('<span>', '<span>', 1)
    prob = ''.join(f'<li class="rv" style="--i:{i}">{p}</li>' for i, p in enumerate(t['problems']))
    vals = ''.join(f'<div class="val rv" style="--i:{i}"><div><b>{a}</b><span>{c}</span></div></div>' for i, (a, c) in enumerate(t['values']))
    svc = ''.join(
        f'<article class="svc {k} rv" style="--i:{i}" data-n="0{i+1}"><small>{tag}</small><h3>{h}</h3><p>{p}</p>{ul(items)}</article>'
        for i, (k, tag, h, p, items) in enumerate(t['svc']))
    lay = ''
    for i, (k, kk, h, groups, extra) in enumerate(t['layers']):
        g = ''.join(f'<h4>{gh}</h4>{tags(gt)}' for gh, gt in groups)
        e = f'<p>{extra}</p>' if extra else ''
        lay += f'<article class="layer {k} rv" style="--i:{i}"><span class="k">{kk}</span><h3>{h}</h3>{g}{e}</article>'
    def steps(lst): return ''.join(f'<div class="step"><i>{i+1}</i><div><b>{a}</b><span>{c}</span></div></div>' for i, (a, c) in enumerate(lst))
    ben = ''.join(f'<div class="rv" style="--i:{i}"><h4>{h}</h4>{ul(items)}</div>' for i, (h, items) in enumerate(t['ben']))
    filt = f'<button class="f on" data-c="all">{t["all_label"]}</button>' + ''.join(f'<button class="f" data-c="{k}">{v}</button>' for k, v in t['cats'].items())
    info = ''.join(f'<div class="rv" style="--i:{i}"><h4>{h}</h4><p>{p}</p></div>' for i, (h, p) in enumerate(t['info']))
    import json
    bgopts = ''.join(f'<button data-bg="{k}" aria-pressed="false"><i class="sw {k}"></i>{v}</button>' for k, v in t['bgs'])
    pipe = ''.join(f'<div class="pn {k}"><i></i><b>{h}</b><span>{d}</span></div>' for k, h, d in t['pipe'])
    pv = PRIV[t['lang']]
    Ljs = json.dumps(dict(t['L'], cats=t['cats']), ensure_ascii=False)
    s = lambda sid, th='light': f'<section id="{sid}" data-acc="{ACC[sid]}" data-theme="{th}"'
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="https://www.open-byte.it/{'' if t['lang']=='it' else 'en/'}">
<link rel="alternate" hreflang="it" href="https://www.open-byte.it/">
<link rel="alternate" hreflang="en" href="https://www.open-byte.it/en/">
<link rel="stylesheet" href="{b}site.css">
<link rel="icon" href="{b}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{b}favicon-32.png">
<link rel="apple-touch-icon" href="{b}apple-touch-icon.png">
<script>document.documentElement.classList.add('js');try{{document.documentElement.dataset.bg=localStorage.getItem('ob-bg')||'chiaro'}}catch(e){{document.documentElement.dataset.bg='chiaro'}}</script>
</head>
<body>
<a href="#main" class="skip">{t['skip']}</a>
<header class="hdr dark" id="hdr"><div class="wrap">
  <a href="#top" class="logo" aria-label="Open Byte Engineering"><img src="{b}logo.png" alt="Open Byte Engineering"></a>
  <div class="hdr-r">
    <a class="lang" href="{t['other']}" hreflang="{'en' if t['lang']=='it' else 'it'}">{t['other_label']}</a>
    <a class="pill cta" href="#contatti">{t['contact']}</a>
    <button class="pill" id="menuBtn" aria-expanded="false" aria-controls="menu">{t['menu']} <span class="burger"><i></i><i></i></span></button>
  </div>
</div></header>
<nav class="menu" id="menu" aria-label="{t['menu']}">{nav}</nav>
<nav class="dots dark" id="dots" aria-hidden="true">{dots}</nav>

<canvas id="netBg" aria-hidden="true"></canvas>
<main id="main">
<section id="top" class="hero" data-acc="#00D2FF" data-theme="dark">
  <canvas id="net" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="co">Open Byte Engineering</div>
    <h1>{t['h1']}</h1>
    <p>{t['lead']}</p>
    <div class="pipe" role="img" aria-label="{t['pipe_label']}">{pipe}</div>
  </div>
  <div class="scroll">{t['scroll']}</div>
</section>

<section id="numeri" class="nums" data-acc="#00D2FF" data-theme="light"><div class="wrap">{nums}</div></section>

{s('chi-siamo')}><div class="wrap">
  <div class="head rv"><div class="eyebrow">{t['about_e']}</div><h2 class="wide">{t['about_h']}</h2><p class="sub">{t['about_s']}</p></div>
  <div class="two"><div><p class="rv">{t['about_p']}</p><ul class="problems">{prob}</ul><p class="note rv">{t['siemens']}</p></div><div class="values">{vals}</div></div>
</div></section>

{s('servizi')} data-alt><div class="wrap">
  <div class="head rv"><div class="eyebrow" style="--ec:#047857">{t['svc_e']}</div><h2>{t['svc_h']}</h2><p class="sub">{t['svc_s']}</p></div>
  <div class="cards3">{svc}</div>
</div></section>

{s('tech-stack')}><div class="wrap">
  <div class="head rv"><div class="eyebrow" style="--ec:#007A7A">{t['tech_e']}</div><h2>{t['tech_h']}</h2><p class="sub">{t['tech_s']}</p></div>
  <div class="flow rv"></div><div class="stack">{lay}</div>
</div></section>

{s('metodologia')} data-alt><div class="wrap">
  <div class="head rv"><div class="eyebrow" style="--ec:#0E7490">{t['met_e']}</div><h2 class="wide">{t['met_h']}</h2><p class="sub">{t['met_s']}</p></div>
  <div class="vs"><div class="col old rv"><h3>{t['old_h']}</h3>{steps(t['old'])}</div><div class="col new rv" style="--i:1"><h3>{t['new_h']}</h3>{steps(t['new'])}</div></div>
  <div class="benefits">{ben}</div>
</div></section>

{s('progetti')}><div class="wrap">
  <div class="head rv"><div class="eyebrow" style="--ec:#1D4ED8">{t['prj_e']}</div><h2 class="wide">{t['prj_h']}</h2><p class="sub">{t['prj_s']}</p></div>
  <div class="tools"><input id="q" class="search" type="search" placeholder="{t['search']}" aria-label="{t['search']}">{filt}</div>
  <div class="grid" id="grid" aria-live="polite"></div>
  <button class="btn d more" id="more"></button>
</div></section>

{s('contatti','dark')}><div class="wrap">
  <div class="eyebrow">{t['ct_e']}</div><h2 class="rv">{t['ct_h']}</h2><p class="sub rv">{t['ct_s']}</p>
  <a class="btn p rv" href="mailto:info@open-byte.it?subject={t['mail_subj']}">{t['ct_btn']} →</a><br>
  <a class="mail rv" href="mailto:info@open-byte.it">info@open-byte.it</a>
  <div class="info">{info}</div>
</div></section>
</main>
<footer><div class="wrap"><span>{t['rights']}</span><a href="#privacy" data-open="privacy">{t['privacy']}</a></div></footer>

<dialog class="modal" id="privacy" aria-labelledby="privT">
  <div class="modal-h"><div><h2 id="privT">{pv['title']}</h2><p>{pv['sub']}</p></div><button class="modal-x" data-close aria-label="{pv['close']}">×</button></div>
  <div class="modal-b"><p class="upd">{pv['upd']}</p>{pv['body']}</div>
</dialog>

<div class="bgsel" id="bgsel">
  <div class="bgpop" id="bgpop" role="group" aria-label="{t['bg_label']}">{bgopts}</div>
  <button class="bgbtn" id="bgbtn" aria-expanded="false" aria-controls="bgpop"><i class="sw chiaro" id="bgsw"></i><span class="lbl">{t['bg_label']}</span></button>
</div>

<script>window.L={Ljs};</script>
<script src="{b}projects.{t['lang']}.js"></script>
<script src="{b}site.js"></script>
</body>
</html>
'''

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # build.py sta in tools/
os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(page(T['it']))
open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(page(T['en']))
print('ok')
