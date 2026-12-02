# Data Wrangler Analytics Tool

[![CI](https://github.com/YOUR_USERNAME/data-wrangler-analytics-tool/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/data-wrangler-analytics-tool/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A Python script that cleans a small simulated user dataset while demonstrating strings, lists, tuples, sets and dictionaries along with their most common methods. Built as a Unit 2 mini project.

## What it does

The raw dataset deliberately includes extra whitespace, mixed capitalization, a missing email, a duplicate user and an email on a banned domain, so every cleaning step has something visible to fix. Output is grouped into string cleaning, list processing, set processing and a dictionary summary.

## Concepts practised

| Data structure | Used for |
|----------------|----------|
| String | `split`, `strip`, `lower`, `title` to normalize raw records |
| List | Cleaned names, a comprehension for valid-email names, `append`, `remove`, `sort` |
| Tuple | Immutable `CONFIG`, tuple unpacking, `count`, `index` |
| Set | Unique email domains, banned-domain set, `intersection`, `difference` |
| Dictionary | Name-to-age mapping, age classification comprehension, `.items()` iteration |

## Requirements

Python 3.9 or newer. No third-party packages.

## Run

```bash
python data_wrangler.py
```

## Project files

| File | Purpose |
|------|---------|
| `data_wrangler.py` | The tool |
| `Algorithm_Design_Report.txt` | Algorithm design notes |
| `Pseudocode.txt` | Design pseudocode |
| `Testing_Report.txt` | Test cases and results |

## Author

Ishant Gite · PRN 2126UMLM1079 · Sanjivani University (AIML)

## License

Released under the [MIT License](LICENSE).
