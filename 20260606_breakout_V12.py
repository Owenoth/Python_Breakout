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
p.display.set_caption("Breakout_V12")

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

def play_sound_effect() : # paddle_hit
    global hit_sound

    try : 
        hit_sound = p.mixer.Sound("코딩2\paddle_hit.wav")
        hit_sound.set_volume(1)
    except p.error as er : 
        hit_sound = None
        print("Sound effect play FAILED")

def play_sound_effect2() : # brick_hit
    global hit_sound2

    try : 
        hit_sound2 = p.mixer.Sound("코딩2\\brick_hit.mp3")
        hit_sound2.set_volume(0.5)
    except p.error as er : 
        hit_sound2 = None
        print("Sound effect2 play FAILED")

def play_sound_effect3() : # Item_normal
    global item_sound_normal

    try : 
        item_sound_normal = p.mixer.Sound("코딩2\Item_normal.mp3")
        item_sound_normal.set_volume(1)
    except p.error as er : 
        item_sound_normal = None
        print("Sound effect3 play FAILED")

def play_sound_effect4() : # Item_fast
    global item_sound_fast

    try : 
        item_sound_fast = p.mixer.Sound("코딩2\Item_fast.mp3")
        item_sound_fast.set_volume(1)
    except p.error as er : 
        item_sound_fast = None
        print("Sound effect4 play FAILED")

def play_sound_effect5() : # Item_slow
    global item_sound_slow

    try : 
        item_sound_slow = p.mixer.Sound("코딩2\Item_slow.mp3")
        item_sound_slow.set_volume(1)
    except p.error as er : 
        item_sound_slow = None
        print("Sound effect5 play FAILED")

def play_sound_effect6() : # explode_brick_hit
    global hit_sound3

    try : 
        hit_sound3 = p.mixer.Sound("코딩2\explode_brick_hit.mp3")
        hit_sound3.set_volume(1)
    except p.error as er : 
        hit_sound3 = None
        print("Sound effect6 play FAILED")

def play_sound_effect7() : # glass_brick_hit
    global hit_sound4

    try : 
        hit_sound4 = p.mixer.Sound("코딩2\glass_brick_hit.mp3")
        hit_sound4.set_volume(1)
    except p.error as er : 
        hit_sound4 = None
        print("Sound effect7 play FAILED")

def play_sound_effect9() : # coin_get
    global coin_sound
    
    try : 
        coin_sound = p.mixer.Sound("코딩2\coin_get.mp3")
        coin_sound.set_volume(1)
    except p.error as er : 
        coin_sound = None
        print("Sound effect9 play FAILED")
    

# 배경음악이 끝났을 때 발생하는 이벤트 나열
p.mixer.music.set_endevent(p.USEREVENT + 1)
BGM_END_EVENT = p.USEREVENT + 1

# 첫 번째 곡 재생
play_random_bgm()

# 효과음 로딩
play_sound_effect()
play_sound_effect2()
play_sound_effect3()
play_sound_effect4()
play_sound_effect5()
play_sound_effect6()
play_sound_effect7()
play_sound_effect9()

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
DARK_GRAY = (90, 90, 100)
BLACK = (0, 0, 0)
BROWN = (150, 75, 0)
GLASS = (80, 160, 160)


# 체력 별 브릭 색상 (현재 브릭의 체력이 색상으로 표시됨)
BRICK_COLORS = {
    1 : RED,
    2 : YELLOW,
    3 : GREEN,
    4 : CYAN,
    5 : PURPLE # 스테이지 배열에서의 노멀 브릭
}

# 익스플로드 브릭 설정
EXPLODE_CELL = 6 # 스테이지 배열에서의 익스플로드 브릭

# 하드 브릭 설정
HARD_CELL = 7 # 스테이지 배열에서의 하드 브릭

# 글래스 브릭 설정
GLASS_CELL = 8 # 스테이지 배열에서의 글래스 브릭

# FPS 설정
clock = p.time.Clock()
FPS = 60

# 기본 설정값
DEFAULT_PADDLE_WIDTH = 100
DEFAULT_BALL_SPEED = a.hypot(0, -7)
DEFAULT_PADDLE_SPEED = 10

