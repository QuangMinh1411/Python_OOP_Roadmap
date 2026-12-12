"""Tầng mô hình miền (Domain Models) gồm `Contact` và `ContactBook`."""

from __future__ import annotations

from .contact import Contact
from .contact_book import ContactBook

__all__ = ["Contact", "ContactBook"]
