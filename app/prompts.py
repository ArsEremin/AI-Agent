def build_system_prompt(base_prompt) -> str:
    return (
        f"{base_prompt}\n\n"
        f"Отвечай ясно, структурированно и по делу."
        f"Если данных недостаточно, то прямо скажи об этом."
    )