"""System calls and process creation demo (portable Windows/Linux/macOS)."""
import os
import subprocess
import sys
from pathlib import Path

def child_task():
    print(f"[CHILD] PID={os.getpid()} | PPID={os.getppid()}")
    # Harmless platform-appropriate command
    command = ["cmd", "/c", "echo Child process command executed"] if os.name == "nt" else ["echo", "Child process command executed"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print("[CHILD] Command output:", result.stdout.strip())
    except (OSError, subprocess.CalledProcessError) as exc:
        print("[CHILD] Command failed:", exc)

def main():
    print("=== SYSTEM CALLS AND PROCESS CREATION ===")
    print(f"[PARENT] PID={os.getpid()} | PPID={os.getppid()}")
    if hasattr(os, "fork"):
        pid = os.fork()
        if pid == 0:
            child_task()
            os._exit(0)
        else:
            print(f"[PARENT] Created child PID={pid}; waiting...")
            os.waitpid(pid, 0)
            print("[PARENT] Child process completed.")
    else:
        # Windows-compatible process creation using multiprocessing
        from multiprocessing import Process
        process = Process(target=child_task)
        process.start()
        print(f"[PARENT] Created child PID={process.pid}; waiting...")
        process.join()
        print(f"[PARENT] Child process completed with exit code {process.exitcode}.")

    test_file = Path("system_call_test.txt")
    try:
        with test_file.open("w", encoding="utf-8") as handle:
            handle.write("Controlled test file: write operation successful.\\n")
        with test_file.open("r", encoding="utf-8") as handle:
            print("[FILE] Read:", handle.read().strip())
        print("[FILE] File closed automatically by with-block.")
    except OSError as exc:
        print("[FILE] File operation failed:", exc)

    device = "NUL" if os.name == "nt" else "/dev/null"
    try:
        with open(device, "w", encoding="utf-8") as handle:
            handle.write("This harmless text is discarded by the null device.")
        print(f"[DEVICE] Successfully inspected writable null interface: {device}")
    except OSError as exc:
        print("[DEVICE] Device operation failed:", exc)

    try:
        with open("this_path_does_not_exist/demo.txt", "r", encoding="utf-8") as handle:
            handle.read()
    except OSError as exc:
        print("[ERROR HANDLING] Expected invalid-path error:", exc)

if __name__ == "__main__":
    main()
