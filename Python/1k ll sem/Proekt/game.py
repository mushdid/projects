import pygame
import math
import sys

# Инициализация Pygame
pygame.init()

# Константы
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (100, 100, 100)

# Настройки машины
CAR_WIDTH = 30
CAR_HEIGHT = 50
CAR_ACCELERATION = 0.2
CAR_BRAKE = 0.3
CAR_TURN_SPEED = 3
CAR_DRIFT_FACTOR = 0.95  # Коэффициент заноса (чем ближе к 1, тем сильнее занос)
CAR_FRICTION = 0.98  # Трение

# Создание экрана
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Дрифт")
clock = pygame.time.Clock()

class Car:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0
        self.speed = 0
        self.velocity_x = 0
        self.velocity_y = 0
        self.drifting = False
        
    def update(self, keys):
        # Управление
        if keys[pygame.K_w]:
            self.speed += CAR_ACCELERATION
        if keys[pygame.K_s] or self.speed > 5:
            self.speed -= CAR_BRAKE
            self.drifting = True
        else:
            self.drifting = False
            
        if keys[pygame.K_a]:
            self.angle -= CAR_TURN_SPEED * (0.5 if self.drifting else 1)
        if keys[pygame.K_d]:
            self.angle += CAR_TURN_SPEED * (0.5 if self.drifting else 1)
            
        # Применение трения
        self.speed *= CAR_FRICTION
        if abs(self.speed) < 0.1:
            self.speed = 0
            
        # Расчет вектора движения
        rad_angle = math.radians(self.angle)
        if self.drifting:
            # Физика заноса
            self.velocity_x = self.velocity_x * CAR_DRIFT_FACTOR + math.sin(rad_angle) * self.speed * 0.1
            self.velocity_y = self.velocity_y * CAR_DRIFT_FACTOR - math.cos(rad_angle) * self.speed * 0.1
        else:
            # Обычное движение
            self.velocity_x = math.sin(rad_angle) * self.speed
            self.velocity_y = -math.cos(rad_angle) * self.speed
            
        # Обновление позиции
        self.x += self.velocity_x
        self.y += self.velocity_y
        
        # Проверка выхода за границы экрана
        self.x = max(0, min(self.x, SCREEN_WIDTH))
        self.y = max(0, min(self.y, SCREEN_HEIGHT))
        
    def draw(self, surface):
        # Создание поверхности для машины
        car_surface = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        
        # Рисуем машину (красный прямоугольник)
        if self.drifting:
            color = RED
        else: GREEN
        pygame.draw.rect(car_surface, color, (0, 0, CAR_WIDTH, CAR_HEIGHT))
        
        # Рисуем "нос" машины (чтобы видеть направление)
        pygame.draw.polygon(car_surface, BLACK, [
            (CAR_WIDTH // 2, 0),
            (CAR_WIDTH, CAR_HEIGHT // 3),
            (0, CAR_HEIGHT // 3)
        ])
        
        # Поворачиваем машину
        rotated_car = pygame.transform.rotate(car_surface, -self.angle)
        rect = rotated_car.get_rect(center=(self.x, self.y))
        
        # Рисуем машину на экране
        surface.blit(rotated_car, rect.topleft)
        
        # Для отладки: рисуем вектор скорости
        pygame.draw.line(surface, WHITE, (self.x, self.y), 
                        (self.x + self.velocity_x * 10, self.y + self.velocity_y * 10), 2)

class Track:
    def __init__(self):
        # Создаем замкнутую трассу из прямоугольников
        self.walls = []
        
        # Внешние стены
        self.walls.append(pygame.Rect(50, 50, 700, 20))  # Верх
        self.walls.append(pygame.Rect(50, 530, 700, 20))  # Низ
        self.walls.append(pygame.Rect(50, 70, 20, 460))  # Лево
        self.walls.append(pygame.Rect(730, 70, 20, 460))  # Право
        
        # Внутренние препятствия
        self.walls.append(pygame.Rect(200, 200, 100, 100))
        self.walls.append(pygame.Rect(500, 200, 100, 100))
        self.walls.append(pygame.Rect(200, 400, 100, 100))
        self.walls.append(pygame.Rect(500, 400, 100, 100))
        
    def draw(self, surface):
        for wall in self.walls:
            pygame.draw.rect(surface, WHITE, wall)

def check_collision(car, track):
    # Создаем хитбокс для машины (упрощенный - прямоугольник)
    car_rect = pygame.Rect(
        car.x - CAR_WIDTH // 2,
        car.y - CAR_HEIGHT // 2,
        CAR_WIDTH,
        CAR_HEIGHT
    )
    
    for wall in track.walls:
        if car_rect.colliderect(wall):
            return True
    return False

def main():
    car = Car(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    track = Track()
    
    running = True
    while running:
        # Обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        # Получаем нажатые клавиши
        keys = pygame.key.get_pressed()
        
        # Обновление машины
        car.update(keys)
        
        # Проверка столкновений
        if check_collision(car, track):
            car.speed = -car.speed * 0.5  # Отскок при столкновении
        
        # Отрисовка
        screen.fill(BLACK)
        track.draw(screen)
        car.draw(screen)
        
        # Отображение информации
        font = pygame.font.SysFont(None, 24)
        speed_text = font.render(f"Скорость: {abs(car.speed):.1f}", True, WHITE)
        drift_text = font.render("Дрифт: " + ("Да" if car.drifting else "Нет"), True, WHITE)
        screen.blit(speed_text, (10, 10))
        screen.blit(drift_text, (10, 40))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()