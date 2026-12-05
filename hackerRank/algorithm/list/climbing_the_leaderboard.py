#!/bin/python3

# HackerRank - Climbing the Leaderboard (climbingLeaderboard)
#
# Task:
# A leaderboard uses Dense Ranking: the highest score is rank 1, tied scores
# share the same rank, and the next lower score gets the immediately following
# rank. Given existing leaderboard scores `ranked` (descending) and a player's
# game scores `player` (ascending), determine the player's rank after each game.
#
# Example:
#   ranked = [100, 90, 90, 80]  -> ranks 1, 2, 2, 3
#   player = [70, 80, 105]
#   After 70: rank 4; after 80: rank 3; after 105: rank 1 -> [4, 3, 1].
#
# Function Description:
#   climbingLeaderboard(ranked: list[int], player: list[int]) -> list[int]
#   - ranked[n]: existing leaderboard scores
#   - player[m]: player's scores
#   Returns: list[int]: the player's rank after each new score.
#
# Input Format:
#   Line 1: integer n, number of leaderboard players
#   Line 2: n space-separated integers ranked[i] (descending)
#   Line 3: integer m, number of games played
#   Line 4: m space-separated integers player[j] (ascending)
#
# Constraints:
#   - 1 <= n, m <= 2 * 10^5
#   - 0 <= ranked[i], player[j] <= 10^9
#   - `ranked` is in descending order; `player` is in ascending order.
#
# Sample Input 1:
#   7
#   100 100 50 40 40 20 10
#   4
#   5 25 50 120
#
# Sample Output 1:
#   6
#   4
#   2
#   1

#  OUTPUT_PATH=/dev/stdout python3 climbing_the_leaderboard.py

import os

def climbingLeaderboard(ranked: list[int], player: list[int]) -> list[int]:
    
    # Deduplicate `ranked` while preserving descending order.
    # In dense ranking, distinct scores map directly to ranks 1..k (0-indexed `i` -> rank `i + 1`).
    unique_ranked = []
    for score in ranked:
        if not unique_ranked or unique_ranked[-1] != score:
            unique_ranked.append(score)

    ranks = []
    i = len(unique_ranked) - 1  # Start at the lowest distinct leaderboard score

    # Since `player` is sorted ascending, `i` only moves left (toward higher scores).
    for score in player:
        while i >= 0 and score >= unique_ranked[i]:
            i -= 1
        # If `score` beat all scores, `i` is -1 -> rank is (-1) + 2 = 1.
        # Otherwise, `score < unique_ranked[i]`, so it ranks immediately after `i + 1` -> `i + 2`.
        ranks.append(i + 2)

    return ranks

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:

        ranked_count = int(input().strip())
        ranked = list(map(int, input().rstrip().split()))

        player_count = int(input().strip())
        player = list(map(int, input().rstrip().split()))

        result = climbingLeaderboard(ranked, player)

        fptr.write('\n'.join(map(str, result)))
        fptr.write('\n')
