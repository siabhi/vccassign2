from fastapi import FastAPI
import time
import multiprocessing

app = FastAPI()

def cpu_heavy_task(n: int):
    """
    A simple recursive function to max out a CPU core.
    Warning: Values above 40 will take significant time.
    """
    if n <= 1:
        return n
    return cpu_heavy_task(n - 1) + cpu_heavy_task(n - 2)

@app.get("/")
def read_root():
    return {"message": "CPU Stress Tester is running. Use /stress/{number}"}

@app.get("/stress/{load_value}")
def trigger_load(load_value: int):
    start_time = time.time()
    
    # Running the calculation
    result = cpu_heavy_task(load_value)
    
    end_time = time.time()
    return {
        "status": "completed",
        "value_calculated": result,
        "time_taken": f"{end_time - start_time:.4f} seconds",
        "cores_available": multiprocessing.cpu_count()
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}