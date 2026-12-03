
class Vozidlo:
    """Základná (rodičovská) trieda pre všetky vozidlá."""

    def __init__(self, znacka, farba, typ_paliva, kapacita_nadrze, spotreba):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.kapacita_nadrze = kapacita_nadrze  # v litroch
        self.spotreba = spotreba                # l / 100 km
        self.stav_nadrze = 0.0                  # aktuálne palivo v litroch
        self.najazdene_km = 0.0

    def natankuj(self, litre):
        """Doplní palivo, maximálne do kapacity nádrže."""
        volne = self.kapacita_nadrze - self.stav_nadrze
        natankovane = min(litre, volne)
        self.stav_nadrze += natankovane
        print(f"{self.znacka}: natankované {natankovane:.1f} l "
              f"({self.typ_paliva}), v nádrži je {self.stav_nadrze:.1f} l.")

    def aktualna_spotreba(self):
        """Spotreba na 100 km; potomkovia ju môžu upraviť (prekrytie metódy)."""
        return self.spotreba

    def jazdi(self, km):
        """Prejde danú vzdialenosť, kým stačí palivo."""
        potrebne = km * self.aktualna_spotreba() / 100
        if potrebne <= self.stav_nadrze:
            prejdene = km
            self.stav_nadrze -= potrebne
        else:
            prejdene = self.stav_nadrze / self.aktualna_spotreba() * 100
            self.stav_nadrze = 0.0
            print(f"{self.znacka}: došlo palivo!")
        self.najazdene_km += prejdene
        print(f"{self.znacka}: prejdené {prejdene:.1f} km, "
              f"v nádrži zostáva {self.stav_nadrze:.1f} l, "
              f"celkovo najazdených {self.najazdene_km:.1f} km.")

    def __str__(self):
        return (f"{self.__class__.__name__} {self.znacka} ({self.farba}), "
                f"palivo: {self.typ_paliva}, nádrž: {self.stav_nadrze:.1f}/"
                f"{self.kapacita_nadrze} l, km: {self.najazdene_km:.1f}")


class Auto(Vozidlo):
    """Osobné auto – rozšírenie: počet dverí a klimatizácia."""

    def __init__(self, znacka, farba, typ_paliva, kapacita_nadrze, spotreba,
                 pocet_dveri=5):
        super().__init__(znacka, farba, typ_paliva, kapacita_nadrze, spotreba)
        self.pocet_dveri = pocet_dveri
        self.klimatizacia = False

    def zapni_klimatizaciu(self):
        self.klimatizacia = True
        print(f"{self.znacka}: klimatizácia zapnutá (spotreba stúpne o 10 %).")

    def vypni_klimatizaciu(self):
        self.klimatizacia = False
        print(f"{self.znacka}: klimatizácia vypnutá.")

    def aktualna_spotreba(self):
        # prekrytá metóda: s klimatizáciou je spotreba vyššia
        return self.spotreba * 1.10 if self.klimatizacia else self.spotreba


class Dodavka(Vozidlo):
    """Dodávka – rozšírenie: nosnosť a naloženie nákladu."""

    def __init__(self, znacka, farba, typ_paliva, kapacita_nadrze, spotreba,
                 nosnost_kg):
        super().__init__(znacka, farba, typ_paliva, kapacita_nadrze, spotreba)
        self.nosnost_kg = nosnost_kg
        self.naklad_kg = 0

    def naloz(self, kg):
        volne = self.nosnost_kg - self.naklad_kg
        nalozene = min(kg, volne)
        self.naklad_kg += nalozene
        if nalozene < kg:
            print(f"{self.znacka}: preťaženie! Naložených len {nalozene} kg.")
        else:
            print(f"{self.znacka}: naložených {nalozene} kg, "
                  f"spolu {self.naklad_kg}/{self.nosnost_kg} kg.")

    def vylož(self):
        print(f"{self.znacka}: vyložených {self.naklad_kg} kg.")
        self.naklad_kg = 0

    def aktualna_spotreba(self):
        # prekrytá metóda: každých 100 kg nákladu zvýši spotrebu o 0,5 l/100 km
        return self.spotreba + (self.naklad_kg / 100) * 0.5


# ---------------------------- DEMONŠTRÁCIA ----------------------------
if __name__ == "__main__":
    auto = Auto("Škoda Octavia", "modrá", "benzín", 50, 6.0)
    dodavka = Dodavka("Ford Transit", "biela", "nafta", 80, 9.0, nosnost_kg=1000)

    print("=== Začiatočný stav ===")
    print(auto)
    print(dodavka)

    print("\n=== Auto ===")
    auto.natankuj(30)
    auto.jazdi(100)               # bez klimatizácie: 6 l
    auto.zapni_klimatizaciu()
    auto.jazdi(100)               # s klimatizáciou: 6,6 l
    auto.jazdi(500)               # nestačí palivo
    print(auto)

    print("\n=== Dodávka ===")
    dodavka.natankuj(60)
    dodavka.jazdi(100)            # prázdna: 9 l
    dodavka.naloz(800)
    dodavka.jazdi(100)            # naložená: 13 l
    dodavka.naloz(500)            # prekročená nosnosť
    dodavka.vylož()
    dodavka.jazdi(100)            # opäť prázdna: 9 l
    print(dodavka)
