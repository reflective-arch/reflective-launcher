import os
import psutil


def check_system_memory():
  # virtual_memory() fetches your PC's RAM stats
  mem = psutil.virtual_memory()

  # Convert bytes to Gigabytes (GB) using math (1024 * 1024 * 1024)
  total_gb = mem.total / (1024**3)
  available_gb = mem.available / (1024**3)

  print(f"Total RAM: {total_gb:.2f} GB")
  print(f"Available RAM: {available_gb:.2f} GB")
  print(f"Current Memory Usage: {mem.percent}%")


if __name__ == "__main__":
  print("Analyzing system RAM...")
  check_system_memory()