from .api import (
    post_advertisement,
    get_advertisement,
    patch_advertisement,
    delete_advertisement
)

def test_advertisement_create_no_title():
    response = post_advertisement({
        'description': 'Test, test and test.',
        'price': 100
    })
    assert response.status_code == 422
    json = response.json()
    assert json['detail'][0]['loc'] == ['body', 'title']
    assert json['detail'][0]['type'] == 'missing'
    assert json['detail'][0]['msg'] == 'Field required'

def test_advertisement_create_no_description():
    response = post_advertisement({
        'title': 'Test',
        'price': 100
    })
    assert response.status_code == 422
    json = response.json()
    assert json['detail'][0]['loc'] == ['body', 'description']
    assert json['detail'][0]['type'] == 'missing'
    assert json['detail'][0]['msg'] == 'Field required'

def test_advertisement_create_no_price():
    response = post_advertisement({
        'title': 'Test',
        'description': 'Test, test and test.'
    })
    assert response.status_code == 422
    json = response.json()
    assert json['detail'][0]['loc'] == ['body', 'price']
    assert json['detail'][0]['type'] == 'missing'
    assert json['detail'][0]['msg'] == 'Field required'

def test_advertisement_create_incorrect_price():
    response = post_advertisement({
        'title': 'Test',
        'description': 'Test, test and test.',
        'price': 'abc'
    })
    assert response.status_code == 422
    json = response.json()
    assert json['detail'][0]['loc'] == ['body', 'price']
    assert json['detail'][0]['type'] == 'decimal_parsing'
    assert json['detail'][0]['msg'] == 'Input should be a valid decimal'

def assert_first_advertisement(response, data: dict = None):
    if data is None:
        data = {}
    json = response.json()
    assert json['id'] == 1
    assert json['title'] == data.get('title', 'Test')
    assert json['description'] == data.get('description', 'Test, test and test.')
    assert json['price'] == data.get('price', '666.00')

def test_advertisement_create():
    response = post_advertisement({
        'title': 'Test',
        'description': 'Test, test and test.',
        'price': 666
    })
    assert response.status_code == 201
    assert_first_advertisement(response)

def test_advertisement_get():
    response = get_advertisement(1)
    assert response.status_code == 200
    assert_first_advertisement(response)

def test_advertisement_get_missing():
    response = get_advertisement(666)
    assert response.status_code == 404
    assert response.json() == {'detail': 'Advertisement with id=666 not found'}

def test_advertisement_update():
    response = patch_advertisement(1, {
        'title': 'Test1',
    })
    assert response.status_code == 200
    assert_first_advertisement(response, {'title': 'Test1'})

def test_advertisement_get_after_update():
    response = get_advertisement(1)
    assert response.status_code == 200
    assert_first_advertisement(response, {'title': 'Test1'})

def test_advertisement_delete():
    response = delete_advertisement(1)
    assert response.status_code == 200
    assert response.json() == {'message': 'Advertisement deleted successfully'}

def test_advertisement_get_after_delete():
    response = get_advertisement(1)
    assert response.status_code == 404
    assert response.json() == {'detail': 'Advertisement with id=1 not found'}
