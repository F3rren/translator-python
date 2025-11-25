from deep_translator import GoogleTranslator
from langdetect import detect

def traduci_testo(testo, lingua_destinazione='en'):
    """Traduci un testo da lingua auto-rilevata a lingua_destinazione."""
    try:
        lingua_sorgente = detect(testo)
        print(f"Rilevato: {lingua_sorgente.upper()}")

        tradotto = GoogleTranslator(source=lingua_sorgente, target=lingua_destinazione).translate(testo)
        return tradotto
    except Exception as e:
        print(f"Errore nella traduzione: {e}")
        return None

def main():
    print("=== Traduttore Automatica Lingua -> Inglese ===")
    print("Scrivi 'esci' per terminare.\n")

    while True:
        testo = input("Parla: ").strip()
        if testo.lower() == 'esci':
            print("Chiusura del programma.")
            break

        traduzione = traduci_testo(testo)
        if traduzione:
            print(f"Tradotto: {traduzione}\n")

if __name__ == "__main__":
    main()
