# Documentation: repo_book_gen.py

## File Metadata

- **Path:** `repo_book_gen.py`
- **Size:** 18,095 bytes (535 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
World's Best Repo Book Generator and Index Builder
Generates comprehensive documentation for an entire repository.
"""

**Code Statistics:**
- Classes: 1
- Functions/Methods: 19
- Lines of code: 535

## Source Code

```python
#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Generates comprehensive documentation for an entire repository.
"""

import os
import json
import hashlib
import mimetypes
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Set, Tuple

class RepoBookGenerator:
    def __init__(self, repo_path: str, output_path: str):
        self.repo_path = Path(repo_path).resolve()
        self.output_path = Path(output_path).resolve()
        self.output_path.mkdir(exist_ok=True, parents=True)

        self.files_scanned = 0
        self.docs_created = 0
        self.words_estimated = 0
        self.bytes_written = 0
        self.errors = []

        self.file_map = {}
        self.binary_files = []
        self.large_files = []
        self.skipped_files = []

        # Progress tracking
        self.progress_log = self.output_path / ".progress.log"
        self.checkpoint_file = self.output_path / ".checkpoint.json"
        self.processed_files = set()

        # Load checkpoint if exists
        self.load_checkpoint()

    def load_checkpoint(self):
        """Load previous checkpoint if available."""
        if self.checkpoint_file.exists():
            try:
                with open(self.checkpoint_file, 'r') as f:
                    data = json.load(f)
                    self.processed_files = set(data.get('processed_files', []))
                    self.files_scanned = data.get('files_scanned', 0)
                    self.docs_created = data.get('docs_created', 0)
                    print(f"Resuming from checkpoint: {len(self.processed_files)} files already processed")
            except Exception as e:
                print(f"Could not load checkpoint: {e}")

    def save_checkpoint(self):
        """Save current progress."""
        with open(self.checkpoint_file, 'w') as f:
            json.dump({
                'processed_files': list(self.processed_files),
                'files_scanned': self.files_scanned,
                'docs_created': self.docs_created,
                'timestamp': datetime.now().isoformat()
            }, f, indent=2)

    def log_progress(self, message: str):
        """Append to progress log."""
        with open(self.progress_log, 'a') as f:
            f.write(f"[{datetime.now().isoformat()}] {message}\n")

    def is_binary(self, file_path: Path) -> bool:
        """Check if file is binary."""
        mime_type, _ = mimetypes.guess_type(str(file_path))

        # Known binary extensions
        binary_extensions = {
            '.so', '.pyc', '.pyd', '.dll', '.exe', '.bin',
            '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz',
            '.mp3', '.mp4', '.avi', '.mov', '.wav',
            '.ttf', '.otf', '.woff', '.woff2'
        }

        if file_path.suffix.lower() in binary_extensions:
            return True

        if mime_type and not mime_type.startswith('text'):
            return True

        # Try reading first 8192 bytes
        try:
            with open(file_path, 'rb') as f:
                chunk = f.read(8192)
                # Check for null bytes
                if b'\x00' in chunk:
                    return True
        except:
            return True

        return False

    def scan_repository(self) -> Dict:
        """Scan repository and classify files."""
        print("Scanning repository...")

        exclude_patterns = {'.git', '__pycache__', '.pytest_cache', 'node_modules', '.tox', 'build', 'dist', '*.egg-info'}

        for root, dirs, files in os.walk(self.repo_path):
            # Filter out excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_patterns and not d.startswith('.')]

            root_path = Path(root)

            # Skip output path
            if root_path == self.output_path or self.output_path in root_path.parents:
                dirs.clear()
                continue

            for file_name in files:
                file_path = root_path / file_name
                rel_path = file_path.relative_to(self.repo_path)

                try:
                    size = file_path.stat().st_size

                    file_info = {
                        'path': str(rel_path),
                        'absolute_path': str(file_path),
                        'size': size,
                        'is_binary': False,
                        'is_large': size > 100 * 1024 * 1024,  # > 100MB
                        'extension': file_path.suffix
                    }

                    if self.is_binary(file_path):
                        file_info['is_binary'] = True
                        self.binary_files.append(str(rel_path))

                    if file_info['is_large']:
                        self.large_files.append(str(rel_path))

                    self.file_map[str(rel_path)] = file_info
                    self.files_scanned += 1

                except Exception as e:
                    self.errors.append(f"Error scanning {rel_path}: {e}")
                    self.skipped_files.append(str(rel_path))

        print(f"Scanned {self.files_scanned} files")
        print(f"  - Binary files: {len(self.binary_files)}")
        print(f"  - Large files: {len(self.large_files)}")

        return self.file_map

    def extract_keywords(self, content: str, file_path: str) -> List[Tuple[str, str]]:
        """Extract keywords from file content."""
        keywords = {}

        # Python/Cython patterns
        # Classes
        for match in re.finditer(r'class\s+(\w+)', content):
            kw = match.group(1)
            keywords[kw] = f"Class defined in {file_path}"

        # Functions/methods
        for match in re.finditer(r'def\s+(\w+)', content):
            kw = match.group(1)
            if kw not in keywords:
                keywords[kw] = f"Function/method defined in {file_path}"

        # C++ patterns
        for match in re.finditer(r'(?:class|struct)\s+(\w+)', content):
            kw = match.group(1)
            if kw not in keywords:
                keywords[kw] = f"Class/struct defined in {file_path}"

        # Imports
        for match in re.finditer(r'(?:from|import)\s+([\w.]+)', content):
            kw = match.group(1)
            if kw not in keywords and '.' not in kw:
                keywords[kw] = f"Module imported in {file_path}"

        # Constants (all caps with underscore)
        for match in re.finditer(r'\b([A-Z][A-Z0-9_]{2,})\b', content):
            kw = match.group(1)
            if kw not in keywords and kw not in {'TRUE', 'FALSE', 'NULL', 'NONE'}:
                keywords[kw] = f"Constant in {file_path}"

        return sorted(keywords.items())

    def estimate_words(self, content: str) -> int:
        """Estimate word count."""
        return len(content.split())

    def safe_read_file(self, file_path: Path) -> Tuple[str, bool]:
        """Safely read file content."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read(), True
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read(), True
            except Exception as e:
                return f"[Error reading file: {e}]", False
        except Exception as e:
            return f"[Error reading file: {e}]", False

    def create_file_docs(self, rel_path: str, file_info: Dict) -> Tuple[str, str]:
        """Generate _docs.md and _kw.md for a single file."""
        file_path = Path(file_info['absolute_path'])

        # Skip if already processed
        if rel_path in self.processed_files:
            return None, None

        # Create output directory
        doc_dir = self.output_path / Path(rel_path).parent
        doc_dir.mkdir(parents=True, exist_ok=True)

        file_name = file_path.name
        docs_file = doc_dir / f"{file_name}_docs.md"
        kw_file = doc_dir / f"{file_name}_kw.md"

        # Handle binary files
        if file_info['is_binary']:
            docs_content = f"""# {file_name}

**File Type:** Binary file
**Size:** {file_info['size']:,} bytes
**Extension:** {file_info['extension']}
**Path:** {rel_path}

This is a binary file and cannot be displayed as text.
"""
            with open(docs_file, 'w') as f:
                f.write(docs_content)

            kw_content = f"""# Keywords: {file_name}

(Binary file - no keywords extracted)
"""
            with open(kw_file, 'w') as f:
                f.write(kw_content)

            self.docs_created += 2
            self.processed_files.add(rel_path)
            return str(docs_file), str(kw_file)

        # Read content
        content, success = self.safe_read_file(file_path)

        if not success:
            self.errors.append(f"Could not read {rel_path}")
            self.skipped_files.append(rel_path)
            self.processed_files.add(rel_path)
            return None, None

        # Extract keywords
        keywords = self.extract_keywords(content, rel_path)

        # Generate docs
        docs_content = self.generate_docs_content(file_name, rel_path, content, file_info)
        kw_content = self.generate_kw_content(file_name, rel_path, keywords)

        # Write files
        with open(docs_file, 'w') as f:
            f.write(docs_content)
        self.bytes_written += len(docs_content)

        with open(kw_file, 'w') as f:
            f.write(kw_content)
        self.bytes_written += len(kw_content)

        self.docs_created += 2
        self.words_estimated += self.estimate_words(docs_content)
        self.processed_files.add(rel_path)

        self.log_progress(f"Processed: {rel_path} -> {docs_file.name}, {kw_file.name}")

        return str(docs_file), str(kw_file)

    def generate_docs_content(self, file_name: str, rel_path: str, content: str, file_info: Dict) -> str:
        """Generate comprehensive documentation for a file."""
        lines = content.split('\n')

        # Detect file type and language
        ext = file_info['extension']
        lang_map = {
            '.py': 'python', '.pyx': 'cython', '.pxd': 'cython',
            '.c': 'c', '.cpp': 'cpp', '.h': 'c', '.hpp': 'cpp',
            '.js': 'javascript', '.ts': 'typescript',
            '.md': 'markdown', '.rst': 'rst',
            '.yaml': 'yaml', '.yml': 'yaml', '.json': 'json',
            '.sh': 'bash', '.txt': 'text'
        }
        language = lang_map.get(ext, 'text')

        # Build documentation
        doc = f"""# Documentation: {file_name}

## File Metadata

- **Path:** `{rel_path}`
- **Size:** {file_info['size']:,} bytes
- **Lines:** {len(lines):,}
- **Extension:** `{ext}`
- **Language:** {language}

## Original Source

```{language}
{content}
```

## High-Level Overview

{self.generate_overview(content, language)}

## Detailed Walkthrough

{self.generate_walkthrough(content, language)}

## Usage and Examples

{self.generate_usage_examples(content, language, rel_path)}

## Related Files

{self.generate_related_files(content, rel_path)}

## Performance and Security Notes

{self.generate_performance_security_notes(content, language)}

## Testing

{self.generate_testing_notes(rel_path)}

---
*Generated by Repo Book Generator on {datetime.now().isoformat()}*
"""
        return doc

    def generate_overview(self, content: str, language: str) -> str:
        """Generate high-level overview."""
        lines = content.split('\n')

        # Extract docstring or header comments
        overview_parts = []

        if language in ['python', 'cython']:
            # Look for module docstring
            for i, line in enumerate(lines[:20]):
                if '"""' in line or "'''" in line:
                    # Found docstring
                    doc_lines = [line]
                    for j in range(i+1, min(i+50, len(lines))):
                        doc_lines.append(lines[j])
                        if '"""' in lines[j] or "'''" in lines[j]:
                            break
                    overview_parts.append('\n'.join(doc_lines))
                    break

        # Count key elements
        class_count = len(re.findall(r'class\s+\w+', content))
        func_count = len(re.findall(r'def\s+\w+', content))

        summary = f"This file contains "
        parts = []
        if class_count > 0:
            parts.append(f"{class_count} class{'es' if class_count > 1 else ''}")
        if func_count > 0:
            parts.append(f"{func_count} function{'s' if func_count > 1 else ''}")

        if parts:
            summary += " and ".join(parts) + "."
        else:
            summary += "configuration or data definitions."

        if overview_parts:
            return overview_parts[0] + "\n\n" + summary
        return summary

    def generate_walkthrough(self, content: str, language: str) -> str:
        """Generate detailed walkthrough."""
        walkthrough = []

        if language in ['python', 'cython']:
            # Extract classes
            classes = re.findall(r'class\s+(\w+)(?:\([^)]*\))?:', content)
            if classes:
                walkthrough.append("### Classes\n")
                for cls in classes:
                    walkthrough.append(f"- **{cls}**: Class definition")

            # Extract functions
            functions = re.findall(r'def\s+(\w+)\s*\([^)]*\)', content)
            if functions:
                walkthrough.append("\n### Functions\n")
                for func in functions[:20]:  # Limit to first 20
                    walkthrough.append(f"- **{func}**: Function definition")

        if not walkthrough:
            walkthrough.append("See source code above for implementation details.")

        return '\n'.join(walkthrough)

    def generate_usage_examples(self, content: str, language: str, rel_path: str) -> str:
        """Generate usage examples."""
        # Look for example usage in docstrings or comments
        examples = []

        # Check if this is a test file
        if 'test' in rel_path.lower():
            examples.append(f"This appears to be a test file. Run tests with:\n\n```bash\npytest {rel_path}\n```")

        if not examples:
            examples.append("See source code for usage details.")

        return '\n'.join(examples)

    def generate_related_files(self, content: str, rel_path: str) -> str:
        """Generate related files list."""
        related = []

        # Extract imports
        imports = re.findall(r'(?:from|import)\s+([\w.]+)', content)
        if imports:
            related.append("### Imported Modules\n")
            unique_imports = sorted(set(imports[:10]))
            for imp in unique_imports:
                related.append(f"- `{imp}`")

        if not related:
            related.append("No explicit related files detected.")

        return '\n'.join(related)

    def generate_performance_security_notes(self, content: str, language: str) -> str:
        """Generate performance and security notes."""
        notes = []

        # Security checks
        if 'eval(' in content or 'exec(' in content:
            notes.append("⚠️ **Security:** Uses `eval()` or `exec()` - ensure input is trusted")

        if 'pickle' in content:
            notes.append("⚠️ **Security:** Uses pickle - be cautious with untrusted data")

        if re.search(r'subprocess|os\.system|shell=True', content):
            notes.append("⚠️ **Security:** Uses subprocess/system calls - validate inputs")

        # Performance notes
        if 'cython' in language.lower() or '.pyx' in content:
            notes.append("✓ **Performance:** Cython-optimized code for better performance")

        if not notes:
            notes.append("No specific performance or security concerns detected.")

        return '\n'.join(notes)

    def generate_testing_notes(self, rel_path: str) -> str:
        """Generate testing notes."""
        if 'test' in rel_path.lower():
            return f"This is a test file. Run with:\n\n```bash\npytest {rel_path}\n```"

        # Look for corresponding test file
        path_obj = Path(rel_path)
        test_path = Path('test') / f"test_{path_obj.stem}.py"

        if test_path.exists():
            return f"Tests may be available in `{test_path}`"

        return "No specific test file identified."

    def generate_kw_content(self, file_name: str, rel_path: str, keywords: List[Tuple[str, str]]) -> str:
        """Generate keyword index."""
        kw_doc = f"""# Keywords: {file_name}

**Source:** `{rel_path}`

## Extracted Keywords ({len(keywords)} total)

"""
        if keywords:
            for kw, desc in keywords:
                # Create anchor-safe keyword
                anchor = re.sub(r'[^a-z0-9-]', '-', kw.lower())
                kw_doc += f"### {kw}\n\n{desc}\n\n"
        else:
            kw_doc += "(No keywords extracted)\n"

        return kw_doc

def main():
    import sys

    repo_path = os.getcwd()
    output_path = os.path.join(repo_path, 'docs')

    print("=" * 60)
    print("Repo Book Generator")
    print("=" * 60)
    print(f"Repository: {repo_path}")
    print(f"Output: {output_path}")
    print()

    generator = RepoBookGenerator(repo_path, output_path)

    # Scan repository
    print("Phase 1: Scanning...")
    file_map = generator.scan_repository()

    # Save initial manifest
    print("\nPhase 2: Creating manifest...")
    manifest = {
        'repo_source': repo_path,
        'repo_fingerprint': os.popen('git rev-parse HEAD 2>/dev/null').read().strip() or 'local',
        'generated_at': datetime.now().isoformat(),
        'files_scanned': generator.files_scanned,
        'file_map': file_map,
        'binary_files': generator.binary_files,
        'large_files': generator.large_files
    }

    with open(os.path.join(output_path, 'manifest.json'), 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"Manifest created with {generator.files_scanned} files")

    return generator

if __name__ == '__main__':
    main()

```

## Detailed Analysis

### Classes Defined

- `RepoBookGenerator`

### Functions/Methods

- `__init__()`
- `load_checkpoint()`
- `save_checkpoint()`
- `log_progress()`
- `is_binary()`
- `scan_repository()`
- `extract_keywords()`
- `estimate_words()`
- `safe_read_file()`
- `create_file_docs()`
- `generate_docs_content()`
- `generate_overview()`
- `generate_walkthrough()`
- `generate_usage_examples()`
- `generate_related_files()`
- `generate_performance_security_notes()`
- `generate_testing_notes()`
- `generate_kw_content()`
- `main()`

## Keywords Extracted

22 keywords identified (see `repo_book_gen.py_kw.md`)

## Related Files

**Imported modules:**

- `Dict`
- `Path`
- `checkpoint`
- `collections`
- `datetime`
- `defaultdict`
- `file`
- `hashlib`
- `json`
- `mimetypes`
- `os`
- `pathlib`
- `re`
- `sys`
- `typing`

---
*Generated: 2025-11-18 08:04:21*
