# Serie A Analytics Hub

**Progetto di Data Collection e Analisi dei Risultati della Serie A (2015-16 → 2024-25)**

---

## Descrizione del progetto

Serie A Analytics Hub è un progetto di raccolta, pulizia e analisi dati dei risultati della Serie A degli ultimi 10 anni.  
Lo scopo del progetto è creare un **dataset storico completo**, calcolare statistiche principali e visualizzare trend chiave delle partite di calcio italiane.

**Obiettivi principali:**
- Raccolta dati storici (CSV) delle stagioni 2015-16 → 2024-25  
- Analisi statistica di vittorie in casa, pareggi e vittorie in trasferta  
- Visualizzazione dei trend per stagione  
- Creazione di grafici chiari e portfolio-ready  

---

## Dataset

I dati sono raccolti dai risultati storici della Serie A, salvati in CSV separati per stagione.  
Cartella `data/` contiene tutti i CSV utilizzati dal progetto.

**Colonne principali:**
- `Date`: Data della partita  
- `HomeTeam`: Squadra di casa  
- `AwayTeam`: Squadra ospite  
- `FTHG`: Gol casa  
- `FTAG`: Gol trasferta  
- `FTR`: Risultato finale (H=Casa, D=Pareggio, A=Trasferta)

---

## Analisi Statistiche

Esempio delle statistiche dal 2015-16 al 2024-25:

- Numero totale partite: 3800  
- Vittorie casa: 1621  
- Pareggi: 966  
- Vittorie trasferta: 1213  

---

## Grafico delle Vittorie Casa/Trasferta

Il progetto include un grafico che mostra **il numero di vittorie in casa e in trasferta per ogni stagione**.

![Vittorie Casa/Trasferta](vittorie_casa_trasferta.png)

---

## Tecnologie e Librerie Utilizzate

- **Python 3.14**  
- **Pandas**: gestione e analisi dei dati  
- **Matplotlib**: visualizzazione dati e grafici  
- CSV come formato principale per dataset storico  

---

## Come eseguire il progetto

1. Clona o scarica il progetto nella tua macchina:  

```bash
git clone <link-del-tuo-repo>