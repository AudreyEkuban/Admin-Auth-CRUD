import reflex as rx
from app.state import AuthState


def signup_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.a(rx.icon("box", class_name="h-8 w-8 text-sky-500"), href="/"),
                rx.el.h2(
                    "Create a new account",
                    class_name="mt-6 text-2xl font-bold leading-9 tracking-tight text-gray-900",
                ),
                rx.el.p(
                    "Or ",
                    rx.el.a(
                        "sign in to your existing account",
                        href="/login",
                        class_name="font-semibold leading-6 text-sky-600 hover:text-sky-500",
                    ),
                    class_name="mt-2 text-sm leading-6 text-gray-500",
                ),
                class_name="sm:mx-auto sm:w-full sm:max-w-sm",
            ),
            rx.el.div(
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Email address",
                            html_for="email",
                            class_name="block text-sm font-medium leading-6 text-gray-900",
                        ),
                        rx.el.div(
                            rx.el.input(
                                id="email",
                                name="email",
                                type="email",
                                on_focus=AuthState.clear_errors,
                                placeholder="you@example.com",
                                class_name="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600 sm:text-sm sm:leading-6",
                                required=True,
                            ),
                            class_name="mt-2",
                        ),
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Password",
                            html_for="password",
                            class_name="block text-sm font-medium leading-6 text-gray-900",
                        ),
                        rx.el.div(
                            rx.el.input(
                                id="password",
                                name="password",
                                type="password",
                                on_focus=AuthState.clear_errors,
                                placeholder="••••••••",
                                class_name="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600 sm:text-sm sm:leading-6",
                                required=True,
                            ),
                            class_name="mt-2",
                        ),
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Confirm Password",
                            html_for="confirm_password",
                            class_name="block text-sm font-medium leading-6 text-gray-900",
                        ),
                        rx.el.div(
                            rx.el.input(
                                id="confirm_password",
                                name="confirm_password",
                                type="password",
                                on_focus=AuthState.clear_errors,
                                placeholder="••••••••",
                                class_name="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600 sm:text-sm sm:leading-6",
                                required=True,
                            ),
                            class_name="mt-2",
                        ),
                    ),
                    rx.el.div(
                        rx.el.input(
                            type="checkbox",
                            name="is_admin",
                            disabled=True,
                            class_name="h-4 w-4 rounded border-gray-300 text-sky-600 focus:ring-sky-600 cursor-not-allowed",
                        ),
                        rx.el.label(
                            "Admin User",
                            html_for="is_admin",
                            class_name="ml-3 block text-sm leading-6 text-gray-500",
                        ),
                        class_name="flex items-center mt-4",
                    ),
                    rx.cond(
                        AuthState.error_message != "",
                        rx.el.div(
                            rx.icon("flag_triangle_right", class_name="h-4 w-4 mr-2"),
                            rx.el.p(AuthState.error_message, class_name="text-sm"),
                            class_name="flex items-center p-2 mt-4 text-red-700 bg-red-100 rounded-md border border-red-200",
                        ),
                        None,
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Create account",
                            type="submit",
                            class_name="flex w-full justify-center rounded-md bg-sky-600 px-3 py-1.5 text-sm font-semibold leading-6 text-white shadow-sm hover:bg-sky-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-600",
                        ),
                        class_name="mt-6",
                    ),
                    on_submit=AuthState.signup,
                    class_name="space-y-6",
                ),
                class_name="mt-10",
            ),
            class_name="mt-10 sm:mx-auto sm:w-full sm:max-w-[480px]",
        ),
        class_name="flex min-h-full flex-1 flex-col justify-center px-6 py-12 lg:px-8 bg-gray-50",
    )