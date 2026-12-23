import csv
import os

class Kun:
    def __init__(self, sana, harorat):
        self.sana = sana
        self.harorat = float(harorat)

def fayl_yaratish(fayl_nomi):
    if not os.path.exists(fayl_nomi):
        malumotlar = [
            ["sana", "harorat"],
            ["2026-12-01", "5"],
            ["2026-12-02", "8"],
            ["2026-12-03", "-2"],
            ["2026-12-04", "0"],
            ["2026-12-05", "10"],
            ["2026-12-06", "-5"],
            ["2026-12-07", "3"]
        ]
        with open(fayl_nomi, mode="w", newline="", encoding="utf-8") as fayl:
            writer = csv.writer(fayl)
            writer.writerows(malumotlar)

def fayldan_oqish(fayl_nomi):
    kunlar = []
    with open(fayl_nomi, mode="r", encoding="utf-8") as fayl:
        reader = csv.DictReader(fayl)
        for qator in reader:
            kun = Kun(qator["sana"], qator["harorat"])
            kunlar.append(kun)
    return kunlar

def tahlil_qilish(kunlar):
    if not kunlar:
        print("Ma'lumot topilmadi.")
        return

    eng_issiq = max(kunlar, key=lambda k: k.harorat)
    eng_sovuq = min(kunlar, key=lambda k: k.harorat)
    ortacha = sum(k.harorat for k in kunlar) / len(kunlar)

    print("=== OB-HAVO TAHLILI ===")
    print(f"Jami kunlar soni: {len(kunlar)} ta")
    print(f"Eng issiq kun: {eng_issiq.sana} ({eng_issiq.harorat}°C)")
    print(f"Eng sovuq kun: {eng_sovuq.sana} ({eng_sovuq.harorat}°C)")
    print(f"Oylik o'rtacha harorat: {ortacha:.1f}°C")

def asosiy():
    fayl_nomi = "ob_havo.csv"
    fayl_yaratish(fayl_nomi)
    kunlar = fayldan_oqish(fayl_nomi)

    while True:
        print("\n1. Tahlilni ko'rish")
        print("2. Barcha kunlar ro'yxati")
        print("3. Yangi kun qo'shish")
        print("0. Chiqish")
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            tahlil_qilish(kunlar)
        elif tanlov == "2":
            print("\n--- Kunlar ro'yxati ---")
            for k in kunlar:
                print(f"{k.sana} -> {k.harorat}°C")
        elif tanlov == "3":
            sana = input("Sanani kiriting (masalan, 2026-12-08): ")
            harorat = input("Haroratni kiriting: ")
            with open(fayl_nomi, mode="a", newline="", encoding="utf-8") as fayl:
                writer = csv.writer(fayl)
                writer.writerow([sana, harorat])
            kunlar.append(Kun(sana, harorat))
            print("Ma'lumot qo'shildi!")
        elif tanlov == "0":
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto'g'ri tanlov!")

if __name__ == "__main__":
    asosiy()
