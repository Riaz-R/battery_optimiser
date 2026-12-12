import sys, pandas, numpy, requests, matplotlib, pyarrow, pulp, duckdb
print("Python:", sys.version.split()[0])
print("Running from:", sys.executable)
for m in (pandas, numpy, requests, matplotlib, pyarrow, pulp, duckdb):
    print(m.__name__, m.__version__)
print("PuLP solvers available:", pulp.listSolvers(onlyAvailable=True))