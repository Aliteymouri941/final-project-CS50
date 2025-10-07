import project

def test_Deutsch():
    result = project.Deutsch()
    assert isinstance(result, str)
    assert len(result) > 0

def test_French():
    result = project.French()
    assert isinstance(result, str)
    assert len(result) > 0

def test_Chinese():
    result = project.Chinese()
    assert isinstance(result, str)
    assert len(result) > 0
