def convert_usd_to_zwg(usd):
    rate=40
    zwg=usd * rate
    return zwg
amount=float(input("enter amount in USD:"))
converted=convert_usd_to_zwg(amount)

print(f"{amount}USD = {converted} zwg")

def