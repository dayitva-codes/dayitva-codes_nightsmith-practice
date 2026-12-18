def get_env_mode(raw: str | None) -> str:
    raw = raw
    return (raw or "dev").strip().lower()
