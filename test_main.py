from main import best_line, LINES

def test_line_fits():
    assert len(best_line()) <= 200
    assert all(len(l) <= 200 for l in LINES)
