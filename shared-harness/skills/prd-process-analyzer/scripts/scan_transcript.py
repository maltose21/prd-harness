#!/usr/bin/env python3
"""Compatibility CLI wrapper for prd-process-analyzer transcript scanning.

The implementation lives in the `prd_process_analyzer` package next to this
file so scanner logic can be imported and tested without shelling out.
"""

from prd_process_analyzer.cli import main, parse_cli, run
from prd_process_analyzer.scanner import scan_file, scan_paths
from prd_process_analyzer.summary import build_summary

__all__ = ['build_summary', 'main', 'parse_cli', 'run', 'scan_file', 'scan_paths']


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    main()
