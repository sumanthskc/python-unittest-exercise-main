import pytest
from calculate import add,subtract

@pytest.mark.parametrize("a,b,expected",[
    (2,3,5),
    (-1,1,0),
    (100,200,300)])
def test_add(a,b,expected):
    assert add(a,b) == expected