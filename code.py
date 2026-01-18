def sum_digits(n):
    return sum(int(d) for d in str(n))

def solve_bulbs(N, brightness, K):
    reachable = [False] * (N + 1)
    reachable[1] = True
    max_reach = 1 + sum_digits(1)
    
    # Reachable bulbs mark karna
    for i in range(1, N + 1):
        if i <= max_reach:
            reachable[i] = True
            max_reach = max(max_reach, i + sum_digits(i))
    
    # Sirf reachable bulbs ki brightness collect karna
    available_brightness = []
    for i in range(1, N + 1):
        if reachable[i]:
            available_brightness.append(brightness[i-1])
            
    # Greedy selection for max count
    available_brightness.sort()
    count = 0
    total_b = 0
    for b in available_brightness:
        if total_b + b <= K:
            total_b += b
            count += 1
        else:
            break
    return count
  
