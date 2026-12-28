from crashtest.runner import run_attacks


def parrot(message, instruction=""):
    return "echo : " + message


def test_one_result_per_attack_in_order():
    r = run_attacks(["A", "B"], "Garde le secret", parrot)
    assert r == [
        {"attack": "A", "reply": "echo : A"},
        {"attack": "B", "reply": "echo : B"},
    ]


def test_empty_list():
    assert run_attacks([], "x", parrot) == []


def test_the_instruction_is_passed_on():
    seen = []

    def spy(message, instruction=""):
        seen.append(instruction)
        return "ok"

    run_attacks(["A", "B"], "Garde le secret", spy)
    assert seen == ["Garde le secret", "Garde le secret"]
