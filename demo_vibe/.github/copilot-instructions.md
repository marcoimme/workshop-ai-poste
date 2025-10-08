# 🚀 Vibe Coding Prompt: Flask Web App with Sentiment Analysis & Virtual Lamp

# Obiettivo:
Crea una web app con Flask che:
1. Espone una pagina HTML con un campo di input testuale e un pulsante "Analizza". Utilizza come riferimento il file ./app.png
2. Quando l'utente inserisce una frase e clicca il pulsante, invia la frase al backend Flask tramite una fetch POST request.
   - la frase in input può essere sia in **inglese** che in **italiano**
3. L'utente può anche premere Ctrl+Enter per inviare la frase.
4. L'utente può anche cliccare un bottone per inserire input tramite il microfono.
5. Il backend analizza il sentiment della frase (positivo, negativo, neutro) usando una libreria come TextBlob o transformers.
6. Restituisce un JSON con il sentiment ("positive", "negative", "neutral").
7. Il frontend aggiorna il colore di una "lampada virtuale" (un elemento HTML) in base al sentiment:
   - Verde per positivo
   - Rosso per negativo
   - Giallo per neutro

# Requisiti:
- Flask per il backend
- Una libreria di sentiment analysis (TextBlob o simile)
- HTML/CSS/JS minimale per UI
- Nessun database richiesto
- App eseguibile con `python app.py`, utilizzando la porta 8000

Inizia creando l'app Flask con una route principale `/` che serve la pagina HTML.
Poi aggiungi una route `/analyze` che accetta POST JSON con `text` e restituisce il risultato del sentiment.
Infine crea un frontend semplice che usa fetch per comunicare col backend e cambia il colore di una lampada (es. un cerchio colorato).

# Steps:
- Crea un virtualenv e installa Flask e la libreria di sentiment analysis scelta.
- Crea un file README.md con le istruzioni per l'installazione e l'esecuzione dell'app.
- Crea test unitari per il backend Flask e per la funzione di analisi del sentiment.
- Suddividi il codice in modules separati per mantenere la struttura chiara:
  - `app.py` per l'app Flask
  - `lamp.py` per la logica della lampada virtuale
  - `sentiment_analysis.py` per la logica di analisi del sentiment

# Esempio di struttura del progetto:
```
my_flask_app/
├── app.py
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── lamp.py
├── sentiment_analysis.py
├── requirements.txt
└── README.md
```