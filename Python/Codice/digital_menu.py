# Esercizio 2: Digital Menù "CloudSub Bistrot" (30 min)
# In questo esercizio applichiamo i Dizionari e i Cicli.
# Obiettivo: Gestire il menù di un ristorante tramite un dizionario Python.
# - Creazione: Crea un dizionario chiamato menu dove le chiavi sono i nomi dei piatti e i valori sono i prezzi (es. {"Pennette": 8.50, "Pollo": 12.00}).
# - Funzione mostra_menu: Crea una funzione che stampi ogni piatto con il relativo prezzo.
# - Funzione applica_sconto: Crea una funzione che accetti il dizionario menu e una percentuale di sconto, aggiornando tutti i prezzi nel dizionario (Simulazione di un SCD Tipo 1, dove sovrascrivi il dato vecchio con il nuovo).

# Dizionario Menu
menu = {"Pennette": 8.50, "Pollo": 12.00, "Dolce": 4.25, "Frutta": 2.50}

# Funzione che mostra menu
def mostra_menu(menu):
    print("\n----- Menù -----")
    for nome_piatto, prezzo in menu.items():
        print(f"Piatto: {nome_piatto}, Prezzo: {prezzo:.2f}€")

def applica_sconto(menu, sconto):
    for nome_piatto in menu:
        menu[nome_piatto] *= (1 - sconto / 100)
    
    # Mostra menu
    mostra_menu(menu)


# Comandi
def comandi():
    print("Scegli un'opzione")
    print("1. Mostra menù")
    print("2. Applica sconto")
    print("3. Esci")

# Funzione main
def main():
    try:
        while(True):
            # Mostra comandi
            comandi()

            scelta = int(input("\nInserisci scelta: ")) # Scelta utente
            
            #Mostra menu originale
            if scelta == 1:
                mostra_menu(menu)
                break
            
            # Applica sconto e mostra menu modificato
            elif scelta == 2:
                sconto = float(input("Inserisci sconto: "))
                print()
                applica_sconto(menu, sconto)
                break
            
            # Chiude programma
            elif scelta == 3:
                print("Chiusura del programma...")
                break
            else:
                print("Scelta non valida, riprova \n")
    except ValueError:
        print("Errore valore non valido")

if __name__  == "__main__":
    main()

