import time

def move_agent(path):
    for step in path:
        print(f"Moving to {step}")
        time.sleep(0.1)