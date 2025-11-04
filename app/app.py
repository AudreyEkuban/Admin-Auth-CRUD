import reflex as rx
from reflex import model

_orig_get_engine_args = model.get_engine_args


def get_engine_args_sqlite_hotfix(url: str):
    if url.startswith("sqlite"):
        return {}
    return _orig_get_engine_args(url)


model.get_engine_args = get_engine_args_sqlite_hotfix
from app.pages.login import login_page
from app.pages.signup import signup_page
from app.pages.admin import admin_page
from app.pages.access_denied import access_denied_page
from app.components.navbar import navbar
from app.state import AuthState


def index() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(
                rx.el.h1(
                    "Welcome to the Admin Portal",
                    class_name="text-4xl font-bold tracking-tight text-gray-900 sm:text-6xl",
                ),
                rx.el.p(
                    "This is the public-facing page. Log in to access more features.",
                    class_name="mt-6 text-lg leading-8 text-gray-600",
                ),
                rx.cond(
                    AuthState.is_logged_in,
                    rx.el.div(
                        rx.cond(
                            AuthState.is_admin,
                            rx.el.a(
                                "Go to Admin Dashboard",
                                href="/admin",
                                class_name="mt-10 rounded-md bg-sky-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-sky-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-600",
                            ),
                            rx.el.p(
                                "You are logged in as a standard user.",
                                class_name="mt-10 text-md text-gray-700 p-4 bg-sky-100 border border-sky-200 rounded-lg w-fit",
                            ),
                        ),
                        class_name="mt-10 flex items-center justify-center gap-x-6",
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Get started",
                            href="/signup",
                            class_name="rounded-md bg-sky-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-sky-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-600",
                        ),
                        rx.el.a(
                            "Log in →",
                            href="/login",
                            class_name="text-sm font-semibold leading-6 text-gray-900",
                        ),
                        class_name="mt-10 flex items-center justify-center gap-x-6",
                    ),
                ),
                class_name="mx-auto max-w-2xl py-32 sm:py-48 lg:py-56 text-center",
            )
        ),
        class_name="font-['Inter'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(login_page, route="/login")
app.add_page(signup_page, route="/signup")
from app.states.content_state import ContentState

app.add_page(
    admin_page,
    route="/admin",
    on_load=[AuthState.require_admin, ContentState.get_all_content],
)
app.add_page(access_denied_page, route="/access_denied")