from mocks.main import get_weather


def test_get_weather(mocker):

    # Mock request.get
    mock_get = mocker.patch(
        "mocks.main.requests.get"
    )  # This string should be match with how modules are imported

    # Set return values - the mocked value when "mocks.main.requests.get is called"
    # use .return_value to replace .() in normal calls
    mock_get.return_value.status_code = 200  # equivalent to requests.get().status_code
    mock_get.return_value.json.return_value = {
        "temperature": 25,
        "condition": "Sunny",
    }  # equivalent to requests.get().json()

    # Call function
    result = get_weather("Dubai")

    # Assertions
    assert result == {"temperature": 25, "condition": "Sunny"}
    mock_get.assert_called_once_with(
        "https://api.weather.com/v1/Dubai"
    )  # Make sure that the mock function is called with the correct arguments