# 패들 설정
paddle_height = 15
paddle_x = SCREEN_WIDTH // 2 - DEFAULT_PADDLE_WIDTH // 2
paddle_y = SCREEN_HEIGHT - 50
paddle_speed = DEFAULT_PADDLE_SPEED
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
    "paddle_speed_up" : {"color" : ORANGE, "duration" : 600}, # 볼 속도 증가 (10초)
    "paddle_speed_down" : {"color" : PURPLE, "duration" : 600}, # 볼 속도 감소 (10초)
    "ball_speed_up" : {"color" : RED, "duration" : 600}, # 볼 속도 증가 (10초)
    "ball_speed_down" : {"color" : BLUE, "duration" : 600}, # 볼 속도 감소 (10초)
    "triple_ball+" : {"color" : GRAY, "duration" : 0}, # 패들에서 추가 볼 3개 발사
    "desthree" : {"color" : YELLOW, "duration" : 0}, # 무작위 브릭 3개 즉시 제거
    "paddle_teleport" : {"color" : BROWN, "duration" : 0} # 패들의 위치를 랜덤으로 순간이동
}

# 활성 효과 추적
active_effects = { # 남은 프레임 수
    "paddle_expand" : 0,
    "paddle_speed_up" : 0,
    "paddle_speed_down" : 0,
    "ball_speed_up" : 0,
    "ball_speed_down" : 0
}

# 다중 공 리스트
balls = []

# 트레일 설정
TRAIL_LENGTH = 7 # 잔상으로 남길 최대 트레일 수
ball_trail = [] # 메인 볼 잔상 위치 리스트 [(x, y), ...]

# 폭발 이펙트 설정(익스플로드 브릭 연쇄 폭발 시각 효과)
explosions = [] # 진행 중인 폭발 이펙트 [{"x", "y", "delay", "timer"}, ...]
EXPLOSION_DURATION = 18 # 폭발 하나가 지속되는 프레임 수
EXPLOSION_MAX_RADIUS = 48 # 폭발 충격파가 퍼지는 최대 반지름
EXPLOSION_STAGGER = 3 # 연쇄 단계(depth)당 이펙트 시작 지연 프레임(파동 효과)

# 글래스 샤드 이펙트 설정(글래스 브릭이 파괴될 때의 시각 효과)
shards = [] # 진행 중인 파편[{"x", "y", "dx", "dy", "size", "angle", "spin", "timer"}, ...]
SHARD_COUNT = 10 # 브릭 하나가 파괴될 때 생기는 파편 개수
SHARD_DURATION = 30 # 파편 하나가 사라지기까지의 프레임 수
SHARD_SPEED = 4 # 파편이 흩어지는 최대 속력
SHARD_GRAVITY = 0.25 # 파편에 매 프레임 더해지는 중력 가속도
SHARD_SIZE = 6 # 파편의 최대 크기(반지름)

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
] # Normal

stage1 = [
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4],
    [4,0,4,0,8,0,8,0,4,0,4,0,8,0,4,0,4,0,8,0,8,0,4,0,4]
] # Rainy day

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
] # Whirlwind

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
] # Colorful coins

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
] # Pac - Man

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
] # My name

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
] # Mushrooms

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
] # Flowers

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
] # Checker board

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
] # Over the rainbow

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
] # Mega bug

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
] # It's time to wash up

stage12 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,1,6,6,1,1,6,6,1,1,6,6,6,6,6,1,1,6,6,1,1,6,6,1,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [2,2,6,6,2,2,6,6,2,2,6,6,6,6,6,2,2,6,6,2,2,2,6,2,2],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,1,6,6,1,1,6,6,1,1,6,6,6,6,6,1,1,6,6,1,1,6,6,1,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
] # Aim for the bombs

stage13 = [
    [4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4],
    [3,6,6,6,3,6,6,6,3,6,6,6,3,6,6,6,3,6,6,6,3,6,6,6,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [2,6,6,6,2,6,6,6,2,6,6,6,2,6,6,6,2,6,6,6,2,6,6,6,2],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [1,6,6,6,1,6,6,6,1,6,6,6,1,6,6,6,1,6,6,6,1,6,6,6,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
] # Open salami!

stage14 = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,0,2,2,2,0,3,3,3,0,3,3,3,0,2,2,2,0,1,1,1,0],
    [0,1,6,1,0,2,6,2,0,3,6,3,0,3,6,3,0,2,6,2,0,1,6,1,0],
    [0,1,1,1,0,2,2,2,0,3,3,3,0,3,3,3,0,2,2,2,0,1,1,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,0,2,2,2,0,3,3,3,0,3,3,3,0,2,2,2,0,1,1,1,0],
    [0,1,6,1,0,2,6,2,0,3,6,3,0,3,6,3,0,2,6,2,0,1,6,1,0],
    [0,1,1,1,0,2,2,2,0,3,3,3,0,3,3,3,0,2,2,2,0,1,1,1,0]
] # Minesweeper

