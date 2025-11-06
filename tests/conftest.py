"""Pytest configuration helpers for this project.

Ensure the project root is on sys.path so tests can import the `app` package
when pytest is run from the project root or from other locations.
"""
import os
import sys


# Insert project root (one level up from tests/) at the front of sys.path.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
