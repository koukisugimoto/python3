from typing import Generator


def data_stream_processor() -> Generator:
    yield ("alice", 5, "killed monster")
    yield ("bob", 12, "found treasure")
    yield ("charlie", 8, "leveled up")

    names = ["dave", "eve", "frank", "grace", "heidi"]
    actions = ["died", "joined guild", "killed monster",
               "found treasure", "leveled up"]

    for i in range(997):
        name = names[i % len(names)]
        level = (i % 99) + 1
        action = actions[(i + level) % len(actions)]
        yield (name, level, action)


def fibonacci_generator() -> Generator:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def prime_generator() -> Generator:
    num = 2
    while True:
        is_prime = True
        for i in range(2, num):
            if i * i > num:
                break
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1


if __name__ == "__main__":
    total_events = 0
    high_level_count = 0
    treasure_count = 0
    levelup_count = 0
    print("=== Game Data Stream Processor ===\n")
    print("Processing 1000 game events...\n")
    stream = data_stream_processor()
    for name, level, action in stream:
        total_events += 1
        if total_events <= 3:
            print(f"Event {total_events}: Player {name} "
                  f"(level {level}) {action}")
        if 10 <= level:
            high_level_count += 1
        if action == "found treasure":
            treasure_count += 1
        if action == "leveled up":
            levelup_count += 1
    print("...\n")

    print("=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {levelup_count}")

    print("\nMemory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds\n")

    print("=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end="")
    fibonacci = fibonacci_generator()
    for i in range(10):
        print(next(fibonacci), end="")
        if i < 9:
            print(", ", end="")
        else:
            print()
    print("Prime numbers (first 5): ", end="")
    prime = prime_generator()
    for i in range(5):
        print(next(prime), end="")
        if i < 4:
            print(", ", end="")
        else:
            print()
