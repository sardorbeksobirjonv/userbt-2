import os
from telethon import TelegramClient, events
from datetime import datetime, timedelta

# ENV dan o‘qiymiz (SERVER UCHUN TO‘G‘RI)
api_id = int(os.environ.get("API_ID"))
api_hash = os.environ.get("API_HASH")

client = TelegramClient("userbot", api_id, api_hash)

# Sozlamalar
INACTIVE_MINUTES = 15
MESSAGE_LIMIT = 1

user_state = {}

AUTO_REPLY_TEXT = (
    "Assalomu alaykum 😊\n\n"
    "Xabaringiz uchun katta rahmat 💬\n"
    "Hozir biroz bandman, bo‘shaganimda albatta javob beraman.\n\n"
    "Agar savolingiz bo‘lsa, yozib qoldirishingiz mumkin ✍️\n"
    "Hozircha siz bilan avtomatik yordamchi muloqot qilmoqda 🤖\n\n"
    "Yaxshi kun tilayman 🌿"
)

FOLLOW_UP_TEXT = (
    "Xabaringizni ko‘rib turibman 😊\n"
    "Hozircha javob bera olmayapman.\n"
    "Iltimos, biroz sabr qiling 🙏"
)

@client.on(events.NewMessage(incoming=True))
async def incoming_handler(event):
    if not event.is_private:
        return

    user_id = event.sender_id
    now = datetime.now()

    state = user_state.setdefault(user_id, {
        "last_manual_reply": None,
        "last_auto_reply": None,
        "pending_count": 0
    })

    if state["last_manual_reply"]:
        if now - state["last_manual_reply"] < timedelta(minutes=INACTIVE_MINUTES):
            return

    if state["last_auto_reply"] is None:
        await event.reply(AUTO_REPLY_TEXT)
        state["last_auto_reply"] = now
        state["pending_count"] = 0
        return

    state["pending_count"] += 1

    if state["pending_count"] >= MESSAGE_LIMIT:
        await event.reply(FOLLOW_UP_TEXT)
        state["last_auto_reply"] = now
        state["pending_count"] = 0


@client.on(events.NewMessage(outgoing=True))
async def outgoing_handler(event):
    if not event.is_private:
        return

    user_state[event.chat_id] = {
        "last_manual_reply": datetime.now(),
        "last_auto_reply": None,
        "pending_count": 0
    }


client.start()
print("🤖 Userbot serverda muvaffaqiyatli ishga tushdi")
client.run_until_disconnected()