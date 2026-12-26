from models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Instrument(Base):

    __tablename__ = "instruments"

    id: Mapped["int"] = mapped_column(primary_key=True)
    name: Mapped["str"] = mapped_column(nullable=True)
    symbol: Mapped["str"] = mapped_column(nullable=False, unique=True)
    price: Mapped["float"] = mapped_column(nullable=False)
    is_active: Mapped["bool"] = mapped_column(default=True)
