from fastapi import HTTPException, Header
from supabase import create_client, Client
from app.config import settings

def get_supabase_client() -> Client:
    """Create Supabase client instance"""
    return create_client(settings.supabase_url, settings.supabase_key)

async def get_current_user(authorization: str = Header(None)):
    """
    Verify JWT token and return user info
    Expects: Authorization: Bearer <token>
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="No authorization header")
    
    try:
        # Extract token from "Bearer <token>"
        token = authorization.replace("Bearer ", "")
        
        # Verify token with Supabase
        supabase = get_supabase_client()
        user = supabase.auth.get_user(token)
        
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        return user.user
    
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Auth failed: {str(e)}")
