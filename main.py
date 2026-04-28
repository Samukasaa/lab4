#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Точка входа в приложение."""

import sys
import logging

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

from model.data_model import DataModel
from command.command_processor import CommandProcessor
from view.app_view import AppView


def main():
    model = DataModel()
    processor = CommandProcessor(model)
    app = AppView(model, processor)
    app.run()


if __name__ == "__main__":
    # Запуск тестов: python main.py --test
    if "--test" in sys.argv:
        import unittest
        from tests.test_model import TestModelAndParser
        suite = unittest.TestLoader().loadTestsFromTestCase(TestModelAndParser)
        unittest.TextTestRunner(verbosity=2).run(suite)
    else:
        main()