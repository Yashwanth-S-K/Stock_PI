import signal
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def launch(script_path):
    return subprocess.Popen([sys.executable, str(script_path)], cwd=ROOT)


def main():
    backend = launch(ROOT / "apps" / "Backend" / "Backend.py")
    frontend = launch(ROOT / "main.py")
    processes = [backend, frontend]

    def shutdown(*_args):
        for process in processes:
            if process.poll() is None:
                process.terminate()
        for process in processes:
            if process.poll() is None:
                process.wait(timeout=5)

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    try:
        while True:
            if any(process.poll() is not None for process in processes):
                break
            time.sleep(1)
    finally:
        shutdown()


if __name__ == "__main__":
    main()
