"""Backup and restore CSV data."""
import shutil
from datetime import datetime
from pathlib import Path

def create_backup(source="data/expenses.csv", backup_dir="backups"):
    source_path = Path(source)
    if not source_path.exists():
        raise FileNotFoundError(f"Data file not found: {source_path}")
    folder = Path(backup_dir)
    folder.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    destination = folder / f"expenses_backup_{stamp}.csv"
    shutil.copy2(source_path, destination)
    return destination

def restore_backup(backup_file, destination="data/expenses.csv"):
    source = Path(backup_file)
    if not source.is_file():
        raise FileNotFoundError(f"Backup not found: {source}")
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    return target
