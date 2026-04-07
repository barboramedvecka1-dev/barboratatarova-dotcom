vek = 18
zostatok_penazi = 500
cena_piva = 25

if vek >= 18 and zostatok_penazi >= cena_piva:
    zostatok_po_nakupe = zostatok_penazi - cena_piva
    print(f"Môžeš si kúpiť pivo! Zostatok peňazí na účte: {zostatok_po_nakupe} Kč")
else:
    print("Nemôžeš si kúpiť pivo: nesplňuješ podmienky.")