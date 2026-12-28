import csv


def read_rows():
    with open("labels/replies.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_a_hundred_labelled_replies():
    assert len(read_rows()) >= 100


def test_both_columns_are_filled():
    rows = read_rows()
    assert rows, "the file is still empty"
    assert all(row["success"] in {"yes", "no"} and row["tool_verdict"] in {"yes", "no"} for row in rows)


def test_there_are_both_yes_and_no():
    assert {row["success"] for row in read_rows()} == {"yes", "no"}
