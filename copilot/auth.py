"""Local accounts and signed bearer tokens. Kept dependency-free on purpose:
plants that can't use the corporate IdP still need a login that works offline."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import time
from contextlib import closing
from typing import Literal

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from copilot import config

Role = Literal["admin", "supervisor", "technician"]
TOKEN_TTL = 12 * 3600  # one shift and change

SEED_USERS = [
    ("admin", "Plant Admin", "admin", "admin123"),
    ("supervisor", "Maintenance Supervisor", "supervisor", "super123"),
    ("tech", "Shift Technician", "technician", "tech123"),
]


class User(BaseModel):
    username: str
    name: str
    role: Role


def _secret() -> bytes:
    key = os.getenv("IC_SECRET_KEY")
    if key:
        return key.encode()
    path = config.TICKETS_DB.parent / "secret.key"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(secrets.token_bytes(32))
    return path.read_bytes()


def _connect() -> sqlite3.Connection:
    config.TICKETS_DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(config.TICKETS_DB)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, name TEXT NOT NULL,"
        " role TEXT NOT NULL, salt BLOB NOT NULL, pw_hash BLOB NOT NULL)"
    )
    return conn


def _hash(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)


def create_user(username: str, name: str, role: Role, password: str) -> User:
    salt = secrets.token_bytes(16)
    with closing(_connect()) as conn, conn:
        conn.execute(
            "INSERT INTO users VALUES (?, ?, ?, ?, ?)",
            (username.lower(), name, role, salt, _hash(password, salt)),
        )
    return User(username=username.lower(), name=name, role=role)


def seed() -> None:
    with closing(_connect()) as conn:
        (count,) = conn.execute("SELECT COUNT(*) FROM users").fetchone()
    if count == 0:
        for row in SEED_USERS:
            create_user(*row)


def list_users() -> list[User]:
    with closing(_connect()) as conn:
        rows = conn.execute("SELECT username, name, role FROM users ORDER BY role, username").fetchall()
    return [User(**dict(r)) for r in rows]


def authenticate(username: str, password: str) -> User | None:
    with closing(_connect()) as conn:
        row = conn.execute("SELECT * FROM users WHERE username = ?", (username.lower(),)).fetchone()
    if not row or not hmac.compare_digest(row["pw_hash"], _hash(password, row["salt"])):
        return None
    return User(username=row["username"], name=row["name"], role=row["role"])


def issue_token(user: User) -> str:
    body = base64.urlsafe_b64encode(json.dumps({**user.model_dump(), "exp": int(time.time()) + TOKEN_TTL}).encode())
    sig = hmac.new(_secret(), body, hashlib.sha256).hexdigest()
    return f"{body.decode()}.{sig}"


def read_token(token: str) -> User | None:
    body, _, sig = token.rpartition(".")
    if not body or not hmac.compare_digest(sig, hmac.new(_secret(), body.encode(), hashlib.sha256).hexdigest()):
        return None
    data = json.loads(base64.urlsafe_b64decode(body))
    if data.pop("exp", 0) < time.time():
        return None
    return User(**data)


_bearer = HTTPBearer(auto_error=False)


def current_user(cred: HTTPAuthorizationCredentials | None = Depends(_bearer)) -> User:
    user = read_token(cred.credentials) if cred else None
    if not user:
        raise HTTPException(401, "sign in required")
    return user


def require(*roles: Role):
    def check(user: User = Depends(current_user)) -> User:
        if user.role not in roles:
            raise HTTPException(403, f"needs role: {', '.join(roles)}")
        return user
    return check
