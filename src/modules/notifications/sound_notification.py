import pygame
from pathlib import Path

def sound_notification():

    pygame.mixer.init()
    sound_path = Path(__file__).resolve().parents[2] / "assets" / "sounds" / "fears-to-fathom-notification-sound.mp3"
    pygame.mixer.music.load(str(sound_path))
    pygame.mixer.music.play()