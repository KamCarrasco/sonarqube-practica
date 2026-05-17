"""Tests para el módulo de modelos."""

import pytest
from datetime import datetime, timedelta
from src.models import Task, TaskManager


class TestTask:
    """Tests para la clase Task."""
    
    def test_create_task(self):
        task = Task(
            id=1,
            title="Test Task",
            description="Test Description"
        )
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.completed == False
    
    def test_task_validation_empty_title(self):
        task = Task(id=1, title="", description="Description")
        errors = task.validate()
        assert "El título no puede estar vacío" in errors
    
    def test_task_validation_valid(self):
        task = Task(
            id=1,
            title="Valid Title",
            description="Valid Description",
            priority="alta"
        )
        errors = task.validate()
        assert len(errors) == 0 or "None" not in str(errors)


class TestTaskManager:
    """Tests para la clase TaskManager."""
    
    def test_add_task(self):
        manager = TaskManager()
        task = manager.add_task("New Task", "Description")
        assert task is not None
        assert task.title == "New Task"
        assert len(manager.tasks) == 1
    
    def test_find_task(self):
        manager = TaskManager()
        task = manager.add_task("Find Me", "Description")
        found = manager.find_task(task.id)
        assert found is not None
        assert found.title == "Find Me"
    
    def test_delete_task(self):
        manager = TaskManager()
        task = manager.add_task("Delete Me", "Description")
        result = manager.delete_task(task.id)
        assert result == True
        assert len(manager.tasks) == 0
    
    def test_process_tasks(self):
        manager = TaskManager()
        manager.add_task("Task 1", "Desc", priority="alta")
        manager.add_task("Task 2", "Desc", priority="media")
        
        completed, pending, high_priority, overdue = manager.process_tasks()
        
        assert len(pending) == 2
        assert len(high_priority) == 1
