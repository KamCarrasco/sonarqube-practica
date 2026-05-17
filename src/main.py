"""
Archivo principal del sistema — intencionalmente simple pero con errores.
"""

from src.models import TaskManager
from src.utils import format_and_log_email
from datetime import datetime


def main():
    m = TaskManager()
    m.add_task("Tarea 1", "desc")
    m.add_task("Tarea 2", "desc2")

    # variable no usada
    unused = 99

    format_and_log_email("test@correo.com")


if __name__ == "__main__":
    main()