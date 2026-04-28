#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Обработчик команд из файла."""

import logging
from model.data_model import DataModel
from parser.object_parser import ObjectParser

logger = logging.getLogger(__name__)


class CommandError(Exception):
    """Ошибка выполнения команды."""
    pass


class CommandProcessor:
    """Выполнение команд из внешнего файла."""

    def __init__(self, model: DataModel):
        self.model = model

    def process_file(self, filepath: str) -> None:
        with open(filepath, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                try:
                    self._execute(line)
                except Exception as e:
                    logger.error(f"[Команда {i}] Ошибка: {e}")

    def _execute(self, command: str) -> None:
        parts = command.split(maxsplit=1)
        if len(parts) < 2:
            raise CommandError(f"Неверный формат команды: {command}")

        cmd, args = parts[0].upper(), parts[1]

        if cmd == "ADD":
            obj = ObjectParser.parse(args)
            self.model.add(obj)
            logger.info(f"Добавлен объект: {obj}")
        elif cmd == "REM":
            rem_parts = args.split()
            if len(rem_parts) != 3:
                raise CommandError(f"Неверный формат REM: {args}")
            field, op, val = rem_parts
            try:
                val = float(val.replace(',', '.'))
            except ValueError:
                pass
            self.model.remove_by_condition(field, op, val)
        elif cmd == "SAVE":
            self.model.save_to_file(args.strip())
        else:
            raise CommandError(f"Неизвестная команда: {cmd}")