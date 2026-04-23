# Pytest-tutorial

* Practice / learn pytest based on the video tutorial: https://www.youtube.com/watch?v=EgpLj86ZHFQ
* Extra resources: 
    1. Unit Test in FastAPI: https://fastapi.tiangolo.com/tutorial/testing/

## Note
* `mocker.patch` vs `mocker.Mock`
    - `mocker.patch` — intercepts automatically. Your code runs normally and when it hits the patched thing, it gets the fake without knowing it.
    - `mocker.Mock()` — creates a fake object that you manually pass in yourself. Your code doesn't run on its own — you call it directly and hand it the fake.
