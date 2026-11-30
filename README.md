# FileWatch — File Integrity Monitor

A Python-based file integrity monitoring project developed as part of the SkillMe Cybersecurity Internship.

## Week 1 — Hashing Files in Python

### Objective

Implement a reusable SHA-256 file hashing function to establish the foundation for a file integrity monitoring system.

### Features

- SHA-256 cryptographic hashing
- Binary file reading
- Memory-efficient 4096-byte chunk processing
- Directory traversal
- Missing and unreadable file handling
- Automated unit testing

### Technologies

- Python 3
- hashlib
- pathlib
- unittest
- unittest.mock

### Project Structure

- `hash_files.py` — File hashing implementation
- `test.py` — Automated unit tests
- `test_folder/` — Sample files
- `README.md` — Project documentation

### Usage

Run the file hashing program:

```bash
python hash_files.py
```

Execute the automated tests:

```bash
python -m unittest test -v
```

### Security Concepts Covered

- File integrity
- Cryptographic hashing
- SHA-256
- Deterministic hashing
- Avalanche effect
- Exception handling

### Legal and Ethical Notice

This project is intended for educational purposes and authorized file integrity monitoring only. Users must ensure they have appropriate permission to access and monitor the files being processed.

### Project Roadmap

- Week 1: Hashing Files in Python
- Week 2: Baseline and Change Detection
- Week 3: Continuous Monitoring and Alerts
- Week 4: Integrity Report and Dashboard