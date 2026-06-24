import importlib
import subprocess
import sys

def verify_and_install_packages(packages: list[str]) -> None:
    for pkg in packages:
        try:
            importlib.import_module(pkg)
        except ImportError:
            print(f"[*] Bootstrapping missing dependency: {pkg}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "--quiet"])

def initialize_environment() -> None:
    verify_and_install_packages(["pandas", "matplotlib", "numpy"])
