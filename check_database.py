
from database import get_game_results

results = get_game_results()

print("Zehnak Game Results")
print("-------------------")

for result in results:
    print("Game:", result["game_name"])
    print("Score:", result["score"])
    print("Attempts:", result["attempts"])
    print("Mistakes:", result["mistakes"])
    print("Completed Levels:", result["completed_levels"])
    print("Duration:", result["duration_seconds"], "seconds")
    print("-------------------")
