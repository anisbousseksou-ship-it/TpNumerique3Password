from checker import evaluer_robustesse
from generator import generer_mot_de_passe


def demander_oui_non(question: str) -> bool:
    return input(f"{question} (o/n) : ").strip().lower() in ("o", "oui", "y", "yes")


def afficher_menu() -> None:
    print("\n=== Outil Mots de Passe (TP CN3) ===")
    print("1. Générer un mot de passe sécurisé")
    print("2. Tester la robustesse d'un mot de passe")
    print("0. Quitter")


def main() -> None:
    while True:
        afficher_menu()
        choix = input("Choix : ").strip()

        if choix == "1":
            try:
                longueur = int(input("Longueur souhaitée (ex: 12) : "))
                maj = demander_oui_non("Inclure des majuscules ?")
                chiffres = demander_oui_non("Inclure des chiffres ?")
                symboles = demander_oui_non("Inclure des symboles ?")
                mdp = generer_mot_de_passe(longueur, maj, chiffres, symboles)
                print(f"\nMot de passe généré : {mdp}")
                resultat = evaluer_robustesse(mdp)
                print(f"Robustesse : {resultat['niveau']} ({resultat['score']}/{resultat['max_score']})")
            except ValueError as e:
                print(f"Erreur : {e}")

        elif choix == "2":
            mdp = input("Entrez le mot de passe à tester : ")
            resultat = evaluer_robustesse(mdp)
            print(f"\nNiveau : {resultat['niveau']} ({resultat['score']}/{resultat['max_score']})")
            if resultat["conseils"]:
                print("Conseils :")
                for c in resultat["conseils"]:
                    print(f" - {c}")

        elif choix == "0":
            print("À bientôt !")
            break
        else:
            print("Option invalide.")


if __name__ == "__main__":
    main()