import os
from dataclasses import dataclass, field

os.environ["DEMO_API_KEY"] = "sk-demo-1234567890abcd"  # pretend the shell or .env set this
os.environ["DEMO_DEBUG"] = "false"

print(repr(os.getenv("DEMO_MISSING")))  # None
print(os.getenv("DEMO_PORT", "8000"), type(os.getenv("DEMO_PORT", "8000")))  # always str
print("bool('false') is", bool(os.environ["DEMO_DEBUG"]))  # the classic trap

try:
    os.environ["DEMO_MISSING"]
except KeyError as err:
    print("KeyError:", err)


def mask(secret):
    return secret[:4] + "…" + secret[-4:] if len(secret) > 12 else "****"


@dataclass(frozen=True)
class Settings:
    api_key: str = field(repr=False)  # never shows up in print/logs
    model: str = "claude-sonnet-5-5"
    debug: bool = False
    port: int = 8000

    @classmethod
    def from_env(cls, env=os.environ):
        missing = [name for name in ["DEMO_API_KEY"] if not env.get(name)]
        if missing:
            raise SystemExit(f"Missing environment variables: {', '.join(missing)}")
        return cls(
            api_key=env["DEMO_API_KEY"],
            model=env.get("DEMO_MODEL", cls.model),
            debug=env.get("DEMO_DEBUG", "").lower() in {"1", "true", "yes", "on"},
            port=int(env.get("DEMO_PORT", cls.port)),
        )


settings = Settings.from_env()
print(settings)  # api_key is hidden
print("using key", mask(settings.api_key))
