from main import add_user
def test_invalid():
    assert add_user("", "wrong") == False
    print("Test Passed")
test_invalid()