def compress_health_data(medical_history: str, lifestyle: str) -> str:
    return f"""
    Medical History (compressed):
    {medical_history[:250]}

    Lifestyle (compressed):
    {lifestyle[:250]}
    """
