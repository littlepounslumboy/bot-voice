import os
import discord
from dotenv import load_dotenv

# ================= INIT =================
load_dotenv()
TOKEN = os.getenv("USER_TOKEN")

GUILD_ID =   #เลขกิวดิสของเรา
CATEGORY_ID =    # หมวดหมู่ที่เราจะสร้างห้องเสียงในนั้น
TEMPLATE_CHANNEL_ID =    # ใส่เลขของช่องเสียง ที่เราจะให้ก็อบสิทธ์มาเหมือนก้นหมด

# ================= VOICE CHANNELS =================
VOICE_CHANNELS = [f"◌﹒🎮 ﹒ 游戏{i}﹒" for i in range(1, 11)]  # ตัวเลข11 คือจํานวนที่จะสร้าง

# ================= INTENTS =================
intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True
intents.messages = True

client = discord.Client(self_bot=True, intents=intents)

# ================= EVENT =================
@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user} (id={client.user.id})")

    guild = client.get_guild(GUILD_ID)
    if not guild:
        print("❌ ไม่พบ guild")
        await client.close()
        return

    category = discord.utils.get(guild.categories, id=CATEGORY_ID)
    if not category:
        print("❌ ไม่พบ category")
        await client.close()
        return

    template_channel = guild.get_channel(TEMPLATE_CHANNEL_ID)
    if not template_channel:
        print("❌ ไม่พบห้องต้นแบบ")
        await client.close()
        return

    template_bitrate = getattr(template_channel, "bitrate", None)
    template_user_limit = getattr(template_channel, "user_limit", None)

    # ================= Overwrites เปิดทุกคน =================
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(connect=True, view_channel=True)
    }

    created = 0
    for name in VOICE_CHANNELS:
        existing = discord.utils.get(guild.voice_channels, name=name)
        if existing:
            print(f"ข้าม: {name} (มีอยู่แล้ว)")
            continue

        kwargs = {
            "name": name,
            "category": category,
            "overwrites": overwrites
        }
        if template_bitrate:
            kwargs["bitrate"] = template_bitrate
        if template_user_limit is not None:
            kwargs["user_limit"] = template_user_limit

        try:
            new_ch = await guild.create_voice_channel(**kwargs)
            print(f"สร้างห้องเสียง: {new_ch.name} (id={new_ch.id})")
            created += 1
        except Exception as e:
            print(f"❌ ล้มเหลวสร้าง {name}: {e}")

    print(f"เสร็จแล้ว — สร้าง {created} ห้อง (จาก {len(VOICE_CHANNELS)})")
    await client.close()

# ================= RUN =================
client.run(TOKEN, bot=False)
