import hashlib
from pathlib import Path


def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)
                if not chunk:
                    break
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print(f"File not found: {path}")
    except PermissionError:
        print(f"Permission denied: {path}")
    except OSError as error:
        print(f"Error reading file: {error}")

    return None


def main():
    folder = Path(__file__).resolve().parent / "test"
    success = 0
    failed = 0

    print("FileWatch - SHA-256 File Scanner\n")

    if not folder.is_dir():
        print("Test folder not found.")
        return

    try:
        for file in sorted(folder.iterdir()):
            if file.is_symlink() or not file.is_file():
                continue

            result = hash_file(file)

            if result is not None:
                print(f"File: {file.name}")
                print(f"SHA-256: {result}\n")
                success += 1
            else:
                failed += 1

    except OSError as error:
        print(f"Error accessing folder: {error}")

    print("Scan Summary")
    print(f"Successful: {success}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    main()