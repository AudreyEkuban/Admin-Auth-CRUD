import reflex as rx
from app.state import AuthState


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.a(
                rx.icon("box", class_name="h-8 w-8 text-sky-500"),
                rx.el.span("Admin Portal", class_name="ml-2 font-semibold text-lg"),
                href="/",
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.cond(
                    AuthState.is_logged_in,
                    rx.el.div(
                        rx.el.span(
                            f"Welcome, {AuthState.logged_in_user['email']}",
                            class_name="text-sm text-gray-600 mr-4",
                        ),
                        rx.el.button(
                            "Logout",
                            on_click=AuthState.logout,
                            class_name="px-4 py-2 text-sm font-medium text-white bg-sky-600 rounded-md hover:bg-sky-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-sky-500",
                        ),
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Login",
                            href="/login",
                            class_name="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-md hover:bg-gray-200",
                        ),
                        rx.el.a(
                            "Sign Up",
                            href="/signup",
                            class_name="ml-2 px-4 py-2 text-sm font-medium text-white bg-sky-600 rounded-md hover:bg-sky-700",
                        ),
                        class_name="flex items-center",
                    ),
                ),
                class_name="flex items-center",
            ),
            class_name="flex items-center justify-between w-full",
        ),
        class_name="bg-white/80 backdrop-blur-md shadow-sm p-4 sticky top-0 z-50",
    )