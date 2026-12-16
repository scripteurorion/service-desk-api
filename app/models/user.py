from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, text, false, ForeignKey, DateTime, func, Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship


from app.core.database import Base
from app.models.role import Role

if TYPE_CHECKING:
    from app.models.clients import Client
    
class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True, nullable=False)
    full_name: Mapped[str] = mapped_column(String(150), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[Role] = mapped_column(SQLAlchemyEnum(Role, name="user_role"), default=Role.requester, server_default=text("'requester'"), nullable=False)
    
    is_active: Mapped[bool] = mapped_column(default=False, server_default=false(), nullable=False)
    client_id: Mapped[int | None] = mapped_column(ForeignKey("clients.id", ondelete="RESTRICT"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    #relationship beetwen clients and users
    client: Mapped["Client | None"] = relationship(
        back_populates="users"
    )