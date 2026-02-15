"""
@author: Steven Cao
This repo historically imported utils across training scripts. During curation,
utilities were split into `utils_deep_learning.py` and
`utils_traditional_learning.py`. This shim preserves the original import path
without changing experiment logic.
"""

from utils_deep_learning import *  # noqa: F401,F403
from utils_deep_learning import calculate_metrics as _calculate_metrics_dl
from utils_traditional_learning import (
    calculate_metrics as _calculate_metrics_traditional,
    case_by_case_analysis,
    create_directory,
    gettingInfoNN,
    gettingInfoXGBoost,
)


def calculate_metrics(*args, **kwargs):
    """Route metric calls to the expected implementation.

    Traditional scripts pass training/testing duration style arguments, while
    deep-learning callers use the deep utility signature.
    """
    if "durationTrain" in kwargs or "durationTest" in kwargs:
        return _calculate_metrics_traditional(*args, **kwargs)

    if len(args) >= 4:
        return _calculate_metrics_traditional(*args, **kwargs)

    if len(args) == 3:
        try:
            if abs(float(args[2])) > 1e-12:
                return _calculate_metrics_traditional(*args, **kwargs)
        except (TypeError, ValueError):
            pass

    return _calculate_metrics_dl(*args, **kwargs)
