import reflex as rx
from app.state import AuthState
from app.states.content_state import ContentState
from app.components.navbar import navbar


def admin_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Admin Dashboard",
                        class_name="text-3xl font-bold tracking-tight text-gray-900",
                    ),
                    rx.el.p(
                        "Welcome to the admin area. Here you can manage site content.",
                        class_name="mt-2 text-lg text-gray-600",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "Create New Content",
                            class_name="text-xl font-semibold mb-4",
                        ),
                        rx.el.form(
                            rx.el.div(
                                rx.el.label(
                                    "Title",
                                    html_for="title",
                                    class_name="block text-sm font-medium leading-6 text-gray-900",
                                ),
                                rx.el.input(
                                    id="title",
                                    name="title",
                                    on_focus=ContentState.clear_errors,
                                    class_name="mt-2 block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600",
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Slug",
                                    html_for="slug",
                                    class_name="block text-sm font-medium leading-6 text-gray-900",
                                ),
                                rx.el.input(
                                    id="slug",
                                    name="slug",
                                    on_focus=ContentState.clear_errors,
                                    class_name="mt-2 block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600",
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Content",
                                    html_for="text_area",
                                    class_name="block text-sm font-medium leading-6 text-gray-900",
                                ),
                                rx.el.textarea(
                                    id="text_area",
                                    name="text_area",
                                    on_focus=ContentState.clear_errors,
                                    class_name="mt-2 block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-sky-600",
                                ),
                                class_name="mb-4",
                            ),
                            rx.cond(
                                ContentState.error_message != "",
                                rx.el.div(
                                    rx.icon(
                                        "flag_triangle_right", class_name="h-4 w-4 mr-2"
                                    ),
                                    rx.el.p(
                                        ContentState.error_message, class_name="text-sm"
                                    ),
                                    class_name="flex items-center p-2 mt-4 text-red-700 bg-red-100 rounded-md border border-red-200",
                                ),
                                None,
                            ),
                            rx.el.button(
                                "Create Content",
                                type="submit",
                                class_name="flex w-full justify-center rounded-md bg-sky-600 px-3 py-1.5 text-sm font-semibold leading-6 text-white shadow-sm hover:bg-sky-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-sky-600 mt-6",
                            ),
                            on_submit=ContentState.create_content,
                            reset_on_submit=True,
                        ),
                        class_name="bg-white shadow-sm ring-1 ring-gray-900/5 sm:rounded-xl md:col-span-2 p-6",
                    ),
                    class_name="grid max-w-7xl grid-cols-1 gap-x-8 gap-y-10 md:grid-cols-3 mt-8",
                ),
                rx.el.div(
                    rx.el.h2(
                        "Existing Content", class_name="text-xl font-semibold mb-4 mt-8"
                    ),
                    rx.el.div(
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "ID",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Title",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Slug",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Actions",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                )
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    ContentState.contents,
                                    lambda content: rx.el.tr(
                                        rx.el.td(
                                            content["id"],
                                            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
                                        ),
                                        rx.el.td(
                                            content["title"],
                                            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
                                        ),
                                        rx.el.td(
                                            content["slug"],
                                            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
                                        ),
                                        rx.el.td(
                                            rx.el.button(
                                                rx.icon(
                                                    "trash-2", class_name="h-4 w-4"
                                                ),
                                                on_click=lambda: ContentState.delete_content(
                                                    content["id"]
                                                ),
                                                class_name="text-red-600 hover:text-red-900",
                                            ),
                                            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
                                        ),
                                    ),
                                ),
                                class_name="bg-white divide-y divide-gray-200",
                            ),
                            class_name="min-w-full divide-y divide-gray-200 table-auto",
                        ),
                        class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg",
                    ),
                ),
                class_name="mx-auto max-w-7xl py-6 sm:px-6 lg:px-8",
            )
        ),
        class_name="font-['Inter'] bg-gray-50 min-h-screen",
    )