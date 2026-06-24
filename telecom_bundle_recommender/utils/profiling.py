"""User profiling utilities for telecom bundle recommendations."""
from typing import Dict, Any


def estimate_user_profile(user_request) -> Dict[str, Any]:
    """
    Estimate user profile based on their request.

    Args:
        user_request: User request with voice_minutes, sms_count, data_mb.

    Returns:
        Dictionary with profile estimation including type, usage level, etc.
    """
    voice = float(user_request.voice_minutes)
    sms = float(user_request.sms_count)
    data_gb = float(user_request.data_mb) / 1024.0

    # Determiner le type d'utilisateur
    if data_gb > 20 and voice > 500:
        profile_type = "Utilisateur intensif"
        description = "Vous avez des besoins eleves en voix et data. Un forfait illimite ou premium est recommande."
    elif data_gb > 10:
        profile_type = "Amateur de Data"
        description = "Vous consommez beaucoup de data. Priorisez les forfaits avec beaucoup de data."
    elif voice > 500:
        profile_type = "Grand communicant"
        description = "Vous passez beaucoup d'appels. Un forfait avec beaucoup de minutes est ideal."
    elif sms > 500:
        profile_type = "Fan de SMS"
        description = "Vous envoyez beaucoup de SMS. Cherchez un forfait avec SMS illimites."
    elif data_gb < 1 and voice < 60 and sms < 100:
        profile_type = "Utilisateur leger"
        description = "Vos besoins sont modestes. Un forfait basique sera suffisant."
    elif data_gb < 3 and voice < 200:
        profile_type = "Utilisateur standard"
        description = "Besoins equilibres. Un forfait standard sera adapte."
    else:
        profile_type = "Utilisateur equilibre"
        description = "Vos besoins sont varies. Un forfait mix sera parfait."

    # Niveau d'usage
    total_usage_score = voice / 100 + sms / 100 + data_gb
    if total_usage_score > 50:
        usage_level = "Tres eleve"
    elif total_usage_score > 20:
        usage_level = "Eleve"
    elif total_usage_score > 5:
        usage_level = "Modere"
    else:
        usage_level = "Faible"

    # Budget estime
    if data_gb > 20 or voice > 1000:
        budget_hint = "15,000 - 25,000 FCFA"
    elif data_gb > 5 or voice > 300:
        budget_hint = "5,000 - 15,000 FCFA"
    elif data_gb > 2 or voice > 100:
        budget_hint = "2,000 - 5,000 FCFA"
    else:
        budget_hint = "500 - 2,000 FCFA"

    return {
        "type": profile_type,
        "description": description,
        "usage_level": usage_level,
        "budget_hint": budget_hint,
        "voice_minutes": voice,
        "sms_count": sms,
        "data_gb": round(data_gb, 2),
    }
