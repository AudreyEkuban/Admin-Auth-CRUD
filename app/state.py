import reflex as rx
import bcrypt
from sqlalchemy import text
from typing import TypedDict, Optional


class User(TypedDict):
    id: int
    email: str
    is_admin: bool


class AuthState(rx.State):
    error_message: str = ""
    logged_in_user: Optional[User] = None

    @rx.var
    def is_logged_in(self) -> bool:
        return self.logged_in_user is not None

    @rx.var
    def is_admin(self) -> bool:
        return (
            self.is_logged_in
            and self.logged_in_user
            and self.logged_in_user["is_admin"]
        )

    def _hash_password(self, password: str) -> str:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    def _verify_password(self, password: str, hashed_password: str) -> bool:
        return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))

    @rx.event
    async def signup(self, form_data: dict):
        self.error_message = ""
        email = form_data.get("email")
        password = form_data.get("password")
        confirm_password = form_data.get("confirm_password")
        if not email or not password or (not confirm_password):
            self.error_message = "All fields are required."
            return
        if password != confirm_password:
            self.error_message = "Passwords do not match."
            return
        async with rx.asession() as session:
            result = await session.execute(
                text("SELECT id FROM user WHERE email = :email"), {"email": email}
            )
            if result.first():
                self.error_message = "User with this email already exists."
                return
            hashed_password = self._hash_password(password)
            await session.execute(
                text(
                    "INSERT INTO user (email, password_hash, is_admin) VALUES (:email, :password_hash, 0)"
                ),
                {"email": email, "password_hash": hashed_password},
            )
            await session.commit()
        return rx.redirect("/")

    @rx.event
    async def login(self, form_data: dict):
        self.error_message = ""
        email = form_data.get("email")
        password = form_data.get("password")
        if not email or not password:
            self.error_message = "Email and password are required."
            return
        async with rx.asession() as session:
            result = await session.execute(
                text(
                    "SELECT id, email, password_hash, is_admin FROM user WHERE email = :email"
                ),
                {"email": email},
            )
            user_row = result.first()
        if user_row and self._verify_password(password, user_row.password_hash):
            self.logged_in_user = {
                "id": user_row.id,
                "email": user_row.email,
                "is_admin": bool(user_row.is_admin),
            }
            if self.is_admin:
                return rx.redirect("/admin")
            else:
                return rx.redirect("/")
        else:
            self.error_message = "Invalid email or password."

    @rx.event
    def logout(self):
        self.logged_in_user = None
        return rx.redirect("/")

    @rx.event
    def clear_errors(self):
        self.error_message = ""

    @rx.event
    async def require_admin(self):
        if not self.is_logged_in:
            return rx.redirect("/login")
        if not self.is_admin:
            return rx.redirect("/access_denied")