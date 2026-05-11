from pathlib import Path

from envda.app import run


def test_run_writes_output_file(tmp_path: Path):
    output_file = tmp_path / "output.txt"
    result = run(message="Tester", output=output_file)

    assert result == 0
    assert output_file.exists()
    assert output_file.read_text(encoding="utf-8") == "Hello, Tester! This is the envda project.\n"
