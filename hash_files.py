
import hashlib
from pathlib import Path

CHUNK_SIZE = 4096


def hash_file(path):
    """Calculate the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(CHUNK_SIZE)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")

    except PermissionError:
        print(f"[ERROR] Permission denied: {path}")

    except OSError as error:
        print(f"[ERROR] Cannot read {path}: {error}")

    return None


def main():
    folder = Path(__file__).resolve().parent / "test"

    print("=" * 75)
    print("          FileWatch - File Integrity Monitor")
    print("                 SHA-256 File Scanner")
    print("=" * 75)

    if not folder.is_dir():
        print("[ERROR] Test folder not found.")
        return

    success = 0
    failed = 0

    try:
        files = sorted(folder.iterdir())
    except OSError as error:
        print(f"[ERROR] Cannot access test folder: {error}")
        return

    for file in files:

        # Skip directories and symbolic links
        if file.is_symlink() or not file.is_file():
            continue

        hash_value = hash_file(file)

        if hash_value is not None:
            print(f"\nFile    : {file.name}")
            print(f"SHA-256 : {hash_value}")
            print("-" * 75)

            success += 1
        else:
            failed += 1

    print("\nScan Summary")
    print(f"Successfully hashed : {success}")
    print(f"Failed              : {failed}")
    print("=" * 75)


if __name__ == "__main__":
    main()
