import os
import shutil


def main():
    # Frozen Mid-Escape: the guilty cat image ships beside this file.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