stage15 = [
    [7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,0,7],
    [7,0,5,6,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,6,5,0,7],
    [7,0,5,4,6,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,6,4,5,0,7],
    [7,0,5,4,3,6,2,2,2,2,2,2,2,2,2,2,2,2,2,6,3,4,5,0,7],
    [7,0,5,4,3,2,6,1,1,1,1,1,1,1,1,1,1,1,6,2,3,4,5,0,7],
    [7,0,5,4,3,2,1,0,0,0,0,0,0,0,0,0,0,0,1,2,3,4,5,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,7,7,7,7,7,7,7,7,0,0,0,0,0,0,0,7,7,7,7,7,7,7,7,7]
] # Weird box

stage16 = [
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [7,7,7,7,7,7,7,0,0,0,0,0,0,0,0,0,0,0,7,7,7,7,7,7,7],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7]
] # The Great Gold Mining Operation

stage17 = [
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
    [6,0,0,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,0,0,6],
    [6,0,3,3,3,3,3,3,3,3,0,3,3,3,0,3,3,3,3,3,3,3,3,0,6],
    [6,0,3,3,3,3,3,3,3,3,3,0,3,0,3,3,3,3,3,3,3,3,3,0,6],
    [6,0,0,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,0,0,6],
    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,0,0,0,0]
] # BOSS : Large Slime

stage18 = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,2,0],
    [0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
] # Mirrorout

stage19 = [
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,2,8,8,8,8,8,8,8,8,8,2,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,8,6,3,4,4,4,4,4,3,6,8,0,0,0,0,0,0,1],
    [1,0,7,0,0,0,0,8,3,2,0,5,6,5,0,2,3,8,0,0,0,0,7,0,1],
    [1,0,7,0,0,0,0,8,4,2,8,0,5,0,8,2,4,8,0,0,0,0,7,0,1],
    [1,0,7,0,0,0,0,8,4,2,8,0,5,0,8,2,4,8,0,0,0,0,7,0,1],
    [1,0,7,0,0,0,0,8,3,2,2,5,6,5,2,2,3,8,0,0,0,0,7,0,1],
    [1,0,0,0,0,0,0,8,6,3,4,4,4,4,4,3,6,8,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,2,8,8,8,8,8,8,8,8,8,2,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1]
] # Breakout in Pong!?

stage = (stage0, stage1, stage2, stage3, stage4, stage5, stage6, stage7, stage8, stage9, stage10, stage11, stage12, stage13, stage14, stage15, stage16, stage17, stage18, stage19)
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
    11 : "Level 12 : It's time to wash up",
    12 : "Level 13 : Aim for the gap",
    13 : "Level 14 : Open salami!",
    14 : "Level 15 : Minesweeper",
    15 : "Level 16 : Weird box",
    16 : "Level 17 : The Great Gold Mining Operation",
    17 : "Level 18 : BOSS : Large Slime",
    18 : "Level 19 : Mirrorout",
    19 : "Level 20 : Breakout in Pong!?"
}
random_num = 17
# rd.randint(0, 18)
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

# 브릭 생성 헬퍼 (격자 좌표 row/col과 익스플로드 브릭 여부 is_explode를 함께 저장)
def make_brick(row, col, cell) : 
    brick_x = col * brick_width + 1
    brick_y = row * brick_height + 50
    is_explode = (cell == EXPLODE_CELL)
    is_hard = (cell == HARD_CELL)
    is_glass = (cell == GLASS_CELL)
    hp = 1 if (is_explode or is_glass) else cell # 익스플로드 브릭과 글래스 브릭은 체력을 1로 고정
    return {
        "rect" : p.Rect(brick_x, brick_y, brick_width - 2, brick_height - 2),
        "hp" : hp,
        "max_hp" : hp,
        "row" : row,
        "col" : col,
        "is_explode" : is_explode,
        "is_hard" : is_hard,
        "is_glass" : is_glass
    }

