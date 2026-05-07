import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db


class PostModel(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    post: so.Mapped[str] = so.mapped_column(sa.String(1024), index=True)
    html_output: so.Mapped[str] = so.mapped_column(sa.String(1024), index=True)

    def __repr__(self) -> str:
        return self.post