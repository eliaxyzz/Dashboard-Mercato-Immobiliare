# Osservatorio Mercato Immobiliare 🏠📈

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

Un progetto end-to-end di Data Analytics e Business Intelligence che estrae, elabora e visualizza i dati del mercato immobiliare residenziale (Appartamenti e Ville). La pipeline automatizzata raccoglie i dati, li pulisce per filtrare gli outlier e li modella in Power BI per un'analisi esplorativa interattiva e granulare.

![Overview Mercato](Asset/copertina.png)

> **Nota sull'Anonimizzazione**
> Per motivi di privacy, rispetto del copyright e Termini di Servizio, il dataset originale è stato **completamente anonimizzato**. I prezzi e le superfici hanno subito una perturbazione statistica (+/- 10%), i riferimenti diretti alle agenzie sono stati oscurati, le descrizioni sono state sostituite con placeholder e le immagini degli immobili sono generate casualmente tramite *Lorem Picsum*. La distribuzione statistica e le relazioni del modello dati rimangono tuttavia intatte e coerenti per dimostrare le logiche di calcolo.

## Panoramica della Dashboard
La dashboard è strutturata in 6 sezioni principali, progettate per guidare l'utente da un'analisi macro-economica fino al dettaglio della singola abitazione:

*   **Overview Mercato:** KPI generali del mercato immobiliare con metriche chiave (prezzo medio, costo al metro quadro, superficie mediana). Include la classifica dei Top 10 Comuni per prezzo al mq e la distribuzione per tipologia.
![Overview Mercato](Asset/overview.png)
*   **Prezzi per Zona:** Mappa interattiva per l'analisi geospaziale dei prezzi. Permette di confrontare dinamicamente i costi del Centro rispetto all'Hinterland.
![Prezzi per Zona](Asset/prezzi_zona.png)
*   **Identikit dell'Offerta:** Analisi strutturale del patrimonio immobiliare. Valuta percentuali di immobili da ristrutturare, nuove costruzioni, disponibilità di ascensore e stato dell'arredamento. Include uno Scatter Plot (Prezzo vs Superficie) per identificare outlier e trend di mercato.
![Identikit dell'Offerta](Asset/identikit.png)
*   **Trend Temporale:** Monitoraggio dei volumi di pubblicazione degli annunci e dei prezzi al Mq per settimana, unito alla variazione percentuale mese su mese (MoM) dei prezzi, utile per identificare la stagionalità del mercato.
![Trend Temporale](Asset/trend_temporale.png)
*   **Simulatore What-If:** Strumento interattivo pensato per l'acquirente finale. Impostando i parametri di Budget e Superficie tramite slider, la mappa si aggiorna per mostrare le aree accessibili, individuando il "Comune più Conveniente" e fornendo la lista degli annunci compatibili.
![Simulatore What-If](Asset/what-if.png)
*   **Dettagli Annuncio (Drill-through):** Una vista in stile "Web-App" dedicata alla singola inserzione. Mostra dinamicamente la foto dell'immobile, le caratteristiche specifiche, la descrizione completa e include un pulsante con formattazione condizionale per aprire l'annuncio reale sul browser.
![Dettagli Annuncio](Asset/dettagli_annuncio.png)

## Stack Tecnologico & Architettura
Il progetto è diviso in due fasi principali:

### 1. Data Engineering (Python)
*   **Web Scraping & Fuzzing:** Script personalizzato per l'estrazione automatizzata degli annunci immobiliari, unito a un modulo di anonimizzazione che perturba i valori quantitativi e offusca il PII (Personally Identifiable Information).
*   **Data Cleaning:** Utilizzo di espressioni regolari per imputare dati mancanti (es. estrarre il numero di locali o bagni dalla descrizione testuale) e per flaggare annunci anomali (es. multiproprietà, aste giudiziarie, geolocalizzazioni errate).
*   **Logica Incremental / Upsert:** Lo script verifica l'esistenza di uno storico CSV e unisce i nuovi dati aggiornando i prezzi degli annunci preesistenti senza creare duplicati.

### 2. Data Visualization (Power BI)
*   **Data Modeling:** Modello relazionale a Stella ottimizzato con separazione tra tabelle dei Fatti (`FACT_Annunci`) e tabelle Dimensionali (`DIM_Immobile`, `DIM_Geo`, `DIM_Tempo`, `DIM_Inserzionista`).
*   **DAX Avanzato:** Utilizzo di funzioni complesse per la gestione del contesto di filtro (es. `CALCULATE`, `REMOVEFILTERS`, `RELATED`, `TOPN`) per creare etichette dinamiche e disinnescare i filtri di drill-through quando necessario.
*   **UI/UX Design:** Uso estensivo di logiche di raggruppamento tramite visual "Scheda", bottoni navigazionali, ombreggiature e layout a griglia tipici del web design.

## Come avviare il progetto
Poiché Power BI utilizza percorsi di file assoluti, il progetto è stato configurato con un **Parametro di Power Query** per rendere l'origine dati dinamica.

1. Clonare il repository: `git clone https://github.com/tuo-username/nome-repo.git`
2. Aprire il file `.pbix` con Power BI Desktop.
3. Nella scheda **Home**, cliccare sulla freccia sotto **Trasforma dati** e selezionare **Modifica parametri**.
4. Nel campo `PercorsoDataset`, incollare il percorso locale in cui si trova la cartella `Dataset` scaricata (assicurarsi di terminare il percorso con la barra rovesciata `\`).
5. Cliccare su **OK**, poi sul pulsante **Aggiorna** per ricaricare i dati nel modello.

## Disclaimer Legale
Questo progetto è stato sviluppato da **Elia Dallanoce** esclusivamente a scopo didattico, di ricerca e per la costruzione di un portfolio personale in ambito Data Analytics. 
I dati mostrati in questa repository sono *mock-data* generati algoritmicamente. Non è presente alcun marchio registrato o logo reale all'interno della dashboard. Lo script di estrazione dati, ove utilizzato su piattaforme reali, è stato progettato per effettuare un numero limitato di richieste, nel rispetto del normale carico server. Non vi è alcuno scopo di lucro associato a questo repository.