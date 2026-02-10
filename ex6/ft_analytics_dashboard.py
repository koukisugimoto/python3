if __name__ == "__main__":
    player_data = [
        {'name': 'alice', 'score': 2300,
         'achievements': 5, 'region': 'north'},
        {'name': 'bob', 'score': 1800,
         'achievements': 3, 'region': 'east'},
        {'name': 'charlie', 'score': 2150,
         'achievements': 7, 'region': 'central'},
        {'name': 'diana',   'score': 1200,
         'achievements': 1, 'region': 'north'},
    ]
    raw_logs = ['first_kill', 'first_kill', 'level_up', 'boss_slayer']

    print("=== Game Analytics Dashboard ===\n")
    print("=== List Comprehension Examples ===")
    high_scorers = [p['name'] for p in player_data if p['score'] > 2000]
    print(f"High scorers (>2000): {sorted(high_scorers)}")
    doubled_scores = [p['score'] * 2 for p in player_data]
    print(f"Scores doubled: {sorted(doubled_scores)}")
    active_players = [p['name'] for p in player_data]
    print(f"Active players: {sorted(active_players)}")

    print("\n=== Dict Comprehension Examples ===")
    player_scores = {p['name']: p['score'] for p in player_data}
    print(f"Player scores: {player_scores}")
    categories = ['high', 'medium', 'low']
    score_categories = {
        cat: sum(1 for p in player_data if (
            (cat == 'high' and p['score'] > 2000) or
            (cat == 'medium' and 1500 <= p['score'] <= 2000) or
            (cat == 'low' and p['score'] < 1500)
        ))
        for cat in categories
    }
    print(f"Score categories: {score_categories}")
    achievement_counts = {p['name']: p['achievements'] for p in player_data}
    print(f"Achievement counts: {achievement_counts}")

    print("\n=== Set Comprehension Examples ===")
    unique_players = {p['name'] for p in player_data}
    print(f"Unique players: {sorted(unique_players)}")
    unique_events = {log for log in raw_logs}
    print(f"Unique achievements: {sorted(unique_events)}")
    active_regions = {p['region'] for p in player_data}
    print(f"Active regions: {sorted(active_regions)}")

    print("\n=== Combined Analysis ===")
    total_players = len(player_data)
    total_score = sum([p['score'] for p in player_data])
    average_score = total_score / total_players
    total_achievements = sum([p['achievements'] for p in player_data])
    top_score, top_player_name = max([(p['score'], p['name']) for p in
                                     player_data])

    top_achievements = achievement_counts[top_player_name]
    print(f"Total players: {total_players}")
    print(f"Total unique achievements: {total_achievements}")
    print(f"Average score: {average_score:.1f}")
    print(f"Top performer: {top_player_name} ({top_score} points,"
          f"{top_achievements} achievements)")
