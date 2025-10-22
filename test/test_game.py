import pytest
from game import (
    is_valid_choice,
    get_computer_choice,
    determine_winner,
    format_choice,
    count_wins,
)


def test_valid_choice_rock():
    assert is_valid_choice("rock") == True


def test_valid_choice_paper():
    assert is_valid_choice("paper") == True


def test_valid_choice_scissors():
    assert is_valid_choice("scissors") == True


def test_invalid_choice():
    assert is_valid_choice("lizard") == False
    assert is_valid_choice("spock") == False
    assert is_valid_choice("gun") == False


def test_valid_choice_case_insensitive():
    assert is_valid_choice("ROCK") == True
    assert is_valid_choice("Paper") == True
    assert is_valid_choice("ScIsSoRs") == True


def test_invalid_choice_empty():
    assert is_valid_choice("") == False


def test_invalid_choice_type_error():
    with pytest.raises(TypeError):
        is_valid_choice(123)
    with pytest.raises(TypeError):
        is_valid_choice(None)


def test_computer_choice_is_string():
    choice = get_computer_choice()
    assert isinstance(choice, str)


def test_computer_choice_is_valid():
    choice = get_computer_choice()
    assert choice in ["rock", "paper", "scissors"]


def test_computer_choice_multiple_calls():
    for _ in range(10):
        choice = get_computer_choice()
        assert choice in ["rock", "paper", "scissors"]


def test_winner_tie_rock():
    assert determine_winner("rock", "rock") == "tie"


def test_winner_tie_paper():
    assert determine_winner("paper", "paper") == "tie"


def test_winner_tie_scissors():
    assert determine_winner("scissors", "scissors") == "tie"


def test_winner_rock_beats_scissors():
    assert determine_winner("rock", "scissors") == "win"


def test_winner_scissors_beats_paper():
    assert determine_winner("scissors", "paper") == "win"


def test_winner_paper_beats_rock():
    assert determine_winner("paper", "rock") == "win"


def test_winner_scissors_loses_to_rock():
    assert determine_winner("scissors", "rock") == "lose"


def test_winner_paper_loses_to_scissors():
    assert determine_winner("paper", "scissors") == "lose"


def test_winner_rock_loses_to_paper():
    assert determine_winner("rock", "paper") == "lose"


def test_winner_case_insensitive():
    assert determine_winner("ROCK", "scissors") == "win"
    assert determine_winner("Paper", "ROCK") == "win"


def test_winner_invalid_player_choice():
    with pytest.raises(ValueError):
        determine_winner("lizard", "rock")


def test_winner_invalid_computer_choice():
    with pytest.raises(ValueError):
        determine_winner("rock", "spock")


def test_winner_type_error_player():
    with pytest.raises(TypeError):
        determine_winner(123, "rock")


def test_winner_type_error_computer():
    with pytest.raises(TypeError):
        determine_winner("rock", 456)


def test_format_choice_lowercase():
    assert format_choice("rock") == "Rock"
    assert format_choice("paper") == "Paper"
    assert format_choice("scissors") == "Scissors"


def test_format_choice_uppercase():
    assert format_choice("ROCK") == "Rock"
    assert format_choice("PAPER") == "Paper"


def test_format_choice_mixed_case():
    assert format_choice("rOcK") == "Rock"
    assert format_choice("PaPeR") == "Paper"


def test_format_choice_type_error():
    with pytest.raises(TypeError):
        format_choice(123)
    with pytest.raises(TypeError):
        format_choice(None)


def test_count_wins_all_wins():
    results = ["win", "win", "win"]
    assert count_wins(results) == 3


def test_count_wins_no_wins():
    results = ["lose", "lose", "tie"]
    assert count_wins(results) == 0


def test_count_wins_mixed():
    results = ["win", "lose", "win", "tie", "win"]
    assert count_wins(results) == 3


def test_count_wins_empty_list():
    results = []
    assert count_wins(results) == 0


def test_count_wins_single_win():
    results = ["win"]
    assert count_wins(results) == 1


def test_count_wins_type_error():
    with pytest.raises(TypeError):
        count_wins("win")
    with pytest.raises(TypeError):
        count_wins(123)
