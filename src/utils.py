"""Utilidades generales del proyecto - Versión refactorizada."""

from datetime import datetime
import re
import hashlib
import secrets
from typing import Optional

# Constantes para validación
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')

# Constantes para deadlines (eliminando magic numbers)
DEADLINE_URGENT_DAYS = 1
DEADLINE_SOON_DAYS = 3
DEADLINE_THIS_WEEK_DAYS = 7


def validate_email(email: Optional[str]) -> bool:
    """
    Valida un email usando expresión regular.
    
    Args:
        email: Dirección de email a validar
        
    Returns:
        True si el email es válido, False en caso contrario
    """
    if email is None or not email.strip():
        return False
    return bool(EMAIL_REGEX.match(email))


def hash_password(password: str) -> str:
    """
    Genera un hash seguro para una contraseña usando SHA-256 con salt.
    
    Args:
        password: Contraseña en texto plano
        
    Returns:
        Hash de la contraseña con salt
    """
    salt = secrets.token_hex(16)
    password_bytes = (salt + password).encode('utf-8')
    hash_obj = hashlib.sha256(password_bytes)
    return f"{salt}${hash_obj.hexdigest()}"


def verify_password(password: str, hashed: str) -> bool:
    """
    Verifica una contraseña contra su hash.
    
    Args:
        password: Contraseña en texto plano
        hashed: Hash almacenado
        
    Returns:
        True si la contraseña coincide
    """
    try:
        salt, stored_hash = hashed.split('$')
        password_bytes = (salt + password).encode('utf-8')
        computed_hash = hashlib.sha256(password_bytes).hexdigest()
        return secrets.compare_digest(computed_hash, stored_hash)
    except ValueError:
        return False


def safe_parse_date(date_string: str, date_format: str = "%Y-%m-%d") -> Optional[datetime]:
    """
    Parsea una fecha de forma segura.
    
    Args:
        date_string: String con la fecha
        date_format: Formato esperado
        
    Returns:
        Objeto datetime o None si falla el parseo
    """
    try:
        return datetime.strptime(date_string, date_format)
    except (ValueError, TypeError):
        return None


def format_date(date_obj: Optional[datetime], fmt: str = "%d/%m/%Y") -> str:
    """
    Formatea una fecha para mostrar.
    
    Args:
        date_obj: Objeto datetime
        fmt: Formato de salida
        
    Returns:
        Fecha formateada o string vacío
    """
    if date_obj is None:
        return ""
    return date_obj.strftime(fmt)


def calculate_deadline_status(due_date: Optional[datetime]) -> str:
    """
    Calcula el estado de una fecha límite.
    
    Args:
        due_date: Fecha de vencimiento
        
    Returns:
        Estado descriptivo de la deadline
    """
    if due_date is None:
        return "sin fecha"
    
    diff = due_date - datetime.now()
    days = diff.days
    
    if days < 0:
        return "vencida"
    if days < DEADLINE_URGENT_DAYS:
        return "urgente"
    if days < DEADLINE_SOON_DAYS:
        return "pronto"
    if days < DEADLINE_THIS_WEEK_DAYS:
        return "esta semana"
    return "sin prisa"

def new_feature_with_bug():
    x = 1
    y = 2
    unused = "this is unused"  # Bug intencional
    return x + y