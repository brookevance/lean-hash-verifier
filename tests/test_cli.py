from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_e203c2():
    raw = [" delta ", "amber\n", "  ", "alpha"]
    assert process_data(raw) == ["delta", "amber", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
