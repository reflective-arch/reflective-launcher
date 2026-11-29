import os
import sys
import tkinter as tk
from tkinter import messagebox

# Add 'src' directory to Python's path so it can find our other files
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

# Try importing the helper functions we built
try:
  from launcher.installroblox import download_and_install_roblox
  from launcher.installstudio import download_and_install_studio
  from launcher.modifications.extras.handler import toggle_extra_feature
  from launcher.modifications.fps.handler import set_fps_cap
  from resources.ram.ramLimit import check_system_memory
except ImportError as e:
  print(f"Notice: Make sure you are running gui.py from the root folder. Details: {e}")


class ReflectiveLauncherApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Reflective Launcher")
    self.root.geometry("400x450")
    self.root.config(bg="#1e1e1e")

    # App Title Header
    title_label = tk.Label(
        root,
        text="Reflective Launcher",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#1e1e1e",
    )
    title_label.pack(pady=20)

    # Styling for our action buttons
    btn_style = {
        "font": ("Arial", 11),
        "bg": "#007acc",
        "fg": "white",
        "width": 26,
        "relief": "flat",
        "bd": 0,
    }

    # Action Buttons
    tk.Button(
        root,
        text="Install / Update Roblox",
        command=self.run_install_roblox,
        **btn_style,
    ).pack(pady=8)
    tk.Button(
        root,
        text="Install / Update Studio",
        command=self.run_install_studio,
        **btn_style,
    ).pack(pady=8)
    tk.Button(
        root, text="Unlock FPS (144 FPS)", command=self.run_fps, **btn_style
    ).pack(pady=8)
    tk.Button(
        root, text="Check System RAM", command=self.run_ram, **btn_style
    ).pack(pady=8)
    tk.Button(
        root,
        text="Toggle Fast Loading",
        command=self.run_extras,
        **btn_style,
    ).pack(pady=8)

    # Exit Button
    tk.Button(
        root,
        text="Exit",
        command=root.quit,
        font=("Arial", 10),
        bg="#d9534f",
        fg="white",
        width=15,
        relief="flat",
    ).pack(pady=20)

  def run_install_roblox(self):
    messagebox.showinfo("Launcher", "Checking and installing Roblox Player...")
    try:
      download_and_install_roblox()
    except Exception as e:
      messagebox.showerror("Error", str(e))

  def run_install_studio(self):
    messagebox.showinfo("Launcher", "Checking and installing Roblox Studio...")
    try:
      download_and_install_studio()
    except Exception as e:
      messagebox.showerror("Error", str(e))

  def run_fps(self):
    try:
      set_fps_cap(144)
      messagebox.showinfo("Success", "FPS cap successfully set to 144!")
    except Exception as e:
      messagebox.showerror("Error", str(e))

  def run_ram(self):
    try:
      import psutil

      mem = psutil.virtual_memory()
      total_gb = mem.total / (1024**3)
      avail_gb = mem.available / (1024**3)
      msg = (
          f"Total RAM: {total_gb:.2f} GB\nAvailable RAM:"
          f" {avail_gb:.2f} GB\nUsage: {mem.percent}%"
      )
      messagebox.showinfo("RAM Status", msg)
    except Exception as e:
      messagebox.showerror(
          "Error", f"Could not load psutil or check RAM: {str(e)}"
      )

  def run_extras(self):
    try:
      toggle_extra_feature("fast_loading_enabled", True)
      messagebox.showinfo("Success", "Fast loading configuration updated!")
    except Exception as e:
      messagebox.showerror("Error", str(e))


if __name__ == "__main__":
  root = tk.Tk()
  app = ReflectiveLauncherApp(root)
  root.mainloop()