def spawn_glass_shards(brick) : 
    # 글래스 브릭이 파괴될 때 글래스 샤드 이펙트를 형성
    # 브릭 중심 부근에서 사방으로 파편을 흩뿌림

    cx, cy = brick["rect"].center
    for i in range(SHARD_COUNT) : 
        angle = rd.uniform(0, 2 * a.pi) # 사방(360˚)으로 균등하게 흩어짐
        speed = rd.uniform(SHARD_SPEED * 0.4, SHARD_SPEED)
        shards.append({
            "x" : cx + rd.uniform(-brick["rect"].width / 3, brick["rect"].width / 3),
            "y" : cy + rd.uniform(-brick["rect"].height / 3, brick["rect"].height / 3),
            "dx" : speed * a.cos(angle),
            "dy" : speed * a.sin(angle),
            "size" : rd.uniform(SHARD_SIZE * 0.4, SHARD_SIZE),
            "angle" : rd.uniform(0, 2 * a.pi), # 파편이 현재 향한 방향
            "spin" : rd.uniform(-0.3, 0.3), # 파편의 회전 속도(라디안/프레임)
            "timer" : SHARD_DURATION
        })

def destroy_brick(brick, bricks_list) : 
    # 브릭 하나를 리스트에서 제거
    # 글래스 브릭이면 제거 직전 글래스 샤드 이펙트를 함께 생성

    if brick.get("is_glass") : 
        spawn_glass_shards(brick)
    if brick in bricks_list : 
        bricks_list.remove(brick)

def explode_blast(blast, bricks_list) : 
    # 익스플로드 블록 연쇄 폭발(BFS)
    # 익스플로드 브릭이 파괴되면, 주변 8칸의 브릭들의 체력이 1씩 줄어듦
    # 그 중 인접한 익스플로드 브릭은 함께 연쇄로 폭발함
    # 폭발한 익스플로드 브릭 본체는 이 함수가 직접 제거하며, 폭발 이펙트를 explosions 리스트에 등록함.

    to_explode = [(blast, 0)]
    exploded = set()

    while to_explode : 
        current, depth = to_explode.pop(0)
        if id(current) in exploded : # 이미 터진 익스플로드 브릭이면 건너뜀
            continue
        exploded.add(id(current))

        cr, cc = current["row"], current["col"]

        # 폭발 이펙트 등록(연쇄 단계에 비례해 시작을 지연 > 파동처럼 번짐)
        cx, cy = current["rect"].center
        explosions.append({
            "x" : cx, "y" : cy,
            "delay" : depth * EXPLOSION_STAGGER,
            "timer" : EXPLOSION_DURATION
        })

        # 터진 익스플로드 브릭 본체 제거
        if current in bricks_list : 
            bricks_list.remove(current)

        # 주변 8칸 검사(행/열 차이가 모두 1 이하)
        for other in bricks_list[:] : # 원본을 수정하므로 사본을 순회함
            if other.get("is_hard") : # 하드 브릭은 폭발의 영향을 받지 않음
                continue
            if abs(other["row"] - cr) <= 1 and abs(other["col"] - cc) <= 1 : 
                if other.get("is_explode") : 
                    # 인접 익스플로드 브릭 > 아직 안 터졌으면 연쇄 폭발 큐에 추가
                    if id(other) not in exploded : 
                        to_explode.append((other, depth + 1))
                else : 
                    # 일반 브릭과 글래스 브릭 > hp 감소, 0 이하면 제거
                    other["hp"] -= 1
                    if other["hp"] <= 0 : 
                        destroy_brick(other, bricks_list) # 글래스 브릭이면 파편 이펙트 형성

