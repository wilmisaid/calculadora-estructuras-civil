
"""Módulo inicial de cálculos básicos para ingeniería civil."""


def calcular_viga_simplemente_apoyada(
    longitud_m: float,
    carga_uniforme_kn_m: float,
    modulo_elasticidad_mpa: float = 20000.0,
    inercia_cm4: float = 8000.0,
) -> dict[str, float]:
    """Calcula momento máximo, cortante máximo y deflexión máxima.

    - longitud_m: longitud de la viga en metros (L)
    - carga_uniforme_kn_m: carga distribuida en kN/m (w)
    - modulo_elasticidad_mpa: módulo de elasticidad E en MPa (por defecto ~20 GPa)
    - inercia_cm4: momento de inercia I en cm^4
    """
    if longitud_m <= 0:
        raise ValueError("La longitud de la viga debe ser mayor que 0.")
    if modulo_elasticidad_mpa <= 0 or inercia_cm4 <= 0:
        raise ValueError("El módulo de elasticidad y la inercia deben ser mayores que 0.")

    # Momento máximo en el centro: M = w * L^2 / 8 (kN*m)
    momento_max_kn_m = (carga_uniforme_kn_m * (longitud_m ** 2)) / 8.0

    # Cortante máximo en apoyos: V = w * L / 2 (kN)
    cortante_max_kn = (carga_uniforme_kn_m * longitud_m) / 2.0

    # Conversión de unidades para deflexión:
    # E en kN/m^2 (1 MPa = 1000 kN/m^2) y I en m^4 (1 cm^4 = 1e-8 m^4)
    e_kn_m2 = modulo_elasticidad_mpa * 1000.0
    i_m4 = inercia_cm4 * 1e-8

    # Deflexión máxima: delta = 5 * w * L^4 / (384 * E * I) en metros -> convertir a mm
    deflexion_m = (5.0 * carga_uniforme_kn_m * (longitud_m ** 4)) / (384.0 * e_kn_m2 * i_m4)
    deflexion_mm = deflexion_m * 1000.0

    return {
        "momento_max_kn_m": round(momento_max_kn_m, 2),
        "cortante_max_kn": round(cortante_max_kn, 2),
        "deflexion_max_mm": round(deflexion_mm, 2),
    }


def estimar_materiales_concreto(volumen_m3: float, desperdicio: float = 0.05) -> dict[str, float]:
    """Estimación orientativa de cemento (fundas de ~42.5 kg), arena y grava para mezcla 1:2:3."""
    if volumen_m3 <= 0:
        raise ValueError("El volumen debe ser mayor que 0.")

    factor = 1.0 + desperdicio
    # Valores de referencia aproximados por m3 de concreto
    fundas_cemento = volumen_m3 * 7.0 * factor
    arena_m3 = volumen_m3 * 0.56 * factor
    grava_m3 = volumen_m3 * 0.84 * factor

    return {
        "volumen_total_m3": round(volumen_m3 * factor, 3),
        "fundas_cemento_aprox": round(fundas_cemento, 1),
        "arena_m3": round(arena_m3, 2),
        "grava_m3": round(grava_m3, 2),
    }


if __name__ == "__main__":
    resultados_viga = calcular_viga_simplemente_apoyada(
        longitud_m=5.0,
        carga_uniforme_kn_m=18.5,
        modulo_elasticidad_mpa=21500.0,
        inercia_cm4=12000.0,
    )
    print("Resultados de la viga:", resultados_viga)

    materiales = estimar_materiales_concreto(volumen_m3=2.4)
    print("Estimación de concreto:", materiales)
