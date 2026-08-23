import pygame as p
import random as rd
import sys as s
import math as a

# 초기화
p.init()
p.mixer.init()
title_font = p.font.SysFont("Agency FB", 40)
clear_font = p.font.SysFont("Agency FB", 40)
game_over_font = p.font.SysFont("Agency FB", 40)
lives_font = p.font.SysFont("Agency FB", 30)
time_attack_font = p.font.SysFont("Agency FB", 30)

# 화면 설정
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
screen = p.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
p.display.set_caption("Breakout_V11")

# BGM 로드 & 재생
BGM_LIST = [
    "코딩2\green greens, python_ver.mp3"
]
BGM_VOLUME = 0.5
BGM_LOOP_START = 7.0

# 현재 재생 중인 곡 추적
current_bgm = None

def play_random_bgm() : 
    global current_bgm
    if not BGM_LIST : 
        return
    current_bgm = rd.choice(BGM_LIST)
    try : 
        p.mixer.music.load(current_bgm)
        p.mixer.music.set_volume(BGM_VOLUME)
        p.mixer.music.play()
    except p.error as er : 
        print("BGM loading FAILED")

def replay_bgm_from_loop() : 
    if current_bgm is None : 
        play_random_bgm()
        return
    try : 
        p.mixer.music.load(current_bgm)
        p.mixer.music.set_volume(BGM_VOLUME)
        p.mixer.music.play(start = BGM_LOOP_START)
    except p.error as er : 
        print(f"BGM loop play FAILED")

# 배경음악이 끝났을 때 발생하는 이벤트 나열
p.mixer.music.set_endevent(p.USEREVENT + 1)
BGM_END_EVENT = p.USEREVENT + 1

# 첫 번째 곡 재생
play_random_bgm()

# 색상 정의
RED = (255, 0, 0)
ORANGE = (255, 125, 0)
YELLOW = (255, 255, 0)
LIME = (125, 255, 0)
GREEN = (0, 255, 0)
MINT = (0, 255, 125)
CYAN = (0, 255, 255)
SKY = (0, 125, 255)
BLUE = (0, 0, 255)
PURPLE = (125, 0, 255)
PINK = (255, 0, 255)
CORAL = (255, 0, 125)
WHITE = (255, 255, 255)
GRAY = (125, 125, 125)
BLACK = (0, 0, 0)

# 체력 별 브릭 색상 (현재 브릭의 체력이 색상으로 표시됨)
BRICK_COLORS = {
    1 : RED,
    2 : YELLOW,
    3 : GREEN,
    4 : CYAN,
    5 : PURPLE
}

# FPS 설정
clock = p.time.Clock()
FPS = 60

# 기본 설정값
DEFAULT_PADDLE_WIDTH = 100
DEFAULT_BALL_SPEED = a.hypot(0, -7)

# 패들 설정
paddle_height = 15
paddle_x = SCREEN_WIDTH // 2 - DEFAULT_PADDLE_WIDTH // 2
paddle_y = SCREEN_HEIGHT - 50
paddle_speed = 10
paddle_center = paddle_x + DEFAULT_PADDLE_WIDTH / 2
current_paddle_width = DEFAULT_PADDLE_WIDTH

# 볼 설정
ball_size = 10
ball_x = paddle_x + 50
ball_y = SCREEN_HEIGHT // 10 * 9
ball_dx = 0
ball_dy = -7

# 브릭 설정
brick_rows = 10
brick_cols = 25
brick_width = SCREEN_WIDTH // brick_cols
brick_height = 30
bricks = []

# 아이템 설정
items = []
ITEM_SIZE = 15
ITEM_DROP_CHANCE = 1

# 아이템 종류 별 색상 및 효과 지속 시간
ITEM_TYPES = {
    "paddle_expand" : {"color" : WHITE, "duration" : 900}, # 패들 길이 증가 (15초)
    "speed_up" : {"color" : RED, "duration" : 600}, # 볼 속도 증가 (10초)
    "speed_down" : {"color" : BLUE, "duration" : 600}, # 볼 속도 감소 (10초)
    "triple_ball+" : {"color" : GRAY, "duration" : 0}, # 패들에서 추가 볼 3개 발사
    "desthree" : {"color" : YELLOW, "duration" : 0} # 무작위 브릭 3개 즉시 제거
}

# 활성 효과 추적
active_effects = { # 남은 프레임 수
    "paddle_expand" : 0,
    "speed_up" : 0,
    "speed_down" : 0
}

# 다중 공 리스트
balls = []

# 트레일 설정
TRAIL_LENGTH = 7 # 잔상으로 남길 최대 트레일 수
ball_trail = [] # 메인 볼 잔상 위치 리스트 [(x, y), ...]

stage0 = [
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [2,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,2],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage1 = [
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4]
]

