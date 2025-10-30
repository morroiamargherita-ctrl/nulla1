#
#   userbot @penzolando
#
def register(client):
    from telethon import events
    from datetime import datetime
    import asyncio
    import time
    from datetime import datetime
    from telethon.tl.functions.messages import GetFullChatRequest
    from telethon.tl.functions.channels import GetFullChannelRequest
    from telethon.tl.types import Channel, Chat
    from telethon.tl.functions.contacts import BlockRequest, UnblockRequest
    import asyncio
    import random
    from telethon.sync import TelegramClient

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: UPtime del userbot  -----------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    start_time = time.time()
    @client.on(events.NewMessage(pattern=r'\.uptime'))
    async def uptime_command(event):
        current_time = time.time()
        uptime_seconds = current_time - start_time
        
        # Converti i secondi in giorni, ore, minuti e secondi
        days = int(uptime_seconds // 86400)
        hours = int((uptime_seconds % 86400) // 3600)
        minutes = int((uptime_seconds % 3600) // 60)
        seconds = int(uptime_seconds % 60)
        
        # Formatta il messaggio di uptime
        uptime_text = "⏰ **Uptime del Bot:**\n\n"
        
        if days > 0:
            uptime_text += f"📅 {days} giorni, "
        if hours > 0:
            uptime_text += f"🕐 {hours} ore, "
        if minutes > 0:
            uptime_text += f"⏱️ {minutes} minuti, "
        
        uptime_text += f"⏳ {seconds} secondi"
        
        # Data e ora di avvio
        start_datetime = datetime.fromtimestamp(start_time)
        uptime_text += f"\n\n🚀 **Avviato il:** `{start_datetime.strftime('%d/%m/%Y alle %H:%M:%S')}`"
        
        await event.reply(uptime_text, parse_mode="markdown")

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: Risposta Automatica Cliente -----------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    replied_users = set()
    
    @client.on(events.NewMessage(incoming=True))
    async def auto_reply_default(event):
        # Ignora se il messaggio non è in una chat privata
        if not event.is_private:
            return

        sender = await event.get_sender()
        me = await client.get_me()

        # Non rispondere a te stesso
        if sender.id == me.id:
            return

        # Se ho già risposto a questo utente, non fare nulla
        if sender.id in replied_users:
            return

        # Aggiungi utente alla lista per evitare risposte future
        replied_users.add(sender.id)
        delay = random.randint(5, 15)
        await asyncio.sleep(delay)
        default_message = (
            " Hey ciao come stai ?  Piacere margherita 19 da napoli, cosa vorresti fare ?"
        )
        await event.reply(default_message, parse_mode="html")
 
    @client.on(events.NewMessage(pattern=r'\.menu'))
    async def menu_handler(event):
        menu_text = (
            "🧠 <b>UserBot Help Menu</b>\n"
            "─────────────────────────────\n"
            "📌 <b>Info & Sistema</b>\n"
            "• `.status` → Stato del bot + ping\n"
            "• `.creator` → Mostra il creatore del bot\n"
            "• `.test` → Controlla se il bot è attivo\n"
            "• `.uptime` → Controlla da quanto tempo è attivo il bot\n"
            "\n"
            "👤 <b>Utenti</b>\n"
            "• `.id [@user | reply]` → Ottieni info utente\n"
            "• `.block [@user | reply]` → Blocca utente\n"
            "• `.unblock [@user | reply]` → Sblocca utente\n"
            "\n"
            "💤 <b>AFK</b>\n"
            "• `.afk [motivo]` → Attiva modalità AFK\n"
            "(Rispondi automatico alle menzioni)\n"
            "\n"
            "👥 <b>Gruppi / Canali</b>\n"
            "• `.ginfo` → Info del gruppo/canale attuale\n"
            "📣 <b>GMEX (Broadcast)</b>\n"
            "• `.addgroup ID` → Aggiungi gruppo a GMEX\n"
            "• `.delgroup ID` → Rimuovi gruppo da GMEX\n"
            "• `.grouplist` → Lista gruppi GMEX\n"
            "\n"
            "📣 <b>GMEX (Broadcast)</b>\n"
            "• `.gmex messaggio` → Invia messaggio a tutti i gruppi\n"
            "• `.gmexloop X | messaggio` → Loop ogni X minuti\n"
            "• `.stopgmex` → Ferma il loop GMEX\n"
            "\n"
        )

        await event.reply(menu_text, parse_mode="html")

    @client.on(events.NewMessage(pattern=r'\.test'))
    async def handler(event):
        await event.reply("✅ Userbot attivo!")

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: creatore ------------------------------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    @client.on(events.NewMessage(pattern=r'\.creator'))
    async def creator_handler(event):
        await event.reply("👨‍💻 Creatore dell'UserBot: @Penzolando")
    
    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: status del bot ------------------------------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    @client.on(events.NewMessage(pattern=r'\.status'))
    async def status_handler(event):
        from datetime import datetime
        start = time.time()
        status_text = "✅ L'UserBot è attivo e funzionante!"
        response = await event.reply("📡 Calcolo ping...")
        end = time.time()
        ping_ms = int((end - start) * 1000)
        status_text += f"\n🏓 Ping: `{ping_ms} ms`"
        await response.edit(status_text)

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: ID UTENTE E PERSONALE -----------------------------------------------------
    #--------------------------------------------------------------------------------------------------------

    @client.on(events.NewMessage(pattern=r'\.id(?: (.+))?'))
    async def id_handler(event):
        input_arg = event.pattern_match.group(1)
        target = None

        try:
            if input_arg:
                target = await client.get_entity(input_arg)
            elif event.reply_to_msg_id:
                reply_msg = await event.get_reply_message()
                target = await reply_msg.get_sender()
            else:
                target = await event.get_sender()
            
            # Costruzione info
            full_name = f"{target.first_name or ''} {target.last_name or ''}".strip()
            username = f"@{target.username}" if target.username else "—"
            is_bot = "✅ Sì" if getattr(target, 'bot', False) else "❌ No"
            is_verified = "✅ Sì" if getattr(target, 'verified', False) else "❌ No"
            is_premium = "💎 Sì" if getattr(target, 'premium', False) else "❌ No"
            dc_id = client.session.dc_id
            status_dc = f"📡 <b>Data Center (sessione):</b> DC{dc_id}"

            text = (
                f"🧾 <b>Informazioni utente</b>\n"
                f"🆔 <b>ID:</b> <code>{target.id}</code>\n"
                f"👤 <b>Nome:</b> {full_name or '—'}\n"
                f"🔤 <b>Username:</b> {username}\n"
                f"🤖 <b>Bot:</b> {is_bot}\n"
                f"✅ <b>Verificato:</b> {is_verified}\n"
                f"💎 <b>Premium:</b> {is_premium}\n"
                f"{status_dc}"
            )

            await event.reply(text, parse_mode='html')

        except Exception as e:
            await event.reply(f"❌ Errore nel recupero dell'utente.\n{e}")

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: AFK ------------------------------------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    afk_status = {"active": False, "reason": ""}
    @client.on(events.NewMessage(pattern=r'\.afk(?: (.*))?'))
    async def afk_handler(event):
        afk_status["active"] = True
        afk_status["reason"] = event.pattern_match.group(1) or "AFK"
        afk_status["since"] = datetime.now()
        await event.reply(f"🏖️ Modalità AFK attivata: {afk_status['reason']}")

    @client.on(events.NewMessage(incoming=True))
    async def mention_handler(event):
        if not afk_status["active"]:
            return
        
        sender = await event.get_sender()
        me = await client.get_me()

        if event.is_private and sender.id != me.id:
            delta = datetime.now() - afk_status["since"]
            mins = int(delta.total_seconds() // 60)
            await event.reply(f"⛱️ Sono AFK ({afk_status['reason']}) sono scomparso da {mins} minuti.")
        elif event.mentioned and sender.id != me.id:
            delta = datetime.now() - afk_status["since"]
            mins = int(delta.total_seconds() // 60)
            await event.reply(f"⛱️ @{me.username} è AFK ({afk_status['reason']}) da {mins} minuti.")

    @client.on(events.NewMessage(outgoing=True))
    async def back_handler(event):
        if afk_status["active"]:
            if event.raw_text.startswith("."):
                return  # Ignora tutti i comandi
            afk_status["active"] = False
            afk_status["reason"] = ""
            afk_status["since"] = None
            await event.reply("✅ Modalità AFK disattivata.")
    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: Info gruppo/canale  -------------------------------------------------------
    #--------------------------------------------------------------------------------------------------------

    @client.on(events.NewMessage(pattern=r'\.ginfo'))
    async def group_info_handler(event):
        try:
            chat = await event.get_chat()
            chat_id = chat.id
            title = chat.title or "—"
            username = f"@{chat.username}" if getattr(chat, 'username', None) else "—"
            is_admin = "✅ Sì" if getattr(chat, "admin_rights", None) else "❌ No"
            is_verified = "✅ Sì" if getattr(chat, "verified", False) else "❌ No"
            # Determina il tipo e ottiene info estese
            if isinstance(chat, Channel):
                tipo = "📣 Canale" if chat.broadcast else "👥 Supergruppo"
                full = await client(GetFullChannelRequest(chat))
                count = full.full_chat.participants_count
            elif isinstance(chat, Chat):
                tipo = "👥 Gruppo"
                full = await client(GetFullChatRequest(chat_id))
                count = full.full_chat.participants_count
            else:
                await event.reply("❌ Questo comando funziona solo nei gruppi o canali.")
                return
            text = (
                f"ℹ️ <b>Informazioni gruppo/canale</b>\n"
                f"🧵 <b>Titolo:</b> {title}\n"
                f"🆔 <b>ID:</b> <code>{chat_id}</code>\n"
                f"🔗 <b>Username:</b> {username}\n"
                f"📍 <b>Tipo:</b> {tipo} ({count} membri)\n"
                f"👑 <b>Sei admin:</b> {is_admin}\n"
                f"✅ <b>Verificato:</b> {is_verified}\n"
            )
            await event.reply(text, parse_mode='html')
        except Exception as e:
            await event.reply(f"❌ Errore durante il recupero delle info:\n<code>{e}</code>", parse_mode='html')


    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: Blocca e Sblocca Utente ---------------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    @client.on(events.NewMessage(pattern=r'\.block(?: (.+))?'))
    async def block_user(event):
        target = event.pattern_match.group(1)
        user = None

        try:
            if target:
                user = await client.get_entity(target)
            elif event.reply_to_msg_id:
                msg = await event.get_reply_message()
                user = await msg.get_sender()
            else:
                await event.reply("❗ Specifica un utente o rispondi a un messaggio.")
                return

            await client(BlockRequest(user.id))
            await event.reply(f"🚫 Utente <code>{user.id}</code> bloccato con successo.", parse_mode="html")

        except Exception as e:
            await event.reply(f"❌ Errore nel blocco:\n<code>{e}</code>", parse_mode="html")

    @client.on(events.NewMessage(pattern=r'\.unblock(?: (.+))?'))
    async def unblock_user(event):
        target = event.pattern_match.group(1)
        user = None

        try:
            if target:
                user = await client.get_entity(target)
            elif event.reply_to_msg_id:
                msg = await event.get_reply_message()
                user = await msg.get_sender()
            else:
                await event.reply("❗ Specifica un utente o rispondi a un messaggio.")
                return

            await client(UnblockRequest(user.id))
            await event.reply(f"✅ Utente <code>{user.id}</code> sbloccato con successo.", parse_mode="html")

        except Exception as e:
            await event.reply(f"❌ Errore nello sblocco:\n<code>{e}</code>", parse_mode="html")

    #--------------------------------------------------------------------------------------------------------
    #-------------------MODALITà: GMEX   --------------------------------------------------------------------
    #--------------------------------------------------------------------------------------------------------
    @client.on(events.NewMessage(pattern=r"\.del (\d+)"))
    async def delete_messages(event):
        try:
            count = int(event.pattern_match.group(1))
            if count <= 0:
                return

            # Ottiene i messaggi da cancellare, incluso il comando stesso
            messages = []
            async for msg in client.iter_messages(event.chat_id, limit=count + 1):
                messages.append(msg.id)

            await client.delete_messages(event.chat_id, messages)
        except:
            # Se c'è un errore, il messaggio non viene mostrato (silenzioso)
            pass
    import json
    import os

    GMEX_FILE = "gmex_groups.json"
    OWNER_ID = 7169933083  # Sostituisci con il tuo ID Telegram

    # Funzione per caricare i gruppi
    def load_gmex_groups():
        if not os.path.exists(GMEX_FILE):
            return []
        with open(GMEX_FILE, 'r') as f:
            return json.load(f)

    # Funzione per salvare i gruppi
    def save_gmex_groups(groups):
        with open(GMEX_FILE, 'w') as f:
            json.dump(groups, f)

    @client.on(events.NewMessage(pattern=r"\.addgroup (\-?\d+)"))
    async def add_group(event):

        chat_id = int(event.pattern_match.group(1))
        groups = load_gmex_groups()

        if chat_id in groups:
            return await event.reply("⚠️ Questo gruppo è già presente.")

        groups.append(chat_id)
        save_gmex_groups(groups)
        await event.reply(f"✅ Gruppo <code>{chat_id}</code> aggiunto con successo!", parse_mode="html")


    @client.on(events.NewMessage(pattern=r"\.delgroup (\-?\d+)"))
    async def del_group(event):

        chat_id = int(event.pattern_match.group(1))
        groups = load_gmex_groups()

        if chat_id not in groups:
            return await event.reply("⚠️ Questo gruppo non è presente.")

        groups.remove(chat_id)
        save_gmex_groups(groups)
        await event.reply(f"🗑️ Gruppo <code>{chat_id}</code> rimosso con successo!", parse_mode="html")

    @client.on(events.NewMessage(pattern=r"\.grouplist"))
    async def list_groups(event):
        try:
            groups = load_gmex_groups()
            
            if not groups:
                await event.reply("📭 **Nessun gruppo registrato**\n\n💡 Usa `.addgroup <ID>` per aggiungere gruppi", parse_mode="markdown")
                return
            
            # Header del messaggio
            group_list = "📋 **GRUPPI GMEX REGISTRATI**\n"
            group_list += "=" * 30 + "\n\n"
            
            total_groups = len(groups)
            
            for i, gid in enumerate(groups, 1):
                try:
                    # Prova a ottenere info sul gruppo
                    try:
                        chat = await client.get_entity(int(gid))
                        chat_title = getattr(chat, 'title', 'Sconosciuto')
                        chat_type = "📢 Canale" if getattr(chat, 'broadcast', False) else "👥 Gruppo"
                        
                        group_list += f"**{i}.** {chat_type}\n"
                        group_list += f"  📝 **Nome:** `{chat_title}`\n"
                        group_list += f"  🆔 **ID:** `{gid}`\n\n"
                        
                    except Exception:
                        # Se non riesce a ottenere info, mostra solo l'ID
                        group_list += f"**{i}.**❓**Gruppo/Canale**\n"
                        group_list += f"  🆔 **ID:** `{gid}`\n"
                        
                except Exception as e:
                    group_list += f"**{i}.** ❌ **Errore gruppo**\n"
                    group_list += f"   🆔 **ID:** `{gid}`\n\n"
            
            # Footer
            group_list += "=" * 30 + "\n"
            group_list += f"📊 **Totale:** {total_groups} gruppi\n"
            group_list += f"🤖 **Comandi:** `.addgroup <ID>` | `.delgroup <ID>`"
            
            await event.reply(group_list, parse_mode="markdown")
            
        except FileNotFoundError:
            await event.reply("❌ **Errore:** File gruppi non trovato!\n\n💡 Usa `.addgroup <ID>` per iniziare", parse_mode="markdown")
        except json.JSONDecodeError:
            await event.reply("❌ **Errore:** File gruppi corrotto!\n\n🔧 Contatta l'amministratore", parse_mode="markdown")
        except Exception as e:
            await event.reply(f"❌ **Errore imprevisto:**\n``````", parse_mode="markdown")

    @client.on(events.NewMessage(pattern=r"\.gmex (.+)"))
    async def gmex_handler(event):
        message = event.pattern_match.group(1)
        groups = load_gmex_groups()

        if not groups:
            return await event.reply("📭 Nessun gruppo a cui inviare il messaggio.")

        sent = 0
        for gid in groups:
            try:
                await client.send_message(gid, message)
                sent += 1
            except Exception as e:
                print(f"[Errore GMEX] {gid} → {e}")

        await event.reply(f"✅ Messaggio inviato a {sent} gruppo(i).")

    @client.on(events.NewMessage(pattern=r"\.gmexloop\s+(.+)"))
    async def gmex_loop_handler(event):
        global gmex_loop_active

        message = event.pattern_match.group(1)
        groups = load_gmex_groups()

        if not groups:
            return await event.reply("📭 Nessun gruppo a cui inviare il messaggio.")

        gmex_loop_active = True
        await event.reply("🔁 Loop GMEX avviato: 1 messaggio per gruppo ogni 5–15 secondi. L'intero ciclo si ripete ogni 15–20 minuti.")

        while gmex_loop_active:
            sent = 0
            for gid in groups:
                try:
                    await client.send_message(gid, message)
                    sent += 1
                except Exception as e:
                    print(f"[Errore GMEX LOOP] {gid} → {e}")
                delay = random.randint(15, 20)
                print(f"[GMEX LOOP] Messaggio inviato a {gid}. Aspetto {delay}s...")
                await asyncio.sleep(delay)

            interval_minutes = random.randint(15, 20)
            print(f"[GMEX LOOP] Inviati a {sent} gruppi. Prossimo giro tra {interval_minutes} minuti.")
            await asyncio.sleep(interval_minutes * 60)

        await event.reply("🛑 Loop GMEX interrotto.")


    @client.on(events.NewMessage(pattern=r"\.stopgmex"))
    async def stop_gmex_loop(event):
        global gmex_loop_active

        if event.sender_id != OWNER_ID:
            return await event.reply("❌ Non hai il permesso di usare questo comando.")

        if not gmex_loop_active:
            return await event.reply("⚠️ Nessun loop GMEX attivo.")

        gmex_loop_active = False
        await event.reply("🛑 Interruzione del loop GMEX in corso...")

