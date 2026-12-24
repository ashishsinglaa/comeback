from models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey


class Holding(Base):

    __tablename__ = "holdings"
    id: Mapped[int] = mapped_column(primary_key=True)
    instrument_id: Mapped[int] = mapped_column(ForeignKey("instruments.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    quantity: Mapped[int] = mapped_column(nullable=False)

    # relationship for instrument_id
    instrument: Mapped["Instrument"] = relationship()
    user: Mapped["User"] = relationship(back_populates="holdings")
