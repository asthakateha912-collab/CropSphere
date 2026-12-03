from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.db_config import Base


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column( Integer,primary_key=True)

    name: Mapped[str] = mapped_column( String(100),nullable=False)

    email: Mapped[str] = mapped_column( String(100),unique=True, nullable=False)

    password: Mapped[str] = mapped_column(String(255), nullable=False)

    contact: Mapped[str] = mapped_column( String(10),unique=True,nullable=False)

    address: Mapped[str | None] = mapped_column( String(255), nullable=True)

    role: Mapped[str] = mapped_column( String(20), default="farmer")
