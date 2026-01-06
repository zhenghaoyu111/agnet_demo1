import sys


def has_winner(board, ch):
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == ch for j in range(3)):
            return True
        if all(board[j][i] == ch for j in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == ch for i in range(3)):
        return True
    if all(board[i][2 - i] == ch for i in range(3)):
        return True
    return False


def parse_board(text):
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return []

    tokens = text.split()
    if len(tokens) == 9:
        return [tokens[i * 3:(i + 1) * 3] for i in range(3)]

    board = []
    for line in lines[:3]:
        parts = line.split()
        if len(parts) == 3:
            board.append(parts)
        else:
            board.append(list(line.replace(" ", ""))[:3])
    return board


def main():
    data = sys.stdin.read()
    board = parse_board(data)
    if not board or len(board) != 3:
        return

    if has_winner(board, "K"):
        print("KiKi wins!")
    elif has_winner(board, "B"):
        print("BoBo wins!")
    else:
        print("No winner!")


if __name__ == "__main__":
    main()
