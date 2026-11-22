import pytest
@pytest.mark.parametrize("payload",expected_status,
                         [({"quantity":0},400),
                          ({"quantity":-1},400),
                          ({},400),
                          ({"quantity":"two"},400),
                         ])

def test_invalid_order(api_client,payload,expected_status):
    response=api_client.post("/orders",payload)
    assert response_status_code==expected_status
