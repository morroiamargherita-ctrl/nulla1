from telethon.sync import TelegramClient
from telethon.tl.functions.messages import GetDialogsRequest
from telethon.tl.types import InputPeerEmpty, Channel, Chat 

# INSERISCI QUI LE TUE CREDENZIALI API
api_id = 29654855  # <-- Sostituisci con il tuo API ID
api_hash = 'bcd65de5f0ee0f4754438ee4b645b50b'  # <-- Sostituisci con il tuo API HASH
phone_number = '+393508659331'  # <-- Inserisci il tuo numero di telefono

client = TelegramClient('session_name', api_id, api_hash)

async def main():
    await client.start(phone=phone_number)

    # Richiesta dei dialoghi (chat, gruppi, canali, ecc.)
    dialogs = await client(GetDialogsRequest(
        offset_date=None,
        offset_id=0,
        offset_peer=InputPeerEmpty(),
        limit=2000,
        hash=0
    ))

    print("Gruppi trovati:")
    for chat in dialogs.chats:
        if isinstance(chat, (Channel, Chat)):
            if getattr(chat, 'megagroup', False) or isinstance(chat, Chat):
                print(f"Nome: {chat.title} | ID: {chat.id}")

with client:
    client.loop.run_until_complete(main())
