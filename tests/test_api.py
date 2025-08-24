from datetime import timedelta, date

from .api import (
    post_advertisement,
    get_advertisement,
    patch_advertisement,
    delete_advertisement,
    search_advertisement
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

def test_advertisement_search():
    # No advertisements at this moment.
    response = search_advertisement()
    assert response.status_code == 200
    assert response.json() == []

    # Add several advertisements to search among.
    data = [
        ("Bohemian Rhapsody", "Is this the real life? Is this just fantasy?"),
        ("Stairway to Heaven", "There's a lady who's sure all that glitters is gold…"),
        ("Hotel California", "On a dark desert highway, cool wind in my hair…"),
        ("Smells Like Teen Spirit", "Load up on guns, bring your friends…"),
        ("Sweet Child o'Mine", "She's got a smile that it seems to me reminds me of childhood memories…"),
        ("Imagine", "Imagine there's no heaven, it's easy if you try…"),
        ("Back in Black", "Back in black, I hit the sack, I've been too long, I'm glad to be back…"),
        ("Born to Run", "In the day we sweat it out on the streets of a runaway American dream…"),
        ("Paint It Black", "I see a red door and I want it painted black…"),
        ("Comfortably Numb", "Hello? Is there anybody in there?")
    ]
    cnt = len(data)
    for i, row in enumerate(data, 1):
        title, description = row
        post_advertisement({
            'title': title,
            'description': description,
            'price': i
        })

    # Search by title.
    response = search_advertisement(title="to")
    assert len(response.json()) == 2

    # Query case doesn't matter.
    response = search_advertisement(title="black")
    assert len(response.json()) == 2

    # Search by description.
    response = search_advertisement(description="that")
    assert len(response.json()) == 2

    # Query case doesn't matter.
    response = search_advertisement(description="There")
    assert len(response.json()) == 3

    today = date.today()

    # All the advertisements are created today.
    response = search_advertisement(created_date=today.isoformat())
    assert len(response.json()) == cnt

    yesterday = today + timedelta(days=-1)

    # No advertisements are created yesterday.
    response = search_advertisement(created_date=yesterday.isoformat())
    assert len(response.json()) == 0

    tomorrow = today + timedelta(days=1)

    # No advertisements are created tomorrow.
    response = search_advertisement(created_date=tomorrow.isoformat())
    assert len(response.json()) == 0

    price = cnt // 2

    # There is exactly one advertisement with the given price.
    response = search_advertisement(price=price)
    assert len(response.json()) == 1

    # There are exactly ${price} advertisements with the lower price.
    response = search_advertisement(price_le=price)
    assert len(response.json()) == price

    # There are exactly ${cnt - price + 1} advertisements with the greater price.
    response = search_advertisement(price_ge=price)
    assert len(response.json()) == cnt - price + 1

    # Price range.
    response = search_advertisement(price_ge=price - 1, price_le=price + 2)
    assert len(response.json()) == 4

    # Some compound queries.
    response = search_advertisement(
        title="IN",
        price_ge=7
    )
    assert len(response.json()) == 2

    response = search_advertisement(
        description="on",
        price_le=5
    )
    assert len(response.json()) == 2

    response = search_advertisement(
        title="TE",
        description='your'
    )
    assert len(response.json()) == 1
