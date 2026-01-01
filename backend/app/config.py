from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App config
    app_name: str = "ResearchFlow"
    debug: bool = True
    
    # Supabase config (we'll fill these in once you create your project)
    supabase_url: str = ""
    supabase_key: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()
