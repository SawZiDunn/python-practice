"""Saving and reloading a Python object with pickle.

Interview points:
  - pickle works on (almost) any Python object; json only on str/num/bool/None/list/dict.
  - pickle files are binary: open with "wb" to write, "rb" to read.
  - pickle is NOT safe on untrusted input -- unpickling can execute arbitrary
    code. Use json for anything that crosses a trust boundary.
  - pickle.dump/load work on file objects; dumps/loads work on bytes.
"""

import os
import pickle


def save(obj, filename):
    """Write obj to filename, returning False instead of clobbering a file."""
    if os.path.exists(filename):
        return False
    with open(filename, "wb") as f:
        pickle.dump(obj, f)
    return True


def load(filename):
    """Read an object back; return None when the file is missing."""
    if not os.path.exists(filename):
        return None
    with open(filename, "rb") as f:
        return pickle.load(f)


def main():
    phonebook = {"Alice": "0812345678", "Bob": "0898765432"}

    path = "phonebook.pkl"
    print("saved:", save(phonebook, path))
    print("saved again:", save(phonebook, path))  # False, file exists

    reloaded = load(path)
    print("reloaded:", reloaded)
    print("round trip preserved the dict:", reloaded == phonebook)
    print("missing file:", load("does_not_exist.pkl"))

    # in-memory round trip, no file involved
    blob = pickle.dumps([1, {"a", "b"}, (2, 3)])
    print("from bytes:", pickle.loads(blob))

    os.remove(path)


if __name__ == "__main__":
    main()
