"""Expose the per-PRD event ledger through the existing metric plugin registry."""
import json
from pathlib import Path

NAME = 'flow_metrics'
REQUIRES = ['prd_dirs']
FIELDS = ['flow_metrics']
ORDER = 55


def collect(ctx):
    out = {}
    for directory in ctx['prd_dirs']:
        path = Path(directory) / 'process/metrics.json'
        pid = Path(directory).name
        try:
            value = json.loads(path.read_text()) if path.is_file() else None
            if value is not None and value.get('schema') != 'sep-flow-metrics/v1':
                value = None
            out[pid] = {'flow_metrics': value}
            if value is None:
                out[pid]['_skipped'] = {'flow_metrics': '缺当前流程自动留痕指标，不能由final文件推断真人接受'}
        except (ValueError, OSError, AttributeError):
            out[pid] = {'flow_metrics': None,
                        '_skipped': {'flow_metrics': '自动留痕指标损坏，未计算'}}
    return out
