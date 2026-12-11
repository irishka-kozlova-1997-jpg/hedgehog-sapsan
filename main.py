import pygame
import random
import math
import sys
import json
import os

# ==========================================
# ИНИЦИАЛИЗАЦИЯ И НАСТРОЙКИ
# ==========================================
pygame.init()
try:
    pygame.mixer.init()
except Exception:
    pass

WIDTH, HEIGHT = 1280, 720
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Мопс на Сапсане: Побег от Монстров (PC Edition)")
clock = pygame.time.Clock()

# Шрифты
font_sm = pygame.font.SysFont("arial", 18, bold=True)
font_md = pygame.font.SysFont("arial", 24, bold=True)
font_lg = pygame.font.SysFont("arial", 42, bold=True)
font_xl = pygame.font.SysFont("arial", 64, bold=True)
font_title = pygame.font.SysFont("arial", 52, bold=True)

# Цвета
WHITE = (255, 255, 255)
BLACK = (15, 18, 25)
RED = (225, 45, 55)
RZD_RED = (210, 30, 40)
TRAIN_SILVER = (225, 230, 238)
TRAIN_DARK = (45, 52, 65)
GOLD = (255, 210, 60)
CYAN = (80, 210, 255)
GREEN = (80, 220, 120)
GRAY = (120, 130, 150)

# Станции маршрута Москва — Санкт-Петербург
STATIONS = [
    ("Москва (Ленинградский вкз.)", 0),
    ("Химки", 18),
    ("Крюково (Зеленоград)", 38),
    ("Тверь", 167),
    ("Вышний Волочёк", 286),
    ("Бологое-Московское", 331),
    ("Окуловка", 401),
    ("Малая Вишера", 488),
    ("Чудово-Московское", 532),
    ("Санкт-Петербург (Московский вкз.)", 650),
]

# Популярные TikTok / интернет-монстры
MONSTERS = [
    {
        "name": "Скибиди-Унитаз (Skibidi)",
        "color": (240, 240, 245),
        "eye_color": (255, 30, 30),
        "speed_range": (450, 1450),
        "desc": "Несётся по рельсам с безумной песней! Держи скорость выше 1450 км/ч или резко сбрасывай!"
    },
    {
        "name": "Хагги Вагги (Huggy Wuggy)",
        "color": (30, 90, 220),
        "eye_color": (255, 220, 0),
        "speed_range": (600, 1650),
        "desc": "Длинные синие лапы тянутся к крыше! Разгоняйся до 1700+ км/ч!"
    },
    {
        "name": "Сиреноголовый (Siren Head)",
        "color": (110, 75, 55),
        "eye_color": (255, 100, 50),
        "speed_range": (300, 1350),
        "desc": "Шагает вдоль путей и воет сиренами! Оторвись на высокой скорости!"
    },
    {
        "name": "Картун Кэт (Cartoon Cat)",
        "color": (25, 25, 30),
        "eye_color": (255, 255, 255),
        "speed_range": (800, 1750),
        "desc": "Самый быстрый кошмар из TikTok! Балансируй на грани срыва (1760-1850 км/ч)!"
    }
]

# ==========================================
# СКИНЫ МОПСА (покупаются за очки)
# ==========================================
SKINS = [
    {
        "id": "classic",
        "name": "Классический",
        "price": 0,
        "body": (218, 185, 140),
        "head": (225, 192, 148),
        "mask": (42, 36, 34),
        "ear": (38, 32, 30),
        "legs": (195, 160, 118),
        "tail": (180, 145, 105),
        "desc": "Обычный бежевый мопс"
    },
    {
        "id": "black",
        "name": "Чёрный Мопс",
        "price": 500,
        "body": (45, 40, 38),
        "head": (55, 50, 48),
        "mask": (20, 18, 16),
        "ear": (25, 22, 20),
        "legs": (60, 55, 52),
        "tail": (40, 35, 33),
        "desc": "Элегантный чёрный окрас"
    },
    {
        "id": "white",
        "name": "Белоснежный",
        "price": 800,
        "body": (245, 245, 248),
        "head": (250, 250, 252),
        "mask": (60, 55, 50),
        "ear": (200, 195, 190),
        "legs": (230, 228, 225),
        "tail": (220, 215, 210),
        "desc": "Чистый белый мопс"
    },
    {
        "id": "golden",
        "name": "Золотой",
        "price": 1500,
        "body": (255, 200, 80),
        "head": (255, 215, 100),
        "mask": (90, 60, 20),
        "ear": (200, 140, 40),
        "legs": (240, 180, 60),
        "tail": (220, 160, 50),
        "desc": "Роскошный золотой окрас"
    },
    {
        "id": "pink",
        "name": "Розовый",
        "price": 1200,
        "body": (255, 170, 190),
        "head": (255, 185, 200),
        "mask": (180, 80, 100),
        "ear": (220, 120, 140),
        "legs": (240, 150, 170),
        "tail": (230, 140, 160),
        "desc": "Милый розовый мопс"
    },
    {
        "id": "blue",
        "name": "Кибер-Синий",
        "price": 2000,
        "body": (80, 140, 220),
        "head": (100, 160, 240),
        "mask": (30, 50, 90),
        "ear": (50, 90, 160),
        "legs": (70, 120, 200),
        "tail": (60, 110, 190),
        "desc": "Футуристический синий"
    },
    {
        "id": "green",
        "name": "Изумрудный",
        "price": 1800,
        "body": (60, 180, 100),
        "head": (80, 200, 120),
        "mask": (20, 60, 30),
        "ear": (40, 120, 60),
        "legs": (50, 160, 90),
        "tail": (45, 150, 80),
        "desc": "Яркий зелёный окрас"
    },
    {
        "id": "fire",
        "name": "Огненный",
        "price": 3000,
        "body": (255, 90, 40),
        "head": (255, 120, 50),
        "mask": (80, 20, 10),
        "ear": (200, 50, 20),
        "legs": (240, 80, 30),
        "tail": (220, 60, 25),
        "desc": "Горящий огненный мопс"
    },
    {
        "id": "rainbow",
        "name": "Радужный",
        "price": 5000,
        "body": (255, 100, 150),
        "head": (100, 200, 255),
        "mask": (80, 40, 120),
        "ear": (255, 200, 50),
        "legs": (120, 255, 150),
        "tail": (200, 100, 255),
        "desc": "Легендарный радужный скин"
    },
]

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save_data.json")

