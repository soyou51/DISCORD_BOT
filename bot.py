import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

TOKEN = 'MTU3NjkxMzQ3MDI0OTc3MTAzOQ.GygagH.1deC9vgjUDtStyVcTqDLFQJxccVXtWdId9zxQs'
NOTICE_CHANNEL_ID = 1576929868745285652
ROLE_ID_ILL = 1573572512191619152
ROLE_ID_VOC = 1573573064233324556
ROLE_ID_PAP = 1573573869204406292
ROLE_ID_YOU = 1573574088255995995
ROLE_ID_ALR = 1573574370843172894
ROLE_ID_SON = 1573574481547501678
TARGET_EMOJI_ILL = '🎨'
TARGET_EMOJI_VOC = '🎤'
TARGET_EMOJI_PAP = '✍️'
TARGET_EMOJI_YOU = '🔃'
TARGET_EMOJI_ALR = '💫'
TARGET_EMOJI_SON = '🎵'

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.reactions = True

bot = commands.Bot(command_prefix='!', intents=intents)

target_message_id = None

@bot.event
async def on_ready():
    print(f'봇 준비 완료: {bot.user.name}')

@bot.command()
async def MAIN(ctx):
    global target_message_id

    channel = bot.get_channel(NOTICE_CHANNEL_ID)
    if not channel:
        await ctx.send("공지 채널을 찾을 수 없습니다. 채널 ID를 확인해 주세요.")
        return

    embed = discord.Embed(
        title="역할",
        description=f"이모티콘 클릭시 역할이 자동으로 부여됩니다.\n일러스트레이터 : {TARGET_EMOJI_ILL} / 보컬 & 더빙 : {TARGET_EMOJI_VOC} / 대본 제작자 : {TARGET_EMOJI_PAP} / 홍보 책임자 : {TARGET_EMOJI_YOU} / 편집자 : {TARGET_EMOJI_ALR} / 작곡가 : {TARGET_EMOJI_SON}\n",
        color=0x00ff00
    )

    msg = await channel.send(embed=embed)
    await msg.add_reaction(TARGET_EMOJI_ILL)
    await msg.add_reaction(TARGET_EMOJI_VOC)
    await msg.add_reaction(TARGET_EMOJI_PAP)
    await msg.add_reaction(TARGET_EMOJI_YOU)
    await msg.add_reaction(TARGET_EMOJI_ALR)
    await msg.add_reaction(TARGET_EMOJI_SON)

    target_message_id = msg.id
    await ctx.send(f"<#{NOTICE_CHANNEL_ID}>")

@bot.event
async def on_raw_reaction_add(payload):
    if payload.user_id == bot.user.id:
        return

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_ILL:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_ILL)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_VOC:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_VOC)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_PAP:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_PAP)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_YOU:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_YOU)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_ALR:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_ALR)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")

    if payload.message_id == target_message_id and str(payload.emoji) == TARGET_EMOJI_SON:
        guild = bot.get_guild(payload.guild_id)
        role = guild.get_role(ROLE_ID_SON)
        member = guild.get_member(payload.user_id)

        if role and member:
            await member.add_roles(role)
            print(f"{member.display_name}님에게 '{role.name}' 역할을 부여했습니다.")



bot.run(TOKEN)