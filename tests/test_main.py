from src.main import main


def test_main_returns_zero(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["main.py", "--hello", "Envda"])
    assert main() == 0
    captured = capsys.readouterr()
    assert "Hello, Envda!" in captured.out
