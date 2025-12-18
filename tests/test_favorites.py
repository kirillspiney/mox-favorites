from script.new_deploy import my_deploy

def test_starting_values(favorites_contract):
    assert favorites_contract.retrieve()==77

def test_can_change_values(favorites_contract):
    favorites_contract.store(42)
    assert favorites_contract.retrieve() == 42

def test_can_add_people(favorites_contract):
    new_person = "Becca"
    favorite_number = 16

    favorites_contract.add_person(new_person, favorite_number)

    assert favorites_contract.list_of_people(0) == (favorite_number, new_person)

def test_correct_word():
    my_deploy()
    assert my_deploy() == "Hello"
