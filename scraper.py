from curl_cffi import requests
from bs4 import BeautifulSoup
import json
import pandas as pd
import time
import random
import os

# =========================
# 1. Parsing ed Estrazione
# =========================

def trova_annunci(nodo, lista_risultati):
    """Esplora ricorsivamente il JSON per trovare i blocchi degli annunci immobiliari"""
    if isinstance(nodo, dict):
        if nodo.get("kind") == "AdItem":
            lista_risultati.append(nodo)
        else:
            for valore in nodo.values():
                trova_annunci(valore, lista_risultati)
    elif isinstance(nodo, list):
        for elemento in nodo:
            trova_annunci(elemento, lista_risultati)

def parse_annuncio(item, tipologia, provincia):
    """Estrae e normalizza i dati di un singolo annuncio per il DataFrame"""
    features = item.get("features", {})
    
    def get_feature(path):
        try:
            return features.get(path, {}).get("values", [{}])[0].get("value")
        except (IndexError, AttributeError):
            return None
            
    def get_feature_key(path):
        try:
            return features.get(path, {}).get("values", [{}])[0].get("key")
        except (IndexError, AttributeError):
            return None

    urn_completo = item.get("urn", "")
    id_annuncio = urn_completo.split(":")[-1] if urn_completo else None
    prezzo_raw = get_feature_key("/price")
    prezzo = int(prezzo_raw) if prezzo_raw and str(prezzo_raw).isdigit() else None
    
    superficie_raw = get_feature_key("/size")
    superficie = int(superficie_raw) if superficie_raw and str(superficie_raw).isdigit() else None
    
    immagini = item.get("images", [])
    
    base_url = immagini[0].get("cdnBaseUrl") if immagini else None
    
    url_immagine = f"{base_url}?rule=gallery-desktop-1x-auto" if base_url else None
    
    url_annuncio = item.get("urls", {}).get("default")
    comune = item.get("geo", {}).get("town", {}).get("value")
    
    return {
        "ID_Annuncio": id_annuncio,
        "Titolo": item.get("subject"),
        "Tipologia": tipologia,
        "Descrizione": item.get("body"), 
        "Prezzo_EUR": prezzo,
        "Superficie_mq": superficie,
        "Locali": get_feature("/room"),
        "Bagni": get_feature("/bathrooms"),
        "Piano": get_feature("/floor"),
        "Ascensore": get_feature("/elevator"),
        "Condizione": get_feature("/building_condition"),
        "Arredato": get_feature("/furnished"),
        "Città": item.get("geo", {}).get("city", {}).get("value"),
        "Comune": comune,
        "Data_Pubblicazione": item.get("date"),
        "URL_Immagine": url_immagine,
        "URL_Annuncio": url_annuncio,
        "Inserzionista": item.get("advertiser", {}).get("name")
    }

def esegui_scraping(url_base, tipologia, provincia):
    """Estrae gli annunci in modo lineare"""
    dati_estratti = []
    pagina = 1
    
    print(f"\n Inizio Estrazione {tipologia.upper()}...")

    while True:
        sep = "&" if "?" in url_base else "?"
        url_pagina = f"{url_base}{sep}o={pagina}"
        
        print(f"Scaricando pagina {pagina}... (Totale {tipologia} estratti: {len(dati_estratti)})")
        
        try:
            response = requests.get(url_pagina, impersonate="chrome120")
            if response.status_code != 200: break
            
            soup = BeautifulSoup(response.text, 'html.parser')
            next_data_script = soup.find('script', id='__NEXT_DATA__')
            if not next_data_script: break
            
            data = json.loads(next_data_script.get_text())
            annunci_pagina = []
            trova_annunci(data, annunci_pagina)
            
            if not annunci_pagina: break
            
            for item in annunci_pagina:
                dati_estratti.append(parse_annuncio(item, tipologia, provincia))
            
            pagina += 1
            time.sleep(random.uniform(5, 10.0)) 
            
        except Exception as e:
            print(f"Errore: {e}")
            break
            
    return dati_estratti

# ==================
# 2. Pipeline ETL
# ==================

if __name__ == "__main__":
    
    print(" Inizio estrazione completa.")
    output_dir = os.path.join(os.path.dirname(__file__), "Dataset")
    os.makedirs(output_dir, exist_ok=True)

    dict_regioni_provincie = {
        "lombardia": ["milano", "cremona"],
        "emilia-romagna": ["piacenza"]
    }
    
    for regione, province_list in dict_regioni_provincie.items():
        for provincia in province_list:
            url_app = f"https://www.portale-immobiliare-fittizio.it/annunci-{regione}/vendita/appartamenti/{provincia}/?"
            url_ville = f"https://www.portale-immobiliare-fittizio.it/annunci-{regione}/vendita/ville-singole-e-a-schiera/{provincia}/?"
            
            dati_app = esegui_scraping(url_app, "Appartamento", provincia)
            dati_ville = esegui_scraping(url_ville, "Villa", provincia)
        
            df_nuovo = pd.DataFrame(dati_app + dati_ville)
            
            nome_file = f"dataset_immobiliare_{provincia}_completo.csv"
            percorso_file = os.path.join(output_dir, nome_file)
            
            if os.path.exists(percorso_file):
                print(f" File storico trovato per {provincia}. Unione in corso...")
                df_storico = pd.read_csv(percorso_file, sep=";")
                
                df_totale = pd.concat([df_nuovo, df_storico], ignore_index=True)
                df_totale.drop_duplicates(subset=["ID_Annuncio"], keep="first", inplace=True)
            else:
                print(f" Nessun file storico per {provincia}. Creazione nuovo dataset...")
                df_totale = df_nuovo
                df_totale.drop_duplicates(subset=["ID_Annuncio"], keep="first", inplace=True)
                
            df_totale.to_csv(percorso_file, index=False, sep=";")
                
            print("\n" + "="*50)
            print(f" FULL CRAWL COMPLETATO per {provincia}!")
            print(f" Totale Immobili: {len(df_totale)}")
            print(f" File salvato: {percorso_file}")
            print("="*50)