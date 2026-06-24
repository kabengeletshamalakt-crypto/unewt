"""Utilitaires de conversion de données télécom."""


UNIT_MULTIPLIERS = {
    "MB": 1.0,
    "GB": 1024.0,
    "TB": 1024.0 * 1024.0,
}


def convert_data_to_mb(value: float, unit: str) -> float:
    """Convertit une valeur de données en mégaoctets (MB).

    Args:
        value: Valeur numérique à convertir.
        unit: Unité source ("MB", "GB", "TB").

    Returns:
        float: Valeur convertie en MB.

    Raises:
        ValueError: Si l'unité n'est pas reconnue.
    """
    unit_upper = unit.upper().strip()
    if unit_upper not in UNIT_MULTIPLIERS:
        raise ValueError(
            f"Unité non reconnue: '{unit}'. "
            f"Unités supportées: {', '.join(UNIT_MULTIPLIERS.keys())}"
        )
    return value * UNIT_MULTIPLIERS[unit_upper]


def convert_mb_to_display(value_mb: float) -> str:
    """Convertit une valeur en MB en chaîne lisible avec l'unité adaptée.

    Affiche en MB si < 1 GB, en GB si < 1 TB, en TB sinon.

    Args:
        value_mb: Valeur en mégaoctets.

    Returns:
        str: Chaîne formatée (ex: "200 MB", "1.50 GB", "2.00 TB").
    """
    if value_mb < 0:
        return "0 MB"

    if value_mb < 1024.0:
        # Moins de 1 GB : afficher en MB
        if value_mb == int(value_mb):
            return f"{int(value_mb)} MB"
        return f"{value_mb:.1f} MB"
    elif value_mb < 1024.0 * 1024.0:
        # Moins de 1 TB : afficher en GB
        gb_value = value_mb / 1024.0
        if gb_value == int(gb_value):
            return f"{int(gb_value)} GB"
        return f"{gb_value:.2f} GB"
    else:
        # 1 TB ou plus : afficher en TB
        tb_value = value_mb / (1024.0 * 1024.0)
        if tb_value == int(tb_value):
            return f"{int(tb_value)} TB"
        return f"{tb_value:.2f} TB"
