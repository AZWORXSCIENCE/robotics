"""Educational computational examples for Virtual Sensors.

Concept ID: robotics.fundamentals.virtual-sensors
Version: 0.1.0
Scope: Idealized mathematical measurement models, bias, synthetic perturbations,
uniform quantization, rectangular quantization uncertainty (GUM), discrete
sampling, range clamping, missing observations, and seeded Gaussian noise.
Strictly non-operational; no hardware interfaces or sensing pipelines.
"""

from __future__ import annotations

import math
import random
from typing import Dict, List, Optional, Sequence, Union

MAX_SAMPLES = 500


def _validate_finite_number(value: object, name: str) -> float:
    """Validate that value is a real finite number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def quantize_value(value: float, resolution: float) -> float:
    """Quantize a scalar value to the nearest multiple of resolution (round-half-to-even)."""
    val = _validate_finite_number(value, "value")
    res = _validate_finite_number(resolution, "resolution")
    if res <= 0.0:
        raise ValueError(f"resolution must be strictly positive, got {res}.")
    return round(val / res) * res


def quantization_standard_uncertainty(resolution: float) -> float:
    """Compute rectangular-distribution standard uncertainty delta / (2 * sqrt(3))."""
    res = _validate_finite_number(resolution, "resolution")
    if res <= 0.0:
        raise ValueError(f"resolution must be strictly positive, got {res}.")
    return res / (2.0 * math.sqrt(3.0))


def observe_scalar_deterministic(
    true_value: float,
    bias: float = 0.0,
    perturbation: float = 0.0,
    resolution: Optional[float] = None,
    min_range: Optional[float] = None,
    max_range: Optional[float] = None,
    is_missing: bool = False,
) -> Optional[float]:
    """Generate a deterministic virtual scalar observation from an underlying state."""
    x = _validate_finite_number(true_value, "true_value")
    b = _validate_finite_number(bias, "bias")
    eps = _validate_finite_number(perturbation, "perturbation")
    if not isinstance(is_missing, bool):
        raise TypeError("is_missing must be a boolean.")

    low = None if min_range is None else _validate_finite_number(min_range, "min_range")
    high = None if max_range is None else _validate_finite_number(max_range, "max_range")
    if low is not None and high is not None and low > high:
        raise ValueError(f"min_range ({low}) cannot exceed max_range ({high}).")
    if resolution is not None:
        res = _validate_finite_number(resolution, "resolution")
        if res <= 0.0:
            raise ValueError(f"resolution must be strictly positive, got {res}.")
    else:
        res = None

    if is_missing:
        return None

    y = x + b + eps
    if res is not None:
        y = quantize_value(y, res)
    if low is not None and y < low:
        y = low
    if high is not None and y > high:
        y = high
    return y


def observe_vector_2d_deterministic(
    true_point: Sequence[float],
    bias: Sequence[float] = (0.0, 0.0),
    perturbation: Sequence[float] = (0.0, 0.0),
    resolution: Optional[float] = None,
) -> List[float]:
    """Generate a deterministic virtual 2D vector observation."""
    for seq, label in ((true_point, "true_point"), (bias, "bias"), (perturbation, "perturbation")):
        if not isinstance(seq, (list, tuple)) or len(seq) != 2:
            raise ValueError(f"{label} must be a 2-element sequence.")
    obs_x = observe_scalar_deterministic(
        true_point[0], bias=bias[0], perturbation=perturbation[0], resolution=resolution
    )
    obs_y = observe_scalar_deterministic(
        true_point[1], bias=bias[1], perturbation=perturbation[1], resolution=resolution
    )
    assert obs_x is not None and obs_y is not None
    return [obs_x, obs_y]


def summarize_measurement_series(
    true_value: float,
    observations: Sequence[Optional[float]],
) -> Dict[str, Union[int, float]]:
    """Summarize accuracy, bias, precision (sample std), RMSE, and missing counts."""
    x_true = _validate_finite_number(true_value, "true_value")
    if not isinstance(observations, (list, tuple)) or len(observations) == 0:
        raise ValueError("observations must be a non-empty sequence.")
    if len(observations) > MAX_SAMPLES:
        raise ValueError(f"observations length exceeds bound {MAX_SAMPLES}.")

    valid: List[float] = []
    missing_count = 0
    for idx, obs in enumerate(observations):
        if obs is None:
            missing_count += 1
        else:
            valid.append(_validate_finite_number(obs, f"observations[{idx}]"))

    if len(valid) == 0:
        raise ValueError("observations must contain at least one non-missing value.")

    n = len(valid)
    mean_obs = sum(valid) / n
    empirical_bias = mean_obs - x_true
    if n >= 2:
        variance = sum((y - mean_obs) ** 2 for y in valid) / (n - 1)
        sample_std = math.sqrt(variance)
    else:
        sample_std = 0.0
    rmse = math.sqrt(sum((y - x_true) ** 2 for y in valid) / n)
    return {
        "total_samples": len(observations),
        "valid_count": n,
        "missing_count": missing_count,
        "mean_observation": mean_obs,
        "empirical_bias": empirical_bias,
        "sample_std": sample_std,
        "rmse": rmse,
    }


def sample_uniform_signal(
    values: Sequence[float],
    sample_stride: int,
) -> List[float]:
    """Uniformly subsample a bounded synthetic signal with integer stride >= 1."""
    if not isinstance(values, (list, tuple)):
        raise TypeError("values must be a list or tuple.")
    if len(values) > MAX_SAMPLES:
        raise ValueError(f"values length exceeds bound {MAX_SAMPLES}.")
    if isinstance(sample_stride, bool) or not isinstance(sample_stride, int):
        raise TypeError("sample_stride must be an integer.")
    if sample_stride <= 0:
        raise ValueError(f"sample_stride must be >= 1, got {sample_stride}.")
    cleaned = [_validate_finite_number(v, f"values[{i}]") for i, v in enumerate(values)]
    return cleaned[::sample_stride]


def observe_seeded_gaussian_series(
    true_value: float,
    n_samples: int,
    bias: float,
    noise_std: float,
    seed: int,
) -> List[float]:
    """Generate a reproducible synthetic Gaussian observation sequence via local RNG."""
    x_true = _validate_finite_number(true_value, "true_value")
    b = _validate_finite_number(bias, "bias")
    sigma = _validate_finite_number(noise_std, "noise_std")
    if sigma < 0.0:
        raise ValueError(f"noise_std must be non-negative, got {sigma}.")
    if isinstance(n_samples, bool) or not isinstance(n_samples, int):
        raise TypeError("n_samples must be an integer.")
    if n_samples < 1 or n_samples > MAX_SAMPLES:
        raise ValueError(f"n_samples must be between 1 and {MAX_SAMPLES}, got {n_samples}.")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise TypeError("seed must be an integer.")

    rng = random.Random(seed)
    if sigma == 0.0:
        return [x_true + b for _ in range(n_samples)]
    return [x_true + b + rng.gauss(0.0, sigma) for _ in range(n_samples)]
