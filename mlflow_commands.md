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