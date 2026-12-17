"""Import every model here so SQLAlchemy knows about all the tables."""

from app.models.appointment import Appointment, AppointmentStatus
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.user import User, UserRole

__all__ = [
    "Appointment",
    "AppointmentStatus",
    "Doctor",
    "Patient",
    "User",
    "UserRole",
]