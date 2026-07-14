import subprocess
import pygame
import pickle
import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))

def getIcons():
    with open(os.path.join(current_dir, "iconpaths.pkl"), "rb") as f:
        return pickle.load(f)

def getApps():

    commandOutput = subprocess.run(["hyprctl clients | grep class"], capture_output=True, text=True, shell=True)

    splitString = commandOutput.stdout.split("\n")

    apps = []

    for app in splitString:
        if len(app) > 1:
            if app.split(": ")[-1] == "altTab.py":
                sys.exit()
            apps.append(app.split(": ")[-1])
    return apps

def startWindow(apps):
    screenInfo = pygame.display.Info()

    screen = pygame.display.set_mode((screenInfo.current_h/10 * len(apps) - 1, screenInfo.current_h/10))

    icons = []

    for app in apps:
        try:
            icons.append(pygame.transform.scale(pygame.image.load(iconRegister[app.lower()]), (screenInfo.current_h/10, screenInfo.current_h/10)))
        except:
            icons.append(pygame.transform.scale(pygame.image.load(os.path.join(current_dir, "Unkown Icon.png")), (screenInfo.current_h/10, screenInfo.current_h/10)))

    appSelectionId = 0

    FPS = 60
    clock = pygame.time.Clock()


    running = True
    while running:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keysHeld = pygame.key.get_pressed()
        keysTapped = pygame.key.get_just_pressed()

        #if keysHeld[pygame.K_LALT]:
        if keysTapped[pygame.K_TAB]:
            if not keysHeld[pygame.K_LSHIFT]:
                appSelectionId = (appSelectionId + 1) % len(apps)
            else:
                appSelectionId = (appSelectionId - 1) % len(apps)

        if keysTapped[pygame.K_SPACE]:
            subprocess.run([f"hyprctl dispatch focuswindow class:{apps[appSelectionId]}"], shell=True)  
            running = False 

        if keysTapped[pygame.K_ESCAPE]:
            running = False 

        print(appSelectionId)
        screen.fill((27, 27, 38))

        pygame.draw.rect(screen, (234, 234, 234), 
                         ((screenInfo.current_h/10)*appSelectionId, 0, 
                           screenInfo.current_h/10, screenInfo.current_h/10))

        for i in range(len(icons)):
            screen.blit(icons[i], ((screenInfo.current_h/10)*i,0))

        pygame.display.update()

    pygame.quit()

pygame.init()

iconRegister = getIcons()

startWindow(getApps())
