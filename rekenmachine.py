"""Eenvoudige rekenmachine voor basisberekeningen in Python."""


def bereken(getal_1: float, bewerking: str, getal_2: float) -> float | str:
    """Voert een optelling, aftrekking, vermenigvuldiging of deling uit."""
    if bewerking == "+":
        return getal_1 + getal_2
    if bewerking == "-":
        return getal_1 - getal_2
    if bewerking == "*":
        return getal_1 * getal_2
    if bewerking == "/":
        if getal_2 == 0:
            return "Fout: delen door nul is niet toegestaan."
        return getal_1 / getal_2
    return "Ongeldige bewerking. Kies uit +, -, * of /."


def main() -> None:
    """Start de interactieve rekenmachine in de terminal."""
    print("=== Welkom bij de Python Rekenmachine ===")
    try:
        getal_1 = float(input("Geef het eerste getal: "))
        bewerking = input("Kies een bewerking (+, -, *, /): ").strip()
        getal_2 = float(input("Geef het tweede getal: "))
    except ValueError:
        print("Fout: vul geldige getallen in.")
        return

    resultaat = bereken(getal_1, bewerking, getal_2)
    print(f"Resultaat: {resultaat}")


if __name__ == "__main__":
    main()
