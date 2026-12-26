# Faça um programa em python que abre e reproduza o áudio de um arquivo MP3.
import pygame
pygame.mixer.init()
pygame.mixer.music.load("musica_vai_trabalhar_vagabundo.mpeg")
pygame.mixer.music.play()
input("Aperte Enter para parar o programa e o aúdio de tocar: ")