import pytest

@pytest.fixture(scope='module')

def preWork():
   print('this is stage of work')


def test_firstIntialCheck(preWork):
   print('this is First check')

def test_secondIntialCheck(preWork):
   print('this is Second check')




