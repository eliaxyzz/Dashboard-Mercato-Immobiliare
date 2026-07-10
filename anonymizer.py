import pandas as pd
import numpy as np
import random
import os

def anonimizza_dataset(percorso_input, percorso_output):
    df = pd.read_csv(percorso_input, sep=";")

    var_prezzo = np.random.uniform(0.90, 1.10, size=len(df))
    df['Prezzo_EUR'] = (df['Prezzo_EUR'] * var_prezzo).round(-3)

    var_sup = np.random.uniform(0.95, 1.05, size=len(df))
    df['Superficie_mq'] = (df['Superficie_mq'] * var_sup).round(0)
    
    df['ID_Annuncio'] = [f"DUMMY{random.randint(100000, 999999)}" for _ in range(len(df))]
    
    df['Inserzionista'] = df['Inserzionista'].apply(
        lambda x: f"Agenzia Partner {random.randint(1, 50)}" if pd.notnull(x) and "privato" not in str(x).lower() else "Privato"
    )
    

    df['URL_Annuncio'] = "https://www.example.com/annuncio-fittizio"
    df['URL_Immagine'] = [f"https://picsum.photos/id/{random.randint(1, 1000)}/800/600" for _ in range(len(df))]
    
    df['Titolo'] = df['Tipologia'] + " in vendita a " + df['Comune']
    df['Descrizione'] = "Descrizione fittizia a scopo di didattico. L'immobile presenta le caratteristiche strutturali indicate."
    
    df.to_csv(percorso_output, index=False, sep=";")
    print(f"File anonimizzato salvato in: {percorso_output}")

if __name__ == "__main__":
    cartella = "Dataset" 
    file_da_anonimizzare = ["dataset_immobiliare_milano.csv", 
                            "dataset_immobiliare_cremona.csv", 
                            "dataset_immobiliare_piacenza.csv"]
    
    for file in file_da_anonimizzare:
        path_in = os.path.join(cartella, file)
        path_out = os.path.join(cartella, file.replace(".csv", "_anonimizzato.csv"))
        if os.path.exists(path_in):
            anonimizza_dataset(path_in, path_out)