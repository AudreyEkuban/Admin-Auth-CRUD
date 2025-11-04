import reflex as rx
from app.components.navbar import navbar


def access_denied_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.icon("ban", class_name="h-12 w-12 mx-auto text-red-500"),
                    rx.el.h1(
                        "Access Denied",
                        class_name="mt-4 text-3xl font-bold tracking-tight text-gray-900 sm:text-5xl",
                    ),
                    rx.el.p(
                        "You do not have permission to view this page. Only admin users can access this site.",
                        class_name="mt-6 text-base leading-7 text-gray-600",
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Go back home",
                            href="/",
                            class_name="rounded-md bg-sky-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-sky-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-600",
                        ),
                        class_name="mt-10 flex items-center justify-center gap-x-6",
                    ),
                    class_name="text-center",
                ),
                class_name="grid min-h-full place-items-center bg-white px-6 py-24 sm:py-32 lg:px-8",
            )
        ),
        class_name="font-['Inter'] bg-white",
    )