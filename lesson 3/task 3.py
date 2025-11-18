purchase_price = float(input("Цена закупки телефона: "))

selling_price = purchase_price * 1.3

print(
    f"Цена закупки: {round(purchase_price, 2)} руб.",
    f"Цена продажи (+30%): {round(selling_price, 2)} руб.",
    f"Цена со скидкой 5%: {round(selling_price * 0.95, 2)} руб.",
    f"Цена со скидкой 10%: {round(selling_price * 0.9, 2)} руб.", 
    f"Цена со скидкой 15%: {round(selling_price * 0.85, 2)} руб.",
    sep="\n"
)