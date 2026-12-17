def get_players():
    players = []
    print("Enter one name per line. Press Enter on a blank line to start.")
    while True:
        name = input("Name: ").strip()
        if not name:
            if len(players) >= 2:
                return players
            print("Enter at least two names.")
        elif name in players:
            print("That name is already taken.")
        else:
            players.append(name)


def make_round(players):
    n = len(players)
    size = 1
    while size < n:
        size *= 2

    byes = size - n
    matches = []
    for name in players[:byes]:
        matches.append((name, None))
    for i in range(byes, n, 2):
        matches.append((players[i], players[i + 1]))
    return matches


def play(players):
    results = []
    while len(players) > 1:
        matches = make_round(players)
        title = "Final" if len(matches) == 1 else f"Round {len(results) + 1}"
        print(f"\n{title}")
        for i, (a, b) in enumerate(matches, 1):
            if b is None:
                print(f"{i}. {a} advances with a bye")
            else:
                print(f"{i}. {a} vs {b}")

        winners = []
        for a, b in matches:
            if b is None:
                winners.append(a)
                continue
            choice = input(f"Winner (1 for {a}, 2 for {b}): ").strip()
            while choice not in ("1", "2"):
                choice = input("Enter 1 or 2: ").strip()
            winners.append(a if choice == "1" else b)

        results.append((title, matches, winners))
        players = winners
    return results


def show(results):
    if not results:
        return

    print("\nTournament results")
    for title, matches, winners in results:
        print(f"\n{title}")
        for (a, b), winner in zip(matches, winners):
            if b is None:
                print(f"{a} advanced with a bye")
            else:
                print(f"{a} vs {b} - Winner: {winner}")
    print(f"\nChampion: {winners[0]}")


def main():
    print("Sports Tournament Bracket Generator")
    try:
        players = get_players()
        results = play(players)
    except (EOFError, KeyboardInterrupt):
        print("\nTournament cancelled.")
        return

    show(results)


if __name__ == "__main__":
    main()
