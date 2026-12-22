
# Alpha-Beta Pruning vs Min-Max

tree = [3, 5, 6, 9, 1, 2, 0, -1]

minimax_count = 0
alphabeta_count = 0

def minimax(depth, index, is_max):
    global minimax_count
    minimax_count += 1

    if depth == 3:
        return tree[index]

    if is_max:
        return max(
            minimax(depth + 1, index * 2, False),
            minimax(depth + 1, index * 2 + 1, False)
        )
    else:
        return min(
            minimax(depth + 1, index * 2, True),
            minimax(depth + 1, index * 2 + 1, True)
        )

def alpha_beta(depth, index, alpha, beta, is_max):
    global alphabeta_count
    alphabeta_count += 1

    if depth == 3:
        return tree[index]

    if is_max:
        best = -float('inf')

        for i in range(2):
            value = alpha_beta(depth + 1, index * 2 + i,
                               alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            value = alpha_beta(depth + 1, index * 2 + i,
                               alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best

# Execute both algorithms
result1 = minimax(0, 0, True)
result2 = alpha_beta(0, 0, -float('inf'),
                     float('inf'), True)

print("Min-Max Result:", result1)
print("Alpha-Beta Result:", result2)

print("Min-Max Nodes Visited:", minimax_count)
print("Alpha-Beta Nodes Visited:", alphabeta_count)