# ==========================================
# ДОСТИЖЕНИЯ
# ==========================================
ACHIEVEMENTS = [
    {"id": "first_ride", "name": "Первая поездка", "desc": "Начать любую игру", "icon": "🚂", "reward": 50},
    {"id": "speed_500", "name": "Разгон", "desc": "Достичь 500 км/ч", "icon": "💨", "reward": 100},
    {"id": "speed_1000", "name": "Тысячник", "desc": "Достичь 1000 км/ч", "icon": "⚡", "reward": 200},
    {"id": "speed_1500", "name": "На грани", "desc": "Достичь 1500 км/ч", "icon": "🔥", "reward": 300},
    {"id": "speed_2000", "name": "Максималка", "desc": "Достичь 2000 км/ч", "icon": "🚀", "reward": 500},
    {"id": "edge_5", "name": "Крепкая хватка", "desc": "Продержаться на грани 5 секунд", "icon": "💪", "reward": 150},
    {"id": "edge_15", "name": "Железные лапы", "desc": "Продержаться на грани 15 секунд", "icon": "🦾", "reward": 400},
    {"id": "edge_30", "name": "Несгибаемый", "desc": "Продержаться на грани 30 секунд", "icon": "🏆", "reward": 800},
    {"id": "first_points", "name": "Первые очки", "desc": "Заработать очки в режиме побега", "icon": "⭐", "reward": 50},
    {"id": "points_1k", "name": "Тысячник очков", "desc": "Накопить 1000 очков всего", "icon": "💰", "reward": 200},
    {"id": "points_5k", "name": "Богач", "desc": "Накопить 5000 очков всего", "icon": "💎", "reward": 500},
    {"id": "points_10k", "name": "Миллионер Сапсана", "desc": "Накопить 10000 очков всего", "icon": "👑", "reward": 1000},
    {"id": "chase_start", "name": "Охота началась", "desc": "Начать режим побега от монстра", "icon": "👾", "reward": 50},
    {"id": "survive_chase", "name": "Убежал!", "desc": "Закончить забег побега, не будучи пойманным", "icon": "🏃", "reward": 250},
    {"id": "caught", "name": "Пойман!", "desc": "Быть пойманным монстром", "icon": "😱", "reward": 100},
    {"id": "blown", "name": "Сдуло!", "desc": "Сорваться с Сапсана ветром", "icon": "🌪️", "reward": 100},
    {"id": "all_monsters", "name": "Знаком со всеми", "desc": "Встретить всех 4 монстров", "icon": "👹", "reward": 400},
    {"id": "first_skin", "name": "Новый образ", "desc": "Купить первый скин", "icon": "🎨", "reward": 150},
    {"id": "all_skins", "name": "Коллекционер", "desc": "Открыть все скины мопса", "icon": "🌈", "reward": 1500},
    {"id": "full_route", "name": "Москва — Питер", "desc": "Проехать все станции маршрута за один забег", "icon": "📍", "reward": 600},
    {"id": "night_storm", "name": "Гроза в ночи", "desc": "Ехать ночью во время грозы", "icon": "⛈️", "reward": 200},
    {"id": "squish", "name": "Вжатый", "desc": "Почувствовать вжимание в вагон (~1000 км/ч)", "icon": "🫣", "reward": 100},
]

ACHIEVEMENT_MAP = {a["id"]: a for a in ACHIEVEMENTS}

def load_save():
    default = {
        "total_points": 0,
        "unlocked_skins": ["classic"],
        "current_skin": "classic",
        "best_survival": 0.0,
        "best_score_run": 0,
        "achievements": [],
        "stats": {
            "max_speed": 0.0,
            "max_edge_time": 0.0,
            "monsters_met": [],
            "stations_visited": [],
            "times_caught": 0,
            "times_blown": 0,
            "games_played": 0,
            "chase_games": 0,
        }
    }
    try:
        if os.path.exists(SAVE_FILE):
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for k, v in default.items():
                    if k not in data:
                        data[k] = v
                if "stats" not in data or not isinstance(data["stats"], dict):
                    data["stats"] = default["stats"]
                else:
                    for sk, sv in default["stats"].items():
                        if sk not in data["stats"]:
                            data["stats"][sk] = sv
                if "achievements" not in data:
                    data["achievements"] = []
                return data
    except Exception:
        pass
    return default

def save_progress(data):
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Ошибка сохранения:", e)

