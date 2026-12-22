1. LAUNCHING MLFLOW FRONTEND AND BACKEND 
---> mlflow server
how to run it ? 
uv run mlflow server
rmq: u should launch in a sperate terminal in order to use it (make it running)

After running it, you'll see something like:
Listening at: http://127.0.0.1:5000
Open that link in your browser to see the MLflow UI.

Rmq: MLFLOW DEPENDS ON SQLAlchely
Rmq: mlflow server needs a database to store the data.
WHEN mlflow server starts and I don't say where to store the data, MLdlow uses this default :

--backend-store-uri sqlite//mlflow.db 
---> IT CREATES A SQLITE DATABASE IN mlflow.db

. WHY WE TYPE UV RUN ? 
---> 
Short answer: mlflow isn't installed globally on your computer. It's installed inside your project's virtual environment (.venv). uv run is how you tell your terminal to use that environment.

The problem uv run solves
When you run uv add mlflow, uv installs MLflow into the .venv folder of this project, not system-wide. So the mlflow command lives somewhere like:


Mlflow Course\.venv\Scripts\mlflow.exe
If you type just mlflow server, your terminal searches the folders in your system PATH. .venv\Scripts isn't in that list, so you get one of two results:

mlflow : The term 'mlflow' is not recognized..., or worse
a different MLflow that happens to be installed globally, with another version and other packages. That causes confusing bugs.

What uv run actually does
uv run mlflow server means: "Run mlflow server inside this project's environment." Before running it, uv:

1. Finds your project by looking for pyproject.toml.

2. Syncs the environment. It checks that .venv matches pyproject.toml and uv.lock, and installs or updates anything missing. So if a teammate added a package and you pulled the change, it's installed automatically.

3. Runs the command with .venv activated just for that command, so mlflow, python and every library come from your project.