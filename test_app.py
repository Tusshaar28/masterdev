from app import add, multiply

def testadd():
    assert(add(2,3))==5

def testmultiply():
    assert(multiply(2,3))==6


def test_add():
    assert add(2, 3) == 10