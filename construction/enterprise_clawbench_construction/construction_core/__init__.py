"""Self-contained construction helpers vendored for EnterpriseClawBench."""

from __future__ import annotations

from . import eval_task_enrichment as _eval_task_enrichment
from . import extract_turns as _extract_turns
from . import kept_task_pack as _kept_task_pack
from . import pipeline as _pipeline
from . import segment_instances as _segment_instances


def cleaning_pipeline():
    return _pipeline


def eval_task_enrichment():
    return _eval_task_enrichment


def kept_task_pack():
    return _kept_task_pack


def pipeline_script(script_name: str):
    if script_name == "01_extract_turns.py":
        return _extract_turns
    if script_name == "02_segment_instances.py":
        return _segment_instances
    raise FileNotFoundError(script_name)
