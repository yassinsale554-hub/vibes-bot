
import discord
from discord.ext import commands
import os, io, random
from PIL import Image, ImageDraw, ImageFont
import aiohttp

TOKEN = os.getenv("TOKEN")
WELCOME_ID = 1581472438284193852
LEAVE_ID = 1581472477211660428
RULES_ID = 1580293992224915475
LEVEL_ID = 1580293992224915470

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None, case_insensitive=True)

levels = {}

def get_font(size, bold=False):
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)
    except:
        return ImageFont.load_default()

async def get_avatar(member):
    async with aiohttp.ClientSession() as s:
        async with s.get(str(member.display_avatar.url)) as r:
            data = await r.read()
    return Image.open(io.BytesIO(data)).convert("RGBA")

async def send_welcome(member):
    ch = bot.get_channel(WELCOME_ID)
    if not ch:
        return
    count = member.guild.member_count
    W, H = 900, 320
    base = Image.new("RGB", (W, H), (12, 12, 14))
    draw = ImageDraw.Draw(base)
    for i in range(30):
        x = random.randint(0, W)
        y = random.randint(0, H)
        draw.ellipse([x, y, x+4, y+4], fill=(120, 120, 130))
    try:
        av = await get_avatar(member)
        av = av.resize((170, 170))
        mask = Image.new("L", (170, 170), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([0, 0, 170, 170], fill=255)
        base.paste(av, (50, 70), mask)
        draw.ellipse([50, 70, 220, 240], outline=(200, 200, 200), width=4)
    except:
        pass
    name = member.display_name[:18]
    draw.text((270, 70), name, font=get_font(48, True), fill=(255, 255, 255))
    draw.text((270, 135), "VILLA SPARK", font=get_font(30, True), fill=(200, 200, 210))
    draw.text((270, 175), "فيلا سبارك", font=get_font(28), fill=(180, 180, 180))
    draw.text((270, 215), f"#{count}  |  PREMIUM HANGOUT & WELLNESS", font=get_font(22), fill=(160, 160, 160))
    buf = io.BytesIO()
    base.save(buf, format="PNG")
    buf.seek(0)
    file = discord.File(buf, filename="welcome.png")
    msg = f"نورت السرفر يحب {member.mention} ياريت تقرا القوانين <#{RULES_ID}>\nانت العضو رقم {count}\nسيرفر {member.guild.name} يرحب بك"
    await ch.send(msg, file=file)

async def send_leave(member):
    ch = bot.get_channel(LEAVE_ID)
    if not ch:
        return
    count = member.guild.member_count
    W, H = 900, 320
    base = Image.new("RGB", (W, H), (12, 12, 14))
    draw = ImageDraw.Draw(base)
    try:
        av = await get_avatar(member)
        av = av.resize((170, 170))
        mask = Image.new("L", (170, 170), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([0, 0, 170, 170], fill=255)
        base.paste(av, (50, 70), mask)
        draw.ellipse([50, 70, 220, 240], outline=(150, 150, 150), width=4)
    except:
        pass
    name = member.display_name[:18]
    draw.text((270, 70), name, font=get_font(48, True), fill=(255, 255, 255))
    draw.text((270, 135), "خرج من السيرفر", font=get_font(30, True), fill=(255, 100, 100))
    draw.text((270, 175), f"بقينا {count} عضو", font=get_font(28), fill=(180, 180, 180))
    draw.text((270, 215), "VILLA SPARK - فيلا سبارك", font=get_font(22), fill=(160, 160, 160))
    buf = io.BytesIO()
    base.save(buf, format="PNG")
    buf.seek(0)
    file = discord.File(buf, filename="leave.png")
    await ch.send(f"خرج {member} من السيرفر 👋", file=file)

@bot.event
async def on_ready():
    print(f"اشتغل ✅ {bot.user}")
    await bot.change_presence(activity=discord.Game(name="VILLA SPARK | !VIBES"))

@bot.event
async def on_member_join(member):
    await send_welcome(member)

@bot.event
async def on_member_remove(member):
    await send_leave(member)

@bot.event
async def on_message(msg):
    if msg.author.bot:
        return
    if msg.channel.id == LEVEL_ID:
        uid = msg.author.id
        xp, lvl = levels.get(uid, (0, 1))
        xp += 10
        need = lvl * 100
        if xp >= need:
            lvl += 1
            xp = 0
            await msg.channel.send(f"مبروك {msg.author.mention} وصلت لفل {lvl} 🔥")
        levels[uid] = (xp, lvl)
    await bot.process_commands(msg)

@bot.command(name="vibes")
async def vibes_cmd(ctx):
    await ctx.send(f"VIBES شغال ✅ {round(bot.latency*1000)}ms 🔥")

@bot.command(name="help")
async def help_cmd(ctx):
    embed = discord.Embed(title="🔥 VIBES - اوامر البوت", color=0xFFD700)
    embed.add_field(name="!VIBES", value="تشوف البوت شغال ولا لا", inline=False)
    embed.add_field(name="!ليفلي", value="تشوف لفلك وصورتك", inline=False)
    embed.add_field(name="!توب", value="توب 10 لفلات", inline=False)
    embed.add_field(name="!help", value="قايمة الاوامر دي", inline=False)
    embed.set_footer(text="VILLA SPARK - فيلا سبارك")
    await ctx.send(embed=embed)

@bot.command()
async def ليفلي(ctx):
    xp, lvl = levels.get(ctx.author.id, (0, 1))
    need = lvl * 100
    W, H = 800, 220
    base = Image.new("RGB", (W, H), (12, 12, 14))
    draw = ImageDraw.Draw(base)
    try:
        av = await get_avatar(ctx.author)
        av = av.resize((130, 130))
        mask = Image.new("L", (130, 130), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([0, 0, 130, 130], fill=255)
        base.paste(av, (40, 45), mask)
    except:
        pass
    draw.text((210, 40), ctx.author.display_name, font=get_font(38, True), fill=(255, 255, 255))
    draw.text((210, 90), f"LVL {lvl}  |  {xp}/{need} XP  |  VILLA SPARK", font=get_font(28), fill=(200, 200, 200))
    draw.rounded_rectangle([210, 140, 700, 165], radius=10, fill=(50, 50, 50))
    prog = int((xp / need) * 490) if need else 0
    if prog > 0:
        draw.rounded_rectangle([210, 140, 210+prog, 165], radius=10, fill=(255, 200, 0))
    buf = io.BytesIO()
    base.save(buf, format="PNG")
    buf.seek(0)
    await ctx.send(file=discord.File(buf, filename="rank.png"))

@bot.command()
async def توب(ctx):
    top = sorted(levels.items(), key=lambda x: x[1][1], reverse=True)[:10]
    txt = "🏆 **توب اللفلات - VILLA SPARK:**\n"
    for i, (uid, (xp, lvl)) in enumerate(top, 1):
        m = ctx.guild.get_member(uid)
        name = m.display_name if m else f"User {uid}"
        txt += f"{i}. {name} - لفل {lvl}\n"
    if not top:
        txt = "لسه محدش خد XP"
    await ctx.send(txt)

bot.run(TOKEN)
