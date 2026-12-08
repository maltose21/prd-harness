"""Consistent UTF-8 output for redirected Windows/Unix CLI sessions."""
import sys


def configure_io():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError):
            pass
