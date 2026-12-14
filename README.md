# pkcnic

Tiny, dependency-free Python helpers for Pakistani CNIC numbers: clean, validate, format, mask, and read the gender digit.

## Why
Forms and apps in Pakistan receive CNICs in many shapes (`3520212345671`, `35202 1234567 1`, `35202-1234567-1`). `pkcnic` gives you one consistent, tested way to handle them.

## Install
```bash
pip install pakistan-cnic-utils
```

## Usage
```python
import pkcnic

pkcnic.is_valid("35202-1234567-1")    # True
pkcnic.format_cnic("3520212345671")   # '35202-1234567-1'
pkcnic.gender("35202-1234567-1")      # 'male'  (odd last digit)
pkcnic.mask("35202-1234567-1")        # '*****-*******-1'
pkcnic.clean("35202 1234567 1")       # '3520212345671'
```

## What validation checks
- Exactly 13 digits (spaces and dashes ignored)
- Does not start with 0
- Is not one repeated digit (e.g. `1111111111111`)

This is a **format** check only. It cannot confirm a CNIC exists or belongs to a person.

## Contributing
Issues and pull requests are welcome. Run tests with:
```bash
pip install pytest
pytest
```

## Roadmap
- Type hints and a `py.typed` marker
- Optional province-code lookup
- Command line tool: `pkcnic check 35202-1234567-1`

## License
MIT
