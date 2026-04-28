#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель данных - управление коллекцией объектов."""

import logging
from typing import List, Any
from model.data_object import DataObject

logger = logging.getLogger(__name__)


class DataModel:
    """Управление коллекцией объектов. Реализует SRP: хранение и бизнес-логика."""

    def __init__(self):
        self.objects: List[DataObject] = []

    def add(self, obj: DataObject) -> None:
        self.objects.append(obj)

    def remove_by_index(self, index: int) -> None:
        if not (0 <= index < len(self.objects)):
            raise IndexError("Недопустимый индекс объекта")
        del self.objects[index]

    def remove_by_condition(self, field: str, op: str, value: Any) -> int:
        """Удаляет объекты, удовлетворяющие условию. Возвращает кол-во удалённых."""
        original_count = len(self.objects)
        self.objects = [obj for obj in self.objects if not self._check_condition(obj, field, op, value)]
        removed_count = original_count - len(self.objects)
        logger.info(f"Удалено объектов по условию '{field} {op} {value}': {removed_count}")
        return removed_count

    def _check_condition(self, obj: DataObject, field: str, op: str, value: Any) -> bool:
        obj_val = getattr(obj, field, None)
        if obj_val is None:
            raise CommandError(f"Поле '{field}' отсутствует в объекте")

        # Приведение типов для сравнения
        if hasattr(obj_val, 'strftime'):
            obj_val = obj_val.strftime("%H:%M")
        if isinstance(value, (int, float)) and isinstance(obj_val, str):
            try:
                obj_val = float(obj_val)
            except ValueError:
                pass

        ops = {
            "==": lambda a, b: a == b,
            "!=": lambda a, b: a != b,
            "<": lambda a, b: float(a) < float(b),
            ">": lambda a, b: float(a) > float(b),
            "<=": lambda a, b: float(a) <= float(b),
            ">=": lambda a, b: float(a) >= float(b),
        }
        if op not in ops:
            raise CommandError(f"Неподдерживаемый оператор: {op}")
        return ops[op](obj_val, value)

    def load_from_file(self, filepath: str) -> None:
        from parser.object_parser import ObjectParser
        self.objects.clear()
        with open(filepath, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f, 1):
                try:
                    obj = ObjectParser.parse(line)
                    self.objects.append(obj)
                except Exception as e:
                    logger.warning(f"[Строка {i}] Пропущено: {e}")
        logger.info(f"Загружено объектов: {len(self.objects)} из {filepath}")

    def save_to_file(self, filepath: str) -> None:
        with open(filepath, 'w', encoding='utf-8') as f:
            for obj in self.objects:
                f.write(f"{obj.name} {obj.price} {obj.cook_time.strftime('%H:%M')} {obj.quality}\n")
        logger.info(f"Сохранено {len(self.objects)} объектов в {filepath}")