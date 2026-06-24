"""Utilitaires de validation des données utilisateur."""
from config.settings import SETTINGS


def validate_positive_integer(value, field_name: str) -> tuple[bool, str]:
    """Valide qu'une valeur est un entier positif.

    Args:
        value: Valeur à valider.
        field_name: Nom du champ pour le message d'erreur.

    Returns:
        tuple[bool, str]: (est_valide, message_erreur).
    """
    try:
        int_value = int(value)
        if int_value < 0:
            return False, f"{field_name} doit être un entier positif (reçu: {value})"
        return True, ""
    except (ValueError, TypeError):
        return False, f"{field_name} doit être un nombre entier valide (reçu: {value})"


def validate_data_unit(unit: str) -> bool:
    """Valide qu'une unité de données est supportée.

    Args:
        unit: Unité à valider ("MB", "GB", "TB").

    Returns:
        bool: True si l'unité est valide.
    """
    return unit.upper().strip() in ("MB", "GB", "TB")


def validate_user_request(
    voice, sms, data, unit: str
) -> tuple[bool, list[str]]:
    """Valide une requête utilisateur complète.

    Args:
        voice: Nombre de minutes d'appel.
        sms: Nombre de SMS.
        data: Valeur du volume de données.
        unit: Unité de données ("MB", "GB", "TB").

    Returns:
        tuple[bool, list[str]]: (est_valide, liste_des_erreurs).
    """
    errors: list[str] = []

    # Validation voice
    is_valid, error_msg = validate_positive_integer(voice, "Minutes d'appel")
    if not is_valid:
        errors.append(error_msg)
    elif int(voice) > SETTINGS.MAX_VOICE_MINUTES:
        errors.append(
            f"Minutes d'appel ne peut pas dépasser {SETTINGS.MAX_VOICE_MINUTES} "
            f"(reçu: {voice})"
        )

    # Validation SMS
    is_valid, error_msg = validate_positive_integer(sms, "Nombre de SMS")
    if not is_valid:
        errors.append(error_msg)
    elif int(sms) > SETTINGS.MAX_SMS_COUNT:
        errors.append(
            f"Nombre de SMS ne peut pas dépasser {SETTINGS.MAX_SMS_COUNT} "
            f"(reçu: {sms})"
        )

    # Validation unité
    if not validate_data_unit(unit):
        errors.append(
            f"Unité de données invalide: '{unit}'. "
            f"Unités supportées: MB, GB, TB"
        )

    # Validation valeur données
    try:
        data_value = float(data)
        if data_value < 0:
            errors.append(
                f"Volume de données doit être positif (reçu: {data})"
            )
        elif data_value > SETTINGS.MAX_DATA_MB:
            errors.append(
                f"Volume de données ne peut pas dépasser {SETTINGS.MAX_DATA_MB} MB "
                f"(reçu: {data})"
            )
    except (ValueError, TypeError):
        errors.append(
            f"Volume de données doit être un nombre valide (reçu: {data})"
        )

    return len(errors) == 0, errors


def validate_weights(w_voice: float, w_sms: float, w_data: float) -> tuple[bool, str]:
    """Valide que les poids sont positifs et somment à 1.0.

    Args:
        w_voice: Poids pour la voix.
        w_sms: Poids pour les SMS.
        w_data: Poids pour les données.

    Returns:
        tuple[bool, str]: (est_valide, message_erreur).
    """
    if w_voice < 0 or w_sms < 0 or w_data < 0:
        return False, "Les poids doivent tous être positifs"

    total = w_voice + w_sms + w_data
    if abs(total - 1.0) < 1e-6:
        return True, ""

    return False, f"La somme des poids doit être 1.0 (actuel: {total:.6f})"