# ==========================================
# СОСТОЯНИЕ ИГРЫ
# ==========================================
class GameState:
    def __init__(self):
        self.screen_mode = "MENU"        # MENU, PLAYING, SHOP, ACHIEVEMENTS
        self.game_mode = "NORMAL"        # NORMAL или CHASE

        self.speed = 120.0
        self.distance_km = 0.0
        self.is_night = False
        self.weather = "CLEAR"
        self.chase_mode = False
        self.pug_state = "ROOF"
        self.pug_x = 560.0
        self.pug_y = 390.0
        self.pug_vx = 0.0
        self.pug_vy = 0.0
        self.pug_angle = 0.0

        self.stamina = 100.0
        self.survival_timer = 0.0
        self.best_survival = 0.0
        self.score = 0
        self.run_points = 0

        self.monster_idx = 0
        self.monster_x = -250.0
        self.monster_bob = 0.0

        self.track_offset = 0.0
        self.bg_offset = 0.0
        self.poles_offset = 0.0
        self.particles = []
        self.lightning_timer = 0.0
        self.station_banner = ""
        self.station_banner_timer = 0.0
        self.last_station_idx = 0

        # Меню / магазин / достижения
        self.menu_selected = 0
        self.shop_selected = 0
        self.ach_scroll = 0
        self.message = ""
        self.message_timer = 0.0

        # Уведомления о достижениях (очередь)
        self.ach_notifications = []   # list of (name, timer)
        self.run_stations = set()
        self.run_survived_chase = True  # сбрасывается если поймали
        self._prev_pug_state = "ROOF"

        # Сохранение
        self.save = load_save()
        self.best_survival = self.save.get("best_survival", 0.0)
        self.current_skin_id = self.save.get("current_skin", "classic")

    def get_skin(self):
        for s in SKINS:
            if s["id"] == self.current_skin_id:
                return s
        return SKINS[0]

    def has_achievement(self, ach_id):
        return ach_id in self.save.get("achievements", [])

    def unlock_achievement(self, ach_id):
        if self.has_achievement(ach_id):
            return False
        ach = ACHIEVEMENT_MAP.get(ach_id)
        if not ach:
            return False
        unlocked = self.save.get("achievements", [])
        unlocked.append(ach_id)
        self.save["achievements"] = unlocked
        reward = ach.get("reward", 0)
        if reward > 0:
            self.save["total_points"] = self.save.get("total_points", 0) + reward
        self.ach_notifications.append({
            "name": ach["name"],
            "desc": ach["desc"],
            "icon": ach.get("icon", "🏅"),
            "reward": reward,
            "timer": 4.0
        })
        save_progress(self.save)
        return True

    def check_achievements(self):
        """Проверка условий достижений (вызывается каждый кадр в игре и при событиях)"""
        stats = self.save.setdefault("stats", {})
        total_pts = self.save.get("total_points", 0) + self.run_points

        # Скорость
        if self.speed >= 500:
            self.unlock_achievement("speed_500")
        if self.speed >= 1000:
            self.unlock_achievement("speed_1000")
        if self.speed >= 1500:
            self.unlock_achievement("speed_1500")
        if self.speed >= 1990:
            self.unlock_achievement("speed_2000")

        max_spd = stats.get("max_speed", 0.0)
        if self.speed > max_spd:
            stats["max_speed"] = self.speed

        # Время на грани
        if self.survival_timer >= 5.0:
            self.unlock_achievement("edge_5")
        if self.survival_timer >= 15.0:
            self.unlock_achievement("edge_15")
        if self.survival_timer >= 30.0:
            self.unlock_achievement("edge_30")
        if self.survival_timer > stats.get("max_edge_time", 0.0):
            stats["max_edge_time"] = self.survival_timer

        # Очки
        if self.score > 0 or self.run_points > 0:
            self.unlock_achievement("first_points")
        if total_pts >= 1000:
            self.unlock_achievement("points_1k")
        if total_pts >= 5000:
            self.unlock_achievement("points_5k")
        if total_pts >= 10000:
            self.unlock_achievement("points_10k")

        # Монстры
        if self.chase_mode:
            met = stats.setdefault("monsters_met", [])
            mid = self.monster_idx
            if mid not in met:
                met.append(mid)
            if len(met) >= 4:
                self.unlock_achievement("all_monsters")

        # Станции
        if len(self.run_stations) >= len(STATIONS):
            self.unlock_achievement("full_route")

        # Ночь + гроза
        if self.is_night and self.weather == "STORM":
            self.unlock_achievement("night_storm")

        # Вжимание
        if 930 <= self.speed <= 1070:
            self.unlock_achievement("squish")

        # Все скины
        unlocked_skins = self.save.get("unlocked_skins", ["classic"])
        if len(unlocked_skins) >= len(SKINS):
            self.unlock_achievement("all_skins")
        if len([s for s in unlocked_skins if s != "classic"]) >= 1:
            self.unlock_achievement("first_skin")

    def reset_pug(self, full=False):
        self.speed = 250.0 if self.game_mode == "CHASE" else 150.0
        self.pug_state = "ROOF"
        self.pug_x = 560.0
        self.pug_y = 390.0
        self.pug_vx = 0.0
        self.pug_vy = 0.0
        self.pug_angle = 0.0
        self.stamina = 100.0
        self.survival_timer = 0.0
        self.monster_x = -300.0
        self.monster_idx = random.randint(0, len(MONSTERS) - 1)
        self._prev_pug_state = "ROOF"
        if full:
            self.score = 0
            self.run_points = 0
            self.distance_km = 0.0
            self.run_stations = set()
            self.run_survived_chase = True

    def start_game(self, mode):
        self.game_mode = mode
        self.chase_mode = (mode == "CHASE")
        self.screen_mode = "PLAYING"
        self.reset_pug(full=True)
        self.unlock_achievement("first_ride")
        stats = self.save.setdefault("stats", {})
        stats["games_played"] = stats.get("games_played", 0) + 1
        if mode == "CHASE":
            self.unlock_achievement("chase_start")
            stats["chase_games"] = stats.get("chase_games", 0) + 1
        save_progress(self.save)

    def add_points(self, pts):
        if self.game_mode == "CHASE" and pts > 0:
            self.score += pts
            self.run_points += pts

    def end_run_and_save(self):
        # События конца забега
        if self.pug_state == "CAUGHT":
            self.unlock_achievement("caught")
            self.run_survived_chase = False
            stats = self.save.setdefault("stats", {})
            stats["times_caught"] = stats.get("times_caught", 0) + 1
        elif self.pug_state == "FLYING":
            self.unlock_achievement("blown")
            stats = self.save.setdefault("stats", {})
            stats["times_blown"] = stats.get("times_blown", 0) + 1
        elif self.game_mode == "CHASE" and self.run_survived_chase and self.score > 0:
            self.unlock_achievement("survive_chase")

        if self.run_points > 0:
            self.save["total_points"] = self.save.get("total_points", 0) + self.run_points
            if self.score > self.save.get("best_score_run", 0):
                self.save["best_score_run"] = self.score
            self.run_points = 0
        if self.best_survival > self.save.get("best_survival", 0.0):
            self.save["best_survival"] = self.best_survival
        self.save["current_skin"] = self.current_skin_id
        self.check_achievements()
        save_progress(self.save)

    def buy_skin(self, skin_id):
        skin = next((s for s in SKINS if s["id"] == skin_id), None)
        if not skin:
            return False
        unlocked = self.save.get("unlocked_skins", ["classic"])
        if skin_id in unlocked:
            self.current_skin_id = skin_id
            self.save["current_skin"] = skin_id
            save_progress(self.save)
            self.message = f"Скин «{skin['name']}» выбран!"
            self.message_timer = 2.5
            return True
        total = self.save.get("total_points", 0)
        if total >= skin["price"]:
            self.save["total_points"] = total - skin["price"]
            unlocked.append(skin_id)
            self.save["unlocked_skins"] = unlocked
            self.current_skin_id = skin_id
            self.save["current_skin"] = skin_id
            self.check_achievements()
            save_progress(self.save)
            self.message = f"Куплен скин «{skin['name']}»!"
            self.message_timer = 2.5
            return True
        else:
            self.message = f"Не хватает очков! Нужно {skin['price']}"
            self.message_timer = 2.5
            return False


state = GameState()

# Инициализация погодных частиц
for _ in range(180):
    state.particles.append([random.randint(0, WIDTH), random.randint(0, HEIGHT), random.uniform(4, 12)])

