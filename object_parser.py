#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Парсер строк в объекты."""

import re
from datetime import datetime, time
from model.data_object import DataObject


class ParsingError(Exception):
    """Ошибка разбора строки."""
    pass


class ValidationError(Exception):
    """Ошибка валидации данных объекта."""
    pass


class ObjectParser:
    """Разбор строки в объект с учётом типов и форматов."""

    @staticmethod
    def parse(line: str) -> DataObject:
        line = line.strip()
        if not line:
            raise ParsingError("Пустая строка")

        # Замена ';' на пробелы для совместимости
        line = line.replace(';', ' ')

        # Регулярное выражение: учитывает кавычки и пробелы-разделители
        tokens = re.findall(r'"[^"]*"|[^\s]+', line)
        if len(tokens) < 3:
            raise ParsingError(f"Ожидается минимум 3 свойства, получено {len(tokens)}")

        name = tokens[0].strip('"')

        try:
            price = float(tokens[1].replace(',', '.'))
        except ValueError:
            raise ValidationError(f"Некорректная цена: {tokens[1]}")

        try:
            cook_time = datetime.strptime(tokens[2], "%H:%M").time()
        except ValueError:
            raise ValidationError(f"Некорректный формат времени: {tokens[2]}")

        # Четвертое поле - качество (опционально, по умолчанию "normal")
        quality = tokens[3].strip('"') if len(tokens) > 3 else "normal"

        return DataObject(name, price, cook_time, quality)