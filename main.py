import discord
from discord.ext import commands
import asyncio, os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

announce_channel_id = None
announce_message = ""

@bot.event
async def on_ready():
    print(f"Bot aktif sebagai {bot.user}")

# ================= AUTO DISCONNECT =================
@bot.command()
async def disconnect(ctx, waktu: str):
    if not ctx.author.voice:
        await ctx.send("❌ Kamu tidak sedang di voice channel")
        return

    allowed_minutes = [30, 60, 90, 120, 150, 180, 210, 240]

    try:
        if waktu.endswith("m"):
            minutes = int(waktu[:-1])
        elif waktu.endswith("h"):
            minutes = int(waktu[:-1]) * 60
        else:
            raise ValueError
    except:
        await ctx.send("❌ Format salah. Contoh: 30m / 2h")
        return

    if minutes not in allowed_minutes:
        await ctx.send("❌ Waktu harus kelipatan 30 menit, maksimal 4 jam")
        return

    seconds = minutes * 60
    await ctx.send(f"⏳ Kamu akan di-disconnect dalam {minutes} menit")

    await asyncio.sleep(seconds)

    if ctx.author.voice:
        await ctx.author.move_to(None)
        await ctx.send("✅ Kamu telah di-disconnect otomatis")

# ================= ANNOUNCE =================
@bot.command()
@commands.has_permissions(administrator=True)
async def setchannel(ctx, channel: discord.TextChannel):
    global announce_channel_id
    announce_channel_id = channel.id
    await ctx.send(f"✅ Channel diset ke {channel.mention}")

@bot.command()
@commands.has_permissions(administrator=True)
async def setmessage(ctx, *, pesan):
    global announce_message
    announce_message = pesan
    await ctx.send("✅ Pesan announce disimpan")

@bot.command()
@commands.has_permissions(administrator=True)
async def announce(ctx):
    if not announce_channel_id or announce_message == "":
        await ctx.send("❌ Channel atau pesan belum di set")
        return
    channel = bot.get_channel(announce_channel_id)
    await channel.send(announce_message)
    await ctx.send("📢 Pesan berhasil dikirim")

bot.run(os.environ['TOKEN'])
