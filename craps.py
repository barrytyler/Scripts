import argparse, random

LEGAL_POINTS = set([4,5,6,8,9,10])

def create_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--point", dest="point", type=int)
    parser.add_argument("--losses", dest="losses", type=int)
    return parser

# roll rolls two dice and returns their sum
def roll() -> int:
    dice_1 = random.randint(1,6)
    dice_2 = random.randint(1,6)
    return dice_1 + dice_2

# play_point returns the number of rolls in the point and whether or not the shooter won
def play_point(point: int) -> tuple[int, bool]:
    num_rolls = 0
    while True:
        last_roll = roll()
        num_rolls += 1
        if last_roll == 7:
            return num_rolls, False
        if last_roll == point:
            return num_rolls, True

# play_until_loss records the number of rolls that occur before a crap out       
def play_until_loss(point: int) -> int:
    num_rolls = 0
    while True:
        point_rolls, shooter_won = play_point(point)
        if shooter_won:
            num_rolls += point_rolls
            continue
        else:
            num_rolls += point_rolls
            return num_rolls

if __name__ == "__main__":
    parser = create_arg_parser()
    args = parser.parse_args()

    # Get the point and rolls from the command line
    point = args.point
    if point not in LEGAL_POINTS:
        print("Point must be one of [4, 5, 6, 8, 9, 10]. Input: ", point)
        exit(1)
    losses = args.losses
    if losses <= 0:
        print("Number of losses must be a positive integer. Input: ", losses)
        exit(1)

    total_rolls_on_point = 0
    for i in range(losses):
        total_rolls_on_point += play_until_loss(point)

    print("Point: ", point)
    print("Average # of rolls before crapping out = ", total_rolls_on_point / losses)
    exit(0)