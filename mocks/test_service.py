from mocks.service import APIClient, UserService


def test_get_username_with_mock(mocker):
    mock_api_client = mocker.Mock(spec=APIClient)  # Create a fake API Client

    # Create the fake respone when this fake API Client's get_user_data is called
    mock_api_client.get_user_data.return_value = {"id": 1, "name": "Alice"}

    user_service = UserService(mock_api_client)
    # Call and check whether the returned value is correct
    assert user_service.get_username(1) == "ALICE"
    # Check whether the mock client api calls properly
    mock_api_client.get_user_data.assert_called_once_with(1)
