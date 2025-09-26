kWh = int(input("kWh: "))


if kWh < 0:
    print("Gabim: kWh duhet të jetë ≥ 0.")
else:
    if kWh <= 100:
        tarifa = 8
    elif kWh <= 300:
        tarifa = 12
    else:
        tarifa = 15

    energjia = tarifa * kWh
    taksa_fikse = 120
    totali = energjia + taksa_fikse

    print(f"Energjia (Lek): {tarifa} * {kWh} = {energjia}")
    print("Taksa fikse:", taksa_fikse)
    print("Totali:", totali)

    if totali > 5000:
        print("Etiketa: Konsum i lartë")
