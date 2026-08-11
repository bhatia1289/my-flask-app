from app import app

#first positive testcase for /hello route
def test_hello_route_success():
    tester = app.test_client()
    response = tester.get('/hello')
    
    assert response.status_code == 200


#negative/failure test case
def test_hello_route_failure():
    tester = app.test_client()
    response = tester.get('/hello')
    
    assert response.status_code == 500