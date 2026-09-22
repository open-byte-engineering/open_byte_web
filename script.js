// Menu mobile
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      links.classList.toggle('open');
      var expanded = links.classList.contains('open');
      toggle.setAttribute('aria-expanded', expanded);
    });
  }
});

// Tech stack tabs (usato solo in tech-stack.html)
function showStackTab(tabId, btn) {
  document.querySelectorAll('.stack-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.stack-tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(tabId).classList.add('active');
  btn.classList.add('active');
}

// ---------- Portfolio (usato solo in portfolio.html) ----------
const projects = [
  { categoria: "Siemens Special Projects", progetto: "Sistema telemetrico trenino turistico in miniera", descrizione: "Progetto svolto in collaborazione con Siemens Italia assieme a clienti-partner. Sistema di monitoraggio e sicurezza passeggeri per un trenino turistico in una miniera di talco dismessa, con acquisizione dello stato dei sensori di cinture e presenza su carrozze componibili riconfigurabili senza riprogrammazione.", dettagli: "Architettura distribuita con PLC Siemens S7-1200 su ogni carrozza; il software riconosce autonomamente la topologia del convoglio e l'ordine delle carrozze, aggiornando la diagnostica centralizzata per il macchinista.", paese: "Italia", tagClass: "tag-siemens", techTags: ["S7-1200"], sfida: "Realizzare un sistema capace di riconoscere e aggiornare automaticamente la topologia delle connessioni e l'ordine dei componenti sulle varie unità al variare della configurazione fisica." },
  { categoria: "Progettazione elettrica", progetto: "Centrale termica di backup e pompaggio teleriscaldamento", descrizione: "Ingegneria ed elaborazione degli schemi elettrici di potenza e ausiliari per la sottostazione di pompaggio e la centrale termica di emergenza a supporto della rete cittadina.", dettagli: "Integrazione quadri di distribuzione e di comando pompe, gestione delle logiche di commutazione automatica della sorgente termica di backup e interfaccia con la rete locale (Fossalta di Portogruaro, VE).", paese: "Italia", tagClass: "tag-elec", techTags: [], sfida: "Progettare quadri e architetture di potenza conformi ai rigidi standard di continuità di servizio per infrastrutture civili e industriali." },
  { categoria: "Pietra naturale", progetto: "Lucidalastre", descrizione: "Macchina con trave mobile trasversalmente sulla lastra in scorrimento, dotata di teste rotanti che si abbassano sulla superficie per levigarla e lucidarla.", dettagli: "Memorizzazione contorno lastra in ingresso e scorrimento virtuale; controllo ad alta precisione. Collaudo completato in sole 2.5 settimane in azienda e 10 giorni on-site grazie all'applicazione di una metodologia di standardizzazione del software, su una linea lunga circa 120m costituita da oltre 40 azionamenti e motori elettrici.", paese: "Italia", tagClass: "tag-stone", techTags: [], sfida: "Mantenere pressione e velocità di lucidatura costanti su lastre a geometria irregolare senza danneggiare il materiale." },
  { categoria: "Pietra naturale", progetto: "Spazzola di pulitura lastre", descrizione: "Macchina dotata di spazzola con funzione di brandeggio trasversale rispetto allo scorrimento della lastra, che eroga acqua e acido per la pulitura, sincronizzando il movimento con la velocità di avanzamento.", dettagli: "-", paese: "Italia", tagClass: "tag-stone", techTags: [], sfida: "Sincronizzare il dosaggio chimico con la velocità di avanzamento del nastro per un trattamento superficiale omogeneo." },
  { categoria: "Converting", progetto: "Tagliaribobinatrice rotoli domestici", descrizione: "Taglierina ribobinatrice dedicata a rotoli per uso domestico (alluminio, pellicola, carta forno).", dettagli: "Software di gestione realizzato internamente, per la selezione rapida del formato di taglio e il controllo del diametro finale del rotolo.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Ottimizzare i tempi di cambio formato e garantire il perfetto controllo del diametro finale ad elevate cadenze produttive." },
  { categoria: "Siemens Special Projects", progetto: "Caricatore lingotti forno fusorio a induzione", descrizione: "Progetto svolto in collaborazione con Siemens Italia assieme a clienti-partner. Realizzazione di un caricatore di lingotti all'interno di un forno fusorio a induzione che alimenta la pressa per lo stampaggio di maniglie in lega Zama.", dettagli: "Automazione entry-level (microautomazione) realizzata nelle fasi iniziali di lancio del PLC S7-1200 e dei Basic Panel di seconda generazione.", paese: "Italia", tagClass: "tag-siemens", techTags: ["S7-1200"], sfida: "Ingegnerizzare un'architettura di microautomazione compatta e altamente affidabile per ambienti ad alta temperatura." },
  { categoria: "Converting", progetto: "Goffratore", descrizione: "Macchina che imprime un rilievo (goffratura) sulla superficie del materiale in bobina.", dettagli: "Coppia di rulli calandra incisi a rilievo, con regolazione della pressione di contatto per adattare la profondità di goffratura allo spessore del materiale.", paese: "Cina", tagClass: "tag-converting", techTags: [], sfida: "Mantenere la sincronizzazione e il tiro del materiale costante durante la deformazione meccanica della calandratura." },
  { categoria: "Intralogistica - magazzini automatici", progetto: "Magazzino verticale a casse", descrizione: "Sistema di stoccaggio automatico 'goods-to-person' composto da due colonne contrapposte di ripiani servite da un estrattore verticale.", dettagli: "Ottimizzazione spazio, gestione altezza automatica vassoi, integrazione WMS e barriere di sicurezza.", paese: "Stati Uniti", tagClass: "tag-intra", techTags: ["WMS"], sfida: "Massimizzare il volume di stoccaggio e velocizzare i cicli di estrazione/deposito in totale sicurezza." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Compatta", descrizione: "Sviluppo software per macchina compattata a ingombro ridotto: gestione dello svolgimento della bobina madre, frazionamento longitudinale e riavvolgimento ad alta dinamica con compensazione inerziale.", dettagli: "Bialbero, piccole dimensioni.", paese: "Cina", tagClass: "tag-converting", techTags: [], sfida: "Integrare algoritmi di Motion avanzati su macchine a ingombro ridotto per mercati ad altissima efficienza." },
  { categoria: "Pietra naturale", progetto: "Tagliatrice a filo", descrizione: "Macchina a portale scorrevole su binari trasversali per il taglio di blocchi di marmo tramite filo diamantato in tensione, con regolazione di precisione della velocità di calata e gestione dinamica della traiettoria.", dettagli: "Regolazione precisa della tensione del filo e della velocità di taglio tramite HMI avanzato per la programmazione e memorizzazione di sequenze complesse su blocchi di differente altezza.", paese: "Italia", tagClass: "tag-stone", techTags: [], sfida: "Sviluppare un'interfaccia chiara per la programmazione flessibile di tagli su blocchi di altezze diverse, memorizzandone le quote e definendo profili di movimento custom per ottimizzare i tempi ed evitare collisioni negli spostamenti trasversali." },
  { categoria: "Converting", progetto: "Ispezionatrice", descrizione: "Controllo optoelettronico continuo in linea del nastro in scorrimento per il tracciamento dei difetti di superficie sul materiale avvolto.", dettagli: "Sistema di visione artificiale ad alta risoluzione per il rilevamento in linea di difetti superficiali e disomogeneità dimensionali, con reiezione automatica del tratto difettoso.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Garantire la costante rispondenza agli standard di qualità del film tramite tracciamento e scarto automatico delle imperfezioni ad alte velocità." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Carta Fotosensibile", descrizione: "Ingegnerizzazione della logica di controllo per l'avvolgimento di supporti fotosensibili, con automazione del posizionamento lame, regolazione della tensione e scarico automatico dei mandrini.", dettagli: "4 alberi, scarico automatico, alberi frizionati, posizionamento automatico taglio; specializzata per carta fotosensibile da camera oscura.", paese: "Olanda", tagClass: "tag-converting", techTags: [], sfida: "Gestire l'automazione meccanica e logica in totale assenza di luce per materiali estremamente sensibili." },
  { categoria: "Intralogistica - magazzini automatici", progetto: "Manipolatore portale cartesiano per prelievo singola lamiera", descrizione: "Portale cartesiano con organo di presa a ventose sottovuoto per il picking di singoli fogli di lamiera.", dettagli: "Rilevamento anomalia doppio prelievo tramite sistema di visione dedicato.", paese: "Germania", tagClass: "tag-intra", techTags: [], sfida: "Progettare la logica di presa a ventose e la gestione del parco depressori per rilevare ed evitare il prelievo involontario di due lamiere sovrapposte trattenute dall'effetto vuoto intermedio." },
  { categoria: "Pietra naturale", progetto: "Calibratrice", descrizione: "Macchina con assieme a movimento verticale regolabile in altezza, dotata di mandrini elettrici con utensili diamantati per la rimozione precisa di materiale e planarità superficiale.", dettagli: "Regolazione PID per la risposta dinamica dei mandrini e posizionamento verticale con precisione di 2/10 di millimetro; algoritmo ottimizzato per garantire elevati standard di finitura superficiale.", paese: "Italia", tagClass: "tag-stone", techTags: ["PID"], sfida: "Garantire la massima velocità di avanzamento del materiale assicurando una precisione di posizionamento al decimo di millimetro senza sacrificare la qualità della lavorazione." },
  { categoria: "Progettazione elettrica", progetto: "Centrale di pompaggio teleriscaldamento", descrizione: "Revisione e re-engineering del progetto elettrico di una centrale di pompaggio a servizio della rete di teleriscaldamento urbano.", dettagli: "Adeguamento degli schemi elettrici di potenza, comando e logiche di sicurezza per la continuità operativa dell'impianto di pompaggio (Torino).", paese: "Italia", tagClass: "tag-elec", techTags: [], sfida: "Eseguire il re-engineering elettrico di impianti esistenti mantenendo il vincolo di continuità operativa." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Alluminio", descrizione: "Automazione per il frazionamento e riavvolgimento di fogli d'alluminio con controllo dinamico del tiro e sincronizzazione vettoriale degli assi per prevenire deformazioni.", dettagli: "Bialbero, alberi frizionati, specializzata per alluminio.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Gestire le basse tolleranze di allungamento dell'alluminio sottile prevenendo grinze e rotture del nastro." },
  { categoria: "Siemens Special Projects", progetto: "Saldatura automatica lamiere ondulate per filtri fumi", descrizione: "Progetto svolto in collaborazione con Siemens Italia assieme a clienti-partner. Macchina per la saldatura di precisione di lamiere ondulate e microforate destinate al materiale filtrante di filtri fumi di ciminiere industriali, con posizionamento delle teste di saldatura nei punti esatti di combaciamento tra gola e picco delle lamiere sovrapposte.", dettagli: "Sensori di distanza laser a triangolazione integrati con il Motion Control per la scansione preventiva del profilo e il riposizionamento dinamico delle torce; azzeramento degli scarti da errore di posizionamento su profili complessi.", paese: "Italia", tagClass: "tag-siemens", techTags: ["Motion Control", "Laser Triangolazione"], sfida: "Coordinare la lettura dinamica laser con gli assi di saldatura ad alte frequenze di campionamento." },
  { categoria: "Converting", progetto: "Spolettatrice", descrizione: "Macchina che avvolge nastri/bende strette di materiale su rocchetti di plastica.", dettagli: "Controllo della tensione di avvolgimento in fase di formazione della spoletta, per garantire un pacco compatto e uniforme sul rocchetto.", paese: "Cina", tagClass: "tag-converting", techTags: [], sfida: "Garantire un deposto incrociato uniforme e una tensione di avvolgimento costante su geometrie sottili." },
  { categoria: "Converting", progetto: "Tagliaribobinatrice rotoli domestici senza anima di cartone", descrizione: "Taglierina ribobinatrice dedicata a rotoli per uso DOMESTICO (alluminio, pellicola, carta forno).", dettagli: "Avvolgitura dei rotoli senza l'utilizzo di un core rigido (sistema brevettato per iniziare e mantenere l'avvolgimento a partire da un foglio di carta).", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Ingegnerizzare la complessa cinematica brevettata per l'innesco e l'avvolgimento privo di anima rigida: un'eccellenza tecnologica che elimina i costi del tubo di cartone garantendo un rotolo compatto ed ecologico." },
  { categoria: "Intralogistica - magazzini automatici", progetto: "Magazzino automatico a casse di grandi dimensioni", descrizione: "Magazzino automatico a scaffalature contrapposte servito da trasloelevatori su rotaia.", dettagli: "Lunghezza 150m, altezza 30m, ~5000 posizioni cassa. Trasloelevatori a tre assi gestiti da WMS/WCS.", paese: "Stati Uniti", tagClass: "tag-intra", techTags: ["WMS", "WCS"], sfida: "Coordinare la cinematica ad altissima dinamica dei trasloelevatori garantendo riduttissimi tempi di ciclo e vibrazioni nulle a 30m di altezza." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Alberi Separati", descrizione: "Architettura di controllo per linea di taglio longitudinale con stazioni di riavvolgimento indipendenti, progettata per la gestione flessibile di rotoli a diametro differenziato.", dettagli: "Alberi di avvolgimento separati, per gestire bobine di diametro/larghezza differenti sullo stesso albero.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Sincronizzare la coppia e il controllo di tiro indipendente su alberi differenti operanti sulla medesima stazione." },
  { categoria: "Progettazione elettrica", progetto: "Impianti elettrici, antincendio e laboratorio ATEX", descrizione: "Progettazione integrata di impianti elettrici, impianti antincendio e impianti di laboratorio con zone classificate ATEX per uno stabilimento produttivo.", dettagli: "-", paese: "Italia", tagClass: "tag-elec", techTags: [], sfida: "Garantire la piena conformità e la sicurezza intrinseca dei sistemi elettrici all'interno di ambienti a rischio di esplosione." },
  { categoria: "Siemens Special Projects", progetto: "Migrazione S7-1500 pressa pressofusione Zama", descrizione: "Progetto svolto in collaborazione con Siemens Italia assieme a clienti-partner. Re-engineering e migrazione dell'automazione di una pressa per pressofusione di leghe Zama da piattaforma S7-300 a S7-1500, con riscrittura della gestione matematica e meccanica della ginocchiera di chiusura e ottimizzazione delle fasi di iniezione ad alta dinamica, con regolazione della pressione in intervalli di tempo estremamente brevi durante l'iniezione del metallo fuso.", dettagli: "Utilizzo di Oggetti Tecnologici e blocchi matematici avanzati per ricalcolare cinematica e geometria della ginocchiera, con maggiore fluidità di movimento e calcolo più accurato della forza di chiusura; riscrittura degli anelli di regolazione tramite controllori PID avanzati ad alta velocità dell'S7-1500.", paese: "Italia", tagClass: "tag-siemens", techTags: ["S7-1500", "S7-300", "Oggetti Tecnologici", "PID"], sfida: "Convertire algoritmi legacy critici in logiche ad alta velocità deterministica sfruttando l'architettura S7-1500." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Plastica", descrizione: "Sistema di controllo per il taglio e l'avvolgimento di film polimerici con regolazione adattiva della tensione e compensazione dell'elasticità del materiale.", dettagli: "Bialbero, alberi frizionati, specializzata per plastica.", paese: "Cina", tagClass: "tag-converting", techTags: [], sfida: "Compensare l'elasticità dei film plastici per prevenire lo slittamento e l'ovalizzazione delle bobine figlie." },
  { categoria: "Pietra naturale", progetto: "Ceratrice", descrizione: "Macchina analoga alla spazzola di pulitura, dedicata all'applicazione della cera lucidante sulla lastra.", dettagli: "Gestione di dosaggio estremamente preciso del prodotto, data l'elevata costosità della cera.", paese: "Italia", tagClass: "tag-stone", techTags: [], sfida: "Mantenere la precisione del micro-dosaggio dei fluidi ad alto costo per azzerare gli sprechi su vasta scala." },
  { categoria: "Converting", progetto: "Ispezionatrice", descrizione: "Stazione automatica di controllo qualità del film sintetico tramite telecamere industriali per il rilevamento istantaneo di imperfezioni.", dettagli: "Visione artificiale ad alta velocità per l'individuazione di difetti estetici o strutturali sul nastro in transito e segnalazione immediata dei tratti non conformi.", paese: "Cina", tagClass: "tag-converting", techTags: [], sfida: "Mantenere un'ispezione accurata ad altissima cadenza operativa, isolando gli scarti senza rallentare il flusso produttivo." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Cartine Sigarette", descrizione: "Gestione Motion ad altissima precisione per il frazionamento di nastri cartacei a ridottissima grammatura con controllo di tiro millimetrico.", dettagli: "Monoalbero, specializzata nel taglio di cartine da sigarette e bustine di tè.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Controllare grammature di carta sottilissime mantenendo la tolleranza di taglio centesimale senza strappi." },
  { categoria: "Progettazione elettrica", progetto: "Impianto di cogenerazione", descrizione: "Progettazione elettrica di un impianto di cogenerazione a servizio di uno stabilimento produttivo.", dettagli: "Cuneo.", paese: "Italia", tagClass: "tag-elec", techTags: [], sfida: "Integrazione elettrica dei sistemi di generazione energia con la distribuzione di stabilimento nel rispetto dei vincoli di rete." },
  { categoria: "Intralogistica - magazzini automatici", progetto: "Manipolatore regolarizzatore pacchi lamiera", descrizione: "Macchina per la regolarizzazione della forma di pacchi di lamiera disposti in modo irregolare.", dettagli: "Deposito su supporto/pallet destinato all'inserimento in magazzino automatico. L'efficacia della messa in servizio è stata garantita da un approccio software standardizzato che ha consentito di simulare integralmente le logiche in-house prima dell'installazione.", paese: "Germania", tagClass: "tag-intra", techTags: [], sfida: "Eseguire il revamping completo dell'automazione di una macchina priva di documentazione sulle logiche preesistenti, garantendo il commissioning entro scadenze tassative e non prorogabili." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Carta Termica", descrizione: "Ingegnerizzazione del software di taglio per carte a reazione termica con gestione calibrata delle accelerate per impedire alterazioni del supporto.", dettagli: "Bialbero, specializzata nel taglio di carta termica (tipo scontrini).", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Prevenire l'innesco termico da sfregamento sulle lame durante il sezionamento ad alta velocità di supporti sensibili." },
  { categoria: "Converting", progetto: "Cartonatrice (Cartoning Machine) per rotoli domestici", descrizione: "Preleva il fustellato/astuccio piatto, lo forma, inserisce il singolo prodotto (es. il rotolo) e chiude la scatola.", dettagli: "Interfacciamento con robot manipolatore per gestione del rotolo in formato industriale.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Sincronizzare l'alimentazione del prodotto con la formatura scatola ed il robot di manipolazione a frequenze elevate." },
  { categoria: "Converting", progetto: "Taglierina-Riavvolgitrice Automatica per Materiali Laminati - Scarico Automatico", descrizione: "Sviluppo logico per macchina da taglio ad elevata produttività equipaggiata con sequenza automatizzata di espulsione e cambio alberi.", dettagli: "4 alberi, scarico automatico, alberi frizionati.", paese: "Italia", tagClass: "tag-converting", techTags: [], sfida: "Azzerare i tempi morti di fermo impianto automatizzando il cambio alberi e l'espulsione delle bobine finite." }
];

let currentCategory = 'all';

function renderProjects() {
  const grid = document.getElementById('projectsGrid');
  if (!grid) return;
  const searchInput = document.getElementById('searchInput');
  const searchVal = searchInput ? searchInput.value.toLowerCase() : '';
  grid.innerHTML = '';

  const filtered = projects.filter(p => {
    const matchesCategory = (currentCategory === 'all' || p.categoria === currentCategory);
    const matchesSearch = p.progetto.toLowerCase().includes(searchVal) ||
      p.descrizione.toLowerCase().includes(searchVal) ||
      p.dettagli.toLowerCase().includes(searchVal) ||
      p.paese.toLowerCase().includes(searchVal);
    return matchesCategory && matchesSearch;
  });

  if (filtered.length === 0) {
    grid.innerHTML = '<div class="no-results">Nessun progetto trovato per questa ricerca.</div>';
    return;
  }

  filtered.forEach(p => {
    const card = document.createElement('div');
    card.className = 'pcard';
    const techTagsHTML = p.techTags && p.techTags.length
      ? `<div class="pcard-techtags">${p.techTags.map(t => `<span class="tech-tag">${t}</span>`).join('')}</div>`
      : '';
    const risultatoHTML = p.dettagli !== '-'
      ? `<div class="pcard-ssr-row risultato"><span class="pcard-ssr-label">Dettagli</span><span class="pcard-ssr-text">${p.dettagli}</span></div>`
      : '';
    card.innerHTML = `
      <div>
        <div class="pcard-header">
          <span class="pcard-title">${p.progetto}</span>
          <span class="tag ${p.tagClass}">${p.categoria.split(' ')[0]}</span>
        </div>
        ${techTagsHTML}
        <div class="pcard-ssr">
          <div class="pcard-ssr-row sfida"><span class="pcard-ssr-label">Sfida</span><span class="pcard-ssr-text">${p.sfida}</span></div>
          <div class="pcard-ssr-row soluzione"><span class="pcard-ssr-label">Soluzione</span><span class="pcard-ssr-text">${p.descrizione}</span></div>
          ${risultatoHTML}
        </div>
      </div>
      <div class="pcard-footer">
        <span>Paese di destinazione:</span>
        <span class="country-flag">${p.paese}</span>
      </div>
    `;
    grid.appendChild(card);
  });
}

function filterCategory(cat, btn) {
  currentCategory = cat;
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderProjects();
}

function filterProjects() {
  renderProjects();
}

document.addEventListener('DOMContentLoaded', renderProjects);

// ---------- Scroll reveal (Intersection Observer) ----------
function initScrollReveal() {
  const targets = document.querySelectorAll('.reveal');
  if (!targets.length) return;

  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) {
    targets.forEach(el => el.classList.add('is-visible'));
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

  targets.forEach(el => observer.observe(el));
}

document.addEventListener('DOMContentLoaded', initScrollReveal);