stage2 = [
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2],
    [2,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0,2],
    [2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2],
    [2,0,2,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0,2,0,2],
    [2,0,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2],
    [2,0,2,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0,2],
    [2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2],
    [2,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage3 = [
    [0,1,1,1,0,0,0,1,1,1,0,0,0,0,0,1,1,1,0,0,0,1,1,1,0],
    [1,1,1,1,1,0,1,1,1,1,1,0,0,0,1,1,1,1,1,0,1,1,1,1,1],
    [1,2,2,2,1,0,1,2,2,2,1,0,0,0,1,2,2,2,1,0,1,2,2,2,1],
    [2,2,2,2,2,0,2,2,2,2,2,0,0,0,2,2,2,2,2,0,2,2,2,2,2],
    [2,3,3,3,2,0,2,3,3,3,2,0,0,0,2,3,3,3,2,0,2,3,3,3,2],
    [3,3,3,3,3,0,3,3,3,3,3,0,0,0,3,3,3,3,3,0,3,3,3,3,3],
    [3,4,4,4,3,0,3,4,4,4,3,0,0,0,3,4,4,4,3,0,3,4,4,4,3],
    [4,4,4,4,4,0,4,4,4,4,4,0,0,0,4,4,4,4,4,0,4,4,4,4,4],
    [4,5,5,5,4,0,4,5,5,5,4,0,0,0,4,5,5,5,4,0,4,5,5,5,4],
    [0,5,5,5,0,0,0,5,5,5,0,0,0,0,0,5,5,5,0,0,0,5,5,5,0]
]

stage4 = [
    [0,0,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0],
    [0,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0],
    [2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1],
    [2,2,0,0,0,0,0,4,0,4,0,4,0,4,0,4,0,0,1,4,1,4,1,1,1],
    [2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1],
    [0,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1],
    [0,0,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage5 = [
    [0,4,4,4,0,0,4,4,0,0,0,4,4,0,4,4,4,4,0,4,4,0,0,4,4],
    [4,4,0,4,4,0,4,4,0,0,0,4,4,0,4,4,4,4,0,4,4,4,0,4,4],
    [4,4,0,4,4,0,4,4,0,4,0,4,4,0,4,4,0,0,0,4,4,4,0,4,4],
    [4,4,0,4,4,0,4,4,4,4,4,4,4,0,4,4,4,0,0,4,4,4,4,4,4],
    [4,4,0,4,4,0,4,4,4,4,4,4,4,0,4,4,0,0,0,4,4,0,4,4,4],
    [4,4,0,4,4,0,4,4,4,0,4,4,4,0,4,4,4,4,0,4,4,0,4,4,4],
    [0,4,4,4,0,0,4,4,0,0,0,4,4,0,4,4,4,4,0,4,4,0,0,4,4],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage6 = [
    [0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,3,3,3,3,3,3,3,0],
    [1,1,1,1,2,1,1,1,1,0,0,0,0,0,0,0,3,3,3,3,2,3,3,3,3],
    [2,1,1,2,2,2,1,1,2,0,0,0,0,0,0,0,2,3,3,2,2,2,3,3,2],
    [2,1,1,2,2,2,1,1,2,0,0,0,0,0,0,0,2,3,3,2,2,2,3,3,2],
    [1,1,1,1,2,1,1,1,1,0,0,0,0,0,0,0,3,3,3,3,2,3,3,3,3],
    [0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,3,3,3,3,3,3,3,0],
    [0,2,2,0,2,0,2,2,0,0,0,0,0,0,0,0,0,2,2,0,2,0,2,2,0],
    [0,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,0],
    [0,0,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,0,2,2,2,2,2,0,0],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3]
]

stage7 = [
    [0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,4,4,4,4,4,4,4,0],
    [1,1,2,2,2,2,2,1,1,0,0,0,0,0,0,0,4,4,2,2,2,2,2,4,4],
    [1,2,2,0,2,0,2,2,1,0,0,0,0,0,0,0,4,2,2,0,2,0,2,2,4],
    [1,2,2,0,2,0,2,2,1,0,0,0,0,0,0,0,4,2,2,0,2,0,2,2,4],
    [1,1,2,2,2,2,2,1,0,0,0,0,0,0,0,0,4,4,2,2,2,2,2,4,4],
    [0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,4,4,4,4,4,4,4,0],
    [0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0],
    [0,3,3,0,3,0,3,3,0,0,0,0,0,0,0,0,0,3,3,0,3,0,3,3,0],
    [0,0,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,0,3,3,3,3,3,0,0],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3]
]

stage8 = [
    [5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5],
    [0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0,5,0],
    [4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4],
    [0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0],
    [3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3],
    [0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0,3,0],
    [2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2],
    [0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0],
    [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1],
    [0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0]
]

stage9 = [
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,0,0,0],
    [0,1,1,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,1,1,0],
    [1,2,2,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,3,3,3,3,2,2,1],
    [2,3,3,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,4,4,4,4,3,3,2],
    [3,4,4,5,5,5,5,0,0,0,0,0,0,0,0,0,0,0,5,5,5,5,4,4,3],
    [4,5,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,5,4],
    [5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage10 = [
    [3,3,3,2,2,2,0,0,5,4,3,2,2,2,3,4,5,0,0,2,2,2,3,3,3],
    [3,3,2,0,2,2,3,3,2,2,2,1,4,1,2,2,2,3,3,2,2,0,2,3,3],
    [3,3,0,0,0,0,0,0,0,0,0,1,3,1,0,0,0,0,0,0,0,0,0,3,3],
    [3,3,0,0,2,2,3,3,2,2,0,0,2,0,0,2,2,3,3,2,2,0,0,3,3],
    [3,3,0,0,2,2,2,3,5,5,4,0,0,0,4,5,5,3,2,2,2,0,0,3,3],
    [3,3,0,0,2,2,0,0,5,5,4,0,0,0,4,5,5,0,0,2,2,0,0,3,3],
    [3,3,0,0,2,2,0,0,5,5,4,0,0,0,4,5,5,0,0,2,2,0,0,3,3],
    [0,3,0,0,2,2,0,0,5,5,4,0,0,0,4,5,5,0,0,2,2,0,0,3,0],
    [0,0,0,0,0,2,0,0,5,5,4,0,0,0,4,5,5,0,0,2,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0]
]

stage11 = [
    [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [2,0,0,0,0,0,0,0,0,0,2,0,0,0,2,0,0,0,0,0,0,0,0,0,2],
    [2,4,4,4,4,4,4,4,4,4,2,0,0,0,2,4,4,4,4,4,4,4,4,4,2],
    [2,4,4,4,4,4,4,4,4,4,2,0,0,0,2,4,4,4,4,4,4,4,4,4,2],
    [2,4,4,4,4,4,4,4,4,4,2,0,0,0,2,4,4,4,4,4,4,4,4,4,2],
    [2,4,4,4,4,4,4,4,4,4,2,0,0,0,2,4,4,4,4,4,4,4,4,4,2],
    [2,4,4,4,4,4,4,4,4,4,2,0,0,0,2,4,4,4,4,4,4,4,4,4,2],
    [2,2,2,2,2,2,2,2,2,2,2,0,0,0,2,2,2,2,2,2,2,2,2,2,2]
]

stage12 = [
    [0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
]

stage = (stage0, stage1, stage2, stage3, stage4, stage5, stage6, stage7, stage8, stage9, stage10, stage11, stage12)
stage_name = {
    0 : "Level 1 : Normal", 
    1 : "Level 2 : Rainy day", 
    2 : "Level 3 : Whirlwind", 
    3 : "Level 4 : Colorful Coins", 
    4 : "Level 5 : Pac - Man", 
    5 : "Level 6 : My name", 
    6 : "Level 7 : Mushrooms",
    7 : "Level 8 : Flowers",
    8 : "Level 9 : Checker board",
    9 : "Level 10 : Over the rainbow",
    10 : "Level 11 : Mega bug",
    11 : "Level 12 : Pool party",
    12 : "Level 13"
}
random_num = rd.randint(0, 13)
stage_n = stage[random_num]
pattern_name = list(stage_name.values())[random_num]

# 레벨 클리어 여부
stage_clear = False

# 1UP 설정
lives = 5
game_over = False

# 레벨 타임 어택 설정
stage_start_time = p.time.get_ticks() # 스테이지 시작 시간 (ms)
stage_clear_time = 0 # 클리어 시 소요 시간 (ms)

def format_time(ms) : 
    # 밀리초를 "MM : SS . ss" 형식의 문자열로 전환
    total_seconds = ms / 1000
    minutes = int(total_seconds // 60)
    seconds = total_seconds % 60
    return f"{minutes : 02d} : {seconds : 05.2f}"

# 브릭 생성
for row in range(brick_rows) : 
    for col in range(brick_cols) : 
        cell = stage_n[row][col]
        if cell >= 1 : # 0은 빈칸, 0보다 크면 그 자리에 브릭 생성
            brick_x = col * brick_width + 1
            brick_y = row * brick_height + 50
            bricks.append({
                "rect" : p.Rect(brick_x, brick_y, brick_width - 2, brick_height - 2),
                "hp" : cell, # 내구도 저장
                "max_hp" : cell # 최대 내구도 저장
            })

def get_brick_color(hp, max_hp) : 
    # 브릭 체력에 따른 브릭 색상 변환, BRICK_COLORS에 정의된 색상 사용
    if hp in BRICK_COLORS : 
        return BRICK_COLORS[hp]
    # 정의되지 않은 체력은 검은색 표시
    return BLACK

# 꼭짓점 충돌 판정 임계값
CORNER_THRESHOLD = 3

def reflect_corner_quadrant(dx, dy, corner_type) : 
    # 꼭짓점 타입과 공의 속도 방향에 따라 반사
    if corner_type == "top_right" : 
        # 우상단 : 브릭이 왼쪽 아래에 있음
        if dx < 0 and dy > 0 : 
            # 제1사분면 : 45˚ 대칭 (x, y 교환)
            return dy, dx
        elif dx > 0 and dy > 0 : 
            # 제2사분면 : 90˚ 대칭 (수직 반사)
            return dx, -dy
        elif dx < 0 and dy < 0 : 
            # 제4사분면 : 0˚ 대칭 (수평 반사)
            return -dx, dy
        else : 
            # 제3사분면 : 불가능하지만 안전 장치 (135˚ 대칭)
            return -dy, -dx
        
    elif corner_type == "top_left" : 
        # 우상단 : 브릭이 오른쪽 아래에 있음
        if dx > 0 and dy > 0 : 
            # 제1사분면 : 45˚ 대칭 (x, y 교환)
            return dy, dx
        elif dx < 0 and dy > 0 : 
            # 제2사분면 : 90˚ 대칭 (수직 반사)
            return dx, -dy
        elif dx > 0 and dy < 0 : 
            # 제4사분면 : 0˚ 대칭 (수평 반사, 실제로는 180˚)
            return -dx, dy
        else : 
            # 제3사분면 : 불가능하지만 안전 장치 (135˚ 대칭)
            return -dy, -dx
        
    elif corner_type == "bottom_right" : 
        # 우상단 : 브릭이 왼쪽 위에 있음
        if dx < 0 and dy < 0 : 
            # 제1사분면 : 45˚ 대칭 (x, y 교환)
            return dy, dx
        elif dx > 0 and dy < 0 : 
            # 제2사분면 : 90˚ 대칭 (수직 반사)
            return dx, -dy
        elif dx < 0 and dy > 0 : 
            # 제4사분면 : 0˚ 대칭 (수평 반사)
            return -dx, dy
        else : 
            # 제3사분면 : 불가능하지만 안전 장치 (135˚ 대칭)
            return -dy, -dx
        
    elif corner_type == "bottom_left" : 
        # 우상단 : 브릭이 왼쪽 아래에 있음
        if dx > 0 and dy < 0 : 
            # 제1사분면 : 45˚ 대칭 (x, y 교환)
            return dy, dx
        elif dx < 0 and dy < 0 : 
            # 제2사분면 : 90˚ 대칭 (수직 반사, 실제로는 270˚)
            return dx, -dy
        elif dx > 0 and dy > 0 : 
            # 제4사분면 : 0˚ 대칭 (수평 반사)
            return -dx, dy
        else : 
            # 제3사분면 : 불가능하지만 안전 장치 (135˚ 대칭)
            return -dy, -dx
        
    return dx, dy

def swept_aabb_hit(p0, p1, rect) :

    # p0 -> p1 선분이 axis-aligned rect에 처음 진입하는 t(0~1)와
    # 어떤 면을 맞았는지('left', 'right', 'top', 'bottom', 'corner')를 반환.
    # 선분 교차 기반(= TOI)로 면을 결정한다.

    x0, y0 = p0
    x1, y1 = p1
    dx = x1 - x0
    dy = y1 - y0

    left, top, width, height = rect
    right = left + width
    bottom = top + height

    # x축 slab
    if dx == 0 : 
        if x0 < left or x0 > right : 
            return None
        tx_min, tx_max = -float("inf"), float("inf")
    else : 
        tx1 = (left - x0) / dx
        tx2 = (right - x0) / dx
        tx_min, tx_max = (tx1, tx2) if tx1 < tx2 else (tx2, tx1)

    # y축 slab
    if dy == 0 : 
        if y0 < top or y0 > bottom:
            return None
        ty_min, ty_max = -float("inf"), float("inf")
    else :
        ty1 = (top - y0) / dy
        ty2 = (bottom - y0) / dy
        ty_min, ty_max = (ty1, ty2) if ty1 < ty2 else (ty2, ty1)

    t_enter = max(tx_min, ty_min)
    t_exit = min(tx_max, ty_max)

    # 교차 없음 / 세그먼트 범위 밖
    if t_enter > t_exit or t_exit < 0 or t_enter > 1 :
        return None

    # 코너(두 축이 같은 시점에 들어감)
    eps = 1e-9
    if abs(tx_min - ty_min) <= eps :
        side = "corner"
    else : 
        if tx_min > ty_min : 
            # x 경계로 먼저 진입 => 좌/우 면
            side = "left" if dx > 0 else "right"
        else : 
            # y 경계로 먼저 진입 => 상/하 면
            side = "top" if dy > 0 else "bottom"

    hit_x = x0 + dx * t_enter
    hit_y = y0 + dy * t_enter
    return t_enter, side, (hit_x, hit_y)

def corner_type_from_hit(hit_pt, expanded_rect) : 
    # expanded_rect의 꼭짓점에 가장 가까운 코너 타입을 골라 reflect_corner_quadrant에 전달

    lx, ty, w, h = expanded_rect
    rx = lx + w
    by = ty + h
    hx, hy = hit_pt

    corners = [
        ((lx, ty), "top-left"),
        ((rx, ty), "top-right"),
        ((lx, by), "bottom-left"),
        ((rx, by), "bottom-right")
    ]
    best = corners[0][1]
    best_d = (hx - corners[0][0][0]) ** 2 + (hy - corners[0][0][1]) ** 2
    for (cx, cy), ctype in corners[1:] :
        d = (hx - cx) ** 2 + (hy - cy) ** 2
        if d < best_d :
            best_d = d
            best = ctype
    return best

def process_ball_brick_collision(bx, by, prev_bx, prev_by, bdx, bdy, bricks_list, items_list) :
    # 볼 하나에 대한 브릭 충돌 처리 (TOI 기반 로직)
    # 반환 : (new_bx, new_by, new_bdx, new_bdy)

    ball_rect = p.Rect(int(bx), int(by), ball_size, ball_size)
    
    hits = []
    for brick in bricks_list :
        if ball_rect.colliderect(brick["rect"]) :
            hits.append(brick)

    if not hits :
        return bx, by, bdx, bdy

    # 가장 가까운 브릭 찾기
    ball_cx = bx + ball_size / 2
    ball_cy = by + ball_size / 2
    min_dist = (ball_cx - hits[0]["rect"].centerx) ** 2 + (ball_cy - hits[0]["rect"].centery) ** 2
    closest_brick = hits[0]
    for brick in hits[1:] :
        dist = (ball_cx - brick["rect"].centerx) ** 2 + (ball_cy - brick["rect"].centery) ** 2
        if dist < min_dist :
            min_dist = dist
            closest_brick = brick

    # 아이템 생성 (브릭이 완전히 부서질 때)
    if closest_brick["hp"] == 1 and rd.random() < ITEM_DROP_CHANCE :
        item_type = get_random_item_type()
        items_list.append({
            "rect" : p.Rect(
                closest_brick["rect"].centerx - ITEM_SIZE // 2,
                closest_brick["rect"].centery - ITEM_SIZE // 2,
                ITEM_SIZE, ITEM_SIZE
            ),
            "type" : item_type
        })

    # TOI 계산 : 볼의 중심을 점으로 보고, 브릭을 반지름만큼 확장하기
    r = ball_size / 2
    p0 = (prev_bx + r, prev_by + r)
    p1 = (bx + r, by + r)

    br = closest_brick["rect"]
    expanded = (br.left - r, br.top - r, br.width + 2*r, br.height + 2*r)

    hit = swept_aabb_hit(p0, p1, expanded)

    new_bdx, new_bdy = bdx, bdy
    new_bx, new_by = bx, by

    if hit is None :
        # 안전장치: 기존 반사 로직
        brick_cx = br.centerx
        brick_cy = br.centery
        diff_x = (bx + r) - brick_cx
        diff_y = (by + r) - brick_cy
        half_w = (br.width + ball_size) / 2
        half_h = (br.height + ball_size) / 2
        overlap_x = abs(diff_x) / half_w
        overlap_y = abs(diff_y) / half_h
        if overlap_x > overlap_y :
            new_bdx = -bdx
        else :
            new_bdy = -bdy
    else :
        t_enter, side, hit_pt = hit
        remain = 1.0 - t_enter

        vx, vy = bdx, bdy

        if side == "left" or side == "right" :
            vx = -vx
        elif side == "top" or side == "bottom" :
            vy = -vy
        else:
            # 코너 : 사분면의 반사 규칙 적용
            ctype = corner_type_from_hit(hit_pt, expanded)
            vx, vy = reflect_corner_quadrant(vx, vy, ctype)

        # 충돌 시점의 중심 좌표 + 남은 이동
        hit_cx = p0[0] + (p1[0] - p0[0]) * t_enter
        hit_cy = p0[1] + (p1[1] - p0[1]) * t_enter
        new_cx = hit_cx + vx * remain
        new_cy = hit_cy + vy * remain

        new_bdx, new_bdy = vx, vy
        new_bx = new_cx - r
        new_by = new_cy - r

    # HP 감소 및 제거
    closest_brick["hp"] -= 1
    if closest_brick["hp"] <= 0 :
        bricks_list.remove(closest_brick)

    return new_bx, new_by, new_bdx, new_bdy

def apply_item_effect(item_type) :
    # 아이템 효과 적용
    global paddle_x, paddle_y, paddle_center, current_paddle_width, ball_dx, ball_dy, active_effects, balls
    global ball_x, ball_y
    
    if item_type == "paddle_expand" : 
        active_effects["paddle_expand"] = ITEM_TYPES["paddle_expand"]["duration"]
        paddle_center = paddle_x + current_paddle_width / 2
        current_paddle_width = int(DEFAULT_PADDLE_WIDTH * 1.5)
        paddle_x = int(paddle_center - current_paddle_width / 2)
        paddle_x = max(0, min(SCREEN_WIDTH - current_paddle_width, paddle_x))
        
    elif item_type == "speed_up" : 
        active_effects["speed_up"] = ITEM_TYPES["speed_up"]["duration"]
        current_speed = a.hypot(ball_dx, ball_dy)
        if current_speed > 0 :
            new_speed = DEFAULT_BALL_SPEED * 1.5
            ball_dx = ball_dx / current_speed * new_speed
            ball_dy = ball_dy / current_speed * new_speed

    elif item_type == "speed_down" : 
        active_effects["speed_down"] = ITEM_TYPES["speed_down"]["duration"]
        current_speed = a.hypot(ball_dx, ball_dy)
        if current_speed > 0 :
            new_speed = DEFAULT_BALL_SPEED * 0.5
            ball_dx = ball_dx / current_speed * new_speed
            ball_dy = ball_dy / current_speed * new_speed
        
    elif item_type == "triple_ball+" : 
        angle = [-15, 0, 15]
        for i in range(3) : 
            speed = DEFAULT_BALL_SPEED
            rad_angle = a.radians(angle[i])
            new_dx = speed * a.sin(rad_angle)
            new_dy = speed * -a.cos(rad_angle)
            
            balls.append({
                "x": paddle_x + current_paddle_width / 2,
                "y": paddle_y,
                "dx": new_dx,
                "dy": new_dy,
                "prev_x": paddle_x,
                "prev_y": paddle_y,
                "trail" : [] # 잔상 위치 리스트
            })

    elif item_type == "desthree" : 
        count = min(3, len(bricks))
        targets = rd.sample(bricks, count)
        for target in targets : 
            bricks.remove(target)

def update_active_effects() :
    # 활성 효과 시간 업데이트 및 만료 처리
    global current_paddle_width, paddle_x, ball_dx, ball_dy, active_effects
    
    if active_effects["paddle_expand"] > 0 : 
        active_effects["paddle_expand"] -= 1
        if active_effects["paddle_expand"] == 0 :
            paddle_center = paddle_x + current_paddle_width / 2
            current_paddle_width = DEFAULT_PADDLE_WIDTH
            paddle_x = int(paddle_center - current_paddle_width / 2)
            paddle_x = max(0, min(SCREEN_WIDTH - current_paddle_width, paddle_x))
    
    if active_effects["speed_up"] > 0 :
        active_effects["speed_up"] -= 1
        if active_effects["speed_up"] == 0 :
            current_speed = a.hypot(ball_dx, ball_dy)
            if current_speed > 0 :
                ball_dx = ball_dx / current_speed * DEFAULT_BALL_SPEED
                ball_dy = ball_dy / current_speed * DEFAULT_BALL_SPEED

    if active_effects["speed_down"] > 0 :
        active_effects["speed_down"] -= 1
        if active_effects["speed_down"] == 0 :
            current_speed = a.hypot(ball_dx, ball_dy)
            if current_speed > 0 :
                ball_dx = ball_dx / current_speed * DEFAULT_BALL_SPEED
                ball_dy = ball_dy / current_speed * DEFAULT_BALL_SPEED

def get_random_item_type() :
    # 랜덤하게 아이템 타입 선택

    return rd.choice(list(ITEM_TYPES.keys()))

# 게임 루프
running = True
while running : 

    # 이벤트 처리
    for event in p.event.get() : 
        if event.type == p.QUIT : 
            running = False

        # 게임 오버 후 엔터 키로 종료
        if event.type == p.KEYDOWN and event.key == p.K_q and game_over : 
            running = False

        # 한 노래가 끝나면 같은 노래의 7초부터 다시 재생
        if event.type == BGM_END_EVENT : 
            replay_bgm_from_loop()

        # 레벨 클리어 후 스페이스 키로 다른 레벨로 이동, 1UP + 1
        if event.type == p.KEYDOWN and event.key == p.K_SPACE and stage_clear : 
            new_num = rd.choice([i for i in range(8) if i != random_num])
            random_num = new_num
            stage_n = stage[random_num]
            pattern_name = list(stage_name.values())[random_num]

            bricks.clear()
            for row in range(brick_rows) : 
                for col in range(brick_cols) : 
                    cell = stage_n[row][col]
                    if cell >= 1 : 
                        brick_x = col * brick_width + 1
                        brick_y = row * brick_height + 50
                        bricks.append({
                            "rect" : p.Rect(brick_x, brick_y, brick_width - 2, brick_height - 2),
                            "hp" : cell,
                            "max_hp" : cell
                        })
            
            balls.clear()
            ball_trail.clear()
            items.clear()
            paddle_x = SCREEN_WIDTH // 2 - DEFAULT_PADDLE_WIDTH // 2
            paddle_y = SCREEN_HEIGHT - 50
            ball_x = paddle_x + 50
            ball_y = SCREEN_HEIGHT // 10 * 9
            ball_dx = 0
            ball_dy = -7
            lives += 1
            stage_clear = False

    # 브릭을 전부 제거하면 클리어로 판정
    if not bricks and not stage_clear : 
        stage_clear = True
        stage_clear_time = p.time.get_ticks() - stage_start_time # 소요 시간 확정

    # 클리어 상태 : 게임의 로직을 스킵하고 클리어 화면만 렌더링
    if stage_clear : 
        screen.fill(BLACK)
        clear_surf = clear_font.render("Congratulations! You have cleared the level!", True, YELLOW)
        clear_rect = clear_surf.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(clear_surf, clear_rect)
        time_surf = clear_font.render(f"Clear time : {format_time(stage_clear_time)}", True, CYAN)
        time_rect = clear_surf.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        screen.blit(time_surf, time_rect)
        hint_surf = title_font.render("Press Space for another stage!", True, WHITE)
        hint_rect = hint_surf.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(hint_surf, hint_rect)
        p.display.flip()
        clock.tick(FPS)
        continue

    # 클리어 상태 : 게임의 로직을 스킵하고 게임 오버 화면만 렌더링
    if game_over : 
        screen.fill(BLACK)
        game_over_surf = game_over_font.render("GAME OVER! You have exhausted all lives.", True, RED)
        game_over_rect = game_over_surf.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(game_over_surf, game_over_rect)
        hint_surf = title_font.render("Press Q to quit!", True, WHITE)
        hint_rect = hint_surf.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(hint_surf, hint_rect)
        p.display.flip()
        clock.tick(FPS)
        continue

    # 키 입력 처리
    keys = p.key.get_pressed()
    if keys[p.K_LEFT] : 
        paddle_x -= paddle_speed
        if paddle_x < 0 : 
            paddle_x += paddle_speed
    if keys[p.K_RIGHT] : 
        paddle_x += paddle_speed
        if paddle_x > SCREEN_WIDTH - current_paddle_width : 
            paddle_x -= paddle_speed

    # 활성 효과 업데이트
    update_active_effects()

    # 기존의 볼 위치 저장
    prev_ball_x = ball_x
    prev_ball_y = ball_y

    # 메인 볼 이동
    ball_x += ball_dx
    ball_y += ball_dy

    # 메인 볼과 벽 충돌
    # 볼이 벽에 끼는 것을 방지하기 위해 반전 대신 위치 보정 + 조건부 반전
    if ball_x <= 0 :
        ball_x = 0
        ball_dx = abs(ball_dx)
    if ball_x >= SCREEN_WIDTH - ball_size:
        ball_x = SCREEN_WIDTH - ball_size
        ball_dx = -abs(ball_dx)
    if ball_y <= 50 :
        ball_y = 50
        ball_dy = abs(ball_dy)

    # 볼이 아래로 추락 (1UP 차감 + 리셋)
    if ball_y >= SCREEN_HEIGHT : 
        lives -= 1
        ball_trail.clear()
        if lives <= 0 : 
            game_over = True
        ball_x = paddle_x + current_paddle_width / 2
        ball_y = SCREEN_HEIGHT // 10 * 9
        ball_dx = 0
        ball_dy = -7

    # 추가 볼 이동 (벽 충돌 보정 적용)
    for ball in balls[:] :
        ball["prev_x"] = ball["x"]
        ball["prev_y"] = ball["y"]
        
        ball["x"] += ball["dx"]
        ball["y"] += ball["dy"]

        # 벽 충돌 (위치 보정 + 조건부 반사)
        if ball["x"] <= 0 :
            ball["x"] = 0
            ball["dx"] = abs(ball["dx"])
        if ball["x"] >= SCREEN_WIDTH - ball_size :
            ball["x"] = SCREEN_WIDTH - ball_size
            ball["dx"] = -abs(ball["dx"])
        if ball["y"] <= 50 :
            ball["y"] = 50
            ball["dy"] = abs(ball["dy"])

        # 바닥에 떨어지면 제거
        if ball["y"] >= SCREEN_HEIGHT :
            balls.remove(ball)

    # 메인 볼과 패들 충돌
    paddle_rect = p.Rect(paddle_x, paddle_y, current_paddle_width, paddle_height)
    ball_rect = p.Rect(ball_x, ball_y, ball_size, ball_size)

    if ball_rect.colliderect(paddle_rect) and ball_dy > 0 : 
        # 볼이 패들에 충돌할 때, 충돌한 위치에 따라 좌우 성분을 변경

        # 1. 볼의 중심이 패들의 어디에 맞았는지 : -1(왼쪽 끝) ~ +1(오른쪽 끝)
        ball_center_x = ball_x + ball_size / 2
        paddle_center_x = paddle_x + current_paddle_width / 2
        offset = (ball_center_x - paddle_center_x) / (current_paddle_width / 2)
        offset = max(-1.0, min(1.0, offset))

        # 2. 현재 속력을 유지하면서 각도만 바꾸기
        speed = a.hypot(ball_dx, ball_dy) # sqrt(dx² + dy²)
        max_angle = a.radians(60)
        angle = offset * max_angle

        ball_dx = speed * a.sin(angle)
        ball_dy = -abs(speed * a.cos(angle))

        # 3. "패들 안에 껴서" 연속 충돌하는 현상 방지
        ball_y = paddle_y - ball_size - 1

    # 추가 볼과 패들 충돌
    for ball in balls :
        ball_rect_extra = p.Rect(ball["x"], ball["y"], ball_size, ball_size)
        if ball_rect_extra.colliderect(paddle_rect) and ball["dy"] > 0 :
            ball_center_x = ball["x"] + ball_size / 2
            paddle_center_x = paddle_x + current_paddle_width / 2
            offset = (ball_center_x - paddle_center_x) / (current_paddle_width / 2)
            offset = max(-1.0, min(1.0, offset))

            speed = a.hypot(ball["dx"], ball["dy"])
            max_angle = a.radians(60)
            angle = offset * max_angle

            ball["dx"] = speed * a.sin(angle)
            ball["dy"] = -abs(speed * a.cos(angle))

            ball["y"] = paddle_y - ball_size - 1
    
    # 메인 볼과 브릭 충돌 (TOI 기반 : "어느 면에 맞았는지"를 선분 교차로 판단 + 남은 거리만 반사)
    ball_x, ball_y, ball_dx, ball_dy = process_ball_brick_collision(
        ball_x, ball_y, prev_ball_x, prev_ball_y, ball_dx, ball_dy, bricks, items
    )
    ball_rect = p.Rect(int(ball_x), int(ball_y), ball_size, ball_size)

    # 추가 볼과 브릭 충돌
    for ball in balls :
        ball["x"], ball["y"], ball["dx"], ball["dy"] = process_ball_brick_collision(
            ball["x"], ball["y"], ball["prev_x"], ball["prev_y"],
            ball["dx"], ball["dy"], bricks, items
        )

    # 아이템 업데이트
    for item in items[:] : 
        # 아이템 낙하
        item["rect"].y += 3

        # 패들과 아이템 충돌
        if paddle_rect.colliderect(item["rect"]) : 
            items.remove(item)
            apply_item_effect(item["type"])
            continue

        # 화면 밖으로 나가면 제거
        if item["rect"].y > SCREEN_HEIGHT : 
            items.remove(item)

    # 잔상 위치 업데이트 (매 프레임 현재 위치를 기록하고 오래된 것은 제거)
    ball_trail.append((ball_x, ball_y))
    if len(ball_trail) > TRAIL_LENGTH : 
        ball_trail.pop(0)

    for ball in balls : 
        ball["trail"].append((ball["x"], ball["y"]))
        if len(ball["trail"]) > TRAIL_LENGTH : 
            ball["trail"].pop(0)

    # 화면 그리기
    screen.fill(BLACK)

    # 패들 그리기
    p.draw.rect(screen, WHITE, paddle_rect)

    # 1UP 표시 (우상단)
    lives_surf = lives_font.render(f"Lives : {lives}", True, WHITE)
    lives_rect = lives_surf.get_rect(topright = (SCREEN_WIDTH - 10, 10))
    screen.blit(lives_surf, lives_rect)

    # 브릭 그리기
    for brick in bricks : 
        color = get_brick_color(brick["hp"], brick["max_hp"])
        p.draw.rect(screen, color, brick["rect"])

    # 레벨 제목 표시(상단 중앙)
    title_surf = title_font.render(pattern_name, True, WHITE)
    title_rect = title_surf.get_rect(midtop = (SCREEN_WIDTH // 2, 1))
    screen.blit(title_surf, title_rect)

    # 경과 시간 표시 (좌측 상단, 제목 왼쪽)
    elapsed_time = p.time.get_ticks() - stage_start_time
    time_attack_surf = time_attack_font.render(format_time(elapsed_time), True, WHITE)
    time_attack_rect = time_attack_surf.get_rect(topleft = (10, 10))
    screen.blit(time_attack_surf, time_attack_rect)

    # 메인 볼 + 트레일 그리기
    for i, (tx, ty) in enumerate(ball_trail) : 
        ratio = (i + 1) / TRAIL_LENGTH
        trail_radius = max(1, int(ball_size / 2 * ratio))
        brightness = int(220 * ratio * 0.7)
        p.draw.circle(screen, (brightness, brightness, brightness), (int(tx + ball_size // 2), int(ty + ball_size // 2)), trail_radius)
    p.draw.circle(screen, WHITE, (ball_x + ball_size // 2, ball_y + ball_size // 2), ball_size // 2)

    # 추가 볼 + 트레일 그리기
    for ball in balls : 
        for j, (tx2, ty2) in enumerate(ball["trail"]) : 
            ratio2 = (j + 1) / TRAIL_LENGTH
            trail_radius2 = max(1, int(ball_size / 2 * ratio2))
            brightness2 = int(125 * ratio2 * 0.7)
            p.draw.circle(screen, (brightness2, brightness2, brightness2), (int(tx2 + ball_size // 2), int(ty2 + ball_size // 2)), trail_radius2)
        p.draw.circle(screen, GRAY, (int(ball["x"] + ball_size // 2), int(ball["y"] + ball_size // 2)), ball_size // 2)
    
    # 아이템 그리기
    for item in items : 
        item_color = ITEM_TYPES[item["type"]]["color"]
        p.draw.rect(screen, item_color, item["rect"])

    # 화면 업데이트
    p.display.flip()
    clock.tick(FPS)

# 종료
p.quit()
s.exit()