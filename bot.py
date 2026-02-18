import discord

from discord import app_commands

from discord.ext import commands

import math



# 1. ბოტის კლასის გამართვა

class MyBot(commands.Bot):

    def __init__(self):

        intents = discord.Intents.default()

        intents.message_content = True

        intents.members = True

        super().__init__(command_prefix="!", intents=intents)



    async def setup_hook(self):

        # სლეშ (/) ბრძანებების სინქრონიზაცია

        await self.tree.sync()

    

    async def on_ready(self):

        print(f'✅ GO SHOP ბოტი ჩაირთო: {self.user}')

        # სტატუსი, რომელიც მარჯვნივ გამოჩნდება

        await self.change_presence(activity=discord.Game(name="/calc | GO SHOP"))



bot = MyBot()



# 2. კალკულატორის ბრძანება

@bot.tree.command(name="calc", description="Calculate Robux price & Gamepass set / გამოიანგარიშე ფასი")

@app_commands.describe(amount="How many Robux do you want to receive? / რამდენი რობუქსის მიღება გსურთ?")

async def calc(interaction: discord.Interaction, amount: int):

    # --- ფასების კონფიგურაცია ---

    if amount < 500:

        rate_per_clean = 0.0140  # მცირე რაოდენობა (~3.8 თეთრი)

    elif amount < 1500:

        rate_per_clean = 0.0125  # საშუალო რაოდენობა (~3.4 თეთრი)

    else:

        rate_per_clean = 0.0115  # დიდი რაოდენობა (~3.1 თეთრი)



    # --- გამოთვლები ---

    # 30%-იანი ტაქსის გათვალისწინება

    gamepass_price = math.ceil(amount / 0.7)

    

    # გადასახდელი თანხა (USD და GEL)

    usd_price = amount * rate_per_clean

    gel_rate = 2.70  # აქ ჩაწერე მიმდინარე ლარის კურსი

    gel_price = usd_price * gel_rate



    # --- ემბედის აწყობა ---

    embed = discord.Embed(

        title="💰 GO SHOP | Robux Calculator",

        description="გამოიყენეთ ეს კალკულატორი ფასების დასაზუსტებლად.\nUse this calculator to check prices and Gamepass settings.",

        color=discord.Color.green()

    )

    

    # 🇬🇪 ქართული სექცია

    ge_info = (

        f"✅ **მისაღები რაოდენობა:** `{amount:,} R$`\n"

        f"🎯 **გეიმპასის ფასი (Set Price):** `{gamepass_price:,} R$`\n"

        f"💳 **გადასახდელი თანხა:** `{gel_price:,.2f} ₾`"

    )

    embed.add_field(name="🇬🇪 ქართული", value=ge_info, inline=False)

    

    # 🇺🇸 English Section

    en_info = (

        f"✅ **You will receive:** `{amount:,} R$`\n"

        f"🎯 **Set Gamepass price to:** `{gamepass_price:,} R$`\n"

        f"💳 **Total Cost:** `${usd_price:,.2f}`"

    )

    embed.add_field(name="🇺🇸 English", value=en_info, inline=False)

    

    embed.set_footer(text="GO SHOP - Fast & Reliable Service | სწრაფი და საიმედო სერვისი")

    

    await interaction.response.send_message(embed=embed)



# 3. ბოტის გაშვება

# ჩასვი შენი ტოკენი აქ

bot.run("MTQ3MjU4NTUxNzkyMDE1Nzk0MQ.GSI-bx.YVLDXeu-CvdT-Pt4DNsSXW7rZJObc2aQci0vCU")