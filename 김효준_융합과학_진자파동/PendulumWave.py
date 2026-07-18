from vpython import *

#3D 도화지 빌드 (가로 1000, 세로 600 해상도의 검은 스크린)
scene = canvas(width=1000, height=600, background=color.black, center=vec(0, -0.5, 0))

g = 9.8           # 중력 가속도
T_cycle = 60      # 다시 정렬될 시간 (60초)
k = 40            # 가장 긴 진자의 기본 왕복 횟수
num_pendulums = 15 # 배치할 진자의 총 개수

pendulums = [] # 생성된 진자 객체들을 통합 관리할 리스트

for n in range(num_pendulums):
    # 주기 공식(T = 2*pi*sqrt(L/g))을 역산하여 진자별 정밀한 실의 길이(L) 도출
    L = g * (T_cycle / (2 * pi * (k + n)))**2
    
    # 미디어 아트 효과를 위한 무지개 그라데이션 색상 연산 (HSV 색상계 활용)
    rainbow_color = color.hsv_to_rgb(vec(n / num_pendulums, 1, 1))
    
    # Z축 방향으로 0.1씩 비껴가며 진자의 3D 추(Sphere) 배치
    bob = sphere(pos=vec(0,-L, n * 0.1), radius=0.03, color=rainbow_color)
    
    #천장 고정점(0,0과 추의 중심을 연결할 3D 실(Cylinder) 배치
    rod = cylinder(pos=vec(0, 0, n * 0.1), axis=bob.pos, radius=0.005, color=color.gray(0.5))
    #딕셔너리 구조로 묶어서 리스트에 보관
    pendulums.append({'bob': bob, 'rod': rod, 'L': L, 'z': n * 0.1})
    t = 0
dt = 0.01 # 가상 프레임 시간의 보폭
    
while True:
    rate(100)# 초당 100회로 연산 갱신 속도 고정 (화면 프리징 방지)
    
    for p in pendulums:
        # 단진자 운동의 각도 공식: 최대각도(0.3라디안) * cos(각속도 * 시간)
        # 각속도 w = sqrt(g / L)
        theta = 0.3 * cos(sqrt(g / p['L']) * t)
        
        #삼각함수(사인,코사인)를 이용해 삼차원 공간상의 새로운 X, Y 좌표 계산
        new_x= p['L'] * sin(theta)
        new_y = -p['L'] * cos(theta)
        # 계산된 좌표를 3D 객체에 실시간 주입
        p['bob'].pos = vec(new_x, new_y, p['z'])
        p['rod'].axis = p['bob'].pos - p['rod'].pos # 실의 끝점을 추의 중심으로 동기화
        
    t += dt # 시간 업데이트
