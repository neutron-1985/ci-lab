"""Проверить OIDC-токен GitHub: подпись, издателя, аудиторию, срок и правило доверия."""
import os
import sys

import jwt
from trust import trusted

ISSUER = "https://token.actions.githubusercontent.com"
AUDIENCE = "ci-lab-demo"
SHOW = ("sub", "event_name", "ref", "repository", "repository_id", "workflow_ref", "run_attempt")

token = os.environ["OIDC_TOKEN"]
key = jwt.PyJWKClient(f"{ISSUER}/.well-known/jwks").get_signing_key_from_jwt(token)
claims = jwt.decode(
    token, key.key, algorithms=["RS256"], audience=AUDIENCE, issuer=ISSUER,
    options={"require": ["exp", "iat", "sub"]},
)
print("подпись, издатель, аудитория и срок верны")
for name in SHOW:
    print(f"{name}: {claims.get(name)}")
if not trusted(claims):
    sys.exit("ОТКАЗ: правило доверия не выполнено")
print("ДОСТУП ВЫДАН")
