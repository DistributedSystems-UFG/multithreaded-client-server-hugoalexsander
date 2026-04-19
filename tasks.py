import time
from invoke import task

@task
def run_st(c, n=6):
    start = time.perf_counter()
    c.run(f"{{ head -n {int(n) * 2} input.txt; echo -e '3\nfim'; }} | python3 client_st.py")
    print(f"Tempo ST: {time.perf_counter() - start:.4f}s")

@task
def run_mt(c, n=6):
    start = time.perf_counter()
    c.run(f"{{ head -n {int(n) * 2} input.txt; echo -e '3\nfim'; }} | python3 client_mt.py")
    print(f"Tempo MT: {time.perf_counter() - start:.4f}s")