# 브릭 생성
for row in range(brick_rows) : 
    for col in range(brick_cols) : 
        cell = stage_n[row][col]
        if cell >= 1 : # 0은 빈칸, 0보다 크면 그 자리에 브릭 생성
            bricks.append(make_brick(row, col, cell))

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

    # 아이템 생성 (노멀 브릭, 글래스 브릭이 완전히 부서질 때)
    if closest_brick["hp"] == 1 and not closest_brick.get("is_explode") and not closest_brick.get("is_hard") and rd.random() < ITEM_DROP_CHANCE :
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
        if closest_brick.get("is_glass") : 
            # 글래스 브릭 : 입사각, 반사각을 무시하고 들어온 방향 그대로 되돌려 보냄
            new_bdx = -bdx
            new_bdy = -bdy
        else : 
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

        if closest_brick.get("is_glass") : 
            # 글래스 브릭 : 입사각, 반사각을 무시하고 들어온 방향 그대로 되돌려 보냄
            vx, vy = -bdx, -bdy
        elif side == "left" or side == "right" :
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

        # 효과음 재생
        if closest_brick.get("is_hard") : 
            if hit_sound : 
                hit_sound.play()
        elif closest_brick.get("is_explode") : 
            if hit_sound3 : 
                hit_sound3.play()
        elif closest_brick.get("is_glass") : 
            if hit_sound4 : 
                hit_sound4.play()
        else : 
            if hit_sound2 : 
                hit_sound2.play()

    # HP 감소 및 제거 (하드 브릭은 튕겨내기만 하고 HP 감소/제거를 건너뜀)
    if not closest_brick.get("is_hard") :
        closest_brick["hp"] -= 1
        if closest_brick["hp"] <= 0 : 
            if closest_brick.get("is_explode") : 
                explode_blast(closest_brick, bricks_list) # 연쇄 폭발(본체 제거까지 함수가 전달)
            else : 
                destroy_brick(closest_brick, bricks_list) # 글래스 브릭이면 파편 이펙트 형성

    return new_bx, new_by, new_bdx, new_bdy

def apply_item_effect(item_type) :
    # 아이템 효과 적용
    global paddle_x, paddle_y, paddle_speed, paddle_center, current_paddle_width, ball_dx, ball_dy, active_effects, balls
    global ball_x, ball_y
    
    if item_type == "paddle_expand" : 
        active_effects["paddle_expand"] = ITEM_TYPES["paddle_expand"]["duration"]
        paddle_center = paddle_x + current_paddle_width / 2
        current_paddle_width = int(DEFAULT_PADDLE_WIDTH * 1.5)
        paddle_x = int(paddle_center - current_paddle_width / 2)
        paddle_x = max(0, min(SCREEN_WIDTH - current_paddle_width, paddle_x))

        # 효과음 재생
        if item_sound_normal : 
            item_sound_normal.play()

    elif item_type == "paddle_speed_up" : 
        active_effects["paddle_speed_down"] = 0
        active_effects["paddle_speed_up"] = ITEM_TYPES["paddle_speed_up"]["duration"]
        paddle_speed = int(DEFAULT_PADDLE_SPEED * 1.5)

        # 효과음 재생
        if item_sound_fast : 
            item_sound_fast.play()

    elif item_type == "paddle_speed_down" : 
        active_effects["paddle_speed_up"] = 0
        active_effects["paddle_speed_down"] = ITEM_TYPES["paddle_speed_down"]["duration"]
        paddle_speed = int(DEFAULT_PADDLE_SPEED * 0.5)

        # 효과음 재생
        if item_sound_slow : 
            item_sound_slow.play()
        
    elif item_type == "ball_speed_up" : 
        active_effects["ball_speed_down"] = 0
        active_effects["ball_speed_up"] = ITEM_TYPES["ball_speed_up"]["duration"]
        current_speed = a.hypot(ball_dx, ball_dy)
        if current_speed > 0 :
            new_speed = DEFAULT_BALL_SPEED * 1.5
            ball_dx = ball_dx / current_speed * new_speed
            ball_dy = ball_dy / current_speed * new_speed

        # 효과음 재생
        if item_sound_fast : 
            item_sound_fast.play()

    elif item_type == "ball_speed_down" : 
        active_effects["ball_speed_up"] = 0
        active_effects["ball_speed_down"] = ITEM_TYPES["ball_speed_down"]["duration"]
        current_speed = a.hypot(ball_dx, ball_dy)
        if current_speed > 0 :
            new_speed = DEFAULT_BALL_SPEED * 0.5
            ball_dx = ball_dx / current_speed * new_speed
            ball_dy = ball_dy / current_speed * new_speed

        # 효과음 재생
        if item_sound_slow : 
            item_sound_slow.play()
        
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
        
        # 효과음 재생
        if item_sound_normal : 
            item_sound_normal.play()

    elif item_type == "desthree" : 
        destructible = [b for b in bricks if not b.get("is_hard")] # 하드 브릭 제외
        count = min(3, len(destructible))
        targets = rd.sample(destructible, count)
        exploded_any = False # 데스트리에 익스플로드 브릭이 제거되었는지 확인
        for target in targets : 
            if target not in bricks : 
                continue
            if target.get("is_explode") : 
                # 익스플로드 브릭 : 데스트리로 제거해도 폭발함
                explode_blast(target, bricks)
                exploded_any = True
            else : 
                destroy_brick(target, bricks) # 글래스 브릭이면 파편 이펙트 형성

        # 효과음 재생
        if exploded_any and hit_sound3 : 
            hit_sound3.play() # 익스플로드 브릭의 폭발음도 함께 재생
        if item_sound_normal : 
            item_sound_normal.play()

    elif item_type == "paddle_teleport" : 
        paddle_x = rd.randint(0, SCREEN_WIDTH - current_paddle_width)

        # 효과음 재생
        if item_sound_normal : 
            item_sound_normal.play()

