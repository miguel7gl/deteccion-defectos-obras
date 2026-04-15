"""
Reorganiza el dataset de imágenes de:
  data/Positive/*.jpg  →  data/raw/defecto/<uuid>.jpg
  data/Negative/*.jpg  →  data/raw/sin_defecto/<uuid>.jpg

Uso:
  python reorganize_dataset.py
  python reorganize_dataset.py --source mi_carpeta --dest otra_carpeta
"""

import os
import shutil
import uuid
import argparse
from pathlib import Path

# ── Configuración por defecto ────────────────────────────────────────────────
DEFAULT_SOURCE = "data"       # carpeta raíz con Positive/ y Negative/
DEFAULT_DEST   = "data/raw"   # carpeta destino

FOLDER_MAP = {
    "Positive": "defecto",
    "Negative": "sin_defecto",
}

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"}

# ────────────────────────────────────────────────────────────────────────────

def reorganize(source_dir: str, dest_dir: str, dry_run: bool = False):
    source = Path(source_dir)
    dest   = Path(dest_dir)

    total_copied = 0
    total_skipped = 0

    for src_folder, dst_folder in FOLDER_MAP.items():
        src_path = source / src_folder
        dst_path = dest / dst_folder

        if not src_path.exists():
            print(f"⚠️  Carpeta no encontrada, saltando: {src_path}")
            continue

        if not dry_run:
            dst_path.mkdir(parents=True, exist_ok=True)

        images = [f for f in src_path.iterdir()
                  if f.is_file() and f.suffix.lower() in VALID_EXTENSIONS]

        print(f"\n📂  {src_folder}  →  {dst_folder}  ({len(images)} imágenes)")

        for img_path in images:
            ext      = img_path.suffix.lower()
            new_name = f"{uuid.uuid4().hex}{ext}"   # nombre único aleatorio
            dst_file = dst_path / new_name

            if not dry_run:
                shutil.copy2(img_path, dst_file)

            total_copied += 1
            if total_copied <= 5 or dry_run:   # muestra solo los primeros 5
                print(f"   {img_path.name}  →  {new_name}")

        if len(images) > 5 and not dry_run:
            print(f"   ... y {len(images) - 5} más")

        total_skipped_folder = sum(
            1 for f in src_path.iterdir()
            if f.is_file() and f.suffix.lower() not in VALID_EXTENSIONS
        )
        if total_skipped_folder:
            print(f"   ⚠️  {total_skipped_folder} archivos ignorados (extensión no válida)")
            total_skipped += total_skipped_folder

    print(f"\n✅  Listo. {total_copied} imágenes copiadas", end="")
    if total_skipped:
        print(f" | {total_skipped} archivos ignorados", end="")
    print(f"\n📁  Destino: {dest.resolve()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reorganiza dataset de imágenes con nombres UUID.")
    parser.add_argument("--source",  default=DEFAULT_SOURCE, help="Carpeta raíz con Positive/ y Negative/")
    parser.add_argument("--dest",    default=DEFAULT_DEST,   help="Carpeta destino (data/raw por defecto)")
    parser.add_argument("--dry-run", action="store_true",    help="Simula sin copiar nada")
    args = parser.parse_args()

    if args.dry_run:
        print("🔍  MODO DRY-RUN — no se copiará nada\n")

    reorganize(args.source, args.dest, dry_run=args.dry_run)
