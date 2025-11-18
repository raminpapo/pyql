#!/usr/bin/env python3
"""
Compute SHA256 checksums for all generated documentation files
"""

import hashlib
import json
from pathlib import Path

def compute_sha256(file_path):
    """Compute SHA256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def main():
    docs_dir = Path('docs')
    checksums = {}

    print("Computing checksums for all documentation files...")

    # Get all markdown files
    md_files = list(docs_dir.rglob('*.md'))
    total = len(md_files)

    for i, md_file in enumerate(md_files, 1):
        try:
            rel_path = str(md_file.relative_to(docs_dir))
            checksum = compute_sha256(md_file)
            checksums[rel_path] = checksum

            if i % 100 == 0:
                print(f"  {i}/{total} files processed...")

        except Exception as e:
            print(f"Error processing {md_file}: {e}")

    print(f"\nCompleted: {len(checksums)} checksums computed")

    # Update manifest
    manifest_path = docs_dir / 'manifest.json'
    with open(manifest_path, 'r') as f:
        manifest = json.load(f)

    manifest['checksums'] = checksums
    manifest['checksum_count'] = len(checksums)

    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"Manifest updated with checksums")

    # Also create a separate checksums file
    with open(docs_dir / 'checksums.json', 'w') as f:
        json.dump(checksums, f, indent=2)

    print(f"Checksums file created: docs/checksums.json")

if __name__ == '__main__':
    main()
