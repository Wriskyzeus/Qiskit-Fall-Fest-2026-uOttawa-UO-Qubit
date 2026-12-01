"""Qiskit Aer noise-model smoke checks."""

from qfest.noise import simple_model


def test_demo_noise_model_contains_gate_errors():
    """The local demo model should contain actual noise, not an ideal simulator."""
    model = simple_model()
    errors = model.to_dict().get("errors", [])
    assert errors
    assert any(error.get("type") == "qerror" for error in errors)
