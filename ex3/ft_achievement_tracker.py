if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    alice_achieve = {'first_kill', 'level_10',
                     'treasure_hunter', 'speed_demon'}
    bob_achieve = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie_achieve = {'level_10', 'treasure_hunter',
                       'boss_slayer', 'speed_demon', 'perfectionist'}
    print("Player alice achievements:", alice_achieve)
    print("Player bob achievements:", bob_achieve)
    print("Player charlie achievements:", charlie_achieve)
    print()

    print("=== Achievement Analytics ===")
    all_unique_achievements = alice_achieve.union(bob_achieve, charlie_achieve)
    print("All unique achievements:", all_unique_achievements)
    print("Total unique achievements:", len(all_unique_achievements))
    print()

    all_players_common = alice_achieve.intersection(bob_achieve,
                                                    charlie_achieve)
    print("Common to all players:", all_players_common)

    alice_only = alice_achieve.difference(bob_achieve, charlie_achieve)
    bob_only = bob_achieve.difference(alice_achieve, charlie_achieve)
    charlie_only = charlie_achieve.difference(alice_achieve, bob_achieve)

    rare_achievements = alice_only.union(bob_only, charlie_only)
    print("Rare achievements (1 player):", rare_achievements)
    print()

    alice_bob_common = alice_achieve.intersection(bob_achieve)
    print("Alice vs Bob common:", alice_bob_common)
    alice_unique_vs_bob = alice_achieve.difference(bob_achieve)
    print("Alice unique:", alice_unique_vs_bob)
    bob_unique_vs_alice = bob_achieve.difference(alice_achieve)
    print("Bob unique:", bob_unique_vs_alice)
