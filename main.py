import json

STAT_FAYL = "statistika.json"


class Oyinchi:
    def __init__(self, ism, belgi):
        self.ism = ism
        self.belgi = belgi


class Taxta:
    CHIZIQLAR = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]

    def __init__(self):
        self.tozala()

    def tozala(self):
        self.kataklar = [None] * 9

    def band_mi(self, raqam):
        return self.kataklar[raqam] is not None

    def yurish(self, raqam, belgi):
        if self.band_mi(raqam):
            return False
        self.kataklar[raqam] = belgi
        return True

    def golib(self):
        for a, b, c in self.CHIZIQLAR:
            if self.kataklar[a] and self.kataklar[a] == self.kataklar[b] == self.kataklar[c]:
                return self.kataklar[a]
        return None

    def tola(self):
        return all(self.kataklar)

    def chiz(self):
        k = [v or str(i + 1) for i, v in enumerate(self.kataklar)]
        print()
        print(f" {k[0]} | {k[1]} | {k[2]}")
        print("---+---+---")
        print(f" {k[3]} | {k[4]} | {k[5]}")
        print("---+---+---")
        print(f" {k[6]} | {k[7]} | {k[8]}")
        print()


class Statistika:
    def __init__(self, fayl=STAT_FAYL):
        self.fayl = fayl
        self.data = {"jami": 0, "durang": 0, "galaba": {}}
        self.yuklash()

    def yuklash(self):
        try:
            with open(self.fayl, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                self.data["jami"] = int(data.get("jami", 0))
                self.data["durang"] = int(data.get("durang", 0))
                if isinstance(data.get("galaba"), dict):
                    self.data["galaba"] = data["galaba"]
        except (OSError, ValueError):
            pass

    def saqlash(self):
        try:
            with open(self.fayl, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
        except OSError:
            print("Statistikani faylga saqlab bo'lmadi.")

    def yozish(self, golib):
        self.data["jami"] += 1
        if golib is None:
            self.data["durang"] += 1
        else:
            galaba = self.data["galaba"]
            galaba[golib.ism] = galaba.get(golib.ism, 0) + 1
        self.saqlash()

    def korsat(self):
        print("=== STATISTIKA ===")
        print(f"Jami o'yinlar: {self.data['jami']}")
        print(f"Durang: {self.data['durang']}")
        if self.data["galaba"]:
            print("G'alabalar:")
            for ism, n in sorted(self.data["galaba"].items(), key=lambda x: -x[1]):
                print(f"  {ism}: {n}")
        else:
            print("Hali g'olib yo'q.")
        print("==================")


class Oyin:
    def __init__(self):
        self.taxta = Taxta()
        self.stat = Statistika()
        ism1 = self.ism_sora("1-o'yinchi (X) ismi", "Oyinchi 1")
        ism2 = self.ism_sora("2-o'yinchi (O) ismi", "Oyinchi 2")
        if ism2 == ism1:
            ism2 += " (O)"
        self.oyinchilar = [Oyinchi(ism1, "X"), Oyinchi(ism2, "O")]

    @staticmethod
    def ism_sora(savol, standart):
        return input(f"{savol} [{standart}]: ").strip() or standart

    def yurish_sora(self, oyinchi):
        while True:
            javob = input(f"{oyinchi.ism} ({oyinchi.belgi}), katakni tanlang (1-9): ").strip()
            if not javob.isdigit() or not 1 <= int(javob) <= 9:
                print("Iltimos, 1 dan 9 gacha raqam kiriting.")
                continue
            raqam = int(javob) - 1
            if self.taxta.band_mi(raqam):
                print("Bu katak band. Boshqasini tanlang.")
                continue
            return raqam

    def bitta_oyin(self):
        self.taxta.tozala()
        navbat = 0
        while True:
            self.taxta.chiz()
            oyinchi = self.oyinchilar[navbat]
            self.taxta.yurish(self.yurish_sora(oyinchi), oyinchi.belgi)

            if self.taxta.golib():
                self.taxta.chiz()
                print(f"G'olib: {oyinchi.ism} ({oyinchi.belgi})!")
                self.stat.yozish(oyinchi)
                return
            if self.taxta.tola():
                self.taxta.chiz()
                print("Durang. Hech kim yutmadi.")
                self.stat.yozish(None)
                return
            navbat = 1 - navbat

    def boshlash(self):
        print("X-O (Tic-Tac-Toe) o'yini")
        while True:
            self.bitta_oyin()
            self.stat.korsat()
            davom = input("Yana o'ynaymizmi? (ha/yo'q): ").strip().lower()
            if davom not in ("ha", "h", "y", "yes"):
                print("Xayr!")
                break


if __name__ == "__main__":
    try:
        Oyin().boshlash()
    except (KeyboardInterrupt, EOFError):
        print("\nO'yin to'xtatildi.")
