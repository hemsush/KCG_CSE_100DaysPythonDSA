# Day 01 · Python & DSA · Part 3

Open this folder in your editor. Activate the Python 3.12 environment from Part 2 or create a local virtual environment. Install the recommended VS Code extensions for the features you need. PyCharm users can ignore the .vscode folder.

Run these commands one at a time in the activated environment.

```sh
python -m pip install -r requirements-dev.txt
python largest.py
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
```

Expect 9 and four passing tests. Open Day_01_Practice.ipynb and select the same Python kernel. Inspect notebook outputs before sharing.

## Optional Docker exercise

With Docker running in Linux container mode, run the following commands from this folder.

```sh
docker build -t day01-dsa .
docker run --rm day01-dsa
```

Only the standard-library example goes into the image. Development packages are local. The handout explains debugging, Git and common setup issues.
