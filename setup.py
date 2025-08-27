"""
Setup script for CELEC Flow Prediction Project (Python 3.11 forced)
Automates environment setup and dependency installation using Python 3.11
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f" {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f" {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f" Error during {description}:")
        print(f"Command: {command}")
        print(f"Error: {e.stderr}")
        return None

def which(cmd):
    """Return True if command exists in PATH"""
    from shutil import which as _which
    return _which(cmd) is not None

def find_python311():
    """
    Find a Python 3.11 executable, preferring:
    - Windows: 'py -3.11' (Python Launcher), fallback to 'python3.11'
    - Unix/macOS: 'python3.11', fallback to 'py -3.11' if available
    Returns the command string to invoke Python 3.11, or None if not found.
    """
    system = platform.system()
    candidates = []
    if system == "Windows":
        candidates = ["py -3.11", "python3.11", "python311"]
    else:
        candidates = ["python3.11", "python311", "py -3.11"]

    for cmd in candidates:
        # Probe the command
        probe = subprocess.run(f'{cmd} -c "import sys; print(sys.version_info[:2])"',
                               shell=True, capture_output=True, text=True)
        if probe.returncode == 0 and "(3, 11)" in probe.stdout:
            return cmd
    return None

def ensure_python311():
    """Ensure Python 3.11 is available; print helpful hints otherwise."""
    cmd = find_python311()
    if cmd:
        print(f" Using Python 3.11 via: {cmd}")
        return cmd

    system = platform.system()
    print("\n ERROR: No se encontró Python 3.11 en tu sistema.")
    if system == "Windows":
        print(" - Instala Python 3.11 desde https://www.python.org/downloads/")
        print(" - Asegúrate de marcar 'Add python.exe to PATH' o usa el Python Launcher (py).")
        print(" - Luego verifica con: py -3.11 --version")
    elif system == "Darwin":
        print(" - En macOS con Homebrew:  brew install python@3.11")
        print(" - Luego verifica con: python3.11 --version")
    else:
        print(" - En Linux (ejemplos):")
        print("   * Debian/Ubuntu (PPA deadsnakes): sudo add-apt-repository ppa:deadsnakes/ppa && sudo apt update && sudo apt install python3.11 python3.11-venv")
        print("   * Fedora: sudo dnf install python3.11")
        print(" - Luego verifica con: python3.11 --version")
    sys.exit(1)

def check_venv_is_py311(venv_python):
    """Verify the venv's python is 3.11"""
    probe = subprocess.run(f'"{venv_python}" -c "import sys; print(sys.version_info[:2])"',
                           shell=True, capture_output=True, text=True)
    if probe.returncode != 0 or "(3, 11)" not in probe.stdout:
        print(" ERROR: El entorno virtual no está usando Python 3.11.")
        print(f"  Detectado: {probe.stdout.strip() or 'desconocido'}")
        print("  Borra el venv existente y vuelve a ejecutar este script.")
        sys.exit(1)

def setup_project():
    """Main setup function"""
    print(" CELEC Flow Prediction Project Setup (Forced Python 3.11)")
    print("=" * 60)

    # 1) Asegurar Python 3.11
    py311 = ensure_python311()

    # 2) Crear directorios
    directories = [
        "data/raw", "data/processed", "data/interim", "data/external",
        "models", "reports/figures", "docs", "references"
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print(" Project directories created")

    # 3) Configurar rutas del venv
    venv_name = "celec_env"
    if platform.system() == "Windows":
        venv_python = f"{venv_name}/Scripts/python.exe"
        activate_script = f"{venv_name}\\Scripts\\activate"
    else:
        venv_python = f"{venv_name}/bin/python"
        activate_script = f"source {venv_name}/bin/activate"

    # 4) Crear venv con Python 3.11 si no existe
    if not Path(venv_python).exists():
        print(" Creating virtual environment with Python 3.11...")
        ok = run_command(f'{py311} -m venv "{venv_name}"', "Virtual environment creation")
        if ok is None:
            sys.exit(1)
    else:
        print(" Virtual environment already exists")

    # 5) Verificar que el venv usa Python 3.11 (si existía antes o recién creado)
    check_venv_is_py311(venv_python)

    # 6) Instalar dependencias con el Python del venv (3.11)
    pip_command = f'"{venv_python}" -m pip'
    run_command(f"{pip_command} install --upgrade pip", "Pip upgrade")
    if Path("requirements.txt").exists():
        run_command(f'{pip_command} install -r "requirements.txt"', "Dependencies installation")
    else:
        print(" Warning: requirements.txt no existe; omitiendo instalación de dependencias")

    # 7) Probar entorno
    if Path("test_environment.py").exists():
        run_command(f'"{venv_python}" test_environment.py', "Environment testing")
    else:
        print(" Warning: test_environment.py no existe; omitiendo prueba")

    # 8) Mensaje final
    print("\n Setup completed successfully with Python 3.11!")
    print("\n Next steps:")
    print(f"1. Activate virtual environment: {activate_script}")
    print("2. Download data: python src/data/download_retrospective.py")
    print("3. Train model: python src/models/data_analysis.py")
    print("4. (Optional) Run MLflow: python run_with_mlflow.py")
    print("\n For more details, see README.md")

if __name__ == "__main__":
    setup_project()
