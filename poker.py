import random

farben = ["Herz", "Karo", "Pik", "Kreuz"]
symbole = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "Koenig", "Ass"]


def erstelle_kartenspiel():
    karten = []
    for farbe in farben:
        for symbol in symbole:
            karte = {"farbe": farbe, "symbol": symbol}
            karten.append(karte)
    return karten


def ziehe_fuenf_karten(karten):
    return random.sample(karten, 5)


def zaehle_symbole(hand):
    anzahl = {}
    for karte in hand:
        symbol = karte["symbol"]
        if symbol not in anzahl:
            anzahl[symbol] = 0
        anzahl[symbol] += 1
    return anzahl


def ist_paar(hand):
    # Genau ein Paar, kein Full House.
    return sorted(zaehle_symbole(hand).values()) == [1, 1, 1, 2]


def ist_zwei_paare(hand):
    return sorted(zaehle_symbole(hand).values()) == [1, 2, 2]


def ist_drilling(hand):
    return sorted(zaehle_symbole(hand).values()) == [1, 1, 3]


def ist_poker(hand):
    return 4 in zaehle_symbole(hand).values()


def ist_full_house(hand):
    return sorted(zaehle_symbole(hand).values()) == [2, 3]


def ist_flush(hand):
    for karte in hand:
        if karte["farbe"] != hand[0]["farbe"]:
            return False
    return True


def ist_strasse(hand):
    werte = []
    for karte in hand:
        werte.append(symbole.index(karte["symbol"]) + 2)
    werte.sort()
    # Das Ass darf auch vor der 2 stehen.
    if werte == [2, 3, 4, 5, 14]:
        return True
    for i in range(4):
        if werte[i + 1] != werte[i] + 1:
            return False
    return True


def bestimme_kombination(hand):
    # Staerkste Kombination zuerst: Jede Hand wird nur einmal gezaehlt.
    flush = ist_flush(hand)
    strasse = ist_strasse(hand)
    if flush and strasse:
        hand_symbole = [karte["symbol"] for karte in hand]
        if "10" in hand_symbole and "Ass" in hand_symbole:
            return "Royal Flush"
        return "Straight Flush"
    if ist_poker(hand):
        return "Poker"
    if ist_full_house(hand):
        return "Full House"
    if flush:
        return "Flush"
    if strasse:
        return "Strasse"
    if ist_drilling(hand):
        return "Drilling"
    if ist_zwei_paare(hand):
        return "Zwei Paare"
    if ist_paar(hand):
        return "Paar"
    return "Hohe Karte"


def simuliere_spiele(karten, spielanzahl):
    if spielanzahl <= 0:
        raise ValueError("Die Spielanzahl muss groesser als 0 sein.")
    ergebnisse = {
        "Royal Flush": 0,
        "Straight Flush": 0,
        "Poker": 0,
        "Full House": 0,
        "Flush": 0,
        "Strasse": 0,
        "Drilling": 0,
        "Zwei Paare": 0,
        "Paar": 0,
        "Hohe Karte": 0,
    }
    for i in range(spielanzahl):
        hand = ziehe_fuenf_karten(karten)
        kombination = bestimme_kombination(hand)
        ergebnisse[kombination] += 1
    return ergebnisse


def zeige_ergebnisse(ergebnisse):
    spielanzahl = sum(ergebnisse.values())
    print("\nErgebnisse von", spielanzahl, "Spielen:")
    for kombination, anzahl in ergebnisse.items():
        prozent = anzahl / spielanzahl * 100
        print(f"{kombination:16} {anzahl:7}   {prozent:7.3f} %")


if __name__ == "__main__":
    karten = erstelle_kartenspiel()
    hand = ziehe_fuenf_karten(karten)
    print("Deine Hand:")
    for karte in hand:
        print(karte["farbe"], karte["symbol"])
    print("Kombination:", bestimme_kombination(hand))

    ergebnisse = simuliere_spiele(karten, 100000)
    zeige_ergebnisse(ergebnisse)
