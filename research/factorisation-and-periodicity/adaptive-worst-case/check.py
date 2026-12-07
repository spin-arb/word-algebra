"""Verify the single-coordinate discrepancy of each rival by direct comparison."""


def history(word):
    answers = []
    for length in range(1, len(word) + 1):
        prefix = word[:length]
        answers.append({p for p in range(1, length + 1)
                        if prefix[:-p] == prefix[p:]})
    return answers


def run_count(word):
    return int(bool(word)) + sum(a != b for a, b in zip(word, word[1:]))


def main():
    verified = 0
    for length in range(2, 49):
        target = "00" + "1" * (length - 2)
        target_history = history(target)
        for k in range(1, length):
            bit = "0" if target[k] == "1" else "1"
            rival = target[:k] + bit + target[k + 1:]
            differences = [j for j, (a, b) in enumerate(zip(target_history, history(rival)))
                           if a != b]
            assert differences == [k], (target, rival, differences)
            assert run_count(rival) <= 4, rival
            verified += 1
    print(f"{verified} single-flip rivals verified at lengths 2 through 48")


if __name__ == "__main__":
    main()
