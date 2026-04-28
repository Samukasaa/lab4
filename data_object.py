#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель данных - объект предметной области."""

from datetime import time


class DataObject:
    """Представление объекта предметной области (Меню)."""

    def __init__(self, name: str, price: float, cook_time: time, quality: str = "normal"):
        self.name = name
        self.price = price
        self.cook_time = cook_time
        self.quality = quality

    def __str__(self) -> str:
        return f"{self.name} {self.price} {self.cook_time.strftime('%H:%M')} {self.quality}"

    def to_tuple(self) -> tuple:
        return (self.name, self.price, self.cook_time.strftime("%H:%M"), self.quality)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "price": self.price,
            "cook_time": self.cook_time.strftime("%H:%M"),
            "quality": self.quality
        }