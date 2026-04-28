#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модульные тесты для модели и парсера."""

import unittest
from datetime import time
from model.data_object import DataObject
from model.data_model import DataModel
from parser.object_parser import ObjectParser, ParsingError, ValidationError


class TestModelAndParser(unittest.TestCase):

    def setUp(self):
        self.parser = ObjectParser()
        self.model = DataModel()

    def test_parse_valid_with_quality(self):
        obj = self.parser.parse('"Борщ" 250.50 12:30 excellent')
        self.assertEqual(obj.name, "Борщ")
        self.assertAlmostEqual(obj.price, 250.50)
        self.assertEqual(obj.cook_time, time(12, 30))
        self.assertEqual(obj.quality, "excellent")

    def test_parse_valid_default_quality(self):
        obj = self.parser.parse('"Суп" 180.00 10:00')
        self.assertEqual(obj.quality, "normal")

    def test_parse_invalid_price(self):
        with self.assertRaises(ValidationError):
            self.parser.parse('"Суп" abc 10:00')

    def test_parse_invalid_time(self):
        with self.assertRaises(ValidationError):
            self.parser.parse('"Суп" 100 25:00')

    def test_model_crud(self):
        o1 = self.parser.parse('"A" 100 10:00 good')
        o2 = self.parser.parse('"B" 200 11:00 bad')
        self.model.add(o1)
        self.model.add(o2)
        self.assertEqual(len(self.model.objects), 2)
        self.model.remove_by_index(0)
        self.assertEqual(len(self.model.objects), 1)
        self.assertEqual(self.model.objects[0].name, "B")

    def test_remove_by_condition(self):
        self.model.add(self.parser.parse('"A" 500 10:00 excellent'))
        self.model.add(self.parser.parse('"B" 1500 11:00 good'))
        self.model.add(self.parser.parse('"C" 800 09:30 bad'))
        removed = self.model.remove_by_condition("price", "<", 1000)
        self.assertEqual(removed, 2)
        self.assertEqual(len(self.model.objects), 1)
        self.assertEqual(self.model.objects[0].price, 1500)

    def test_data_object_to_tuple(self):
        obj = DataObject("Test", 100.5, time(14, 30), "excellent")
        expected = ("Test", 100.5, "14:30", "excellent")
        self.assertEqual(obj.to_tuple(), expected)

    def test_data_object_to_dict(self):
        obj = DataObject("Test", 100.5, time(14, 30), "good")
        expected = {
            "name": "Test",
            "price": 100.5,
            "cook_time": "14:30",
            "quality": "good"
        }
        self.assertEqual(obj.to_dict(), expected)


if __name__ == '__main__':
    unittest.main()