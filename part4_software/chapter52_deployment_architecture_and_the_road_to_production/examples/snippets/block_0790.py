from pathlib import Path
import shutil


def copy_stopped_service_data(source: Path, destination: Path) -> None:
    if not source.is_dir():
        raise FileNotFoundError(f"Data directory does not exist: {source}")

    if destination.exists():
        raise FileExistsError(f"Backup destination already exists: {destination}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination)
