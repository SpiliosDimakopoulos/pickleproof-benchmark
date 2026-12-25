import pytest
import standpkg


def test_before():
    with pytest.raises(standpkg.Fine):
        raise standpkg.Fine("x")
