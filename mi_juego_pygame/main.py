import pygame
import sys

pygame.init()

pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mi Primer Juego")

# Posición y tamaño del personaje
x = 375
y = 275
ancho = 50
alto = 50
velocidad = 5

reloj = pygame.time.Clock()
corriendo = True

while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Capturar teclas presionadas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= velocidad
    if teclas[pygame.K_RIGHT]:
        x += velocidad
    if teclas[pygame.K_UP]:
        y -= velocidad
    if teclas[pygame.K_DOWN]:
        y += velocidad

    # Limpiar pantalla (Fondo azul)
    pantalla.fill((20, 30, 50))

    # Dibujar al personaje (Cuadrado rojo: R, G, B)
    pygame.draw.rect(pantalla, (255, 80, 80), (x, y, ancho, alto))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()