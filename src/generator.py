import secrets
import string


def generer_mot_de_passe(
    longueur: int = 12,
    inclure_majuscules: bool = True,
    inclure_chiffres: bool = True,
    inclure_symboles: bool = True,
) -> str:
    if longueur < 4:
        raise ValueError("La longueur minimale est de 4 caractères.")

    alphabet = string.ascii_lowercase
    obligatoires = [secrets.choice(string.ascii_lowercase)]

    if inclure_majuscules:
        alphabet += string.ascii_uppercase
        obligatoires.append(secrets.choice(string.ascii_uppercase))
    if inclure_chiffres:
        alphabet += string.digits
        obligatoires.append(secrets.choice(string.digits))
    if inclure_symboles:
        symboles = "!@#$%^&*()-_=+?"
        alphabet += symboles
        obligatoires.append(secrets.choice(symboles))

    restant = longueur - len(obligatoires)
    caracteres = obligatoires + [secrets.choice(alphabet) for _ in range(restant)]
    secrets.SystemRandom().shuffle(caracteres)
    return "".join(caracteres)