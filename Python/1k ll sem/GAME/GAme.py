import pygame
import math

pygame.init()
pygame.mixer.init()

# Настройки экрана
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Only foward!")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Размеры карты
MAP_WIDTH = 3000
MAP_HEIGHT = 3000

# Загрузка звуков
def load_sound(filename):
    try:
        sound = pygame.mixer.Sound(filename)
        return sound
    except pygame.error as e:
        print(f"Cannot load sound: {filename}")
        return None

# Загрузка изображений
def load_image(name, size=None, colorkey=None):
    try:
        image = pygame.image.load(name)
        if size:
            image = pygame.transform.scale(image, size)
        if colorkey is not None:
            image = image.convert()
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey)
        else:
            image = image.convert_alpha()
        return image
    except pygame.error as e:
        print(f"Cannot load image: {name}")
        surf = pygame.Surface(size if size else (50, 50))
        surf.fill(RED)
        return surf

class Car(pygame.sprite.Sprite):
    def __init__(self, car_type):
        super().__init__()
        self.car_type = car_type
        self.load_animation()
        self.current_frame = 0
        self.animation_speed = 0.2
        self.original_image = self.frames[0]
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.position = pygame.math.Vector2(300, 300)  # Стартовая позиция
        self.velocity = pygame.math.Vector2(0, 0)
        self.acceleration = pygame.math.Vector2(0, 0)
        self.angle = 90
        self.max_speed = 15
        self.acceleration_value = 0.2
        self.deceleration = 0.1
        self.rotation_speed = 3
        self.drift_factor = 0.99
        self.drift_points = 0
        self.last_drift_time = 0
        self.speed = 0
        self.friction = 0.985
        self.engine_power = 0
        self.max_reverse_speed = 4
        self.engine_sound = load_sound("engine.wav")
        self.engine_channel = pygame.mixer.Channel(0)
        self.last_engine_play = 0
        
    def load_animation(self):
        self.frames = []
        for i in range(2):
            frame = load_image(f"car{self.car_type}_anim{i}.png", (60, 115))
            self.frames.append(frame)
    
    def update_animation(self):
        self.animation_speed = 0 + abs(self.speed) / self.max_speed * 0.3
        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.frames):
            self.current_frame = 0
        self.original_image = self.frames[int(self.current_frame)]
        
    def update(self):
        self.update_animation()
        
        self.velocity *= self.friction
        
        self.position += self.velocity
        self.rect.center = self.position
        
        self.image = pygame.transform.rotate(self.original_image, -self.angle)
        self.rect = self.image.get_rect(center=self.rect.center)
        
        self.speed = self.velocity.length()
        
        if pygame.time.get_ticks() - self.last_drift_time > 1000 and abs(self.speed) > 3:
            self.drift_points += int(self.speed * 10)
            self.last_drift_time = pygame.time.get_ticks()
        
        if pygame.time.get_ticks() - self.last_engine_play > 100 and abs(self.speed) > 1:
            if self.engine_sound and not self.engine_channel.get_busy():
                pitch = 0.5 + abs(self.speed) / self.max_speed * 0.5
                self.engine_channel.set_volume(0.1 + abs(self.speed) / self.max_speed * 0.7)
                self.engine_channel.play(self.engine_sound)
                self.last_engine_play = pygame.time.get_ticks()
    
    def accelerate(self):
        rad = math.radians(self.angle)
        self.acceleration = pygame.math.Vector2(math.sin(rad), -math.cos(rad)) * self.acceleration_value
        
        self.velocity += self.acceleration

        if self.velocity.length() > self.max_speed:
            self.velocity = self.velocity.normalize() * self.max_speed
    
    def brake(self):
        if self.velocity.length() > 0.1:
            brake_force = self.velocity.normalize() * -self.deceleration * 2
            self.velocity += brake_force
        else:
            self.velocity = pygame.math.Vector2(0, 0)
    
    def reverse(self):
        rad = math.radians(self.angle)
        reverse_accel = pygame.math.Vector2(math.sin(rad), -math.cos(rad)) * -self.acceleration_value * 0.5
        
        self.velocity += reverse_accel
        
        if self.velocity.length() > self.max_reverse_speed:
            self.velocity = self.velocity.normalize() * self.max_reverse_speed
    
    def coast(self):
        if self.velocity.length() > 0.1:
            self.velocity *= 0.98
        else:
            self.velocity = pygame.math.Vector2(0, 0)
    
    def turn_left(self):
        turn_speed = self.rotation_speed * (0.5 + abs(self.speed) / self.max_speed * 0.5)
        self.angle -= turn_speed
        
        if abs(self.speed) > 3:
            self.velocity *= self.drift_factor
            self.drift_points += int(turn_speed * 2)
    
    def turn_right(self):
        turn_speed = self.rotation_speed * (0.5 + abs(self.speed) / self.max_speed * 0.5)
        self.angle += turn_speed

        if abs(self.speed) > 3:
            self.velocity *= self.drift_factor
            self.drift_points += int(turn_speed * 2)

