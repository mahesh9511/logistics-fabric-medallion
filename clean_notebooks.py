"""Strip outputs and workspace/lakehouse IDs from notebooks before committing.  python clean_notebooks.py"""
import glob, nbformat
for path in glob.glob("notebooks/*.ipynb"):
    nb = nbformat.read(path, as_version=4)
    for c in nb.cells:
        if c.cell_type == "code":
            c.outputs, c.execution_count = [], None
    nb.metadata.pop("dependencies", None)      # holds lakehouse + workspace GUIDs
    nbformat.write(nb, path)
    print("cleaned", path)
