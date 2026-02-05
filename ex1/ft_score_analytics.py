import sys

if __name__ == "__main__":
    args = sys.argv[1:]
    argc = len(args)

    print("=== Player Score Analytics ===")
    if (argc == 0):
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
    else:
        try:
            scores = [int(score) for score in args]
            print("Scores processed:", scores)
            count = len(scores)
            total_score = sum(scores)
            print("Total players:", count)
            print("Total score:", total_score)
            print("Average score:", total_score / count)
            high = max(scores)
            low = min(scores)
            print("High score:", high)
            print("Low score:", low)
            print("Score range:", high - low)

        except ValueError:
            print("Error: Input contains non-numeric values.")