class Camera:
    def __init__(self, width, height):
        self.camera = pygame.Rect(0, 0, width, height)
        self.width = width
        self.height = height
        self.smooth_speed = 5
        
    def apply(self, entity):
        return entity.rect.move(self.camera.topleft)
        
    def update(self, target):
        x = -target.rect.centerx + int(SCREEN_WIDTH / 2)
        y = -target.rect.centery + int(SCREEN_HEIGHT / 2)

        x = min(0, x)
        y = min(0, y)
        x = max(-(self.width - SCREEN_WIDTH), x)
        y = max(-(self.height - SCREEN_HEIGHT), y)
        
        self.camera.x += (x - self.camera.x) / self.smooth_speed
        self.camera.y += (y - self.camera.y) / self.smooth_speed

class Track:
    def __init__(self):
        self.frames = []
        self.load_frames()
        self.current_frame = 0
        self.animation_speed = 0.05
        self.image = self.frames[0]
        self.rect = self.image.get_rect()
        self.collision_map = load_image("collision.png", (MAP_WIDTH, MAP_HEIGHT))
        self.start_pos = (300, 300)
        self.finish_pos = (MAP_WIDTH - 300, MAP_HEIGHT - 300)
        self.finish_rect = pygame.Rect(self.finish_pos[0] - 50, self.finish_pos[1] - 50, 100, 100)
    
    def load_frames(self):
        for i in range(4):
            frame = load_image(f"track_anim{i}.png", (MAP_WIDTH, MAP_HEIGHT))
            self.frames.append(frame)
    
    def update(self):
        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.frames):
            self.current_frame = 0
        self.image = self.frames[int(self.current_frame)]
    
    def check_collision(self, car):
        if 0 <= car.rect.centerx < MAP_WIDTH and 0 <= car.rect.centery < MAP_HEIGHT:
            try:
                pixel_color = self.collision_map.get_at((int(car.rect.centerx), int(car.rect.centery)))
                if pixel_color == BLACK:
                    car.velocity = -car.velocity * 0.9
                    car.drift_points = max(0, car.drift_points - 400)
                elif pixel_color == GREEN:
                    car.drift_points += 20
                elif pixel_color == RED:
                    car.velocity *= 0.95
            except IndexError:
                pass

        if car.rect.colliderect(self.finish_rect):
            return True
        return False

