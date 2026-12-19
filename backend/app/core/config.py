from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Agriculture Stress Monitoring Backend"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/wheat_stress"
    storage_backend: str = "local"
    local_storage_dir: Path = Path("./storage")
    max_upload_bytes: int = 10 * 1024 * 1024
    allowed_image_extensions: str = ".jpg,.jpeg,.png,.tif,.tiff"
    allowed_csv_extensions: str = ".csv"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def image_extensions(self) -> set[str]:
        return {x.strip().lower() for x in self.allowed_image_extensions.split(",")}

    @property
    def csv_extensions(self) -> set[str]:
        return {x.strip().lower() for x in self.allowed_csv_extensions.split(",")}


settings = Settings()
