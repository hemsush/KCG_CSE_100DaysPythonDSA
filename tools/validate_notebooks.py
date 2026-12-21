"""Execute each notebook: Jupyter kernels by default, --plain-python for restricted hosts."""
from pathlib import Path
import argparse, contextlib, io, json, os, subprocess, sys
import nbformat
from nbclient import NotebookClient
ROOT=Path(__file__).resolve().parents[1]

def plain_one(path):
    notebook=nbformat.read(path,as_version=4)
    nbformat.validate(notebook)
    os.chdir(path.parent)
    namespace={"__name__":"__main__"}
    count=0
    for index,cell in enumerate(notebook.cells):
        if cell.cell_type!="code":continue
        count+=1
        output=io.StringIO()
        with contextlib.redirect_stdout(output),contextlib.redirect_stderr(output):
            exec(compile(cell.source,f"{path.name}:cell{index}","exec"),namespace)
        cell.execution_count=count
        cell.outputs=[nbformat.v4.new_output("stream",name="stdout",text=output.getvalue())] if output.getvalue() else []
    nbformat.write(notebook,path)

parser=argparse.ArgumentParser()
parser.add_argument("--plain-python",action="store_true",help="No sockets; fresh Python process per notebook. Supports these plain-Python cells, not IPython magics.")
parser.add_argument("--one",type=Path,help=argparse.SUPPRESS)
args=parser.parse_args()
if args.one:
    plain_one(args.one.resolve())
    sys.exit(0)
report=[]
for path in sorted((ROOT/"notebooks").glob("*.ipynb")):
    notebook=nbformat.read(path,as_version=4)
    nbformat.validate(notebook)
    if args.plain_python:
        subprocess.run([sys.executable,str(Path(__file__).resolve()),"--one",str(path)],check=True)
    else:
        client=NotebookClient(notebook,timeout=180,kernel_name="python3",resources={"metadata":{"path":str(ROOT/"notebooks")}})
        client.execute()
        nbformat.write(notebook,path)
    count=sum(cell.cell_type=="code" for cell in notebook.cells)
    report.append({"notebook":path.name,"code_cells":count,"status":"passed","execution":"isolated-python" if args.plain_python else "jupyter-kernel"})
    print(path.name,"PASS",count,"code cells",flush=True)
(ROOT/"execution_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
