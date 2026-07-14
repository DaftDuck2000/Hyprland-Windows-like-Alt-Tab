import os
import gi
import subprocess
import pickle

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

theme = Gtk.IconTheme.get_default()

def getIcons():
    globalApps = os.listdir("/usr/share/applications")
    globaldict = getIconPaths(globalApps, "/usr/share/applications")

    localApps = os.listdir("/home/amy/.local/share/applications")
    localdict = getIconPaths(localApps, "/home/amy/.local/share/applications")

    completeDict = globaldict | localdict

    print(f"Discovered {len(completeDict)} Applications... Indexing")

    return completeDict


def getIconPaths(files, dir):

    reference = {}

    for file in files:
        startupClass = subprocess.run([f"cat {dir}/{file} | grep StartupWMClass"], capture_output=True, text=True, shell=True)
        if len(startupClass.stdout) >= 1:
            iconName = subprocess.run([f"cat {dir}/{file} | grep Icon"], capture_output=True, text=True, shell=True)
            iconDir = theme.lookup_icon(iconName.stdout.split("=")[-1].replace("\n", ""), 64, 0)
            if iconDir:
                reference[startupClass.stdout.split("=")[-1].replace("\n", "").lower()] = iconDir.get_filename()

    print(reference)
    return reference

with open("iconpaths.pkl", "wb") as f:
    pickle.dump(getIcons(), f)


