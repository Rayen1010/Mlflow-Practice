1. HOW TO CREATE A UV NEW PROJECT :
---> uv init 
It creates these files: 

- pyproject.toml : The project's config: name, Python version, list of dependencies 

- python-version : tells uv which Python version to use 
- main.py        : a sample "hello world" script 
- README.md      : An empty readme 
- !! It also runs git init if the folder isn't already a git repo
- Variation : uv init --python 3.11 pins a specific python version 


2. INSTALL A PACAKAGE USING UV ? 
---> uv add <Package-name >
example : uv add mlflow
WHAT IT DOES?

- Creates a .venv/ if it does not exist 
- Install the package and ALL ITS DEPENDENCIES  into that .venv
- Records the package:
    - in pyproject.toml , under dependencies = [exmpl: "mlflow >= xyz"]
    - in uv.lock (in venv/), which stores the exact versions of every package . Anyone can rebuild the same env from it using uv sync 

VARIATIONS: 
- ADDING SEVERAL PACKAGES: 
---> uv add <package 1> <pacakge 2> ... 

- INSTALLS A SPECIFICVERSION:
---> uv add mlflow == 2.15.0 

- uv remove <package-name>
    
4. RUNNING COMMANDS USING UV:
---> uv run 
It runs a command inside .venv, where the  packages are installed
++++++ ---> without me activating the environnement myself !!!   