class GameState:
    def __init__(self):
        self.state = "car_selection"
        self.selected_car = 1
        self.countdown_timer = 0
        self.countdown_number = 3
        self.race_start_time = 0
        self.race_time = 0
        self.results_bg = load_image("car_select.png", (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.music = load_sound("music.wav")
        self.music_channel = pygame.mixer.Channel(1)
    
    def change_state(self, new_state):
        self.state = new_state
        if new_state == "racing":
            self.race_start_time = pygame.time.get_ticks()
            if self.music:
                self.music_channel.play(self.music, loops=-1)
        elif new_state == "car_selection":
            self.music_channel.stop()
    
    def update(self):
        if self.state == "countdown":
            self.countdown_timer += 1
            if self.countdown_timer >= 60:
                self.countdown_timer = 0
                self.countdown_number -= 1
                if self.countdown_number < 0:
                    self.change_state("racing")
        
        if self.state == "racing":
            self.race_time = (pygame.time.get_ticks() - self.race_start_time) / 1000  # в секундах
    
    def get_formatted_time(self):
        minutes = int(self.race_time // 60)
        seconds = int(self.race_time % 60)
        milliseconds = int((self.race_time % 1) * 1000)
        return f"{minutes:02}:{seconds:02}.{milliseconds:03}"

def main():
    clock = pygame.time.Clock()
    running = True

    game_state = GameState()
    track = Track()

    camera = Camera(MAP_WIDTH, MAP_HEIGHT)

    all_sprites = pygame.sprite.Group()
    car = None

    count_images = [
        load_image("count3.png", (200, 200)),
        load_image("count2.png", (200, 200)),
        load_image("count1.png", (200, 200)),
        load_image("count4.png", (200, 200))
    ]

    font_large = pygame.font.SysFont("Arial", 48)
    font_medium = pygame.font.SysFont("Arial", 36)
    font_small = pygame.font.SysFont("Arial", 24)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.KEYDOWN:
                if game_state.state == "car_selection":
                    if event.key == pygame.K_LEFT:
                        game_state.selected_car = max(1, game_state.selected_car - 1)
                    elif event.key == pygame.K_RIGHT:
                        game_state.selected_car = min(3, game_state.selected_car + 1)
                    elif event.key == pygame.K_RETURN:
                        game_state.change_state("countdown")
                        car = Car(game_state.selected_car)
                        car.position = pygame.math.Vector2(track.start_pos)
                        all_sprites.add(car)
                
                if game_state.state == "results" and event.key == pygame.K_RETURN:
                    game_state.change_state("car_selection")
                    all_sprites.empty()

        game_state.update()

        if game_state.state == "racing" and car:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w]:
                car.accelerate()
            elif keys[pygame.K_s]:
                car.brake()
            elif keys[pygame.K_x]:
                car.reverse()
            else:
                car.coast()
                
            if keys[pygame.K_a]:
                car.turn_left()
            if keys[pygame.K_d]:
                car.turn_right()

            if track.check_collision(car):
                game_state.change_state("results")

        track.update()
        if car:
            all_sprites.update()
            camera.update(car)

        screen.fill(BLACK)

        screen.blit(track.image, (0, 0), area=pygame.Rect(-camera.camera.x, -camera.camera.y, SCREEN_WIDTH, SCREEN_HEIGHT))

        for sprite in all_sprites:
            screen.blit(sprite.image, (sprite.rect.x + camera.camera.x, sprite.rect.y + camera.camera.y))

        if game_state.state == "car_selection":
            text = font_large.render(f"Выберите машину: {game_state.selected_car}", True, WHITE)
            screen.blit(text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 200))
            
            preview_car = load_image(f"car{game_state.selected_car}_anim0.png", (240, 460))
            screen.blit(preview_car, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 100))

            instruction = font_medium.render("Стрелки: выбор, Enter: подтвердить", True, WHITE)
            screen.blit(instruction, (SCREEN_WIDTH // 2 - 210, SCREEN_HEIGHT // 2 - 140))

        elif game_state.state == "countdown":
            if game_state.countdown_number >= 0:
                count_img = count_images[game_state.countdown_number]
                screen.blit(count_img, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 100))
            else:
                if game_state.countdown_timer < 60:
                    count_img = count_images[3]
                    screen.blit(count_img, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 100))

        elif game_state.state == "racing":
            time_text = font_large.render(game_state.get_formatted_time(), True, WHITE)
            screen.blit(time_text, (SCREEN_WIDTH - 250, 20))
            
            drift_text = font_large.render(f"Очки: {car.drift_points}", True, WHITE)
            screen.blit(drift_text, (20, 20))

        elif game_state.state == "results" and car:
            screen.blit(game_state.results_bg, (0, 0))

            title = font_large.render("Результаты заезда", True, WHITE)
            screen.blit(title, (SCREEN_WIDTH // 2 - 150, 150))

            time_result = font_medium.render(f"Время: {game_state.get_formatted_time()}", True, WHITE)
            screen.blit(time_result, (SCREEN_WIDTH // 2 - 100, 220))

            drift_result = font_medium.render(f"Очки: {car.drift_points}", True, WHITE)
            screen.blit(drift_result, (SCREEN_WIDTH // 2 - 100, 280))

            car_image = pygame.transform.scale(car.frames[0], (240, 460))
            screen.blit(car_image, (SCREEN_WIDTH // 2 - 120, 320))

            instruction = font_small.render("Нажмите Enter для продолжения", True, WHITE)
            screen.blit(instruction, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 50))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()