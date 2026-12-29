        user="Opcjonalny użytkownik."
    )
    async def gayrate(
        self,
        interaction: discord.Interaction,
        procent: app_commands.Range[int, 0, 100],
        user: discord.User = None
    ):
        target = user or interaction.user

        if procent <= 10:
            messages = [
                "Absolutnie hetero według kalkulatora. 🗿",
                "System nie wykrył tęczowego sygnału.",
                "Spokojnie, radar prawie nic nie pokazuje."
            ]
        elif procent <= 30:
            messages = [
                "System wykrył niewielkie podejrzenia. 👀",
                "Coś tam zaczyna migać...",
                "Radar właśnie się uruchomił. 🌈",
                "Przebudza się. Sir nowy to będzie nowy Avangeys"
            ]
        elif procent <= 50:
            messages = [
                "Interesujący obrót spraw. 🤨",
                "System nie jest jeszcze pewien.",
                "Wynik wymaga dalszej analizy. 🤔"
            ]
        elif procent <= 70:
            messages = [
                "Tęczowy sygnał coraz silniejszy. 🌈",
                "Radar zaczyna świecić!",
                "Oho, robi się kolorowo.",
                "Kolorowa impreza"
            ]
        elif procent <= 90:
            messages = [
                "System zaczyna świecić na różowo. 💗",
                "Tęczowy alarm został aktywowany!",
                "J.A.R.V.I.S. wykrył potężną aurę. ✨",
                "Może femboy? 👀",
                f"<@311531658618732544> 👀👀👀👀👀👀👀",
            ]
        elif procent < 100:
            messages = [
                "Kalkulator potrzebuje okularów przeciwsłonecznych. 😭",
                "Radar prawie eksplodował!",
                "Poziom tęczy przekracza normy systemowe. 🚨",
                "Gratulacje misiu",
                f"<@311531658618732544> kochamy cię",
            ]
        else:
            messages = [
                "MAKSYMALNY POZIOM TĘCZY. 🌈👑",
                "100%! System osiągnął tęczową perfekcję!",
                "Sir, radar właśnie eksplodował. 💀"
            ]

        await self.send_embed(
            interaction,
            "🌈 GAYRATE RADAR",
            f"**Użytkownik:** {target.mention}\n\n"
            f"**Wynik:** {procent}%\n\n"
            f"**Analiza:** {random.choice(messages)}"
        )



# =====================================
# ŁADOWANIE COGA
# =====================================

async def setup(bot):
    await bot.add_cog(Fun(bot))
