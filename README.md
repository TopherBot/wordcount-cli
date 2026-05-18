# wordcount-cli

A minimal Python script that mimics the classic `wc` utility.

## Features
- Count lines, words, and characters.
- Accept input from a file path or standard input.
- Zero‑dependency, runs with any Python 3.x interpreter.

## Usage
```bash
# Count a file
python wordcount.py example.txt

# Use with a pipe
cat example.txt | python wordcount.py -
```

## Output
The script prints three numbers separated by spaces, just like `wc`:
```
<lines> <words> <characters> <filename>
```
If reading from stdin (`-`), the filename column is omitted.

## License
MIT – see LICENSE file.
