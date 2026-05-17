"""Modelos de datos para la aplicación de tareas - Versión refactorizada."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class Priority(Enum):
    """Enumeración de prioridades de tareas."""
    HIGH = "alta"
    MEDIUM = "media"
    LOW = "baja"


# Constantes correctamente nombradas
DEFAULT_PRIORITY = Priority.MEDIUM
MAX_TITLE_LENGTH = 200
MAX_DESCRIPTION_LENGTH = 1000


@dataclass
class Task:
    """Representa una tarea en el sistema."""
    id: int
    title: str
    description: str
    completed: bool = False
    priority: Priority = Priority.MEDIUM
    created_at: datetime = field(default_factory=datetime.now)
    due_date: Optional[datetime] = None
    
    def validate(self) -> list[str]:
        """Valida los campos de la tarea."""
        errors = []
        errors.extend(self._validate_title())
        errors.extend(self._validate_description())
        errors.extend(self._validate_due_date())
        return errors
    
    def _validate_title(self) -> list[str]:
        """Valida el título de la tarea."""
        errors = []
        if self.title is None:
            errors.append("El título no puede ser None")
        elif not self.title.strip():
            errors.append("El título no puede estar vacío")
        elif len(self.title) > MAX_TITLE_LENGTH:
            errors.append(f"El título no puede exceder {MAX_TITLE_LENGTH} caracteres")
        return errors
    
    def _validate_description(self) -> list[str]:
        """Valida la descripción de la tarea."""
        errors = []
        if self.description is None:
            errors.append("La descripción no puede ser None")
        elif len(self.description) > MAX_DESCRIPTION_LENGTH:
            errors.append(f"La descripción no puede exceder {MAX_DESCRIPTION_LENGTH} caracteres")
        return errors
    
    def _validate_due_date(self) -> list[str]:
        """Valida la fecha de vencimiento."""
        errors = []
        if self.due_date is not None and self.due_date < datetime.now():
            errors.append("La fecha de vencimiento no puede ser pasada")
        return errors
    
    def update(self, **kwargs) -> None:
        """Actualiza los campos de la tarea."""
        allowed_fields = {'title', 'description', 'completed', 'priority', 'due_date'}
        for key, value in kwargs.items():
            if key in allowed_fields and value is not None:
                setattr(self, key, value)


class TaskManager:
    """Gestor de tareas con responsabilidad única."""
    
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id = 1
    
    @property
    def tasks(self) -> list[Task]:
        """Retorna una copia de la lista de tareas."""
        return self._tasks.copy()
    
    def add_task(
        self,
        title: str,
        description: str,
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[datetime] = None
    ) -> Optional[Task]:
        """Agrega una nueva tarea."""
        if not title or not title.strip():
            logger.warning("Intento de crear tarea con título vacío")
            return None
        
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description or "",
            priority=priority,
            created_at=datetime.now(),
            due_date=due_date
        )
        
        logger.info("Tarea creada: %s (prioridad: %s)", title, priority.value)
        
        self._tasks.append(task)
        self._next_id += 1
        
        return task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Busca una tarea por su ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """Elimina una tarea por su ID."""
        task = self.get_task_by_id(task_id)
        if task is not None:
            self._tasks.remove(task)
            logger.info("Tarea eliminada: ID %d", task_id)
            return True
        return False
    
    def get_completed_tasks(self) -> list[Task]:
        """Retorna las tareas completadas."""
        return [task for task in self._tasks if task.completed]
    
    def get_pending_tasks(self) -> list[Task]:
        """Retorna las tareas pendientes."""
        return [task for task in self._tasks if not task.completed]
    
    def get_high_priority_tasks(self) -> list[Task]:
        """Retorna las tareas de alta prioridad."""
        return [task for task in self._tasks if task.priority == Priority.HIGH]
    
    def get_overdue_tasks(self) -> list[Task]:
        """Retorna las tareas vencidas."""
        now = datetime.now()
        return [
            task for task in self._tasks
            if task.due_date is not None 
            and task.due_date < now 
            and not task.completed
        ]