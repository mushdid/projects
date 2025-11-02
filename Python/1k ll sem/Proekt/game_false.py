import pygame
import math


pygame.init()

# Константы
WIDTH, HEIGHT = 800, 600
FPS = 60
CAR_WIDTH, CAR_HEIGHT = 30, 50
CAR_SPEED = 8
CAR_ROTATION_SPEED = 3
CAR_ACCELERATION = 0.1
CAR_DECELERATION = 0.05

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (100, 100, 100)
DARK_GREEN = (0, 100, 0)

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Гонки сверху")
clock = pygame.time.Clock()

# Создание трассы
def create_track():
    track = pygame.Surface((2000, 2000))
    track.fill(DARK_GREEN)
    
    # Основная дорога
    pygame.draw.rect(track, GRAY, (300, 300, 1400, 1400))
    
    # Внутренние границы
    pygame.draw.rect(track, DARK_GREEN, (500, 500, 1000, 1000))
    
    # Горизонтальные дороги
    pygame.draw.rect(track, GRAY, (300, 800, 200, 100))  # левая
    pygame.draw.rect(track, GRAY, (1500, 800, 200, 100))  # правая
    
    # Вертикальные дороги
    pygame.draw.rect(track, GRAY, (800, 300, 100, 200))  # верхняя
    pygame.draw.rect(track, GRAY, (800, 1500, 100, 200))  # нижняя
    
    return track

class Car:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = CAR_WIDTH
        self.height = CAR_HEIGHT
        self.angle = 0
        self.speed = 0
        self.max_speed = CAR_SPEED
        self.acceleration = CAR_ACCELERATION
        self.deceleration = CAR_DECELERATION
        self.rotation_speed = CAR_ROTATION_SPEED
        
    def update(self, keys):

        # Управление
        if keys[pygame.K_w]:
            self.speed += self.acceleration
            if self.speed > self.max_speed:
                self.speed = self.max_speed
        elif keys[pygame.K_s]:
            self.speed -= self.deceleration * 2
            if self.speed < 0:
                self.speed = 0
        else:
            # Постепенное замедление
            if self.speed > 0:
                self.speed -= self.deceleration
                if self.speed < 0:
                    self.speed = 0
            elif self.speed < 0:
                self.speed += self.deceleration
                if self.speed > 0:
                    self.speed = 0
        
        if keys[pygame.K_a]:
            self.angle += self.rotation_speed * (self.speed / self.max_speed if self.speed > 0 else 1)
        if keys[pygame.K_d]:
            self.angle -= self.rotation_speed * (self.speed / self.max_speed if self.speed > 0 else 1)
        
        # Движение
        rad_angle = math.radians(self.angle)
        self.x += self.speed * math.sin(rad_angle)
        self.y += self.speed * math.cos(rad_angle)
        
        # Проверка границ
        if self.x < 0:
            self.x = 0
            self.speed = 0
        elif self.x > 2000 - self.width:
            self.x = 2000 - self.width
            self.speed = 0
            
        if self.y < 0:
            self.y = 0
            self.speed = 0
        elif self.y > 2000 - self.height:
            self.y = 2000 - self.height
            self.speed = 0
    
    def draw(self, surface, offset_x, offset_y):
        car_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(car_surface, RED, (0, 0, self.width, self.height))
        
        # поворот
        rotated_car = pygame.transform.rotate(car_surface, self.angle)
        rect = rotated_car.get_rect(center=(self.x + self.width/2 - offset_x, self.y + self.height/2 - offset_y))
        
        surface.blit(rotated_car, rect.topleft)
        

def main():
    track = create_track()
    car = Car(900, 900)  # Начальная позиция машины
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Управление машиной
        keys = pygame.key.get_pressed()
        car.update(keys)
        
        # камера
        offset_x = car.x + car.width/2 - WIDTH/2
        offset_y = car.y + car.height/2 - HEIGHT/2
        
        screen.fill(BLACK)
        
        screen.blit(track, (-offset_x, -offset_y))
        
        car.draw(screen, offset_x, offset_y)
        
        # Отображение скорости
        font = pygame.font.SysFont(None, 36)
        speed_text = font.render(f"Скорость: {abs(car.speed):.1f}", True, WHITE)
        screen.blit(speed_text, (10, 10))
        
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()