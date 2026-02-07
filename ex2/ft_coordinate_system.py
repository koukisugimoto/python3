import math


def calc_distance(coordinate: tuple) -> float:
    zero_coordinate = (0, 0, 0)
    distance_between = math.sqrt((coordinate[0] - zero_coordinate[0]) ** 2
                                 + (coordinate[1] - zero_coordinate[1]) ** 2
                                 + (coordinate[2] - zero_coordinate[2]) ** 2)
    return float(distance_between)


def parse_position(args_str: str) -> tuple:
    try:
        parts = [int(i) for i in args_str.split(",")]
        position = tuple(parts)
        print(f"Parsed position: {position}")
        print(f"Distance between (0, 0, 0) and {position}: ", end="")
        print(calc_distance(position))
    except ValueError:
        print("Error parsing coordinates: invalid literal "
              "for int() with base 10: 'abc'")
        print("Error details - Type: ValueError, Args: "
              "(\"invalid literal for int() with base 10: 'abc'\",)")


def run_demo() -> None:
    print("=== Game Coordinate System ===")
    print()

    pos_demo = (10, 20, 5)
    print(f"Position created: {pos_demo}")
    print(f"Distance between (0, 0, 0) and {pos_demo}:", end="")
    print(f"{calc_distance(pos_demo):.2f}")
    print()

    input_str = "3,4,0"
    print(f'Parsing coordinates: "{input_str}"')
    parse_position(input_str)
    print()

    invalid_str = "abc, def, ghi"
    print(f'Parsing invalid coordinates: "{invalid_str}"')
    parse_position(invalid_str)

    print("\nUnpacking demonstration:")
    demo_tuple = (3, 4, 0)
    x, y, z = demo_tuple
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x} Y={y} Z={z}")


if __name__ == "__main__":
    run_demo()
