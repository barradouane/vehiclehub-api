#!/usr/bin/env python3
"""
🚗 Pipeline ETL Principale - Automobile API

Ce script orchestr les étapes:
1. EXTRACT: Web scraping (scrapp_indiv_1.py)
2. TRANSFORM: Nettoyage (data_vehicule_v1.5.py)
3. VALIDATE: Réparation JSON (json_repair.py)
4. LOAD: Sauvegarde dans Output/data.json
"""

import os
import sys
import json
import time
from datetime import datetime

# Ajoute le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def print_header(title):
    """Affiche un header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def print_step(step_num, title):
    """Affiche le titre d'une étape"""
    print(f"\n[ÉTAPE {step_num}] {title}")
    print("-" * 70)

def load_config(config_path="config.json"):
    """Charge la configuration"""
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️  Fichier config non trouvé: {config_path}")
        return None

def main():
    """Exécute la pipeline complète"""
    
    start_time = datetime.now()
    
    print_header("🚗 PIPELINE ETL - AUTOMOBILE API")
    print(f"⏱️  Début: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Charge la configuration
    config = load_config()
    if not config:
        print("❌ Impossible de charger la configuration")
        return False
    
    print(f"✅ Configuration chargée")
    print(f"   - Timeout: {config['scraping_config']['timeout']}s")
    print(f"   - Délai: {config['scraping_config']['delay_between_requests']}s")
    print(f"   - Output: {config['output']['path']}")
    
    # ÉTAPE 1: EXTRACT
    print_step(1, "WEB SCRAPING (EXTRACT)")
    
    try:
        from DEV.scrapp_indiv_1 import scrapping_from_url, scrapping_multiple_urls
        
        # Scrape la première URL comme test
        if config['scraping_urls']:
            urls = [u['url'] for u in config['scraping_urls'][:1]]
            print(f"🔍 Scraping de {len(urls)} URL(s)...")
            
            try:
                data_raw = scrapping_from_url(urls[0])
                print(f"✅ {len(data_raw)} éléments extraits")
            except Exception as e:
                print(f"⚠️  Scraping échoué: {e}")
                data_raw = []
    
    except ImportError as e:
        print(f"❌ Erreur import: {e}")
        data_raw = []
    
    # ÉTAPE 2: TRANSFORM
    print_step(2, "TRANSFORMATION (TRANSFORM)")
    
    try:
        from DEV.data_vehicule_v1 import transform_data
        
        if data_raw:
            print(f"🔄 Transformation de {len(data_raw)} éléments...")
            data_transformed = transform_data(data_raw)
            print(f"✅ Données transformées")
        else:
            print("⚠️  Pas de données à transformer")
            data_transformed = []
    
    except ImportError:
        print("⚠️  Module transformation non disponible")
        data_transformed = data_raw
    except Exception as e:
        print(f"⚠️  Erreur transformation: {e}")
        data_transformed = data_raw
    
    # ÉTAPE 3: VALIDATE
    print_step(3, "VALIDATION JSON (VALIDATE)")
    
    try:
        from DEV.json_repair import validate_json
        
        if data_transformed:
            print(f"🧹 Validation de {len(data_transformed)} éléments...")
            data_validated = validate_json(data_transformed)
            print(f"✅ Données validées")
        else:
            data_validated = data_transformed
    
    except ImportError:
        print("⚠️  Module validation non disponible")
        data_validated = data_transformed
    except Exception as e:
        print(f"⚠️  Erreur validation: {e}")
        data_validated = data_transformed
    
    # ÉTAPE 4: LOAD
    print_step(4, "SAUVEGARDE (LOAD)")
    
    output_dir = os.path.join(os.path.dirname(__file__), config['output']['path'].split('/')[0])
    output_path = os.path.join(os.path.dirname(__file__), config['output']['path'])
    
    # Crée le répertoire si nécessaire
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data_validated, f, indent=2, ensure_ascii=False)
        
        file_size = os.path.getsize(output_path) / 1024
        print(f"💾 Données sauvegardées: {output_path}")
        print(f"   - Éléments: {len(data_validated)}")
        print(f"   - Taille: {file_size:.2f} KB")
        
    except Exception as e:
        print(f"❌ Erreur sauvegarde: {e}")
        return False
    
    # Résumé
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print_header("✅ PIPELINE TERMINÉE AVEC SUCCÈS")
    print(f"⏱️  Durée: {duration:.2f} secondes")
    print(f"✨ Les données sont prêtes pour l'API!")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrompue par l'utilisateur")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erreur fatale: {e}")
        sys.exit(1)