# ==========================================
# ОТРИСОВКА ОБЪЕКТОВ
# ==========================================
def draw_sky_and_bg(surf, st):
    if st.is_night:
        top_col = (8, 12, 28)
        bot_col = (22, 32, 58)
    elif st.weather in ("RAIN", "STORM"):
        top_col = (55, 65, 80)
        bot_col = (95, 108, 125)
    else:
        top_col = (70, 155, 235)
        bot_col = (175, 220, 250)

    for y in range(0, 520, 4):
        t = y / 520.0
        r = int(top_col[0] * (1 - t) + bot_col[0] * t)
        g = int(top_col[1] * (1 - t) + bot_col[1] * t)
        b = int(top_col[2] * (1 - t) + bot_col[2] * t)
        pygame.draw.rect(surf, (r, g, b), (0, y, WIDTH, 4))

    if st.weather == "STORM" and st.lightning_timer > 0:
        flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        flash.fill((230, 240, 255, int(140 * st.lightning_timer)))
        surf.blit(flash, (0, 0))

    if st.is_night:
        pygame.draw.circle(surf, (245, 245, 220), (1050, 100), 34)
        pygame.draw.circle(surf, top_col, (1038, 92), 30)
    elif st.weather == "CLEAR":
        pygame.draw.circle(surf, (255, 240, 150), (1050, 100), 42)

    tree_col = (14, 24, 22) if st.is_night else ((180, 195, 210) if st.weather == "SNOW" else (42, 95, 58))
    for i in range(-1, 18):
        x = (i * 90 - int(st.bg_offset * 0.25) % 90)
        pygame.draw.polygon(surf, tree_col, [(x, 510), (x + 45, 430), (x + 90, 510)])

    ground_col = (20, 25, 30) if st.is_night else ((230, 238, 245) if st.weather == "SNOW" else (65, 110, 55))
    pygame.draw.rect(surf, ground_col, (0, 510, WIDTH, 210))

    pygame.draw.rect(surf, (55, 52, 50), (0, 540, WIDTH, 45))
    sleeper_step = 40
    for i in range(-2, WIDTH // sleeper_step + 3):
        sx = i * sleeper_step - int(st.track_offset) % sleeper_step
        pygame.draw.rect(surf, (35, 30, 28), (sx, 545, 18, 35))
    pygame.draw.line(surf, (170, 180, 190), (0, 548), (WIDTH, 548), 4)
    pygame.draw.line(surf, (170, 180, 190), (0, 574), (WIDTH, 574), 4)

    pole_step = 320
    for i in range(-1, WIDTH // pole_step + 3):
        px = i * pole_step - int(st.poles_offset) % pole_step
        pygame.draw.rect(surf, (90, 95, 105), (px, 230, 8, 320))
        pygame.draw.line(surf, (90, 95, 105), (px - 25, 260), (px + 25, 260), 4)
    pygame.draw.line(surf, (40, 45, 55), (0, 260), (WIDTH, 260), 2)
    pygame.draw.line(surf, (40, 45, 55), (0, 285), (WIDTH, 285), 1)


def draw_sapsan(surf, st):
    shake_y = 0
    if st.speed > 700:
        shake_y = random.uniform(-1.5, 1.5) * (st.speed / 1200.0)

    train_y = 395 + shake_y
    train_h = 148

    if st.is_night:
        beam = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pts = [(940, train_y + 108), (WIDTH, train_y + 30), (WIDTH, train_y + 210)]
        pygame.draw.polygon(beam, (255, 250, 200, 75), pts)
        surf.blit(beam, (0, 0))

    body_rect = pygame.Rect(140, train_y, 660, train_h)
    pygame.draw.rect(surf, TRAIN_SILVER, body_rect, border_top_left_radius=18)

    nose_pts = [
        (800, train_y),
        (865, train_y + 25),
        (935, train_y + 88),
        (955, train_y + 125),
        (945, train_y + train_h),
        (800, train_y + train_h)
    ]
    pygame.draw.polygon(surf, TRAIN_SILVER, nose_pts)

    pygame.draw.rect(surf, RZD_RED, (140, train_y + 92, 795, 18))
    pygame.draw.rect(surf, TRAIN_DARK, (140, train_y + 122, 805, 26))

    cab_pts = [(815, train_y + 14), (862, train_y + 32), (898, train_y + 72), (815, train_y + 72)]
    cab_col = (255, 235, 150) if st.is_night else (35, 50, 75)
    pygame.draw.polygon(surf, cab_col, cab_pts)

    win_col = (255, 228, 130) if st.is_night else (45, 65, 90)
    for wx in range(180, 770, 72):
        pygame.draw.rect(surf, (30, 35, 45), (wx - 2, train_y + 32, 54, 38), border_radius=8)
        pygame.draw.rect(surf, win_col, (wx, train_y + 34, 50, 34), border_radius=6)

    pygame.draw.rect(surf, (130, 140, 155), (490, train_y + 78, 95, 6), border_radius=3)

    headlight_col = (255, 255, 220) if st.is_night else (210, 220, 230)
    pygame.draw.circle(surf, headlight_col, (938, int(train_y + 108)), 9)
    pygame.draw.circle(surf, RZD_RED, (944, int(train_y + 122)), 5)

    for bx in [230, 460, 720]:
        pygame.draw.rect(surf, (25, 28, 35), (bx - 35, train_y + 135, 70, 22), border_radius=5)
        pygame.draw.circle(surf, (75, 80, 90), (bx - 18, int(train_y + 150)), 14)
        pygame.draw.circle(surf, (75, 80, 90), (bx + 18, int(train_y + 150)), 14)


def draw_pug(surf, st):
    if st.pug_state not in ("FLYING", "CAUGHT"):
        if st.speed <= 360:
            st.pug_state = "ROOF"
            target_x, target_y = 550.0, 376.0
        elif st.speed <= 1550:
            st.pug_state = "SIDE"
            target_x, target_y = 535.0, 462.0
        else:
            st.pug_state = "EDGE"
            target_x, target_y = 515.0, 468.0

        st.pug_x += (target_x - st.pug_x) * 0.14
        st.pug_y += (target_y - st.pug_y) * 0.14

    px, py = int(st.pug_x), int(st.pug_y)
    wind_factor = min(1.8, st.speed / 1000.0)
    is_squished = 930 <= st.speed <= 1070

    skin = st.get_skin()
    pug_surf = pygame.Surface((160, 120), pygame.SRCALPHA)
    cx, cy = 85, 65

    scale_x = 1.0 + wind_factor * 0.28
    scale_y = 0.72 if is_squished else max(0.82, 1.0 - wind_factor * 0.1)

    body_w = int(58 * scale_x)
    body_h = int(38 * scale_y)
    pygame.draw.ellipse(pug_surf, skin["body"], (cx - body_w // 2, cy - body_h // 2 + 8, body_w, body_h))

    tail_stretch = int(wind_factor * 14)
    pygame.draw.arc(pug_surf, skin["tail"], (cx - body_w // 2 - 14 - tail_stretch, cy - 8, 22 + tail_stretch, 20), 0.2, 4.8, 5)

    head_x = cx + int(22 * scale_x)
    head_y = cy - 4
    pygame.draw.circle(pug_surf, skin["head"], (head_x, head_y), 21)

    pygame.draw.ellipse(pug_surf, skin["mask"], (head_x + 2, head_y - 6, 20, 18))

    ear_len = 14 + int(wind_factor * 16)
    pygame.draw.polygon(pug_surf, skin["ear"], [
        (head_x - 2, head_y - 16),
        (head_x - 12 - ear_len, head_y - 10 - int(wind_factor * 4)),
        (head_x - 6, head_y - 2)
    ])

    eye_r = 6 if st.speed > 900 else 5
    pygame.draw.circle(pug_surf, WHITE, (head_x + 8, head_y - 6), eye_r)
    pygame.draw.circle(pug_surf, BLACK, (head_x + 9, head_y - 6), 3)

    if st.speed > 400:
        tongue_len = int(min(36, (st.speed - 400) / 35.0))
        wave = int(math.sin(pygame.time.get_ticks() * 0.03) * 4)
        pygame.draw.line(pug_surf, (255, 105, 130), (head_x + 12, head_y + 7), (head_x - tongue_len, head_y + 10 + wave), 5)

    if st.pug_state == "ROOF":
        pygame.draw.rect(pug_surf, skin["legs"], (cx - 16, cy + 16, 8, 16), border_radius=3)
        pygame.draw.rect(pug_surf, skin["legs"], (cx + 14, cy + 16, 8, 16), border_radius=3)
    elif st.pug_state == "SIDE":
        pygame.draw.line(pug_surf, skin["legs"], (head_x - 4, head_y + 8), (head_x + 12, head_y + 22), 7)
        pygame.draw.line(pug_surf, skin["legs"], (cx - 10, cy + 10), (cx + 6, cy + 22), 7)
    elif st.pug_state == "EDGE":
        flutter = int(math.sin(pygame.time.get_ticks() * 0.04) * 6)
        pygame.draw.line(pug_surf, skin["legs"], (head_x, head_y + 6), (head_x + 16, head_y + 18 + flutter), 7)

    # Радужный эффект для легендарного скина
    if skin["id"] == "rainbow":
        t = pygame.time.get_ticks() * 0.005
        for i in range(3):
            col = (
                int(128 + 127 * math.sin(t + i)),
                int(128 + 127 * math.sin(t + 2 + i)),
                int(128 + 127 * math.sin(t + 4 + i))
            )
            pygame.draw.circle(pug_surf, (*col, 80), (cx, cy), 50 - i * 8, 2)

    if st.pug_state == "FLYING":
        pug_surf = pygame.transform.rotate(pug_surf, st.pug_angle)

    rect = pug_surf.get_rect(center=(px, py))
    surf.blit(pug_surf, rect.topleft)


def draw_monster(surf, st):
    if not st.chase_mode:
        return

    m = MONSTERS[st.monster_idx]
    mx = int(st.monster_x)
    if mx < -220:
        return

    st.monster_bob += 0.18
    bob = int(math.sin(st.monster_bob) * 10)
    my = 410 + bob

    aura = pygame.Surface((220, 220), pygame.SRCALPHA)
    pygame.draw.circle(aura, (220, 20, 40, 45), (110, 110), 95)
    surf.blit(aura, (mx - 110, my - 110))

    if st.monster_idx == 0:
        pygame.draw.rect(surf, m["color"], (mx - 45, my + 20, 90, 75), border_radius=12)
        pygame.draw.rect(surf, (200, 205, 215), (mx - 52, my - 5, 104, 30), border_radius=8)
        pygame.draw.rect(surf, m["color"], (mx - 50, my - 55, 32, 65), border_radius=6)
        pygame.draw.rect(surf, (225, 185, 155), (mx - 12, my - 55, 28, 55))
        pygame.draw.circle(surf, (235, 195, 165), (mx + 4, my - 68), 26)
        pygame.draw.circle(surf, m["eye_color"], (mx + 14, my - 72), 6)
        pygame.draw.arc(surf, BLACK, (mx - 6, my - 64, 24, 16), 3.2, 6.2, 4)

    elif st.monster_idx == 1:
        pygame.draw.ellipse(surf, m["color"], (mx - 40, my - 30, 80, 125))
        pygame.draw.polygon(surf, m["color"], [(mx - 45, my - 65), (mx + 45, my - 65), (mx + 30, my - 15), (mx - 30, my - 15)])
        pygame.draw.circle(surf, m["eye_color"], (mx - 14, my - 48), 8)
        pygame.draw.circle(surf, m["eye_color"], (mx + 18, my - 48), 8)
        pygame.draw.arc(surf, RED, (mx - 22, my - 40, 48, 22), 3.14, 6.28, 5)
        pygame.draw.line(surf, m["color"], (mx + 25, my - 10), (mx + 115, my - 35 + bob), 14)

    elif st.monster_idx == 2:
        pygame.draw.rect(surf, m["color"], (mx - 12, my - 60, 24, 165))
        pygame.draw.polygon(surf, (70, 50, 40), [(mx - 10, my - 75), (mx + 45, my - 95), (mx + 45, my - 55)])
        pygame.draw.polygon(surf, (70, 50, 40), [(mx + 10, my - 45), (mx - 40, my - 60), (mx - 40, my - 30)])
        pygame.draw.line(surf, m["color"], (mx + 8, my - 20), (mx + 95, my + 20 - bob), 10)

    else:
        pygame.draw.ellipse(surf, m["color"], (mx - 50, my - 40, 100, 140))
        pygame.draw.circle(surf, m["color"], (mx, my - 70), 38)
        pygame.draw.circle(surf, m["eye_color"], (mx - 12, my - 78), 10)
        pygame.draw.circle(surf, m["eye_color"], (mx + 16, my - 78), 10)
        pygame.draw.arc(surf, WHITE, (mx - 4, my - 46, 36, 18), 3.14, 6.28, 4)


def draw_weather_and_wind(surf, st):
    if st.speed > 300:
        alpha = min(190, int((st.speed - 300) / 9))
        wind_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        count = int(st.speed / 85)
        for i in range(count):
            wy = (i * 53 + int(pygame.time.get_ticks() * 0.7)) % HEIGHT
            wx = WIDTH - ((i * 197 + int(pygame.time.get_ticks() * (st.speed / 240.0))) % (WIDTH + 200))
            wlen = int(40 + st.speed * 0.08)
            pygame.draw.line(wind_surf, (220, 240, 255, alpha), (wx, wy), (wx + wlen, wy), 2)
        surf.blit(wind_surf, (0, 0))

    if st.weather in ("RAIN", "STORM"):
        for p in st.particles:
            pygame.draw.line(surf, (165, 200, 245), (p[0], p[1]), (p[0] - 14 - st.speed * 0.015, p[1] + 18), 2)
    elif st.weather == "SNOW":
        for p in st.particles:
            pygame.draw.circle(surf, WHITE, (int(p[0]), int(p[1])), 3)


def draw_hud(surf, st):
    panel = pygame.Surface((WIDTH - 40, 95), pygame.SRCALPHA)
    pygame.draw.rect(panel, (15, 20, 32, 210), (0, 0, WIDTH - 40, 95), border_radius=14)
    pygame.draw.rect(panel, (70, 90, 120, 180), (0, 0, WIDTH - 40, 95), 2, border_radius=14)
    surf.blit(panel, (20, 15))

    spd_col = GOLD if 930 <= st.speed <= 1070 else (RED if st.speed > 1550 else CYAN)
    spd_txt = font_lg.render(f"{int(st.speed)} км/ч", True, spd_col)
    surf.blit(spd_txt, (40, 24))

    status_map = {
        "ROOF": ("МОПС НА КРЫШЕ (0–360 км/ч)", (120, 240, 150)),
        "SIDE": ("ДЕРЖИТСЯ ЗА БОРТ", CYAN),
        "EDGE": ("НА ГРАНИ СРЫВА! (1550+ км/ч)", RED),
        "FLYING": ("МОПСА СДУЛО ВЕТРОМ!", RED),
        "CAUGHT": ("МОНСТР ДОГНАЛ МОПСА!", RED),
    }
    if 930 <= st.speed <= 1070 and st.pug_state == "SIDE":
        st_label, st_col = ("ВЖИМАЕТ В ВАГОН! (~1000 ± 50 км/ч)", GOLD)
    else:
        st_label, st_col = status_map[st.pug_state]

    surf.blit(font_sm.render(st_label, True, st_col), (40, 72))

    mode_label = "РЕЖИМ: ПОБЕГ" if st.game_mode == "CHASE" else "РЕЖИМ: ОБЫЧНЫЙ"
    mode_col = RED if st.game_mode == "CHASE" else GREEN
    surf.blit(font_sm.render(mode_label, True, mode_col), (380, 26))

    if st.game_mode == "CHASE":
        surf.blit(font_sm.render(f"Очки забега: {st.score}  |  Всего: {st.save.get('total_points', 0)}", True, GOLD), (380, 50))
        surf.blit(font_sm.render(f"Хватка: {int(st.stamina)}%  |  Рекорд: {st.best_survival:.1f} с", True, WHITE), (380, 72))
    else:
        surf.blit(font_sm.render(f"Скин: {st.get_skin()['name']}  |  [ESC] Меню", True, WHITE), (380, 50))

    weather_names = {"CLEAR": "Ясно", "RAIN": "Дождь", "SNOW": "Снег", "STORM": "Гроза"}
    time_name = "Ночь" if st.is_night else "День"
    surf.blit(font_sm.render(f"Маршрут: {st.distance_km:.1f} / 650 км", True, WHITE), (780, 26))
    surf.blit(font_sm.render(f"{time_name} [N]  |  {weather_names[st.weather]} [W]", True, (190, 210, 235)), (780, 54))

    if st.station_banner_timer > 0:
        b_surf = pygame.Surface((520, 48), pygame.SRCALPHA)
        pygame.draw.rect(b_surf, (20, 25, 40, 230), (0, 0, 520, 48), border_radius=10)
        pygame.draw.rect(b_surf, RZD_RED, (0, 0, 520, 48), 2, border_radius=10)
        txt = font_md.render(f"СТАНЦИЯ: {st.station_banner}", True, WHITE)
        b_surf.blit(txt, (260 - txt.get_width() // 2, 10))
        surf.blit(b_surf, (WIDTH // 2 - 260, 122))

    if st.chase_mode and st.pug_state not in ("FLYING", "CAUGHT"):
        m = MONSTERS[st.monster_idx]
        dist_m = max(0, int((500 - st.monster_x) / 5))
        warn_col = RED if dist_m < 35 else GOLD
        m_txt = font_sm.render(
            f"ПОГОНЯ: {m['name']} | Дистанция: {dist_m} м | Безопасная скорость: > {m['speed_range'][1]} км/ч",
            True, warn_col
        )
        surf.blit(m_txt, (30, HEIGHT - 62))

    ctrl_txt = font_sm.render(
        "←→/↑↓ Скорость | SPACE Вернуть | N День/Ночь | W Погода | C Монстр | S Магазин | A Достижения | ESC Меню",
        True, (200, 215, 235)
    )
    surf.blit(ctrl_txt, (30, HEIGHT - 32))

    if st.pug_state in ("FLYING", "CAUGHT"):
        overlay = pygame.Surface((640, 260), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (15, 18, 28, 240), (0, 0, 640, 260), border_radius=18)
        pygame.draw.rect(overlay, RED, (0, 0, 640, 260), 3, border_radius=18)

        title = "МОПСА СДУЛО С САПСАНА!" if st.pug_state == "FLYING" else f"{MONSTERS[st.monster_idx]['name'].upper()} ДОГНАЛ!"
        t1 = font_lg.render(title, True, RED)
        t2 = font_md.render(f"Продержался: {st.survival_timer:.2f} с (Рекорд: {st.best_survival:.2f} с)", True, WHITE)
        if st.game_mode == "CHASE":
            t3 = font_md.render(f"Очки забега: +{st.score}  (всего: {st.save.get('total_points', 0) + st.run_points})", True, GOLD)
        else:
            t3 = font_md.render("В обычном режиме очки не начисляются", True, GRAY)
        t4 = font_md.render("SPACE — вернуть  |  ESC — в меню", True, CYAN)

        overlay.blit(t1, (320 - t1.get_width() // 2, 25))
        overlay.blit(t2, (320 - t2.get_width() // 2, 90))
        overlay.blit(t3, (320 - t3.get_width() // 2, 135))
        overlay.blit(t4, (320 - t4.get_width() // 2, 190))
        surf.blit(overlay, (WIDTH // 2 - 320, HEIGHT // 2 - 130))


def draw_menu(surf, st):
    for y in range(0, HEIGHT, 4):
        t = y / HEIGHT
        r = int(12 * (1 - t) + 25 * t)
        g = int(18 * (1 - t) + 35 * t)
        b = int(35 * (1 - t) + 55 * t)
        pygame.draw.rect(surf, (r, g, b), (0, y, WIDTH, 4))

    title = font_title.render("МОПС НА САПСАНЕ", True, RZD_RED)
    sub = font_md.render("Москва — Санкт-Петербург  •  Побег от TikTok-монстров", True, (180, 200, 220))
    surf.blit(title, (WIDTH // 2 - title.get_width() // 2, 50))
    surf.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 110))

    unlocked_count = len(st.save.get("achievements", []))
    options = [
        ("ОБЫЧНЫЙ РЕЖИМ", "Спокойная поездка без монстров.\nОчки не начисляются.", GREEN),
        ("ПОБЕГ ОТ МОНСТРА", "Монстры преследуют Сапсан!\nОчки — только здесь. За них — скины.", RED),
        ("МАГАЗИН СКИНОВ", f"Очки: {st.save.get('total_points', 0)}  •  Купи и выбери скин.", GOLD),
        ("ДОСТИЖЕНИЯ", f"Открыто: {unlocked_count} / {len(ACHIEVEMENTS)}", CYAN),
    ]

    start_y = 165
    for i, (name, desc, col) in enumerate(options):
        y = start_y + i * 95
        selected = (st.menu_selected == i)
        bg_col = (30, 40, 60) if selected else (20, 28, 42)
        border = col if selected else (60, 70, 90)
        rect = pygame.Rect(WIDTH // 2 - 320, y, 640, 85)
        pygame.draw.rect(surf, bg_col, rect, border_radius=14)
        pygame.draw.rect(surf, border, rect, 3 if selected else 2, border_radius=14)

        name_s = font_lg.render(name, True, col if selected else WHITE)
        surf.blit(name_s, (rect.x + 24, rect.y + 10))
        for j, line in enumerate(desc.split("\n")):
            line_s = font_sm.render(line, True, (180, 195, 215))
            surf.blit(line_s, (rect.x + 24, rect.y + 50 + j * 18))

    hint = font_sm.render("↑↓ — выбор   |   ENTER / SPACE — подтвердить   |   ESC — выход", True, (160, 175, 195))
    surf.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT - 45))

    skin = st.get_skin()
    skin_txt = font_sm.render(f"Скин: {skin['name']}", True, CYAN)
    surf.blit(skin_txt, (WIDTH // 2 - skin_txt.get_width() // 2, HEIGHT - 70))


def draw_achievements(surf, st):
    for y in range(0, HEIGHT, 4):
        t = y / HEIGHT
        r = int(12 * (1 - t) + 22 * t)
        g = int(16 * (1 - t) + 28 * t)
        b = int(32 * (1 - t) + 48 * t)
        pygame.draw.rect(surf, (r, g, b), (0, y, WIDTH, 4))

    unlocked = set(st.save.get("achievements", []))
    title = font_title.render("ДОСТИЖЕНИЯ", True, GOLD)
    surf.blit(title, (WIDTH // 2 - title.get_width() // 2, 25))
    count_txt = font_md.render(f"{len(unlocked)} / {len(ACHIEVEMENTS)} открыто", True, WHITE)
    surf.blit(count_txt, (WIDTH // 2 - count_txt.get_width() // 2, 85))

    # Список с прокруткой
    visible = 6
    max_scroll = max(0, len(ACHIEVEMENTS) - visible)
    st.ach_scroll = max(0, min(st.ach_scroll, max_scroll))

    card_h = 78
    start_y = 130
    for i in range(st.ach_scroll, min(st.ach_scroll + visible, len(ACHIEVEMENTS))):
        ach = ACHIEVEMENTS[i]
        is_on = ach["id"] in unlocked
        y = start_y + (i - st.ach_scroll) * (card_h + 8)
        bg = (35, 55, 40) if is_on else (25, 28, 40)
        border = GREEN if is_on else (55, 60, 75)
        pygame.draw.rect(surf, bg, (80, y, WIDTH - 160, card_h), border_radius=12)
        pygame.draw.rect(surf, border, (80, y, WIDTH - 160, card_h), 2, border_radius=12)

        # Иконка-кружок
        icon_col = GOLD if is_on else (70, 75, 90)
        pygame.draw.circle(surf, icon_col, (130, y + card_h // 2), 26)
        status = "✓" if is_on else "?"
        st_s = font_md.render(status, True, BLACK if is_on else GRAY)
        surf.blit(st_s, (130 - st_s.get_width() // 2, y + card_h // 2 - st_s.get_height() // 2))

        name_col = WHITE if is_on else (140, 150, 165)
        name_s = font_md.render(ach["name"], True, name_col)
        surf.blit(name_s, (175, y + 12))
        desc_s = font_sm.render(ach["desc"], True, (160, 175, 195) if is_on else (100, 110, 125))
        surf.blit(desc_s, (175, y + 42))
        reward_s = font_sm.render(f"+{ach['reward']} очков", True, GOLD if is_on else (90, 90, 100))
        surf.blit(reward_s, (WIDTH - 220, y + 28))

    # Полоса прокрутки
    if max_scroll > 0:
        bar_h = 400
        thumb_h = max(30, int(bar_h * visible / len(ACHIEVEMENTS)))
        thumb_y = 130 + int((bar_h - thumb_h) * st.ach_scroll / max_scroll)
        pygame.draw.rect(surf, (40, 45, 60), (WIDTH - 50, 130, 8, bar_h), border_radius=4)
        pygame.draw.rect(surf, CYAN, (WIDTH - 50, thumb_y, 8, thumb_h), border_radius=4)

    # Статистика внизу
    stats = st.save.get("stats", {})
    stat_line = (
        f"Макс. скорость: {int(stats.get('max_speed', 0))} км/ч  •  "
        f"Рекорд на грани: {stats.get('max_edge_time', 0):.1f} с  •  "
        f"Игр: {stats.get('games_played', 0)}"
    )
    stat_s = font_sm.render(stat_line, True, (150, 165, 185))
    surf.blit(stat_s, (WIDTH // 2 - stat_s.get_width() // 2, HEIGHT - 70))

    hint = font_sm.render("↑↓ — прокрутка   |   ESC — назад в меню", True, (160, 175, 195))
    surf.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT - 40))


def draw_ach_notifications(surf, st):
    """Всплывающие уведомления о разблокировке достижений"""
    y_off = 140
    for i, note in enumerate(st.ach_notifications[:3]):
        alpha = min(1.0, note["timer"] / 0.5) if note["timer"] < 0.5 else min(1.0, (4.0 - note["timer"]) if note["timer"] > 3.5 else 1.0)
        # упрощённо: полная непрозрачность
        panel = pygame.Surface((480, 70), pygame.SRCALPHA)
        pygame.draw.rect(panel, (20, 30, 50, 230), (0, 0, 480, 70), border_radius=12)
        pygame.draw.rect(panel, GOLD, (0, 0, 480, 70), 2, border_radius=12)
        title_s = font_md.render(f"🏅 {note['name']}", True, GOLD)
        desc_s = font_sm.render(note["desc"], True, WHITE)
        rew_s = font_sm.render(f"+{note['reward']} очков", True, GREEN)
        panel.blit(title_s, (16, 8))
        panel.blit(desc_s, (16, 36))
        panel.blit(rew_s, (360, 36))
        surf.blit(panel, (WIDTH - 500, y_off + i * 80))


def draw_shop(surf, st):
    for y in range(0, HEIGHT, 4):
        t = y / HEIGHT
        r = int(15 * (1 - t) + 28 * t)
        g = int(20 * (1 - t) + 32 * t)
        b = int(40 * (1 - t) + 50 * t)
        pygame.draw.rect(surf, (r, g, b), (0, y, WIDTH, 4))

    title = font_title.render("МАГАЗИН СКИНОВ МОПСА", True, GOLD)
    surf.blit(title, (WIDTH // 2 - title.get_width() // 2, 30))

    pts = font_md.render(f"Ваши очки: {st.save.get('total_points', 0)}  (зарабатываются только в режиме побега)", True, WHITE)
    surf.blit(pts, (WIDTH // 2 - pts.get_width() // 2, 95))

    unlocked = st.save.get("unlocked_skins", ["classic"])
    cols = 3
    card_w, card_h = 360, 130
    start_x = (WIDTH - cols * card_w - (cols - 1) * 20) // 2
    start_y = 150

    for i, skin in enumerate(SKINS):
        col = i % cols
        row = i // cols
        x = start_x + col * (card_w + 20)
        y = start_y + row * (card_h + 16)

        selected = (st.shop_selected == i)
        is_unlocked = skin["id"] in unlocked
        is_current = skin["id"] == st.current_skin_id

        bg = (35, 50, 40) if is_current else ((40, 45, 70) if selected else (25, 30, 45))
        border = GREEN if is_current else (GOLD if selected else (70, 80, 100))
        pygame.draw.rect(surf, bg, (x, y, card_w, card_h), border_radius=12)
        pygame.draw.rect(surf, border, (x, y, card_w, card_h), 3 if selected or is_current else 2, border_radius=12)

        # Мини-превью цвета
        pygame.draw.circle(surf, skin["body"], (x + 40, y + 45), 28)
        pygame.draw.circle(surf, skin["head"], (x + 55, y + 35), 16)
        pygame.draw.ellipse(surf, skin["mask"], (x + 52, y + 32, 14, 12))

        name_s = font_md.render(skin["name"], True, WHITE)
        surf.blit(name_s, (x + 90, y + 18))

        if is_current:
            status = font_sm.render("✓ ВЫБРАН", True, GREEN)
        elif is_unlocked:
            status = font_sm.render("Открыт — ENTER выбрать", True, CYAN)
        else:
            status = font_sm.render(f"Цена: {skin['price']} очков", True, GOLD)
        surf.blit(status, (x + 90, y + 52))

        desc_s = font_sm.render(skin["desc"], True, (160, 175, 195))
        surf.blit(desc_s, (x + 90, y + 80))

    if st.message_timer > 0:
        msg_s = font_md.render(st.message, True, GOLD)
        pygame.draw.rect(surf, (20, 25, 40), (WIDTH // 2 - 250, HEIGHT - 90, 500, 40), border_radius=10)
        surf.blit(msg_s, (WIDTH // 2 - msg_s.get_width() // 2, HEIGHT - 82))

    hint = font_sm.render("←→↑↓ — выбор   |   ENTER — купить / выбрать   |   ESC — назад в меню", True, (160, 175, 195))
    surf.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT - 40))


# ==========================================
# ГЛАВНЫЙ ИГРОВОЙ ЦИКЛ
# ==========================================
def main():
    weather_cycle = ["CLEAR", "RAIN", "SNOW", "STORM"]
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                state.end_run_and_save()
                running = False

            elif event.type == pygame.KEYDOWN:
                # ===== МЕНЮ =====
                if state.screen_mode == "MENU":
                    if event.key in (pygame.K_UP, pygame.K_w):
                        state.menu_selected = (state.menu_selected - 1) % 4
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        state.menu_selected = (state.menu_selected + 1) % 4
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                        if state.menu_selected == 0:
                            state.start_game("NORMAL")
                        elif state.menu_selected == 1:
                            state.start_game("CHASE")
                        elif state.menu_selected == 2:
                            state.screen_mode = "SHOP"
                            state.shop_selected = 0
                        else:
                            state.screen_mode = "ACHIEVEMENTS"
                            state.ach_scroll = 0
                    elif event.key == pygame.K_ESCAPE:
                        running = False

                # ===== МАГАЗИН =====
                elif state.screen_mode == "SHOP":
                    cols = 3
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        state.shop_selected = (state.shop_selected - 1) % len(SKINS)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        state.shop_selected = (state.shop_selected + 1) % len(SKINS)
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        state.shop_selected = (state.shop_selected - cols) % len(SKINS)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        state.shop_selected = (state.shop_selected + cols) % len(SKINS)
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_KP_ENTER):
                        skin = SKINS[state.shop_selected]
                        state.buy_skin(skin["id"])
                    elif event.key == pygame.K_ESCAPE:
                        state.screen_mode = "MENU"
                        state.message_timer = 0

                # ===== ДОСТИЖЕНИЯ =====
                elif state.screen_mode == "ACHIEVEMENTS":
                    if event.key in (pygame.K_UP, pygame.K_w):
                        state.ach_scroll = max(0, state.ach_scroll - 1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        state.ach_scroll = min(max(0, len(ACHIEVEMENTS) - 6), state.ach_scroll + 1)
                    elif event.key == pygame.K_ESCAPE:
                        state.screen_mode = "MENU"

                # ===== ИГРА =====
                elif state.screen_mode == "PLAYING":
                    if event.key == pygame.K_SPACE:
                        if state.pug_state in ("FLYING", "CAUGHT"):
                            state.end_run_and_save()
                        state.reset_pug()
                    elif event.key == pygame.K_n:
                        state.is_night = not state.is_night
                    elif event.key == pygame.K_w:
                        idx = (weather_cycle.index(state.weather) + 1) % len(weather_cycle)
                        state.weather = weather_cycle[idx]
                    elif event.key == pygame.K_c and state.chase_mode:
                        state.monster_idx = (state.monster_idx + 1) % len(MONSTERS)
                        state.monster_x = -250.0
                    elif event.key == pygame.K_ESCAPE:
                        state.end_run_and_save()
                        state.screen_mode = "MENU"
                    elif event.key == pygame.K_s:
                        state.end_run_and_save()
                        state.screen_mode = "SHOP"
                    elif event.key == pygame.K_a:
                        state.end_run_and_save()
                        state.screen_mode = "ACHIEVEMENTS"
                        state.ach_scroll = 0

        if state.message_timer > 0:
            state.message_timer -= dt

        # Таймеры уведомлений о достижениях
        for note in state.ach_notifications[:]:
            note["timer"] -= dt
            if note["timer"] <= 0:
                state.ach_notifications.remove(note)

        # ===== ОТРИСОВКА В ЗАВИСИМОСТИ ОТ РЕЖИМА =====
        if state.screen_mode == "MENU":
            draw_menu(screen, state)
            draw_ach_notifications(screen, state)
            pygame.display.flip()
            continue

        if state.screen_mode == "SHOP":
            draw_shop(screen, state)
            draw_ach_notifications(screen, state)
            pygame.display.flip()
            continue

        if state.screen_mode == "ACHIEVEMENTS":
            draw_achievements(screen, state)
            draw_ach_notifications(screen, state)
            pygame.display.flip()
            continue

        # ===== ИГРОВАЯ ЛОГИКА =====
        if state.pug_state not in ("FLYING", "CAUGHT"):
            if keys[pygame.K_RIGHT] or keys[pygame.K_UP]:
                state.speed = min(2000.0, state.speed + 480.0 * dt)
            if keys[pygame.K_LEFT] or keys[pygame.K_DOWN]:
                state.speed = max(0.0, state.speed - 520.0 * dt)

        px_speed = state.speed * 1.45
        state.track_offset += px_speed * dt
        state.bg_offset += px_speed * dt
        state.poles_offset += px_speed * 1.2 * dt
        state.distance_km = (state.distance_km + (state.speed / 3600.0) * dt * 18.0) % 650.0

        for idx, (st_name, st_km) in enumerate(STATIONS):
            if abs(state.distance_km - st_km) < 2.5 and state.last_station_idx != idx:
                state.last_station_idx = idx
                state.station_banner = st_name
                state.station_banner_timer = 4.0
                state.run_stations.add(idx)
                stats = state.save.setdefault("stats", {})
                visited = stats.setdefault("stations_visited", [])
                if idx not in visited:
                    visited.append(idx)

        if state.station_banner_timer > 0:
            state.station_banner_timer -= dt

        if state.pug_state not in ("FLYING", "CAUGHT"):
            if state.speed > 1550:
                drain = 14.0 + ((state.speed - 1550) / 450.0) * 32.0
                state.stamina = max(0.0, state.stamina - drain * dt)
                state.survival_timer += dt
                if state.game_mode == "CHASE":
                    pts = int(state.speed * dt * 0.35)
                    state.add_points(pts)
                if state.survival_timer > state.best_survival:
                    state.best_survival = state.survival_timer
                if state.stamina <= 0.0:
                    state.pug_state = "FLYING"
                    state.pug_vx = -420.0
                    state.pug_vy = -240.0
            else:
                state.stamina = min(100.0, state.stamina + 24.0 * dt)
                state.survival_timer = 0.0
                if state.game_mode == "CHASE":
                    pts = int(state.speed * dt * 0.08)
                    state.add_points(pts)

            if state.chase_mode:
                m = MONSTERS[state.monster_idx]
                min_s, max_s = m["speed_range"]
                if min_s <= state.speed <= max_s:
                    state.monster_x += 95.0 * dt
                elif state.speed < min_s:
                    state.monster_x += 45.0 * dt
                else:
                    state.monster_x -= (state.speed - max_s) * 0.35 * dt

                state.monster_x = max(-350.0, state.monster_x)
                if state.monster_x >= 495.0:
                    state.pug_state = "CAUGHT"
                    state.run_survived_chase = False
        elif state.pug_state == "FLYING":
            state.pug_x += state.pug_vx * dt
            state.pug_y += state.pug_vy * dt
            state.pug_vy += 450.0 * dt
            state.pug_angle += 420.0 * dt

        # Проверка достижений каждый кадр
        state.check_achievements()

        if state.weather == "STORM" and random.random() < 0.015:
            state.lightning_timer = 1.0
        state.lightning_timer = max(0.0, state.lightning_timer - 3.5 * dt)

        for p in state.particles:
            p[0] -= (180 + state.speed * 0.8) * dt
            p[1] += (380 if state.weather in ("RAIN", "STORM") else 110) * dt
            if p[0] < 0 or p[1] > HEIGHT:
                p[0] = random.randint(0, WIDTH + 200)
                p[1] = random.randint(-50, 0)

        # Отрисовка игры
        draw_sky_and_bg(screen, state)
        draw_sapsan(screen, state)
        draw_pug(screen, state)
        draw_monster(screen, state)
        draw_weather_and_wind(screen, state)
        draw_hud(screen, state)
        draw_ach_notifications(screen, state)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
