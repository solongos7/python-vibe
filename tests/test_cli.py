import subprocess, sys

def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "src.cli", *args],
        capture_output=True, text=True
    )

def test_hello_default():
    p = run_cli("hello")
    assert "hello, world" in p.stdout

def test_hello_name():
    p = run_cli("hello", "--name", "kim")
    assert "hello, kim" in p.stdout
