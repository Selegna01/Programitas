import os
import subprocess
import time
import webbrowser
#import requests
import winreg

git_dir = r"C:\Users\CC6\Desktop\PR"
repos= {}

repost = [name for name in os.listdir(git_dir)
if os.path.isdir(os.path.join(git_dir,name)) and 
os.path.exists(os.path.join(git_dir,name, ".git"))]
if repos:
    print("Found the following GitHub repository : ")
    for idx, repo in enumerate(repos, 1):
        print(f"{idx}. {repo}")

    else: 
        print("No GitHub repositories found in C:\\git.")
        print("Pleade provide a GitHub respository URKL to clone ")
        
