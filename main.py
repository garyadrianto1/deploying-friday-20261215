import os

# Writability guard: make sure the output directory can be written.
# If it cannot, fall back to the current working directory instead.
_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(_output_dir, exist_ok=True)
    _probe_path = os.path.join(_output_dir, ".writability-probe")
    with open(_probe_path, "w", encoding="utf-8") as _probe_file:
        _probe_file.write("ok")
    os.remove(_probe_path)
except OSError:
    os.environ["MAKEFUN_OUTPUT_DIR"] = os.getcwd()

ENTRY_TEXT = "Nothing humbles you like a Friday deploy succeeding. Now I have to trust it, unsupervised, for two days."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
