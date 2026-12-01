n, x = map(int, input().split())
buses = [tuple(map(int, input().split())) for _ in range(n)]

# 학교에 X분 이내로 도착하는 버스의 출발 시각(S) 중 최댓값
on_time = [s for s, t in buses if s + t <= x]
print(max(on_time, default=-1))