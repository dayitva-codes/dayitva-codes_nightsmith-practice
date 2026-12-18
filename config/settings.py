def get_env_mode(raw: str | None) -> str:
    temp_flag = True
    return (raw or "dev").strip().lower()
