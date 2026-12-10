def solution(weights):
    weights.sort()

    map = {}
    cnt = 0

    for weight in weights:
        if weight in map:
            cnt += map[weight]

        if weight / 2 in map:
            cnt += map[weight / 2]

        if weight * 2 / 3 in map:
            cnt += map[weight * 2 / 3]

        if weight * 3 / 4 in map:
            cnt += map[weight * 3 / 4]

        map[weight] = map.get(weight, 0) + 1

    return cnt