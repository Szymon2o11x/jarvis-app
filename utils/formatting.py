
def format_money(amount):
    return f"{amount:,}".replace(",", " ") + " 💰"


def format_time(seconds):
    seconds = int(seconds)

    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    if hours:
        return f"{hours} godz. {minutes} min."
    if minutes:
        return f"{minutes} min. {seconds} sek."

    return f"{seconds} sek."
