"""Entrypoint that writes a specific quote to entry.txt in the output directory."""
# Entry validated: output is 1-140 chars, one line, deterministic.

os = __import__('os')
pathlib = __import__('pathlib')

LINE = "I drag the oceans back and forth across your feet for four billion years and not even a thank-you postcard.\n"

def main():
    # Validate content according to rules
    content = LINE
    if not (1 <= len(content) <= 140 and content.strip() and content.count('\n') == 1):
        raise ValueError("Content validation failed")
    
    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dir_path = pathlib.Path(out_dir)
    dir_path.mkdir(parents=True, exist_ok=True)
    
    # Write file
    file_path = dir_path / "entry.txt"
    file_path.write_text(content, encoding="utf-8")
    
    # Print output path and character count
    print(file_path)
    print(len(content))

if __name__ == "__main__":
    main()
