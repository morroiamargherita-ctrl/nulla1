# userbot @penzolando

from telethon import TelegramClient
import os
import sys
import time
import asyncio
import logging
from datetime import datetime
import importlib
import config

# Setup logging per tracciare riavvii e errori (path cross-platform)
log_filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mainbot.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_filename),  # Log nella stessa cartella del script
        logging.StreamHandler()  # Anche su console
    ]
)

async def main():
    """Funzione principale con il tuo userbot Telethon"""
    print("📦 Avvio del client...")
    logging.info("Avvio del client...")

    client = TelegramClient(config.session_name, config.api_id, config.api_hash)

    try:
        print("🚀 Connessione in corso...")
        logging.info("Connessione in corso...")
        
        await client.start()  # Await per login asincrono

        # Rende disponibile il client ai plugin
        import plugins
        plugins.register(client)

        print("✅ Plugin caricati correttamente!")
        print("✅ Bot connesso!")
        logging.info("Plugin caricati e bot connesso correttamente")

        # Loop principale: mantieni connesso e cattura errori specifici Telethon
        while True:
            try:
                await client.run_until_disconnected()
            except Exception as telethon_error:
                # Gestione specifica per errori Telethon (es. disconnessione, flood wait)
                error_msg = f"Errore Telethon rilevato: {str(telethon_error)} alle {datetime.now()}. Tentativo riconnessione..."
                print(error_msg)
                logging.warning(error_msg)
                
                # Riconnetti invece di crashare immediatamente
                await client.disconnect()
                await asyncio.sleep(30)  # Attendi 30s prima di riconnettere (per rate limit)
                await client.connect()
                await client.start()  # Riconnettiti se necessario
                continue  # Continua il loop invece di uscire
            
    except Exception as e:
        # Errore critico durante setup (es. sessione invalida)
        error_msg = f"Errore critico durante setup: {str(e)} alle {datetime.now()}. Riavvio completo necessario."
        print(error_msg)
        logging.error(error_msg)
        raise  # Rilancia per attivare il riavvio esterno

if __name__ == '__main__':
    while True:
        try:
            # Esegui la funzione main
            asyncio.run(main())
        except KeyboardInterrupt:
            # Stop manuale (Ctrl+C)
            print("Stop manuale richiesto. Uscita pulita.")
            logging.info(f"Stop manuale alle {datetime.now()}")
            sys.exit(0)
        except Exception as e:
            # Cattura qualsiasi errore non gestito (crash, timeout, ecc.)
            error_msg = f"Crash generale rilevato: {str(e)} alle {datetime.now()}. Riavvio automatico in 10 secondi..."
            print(error_msg)
            logging.error(error_msg)
            time.sleep(10)  # Delay per evitare riavvii rapidi (aumenta se serve)
        
        # Riavvio pulito: sostituisce il processo corrente (libera memoria)
        print(f"Riavvio del processo alle {datetime.now()}")
        logging.info("Riavvio processo")
        os.execv(sys.executable, [sys.executable] + sys.argv)
