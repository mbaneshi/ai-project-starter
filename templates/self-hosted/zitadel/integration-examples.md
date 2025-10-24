# Zitadel Integration Examples for FastAPI and Next.js

## FastAPI Integration

```python
# requirements.txt
fastapi==0.115.0
python-jose[cryptography]==3.3.0
python-multipart==0.0.6
httpx==0.27.0

# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
import httpx
from typing import Optional

app = FastAPI(title="API with Zitadel Auth")
security = HTTPBearer()

# Zitadel Configuration
ZITADEL_DOMAIN = "auth.yourdomain.com"
ZITADEL_CLIENT_ID = "your_client_id"
ZITADEL_CLIENT_SECRET = "your_client_secret"
ZITADEL_ISSUER = f"https://{ZITADEL_DOMAIN}"

class ZitadelAuth:
    def __init__(self):
        self.jwks_url = f"{ZITADEL_ISSUER}/.well-known/jwks.json"
        self.jwks = None
    
    async def get_jwks(self):
        if not self.jwks:
            async with httpx.AsyncClient() as client:
                response = await client.get(self.jwks_url)
                self.jwks = response.json()
        return self.jwks
    
    async def verify_token(self, token: str) -> dict:
        try:
            # Get JWKS
            jwks = await self.get_jwks()
            
            # Decode token
            payload = jwt.decode(
                token,
                jwks,
                algorithms=["RS256"],
                audience=ZITADEL_CLIENT_ID,
                issuer=ZITADEL_ISSUER
            )
            
            return payload
        except JWTError as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid token: {str(e)}"
            )

zitadel_auth = ZitadelAuth()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = await zitadel_auth.verify_token(token)
    
    return {
        "user_id": payload.get("sub"),
        "email": payload.get("email"),
        "name": payload.get("name"),
        "roles": payload.get("roles", [])
    }

@app.get("/api/protected")
async def protected_route(current_user: dict = Depends(get_current_user)):
    return {
        "message": "This is a protected route",
        "user": current_user
    }

@app.get("/api/public")
async def public_route():
    return {"message": "This is a public route"}
```

## Next.js Integration

```typescript
// lib/auth.ts
import { createClient } from '@supabase/supabase-js'
import { createClientComponentClient } from '@supabase/auth-helpers-nextjs'

// Zitadel OIDC Configuration
export const zitadelConfig = {
  issuer: 'https://auth.yourdomain.com',
  clientId: 'your_client_id',
  clientSecret: 'your_client_secret',
  redirectUri: 'https://yourdomain.com/auth/callback',
  scopes: ['openid', 'profile', 'email']
}

// Supabase with Zitadel integration
export const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
)

// Auth hook
export const useAuth = () => {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const { data: { session } } = supabase.auth.getSession()
    setUser(session?.user ?? null)
    setLoading(false)

    const { data: { subscription } } = supabase.auth.onAuthStateChange(
      (event, session) => {
        setUser(session?.user ?? null)
        setLoading(false)
      }
    )

    return () => subscription.unsubscribe()
  }, [])

  const signInWithZitadel = async () => {
    const { data, error } = await supabase.auth.signInWithOAuth({
      provider: 'zitadel',
      options: {
        redirectTo: `${window.location.origin}/auth/callback`
      }
    })
    
    if (error) throw error
    return data
  }

  const signOut = async () => {
    const { error } = await supabase.auth.signOut()
    if (error) throw error
  }

  return {
    user,
    loading,
    signInWithZitadel,
    signOut
  }
}

// pages/auth/callback.tsx
import { useEffect } from 'react'
import { useRouter } from 'next/router'
import { supabase } from '../../lib/auth'

export default function AuthCallback() {
  const router = useRouter()

  useEffect(() => {
    const handleAuthCallback = async () => {
      const { data, error } = await supabase.auth.getSession()
      
      if (error) {
        console.error('Auth callback error:', error)
        router.push('/auth/error')
        return
      }

      if (data.session) {
        router.push('/dashboard')
      } else {
        router.push('/auth/login')
      }
    }

    handleAuthCallback()
  }, [router])

  return <div>Authenticating...</div>
}
```

## React Native CLI Integration

```typescript
// services/auth.ts
import AsyncStorage from '@react-native-async-storage/async-storage'
import { supabase } from './supabase'

export class AuthService {
  private static instance: AuthService
  private user: any = null

  static getInstance(): AuthService {
    if (!AuthService.instance) {
      AuthService.instance = new AuthService()
    }
    return AuthService.instance
  }

  async signInWithZitadel(): Promise<any> {
    try {
      const { data, error } = await supabase.auth.signInWithOAuth({
        provider: 'zitadel',
        options: {
          redirectTo: 'yourapp://auth/callback'
        }
      })

      if (error) throw error
      return data
    } catch (error) {
      console.error('Zitadel sign in error:', error)
      throw error
    }
  }

  async signOut(): Promise<void> {
    try {
      const { error } = await supabase.auth.signOut()
      if (error) throw error
      
      await AsyncStorage.removeItem('user_session')
      this.user = null
    } catch (error) {
      console.error('Sign out error:', error)
      throw error
    }
  }

  async getCurrentUser(): Promise<any> {
    try {
      const { data: { session } } = await supabase.auth.getSession()
      this.user = session?.user || null
      return this.user
    } catch (error) {
      console.error('Get current user error:', error)
      return null
    }
  }

  async refreshToken(): Promise<any> {
    try {
      const { data, error } = await supabase.auth.refreshSession()
      if (error) throw error
      return data
    } catch (error) {
      console.error('Token refresh error:', error)
      throw error
    }
  }
}

// hooks/useAuth.ts
import { useState, useEffect } from 'react'
import { AuthService } from '../services/auth'

export const useAuth = () => {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const authService = AuthService.getInstance()

  useEffect(() => {
    const initAuth = async () => {
      try {
        const currentUser = await authService.getCurrentUser()
        setUser(currentUser)
      } catch (error) {
        console.error('Auth initialization error:', error)
      } finally {
        setLoading(false)
      }
    }

    initAuth()
  }, [])

  const signIn = async () => {
    try {
      setLoading(true)
      const result = await authService.signInWithZitadel()
      return result
    } catch (error) {
      throw error
    } finally {
      setLoading(false)
    }
  }

  const signOut = async () => {
    try {
      setLoading(true)
      await authService.signOut()
      setUser(null)
    } catch (error) {
      throw error
    } finally {
      setLoading(false)
    }
  }

  return {
    user,
    loading,
    signIn,
    signOut
  }
}
```

## Environment Variables

```bash
# .env
ZITADEL_DOMAIN=auth.yourdomain.com
ZITADEL_CLIENT_ID=your_client_id
ZITADEL_CLIENT_SECRET=your_client_secret
ZITADEL_REDIRECT_URI=https://yourdomain.com/auth/callback

# Supabase Configuration
NEXT_PUBLIC_SUPABASE_URL=https://yourdomain.com/supabase
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key
```

## Setup Instructions

1. **Deploy Zitadel**: Use the docker-compose.yml configuration
2. **Create Application**: In Zitadel console, create a new application
3. **Configure OIDC**: Set up OIDC provider with your application
4. **Update Environment**: Set the correct client ID and secret
5. **Test Integration**: Verify authentication flow works end-to-end
