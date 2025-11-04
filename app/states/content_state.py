import reflex as rx
from sqlalchemy import text
from typing import TypedDict
import logging


class Content(TypedDict):
    id: int
    title: str
    slug: str
    text_area: str


class ContentState(rx.State):
    contents: list[Content] = []
    error_message: str = ""

    @rx.event
    async def get_all_content(self):
        async with rx.asession() as session:
            result = await session.execute(
                text("SELECT id, title, slug, text_area FROM content ORDER BY id DESC")
            )
            rows = result.fetchall()
            self.contents = [
                {
                    "id": row.id,
                    "title": row.title,
                    "slug": row.slug,
                    "text_area": row.text_area,
                }
                for row in rows
            ]

    @rx.event
    async def create_content(self, form_data: dict):
        self.error_message = ""
        title = form_data.get("title", "").strip()
        slug = form_data.get("slug", "").strip()
        text_area = form_data.get("text_area", "").strip()
        if not title or not slug:
            self.error_message = "Title and Slug are required."
            return
        try:
            async with rx.asession() as session:
                async with session.begin():
                    await session.execute(
                        text(
                            "INSERT INTO content (title, slug, text_area) VALUES (:title, :slug, :text_area)"
                        ),
                        {"title": title, "slug": slug, "text_area": text_area},
                    )
            yield ContentState.get_all_content
        except Exception as e:
            logging.exception(f"Error creating content: {e}")
            self.error_message = f"Failed to create content: {str(e)}"

    @rx.event
    async def delete_content(self, content_id: int):
        try:
            async with rx.asession() as session:
                async with session.begin():
                    await session.execute(
                        text("DELETE FROM content WHERE id = :id"), {"id": content_id}
                    )
            yield ContentState.get_all_content
        except Exception as e:
            logging.exception(f"Error deleting content: {e}")
            self.error_message = f"Failed to delete content: {str(e)}"

    @rx.event
    def clear_errors(self):
        self.error_message = ""