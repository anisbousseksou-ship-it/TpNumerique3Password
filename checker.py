import re
from typing import Dict, List


def evaluer_robustesse(mot_de_passe: str) -> Dict[str, object]:
    score = 0
    conseils: List[str] = []

    if len(mot_de_passe) >= 12:
        score += 2
    elif len(mot_de_passe) >= 8:
        score += 1
        conseils.append("Utilisez au moins 12 caractères.")
    else:
        conseils.append("Mot de passe trop court (minimum 8, idéalement 12+).")

    if re.search(r"[a-z]", mot_de_passe):
        score += 1
    else:
        conseils.append("Ajoutez des lettres minuscules.")

    if re.search(r"[A-Z]", mot_de_passe):
        score += 1
    else:
        conseils.append("Ajoutez des lettres majuscules.")

    if re.search(r"\d", mot_de_passe):
        score += 1
    else:
        conseils.append("Ajoutez des chiffres.")

    if re.search(r"[!@#$%^&*()\-_=+?]", mot_de_passe):
        score += 1
    else:
        conseils.append("Ajoutez des caractères spéciaux.")

    if score <= 2:
        niveau = "Faible"
    elif score <= 4:
        niveau = "Moyen"
    else:
        niveau = "Fort"

    return {"score": score, "max_score": 6, "niveau": niveau, "conseils": conseils}