def clamp(score):
    return max(0, min(100, score))

def test_clamp():
    assert clamp(120) == 100
    assert clamp(-5) == 0
    assert clamp(95) == 95