def update_active_effects() :
    # 활성 효과 시간 업데이트 및 만료 처리
    global current_paddle_width, paddle_x, paddle_speed, ball_dx, ball_dy, active_effects
    
    if active_effects["paddle_expand"] > 0 : 
        active_effects["paddle_expand"] -= 1
        if active_effects["paddle_expand"] == 0 : 
            paddle_center = paddle_x + current_paddle_width / 2
            current_paddle_width = DEFAULT_PADDLE_WIDTH
            paddle_x = int(paddle_center - current_paddle_width / 2)
            paddle_x = max(0, min(SCREEN_WIDTH - current_paddle_width, paddle_x))

    if active_effects["paddle_speed_up"] > 0 : 
        active_effects["paddle_speed_up"] -= 1
        if active_effects["paddle_speed_up"] == 0 : 
            paddle_speed = DEFAULT_PADDLE_SPEED

    if active_effects["paddle_speed_down"] > 0 : 
        active_effects["paddle_speed_down"] -= 1
        if active_effects["paddle_speed_down"] == 0 : 
            paddle_speed = DEFAULT_PADDLE_SPEED

    if active_effects["ball_speed_up"] > 0 :
        active_effects["ball_speed_up"] -= 1
        if active_effects["ball_speed_up"] == 0 : 
            current_speed = a.hypot(ball_dx, ball_dy)
            if current_speed > 0 :
                ball_dx = ball_dx / current_speed * DEFAULT_BALL_SPEED
                ball_dy = ball_dy / current_speed * DEFAULT_BALL_SPEED

    if active_effects["ball_speed_down"] > 0 :
        active_effects["ball_speed_down"] -= 1
        if active_effects["ball_speed_down"] == 0 : 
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
                        bricks.append(make_brick(row, col, cell))
            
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

    # 하드 브릭을 제외한 브릭을 전부 제거하면 클리어로 판정
    breakable_left = [b for b in bricks if not b.get("is_unbreakable")]
    if not breakable_left and not stage_clear : 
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

        # 효과음 재생
        if hit_sound : 
            hit_sound.play()
    elif ball_x >= SCREEN_WIDTH - ball_size : 
        ball_x = SCREEN_WIDTH - ball_size
        ball_dx = -abs(ball_dx)

        # 효과음 재생
        if hit_sound : 
            hit_sound.play()
    elif ball_y <= 50 :
        ball_y = 50
        ball_dy = abs(ball_dy)

        # 효과음 재생
        if hit_sound : 
            hit_sound.play()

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

            # 효과음 재생
            if hit_sound : 
                hit_sound.play()
        elif ball["x"] >= SCREEN_WIDTH - ball_size :
            ball["x"] = SCREEN_WIDTH - ball_size
            ball["dx"] = -abs(ball["dx"])

            # 효과음 재생
            if hit_sound : 
                hit_sound.play()
        elif ball["y"] <= 50 :
            ball["y"] = 50
            ball["dy"] = abs(ball["dy"])

            # 효과음 재생
            if hit_sound : 
                hit_sound.play()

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

        # 효과음 재생
        if hit_sound : 
            hit_sound.play()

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

            # 효과음 재생
            if hit_sound : 
                hit_sound.play()
    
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

    # 폭발 이펙트 업데이트(지연 소진 후 타이머 감소, 끝난 이펙트 제거)
    for ex in explosions[:] : 
        if ex["delay"] > 0 : 
            ex["delay"] -= 1
        else : 
            ex["timer"] -= 1
            if ex["timer"] <= 0 : 
                explosions.remove(ex)

    # 글래스 샤드 이펙트 업데이트(이동 + 중력 + 회전 + 수명 감소)
    for sh in shards[:] : 
        sh["x"] += sh["dx"]
        sh["y"] += sh["dy"]
        sh["dy"] += SHARD_GRAVITY # 중력을 받아 점점 아래로 낙하함
        sh["angle"] += sh["spin"]
        sh["timer"] -= 1
        if sh["timer"] <= 0 or sh["y"] > SCREEN_HEIGHT : 
            shards.remove(sh)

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
        if brick.get("is_explode") : 
            p.draw.rect(screen, GRAY, brick["rect"])
            bx_c, by_c = brick["rect"].center
            core_r = brick["rect"].height // 3
            p.draw.circle(screen, BLACK, (bx_c, by_c), core_r)
            p.draw.circle(screen, RED, (bx_c, by_c - core_r), 3)
        elif brick.get("is_hard") : 
            p.draw.rect(screen, DARK_GRAY, brick["rect"])
            p.draw.rect(screen, GRAY, brick["rect"], 2)
        elif brick.get("is_glass") : 
            p.draw.rect(screen, GLASS, brick["rect"])
            p.draw.rect(screen, WHITE, brick["rect"], 2)
            gx, gy, gw, gh = brick["rect"]
            p.draw.line(screen, WHITE, (gx + 4, gy + gh - 4), (gx + gw - 4, gy + 4), 1)
        else : 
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

    # 폭발 이펙트 그리기(커지는 빨간색 충격파 고리 + 작아지는 섬광 코어)
    for ex in explosions : 
        if ex["delay"] > 0 : 
            continue # 아직 시작 전(연쇄 지연 중)
        progress = 1 - ex["timer"] / EXPLOSION_DURATION # 0(시작) ~ 1(끝)
        # 충격파 고리 : 커지면서 얇아짐
        ring_r = int(EXPLOSION_MAX_RADIUS * progress)
        if ring_r > 0 : 
            ring_w = max(1, int(5 * (1 - progress)))
            p.draw.circle(screen, RED, (ex["x"], ex["y"]), ring_r, ring_w)
        # 섬광 코어 : 초반에 크고 밝게, 빠르게 작아짐
        flash_r = int(EXPLOSION_MAX_RADIUS * 0.5 * (1 - progress))
        if flash_r > 0 : 
            p.draw.circle(screen, YELLOW, (ex["x"], ex["y"]), flash_r)
            p.draw.circle(screen, WHITE, (ex["x"], ex["y"]), max(1, flash_r // 2))

    # 글래스 샤드 이펙트 그리기(회전하며 흩어지고 점점 작아지는 정삼각형 조각)
    for sh in shards : 
        ratio = sh["timer"] / SHARD_DURATION # 1(생성 직후) ~ 0(소멸 직전)
        size = sh["size"] * ratio
        if size < 1 : 
            continue
        # 파편의 회전각에 맞춰 정삼각형 세 꼭짓점을 계산
        points = []
        for k in range(3) : 
            th = sh["angle"] + k * (2 * a.pi / 3)
            points.append((sh["x"] + size * a.cos(th), sh["y"] + size * a.sin(th)))
        # 막 파괴되었을 때는 흰빛에 가깝게 반짝이고, 시간이 지나면 글래스 색으로 어두워짐
        shade = (
            int(GLASS[0] + (255 - GLASS[0]) * ratio),
            int(GLASS[1] + (255 - GLASS[1]) * ratio),
            int(GLASS[2] + (255 - GLASS[2]) * ratio)
        )
        p.draw.polygon(screen, shade, points)

    # 화면 업데이트
    p.display.flip()
    clock.tick(FPS)

# 종료
p.quit()
s.exit()