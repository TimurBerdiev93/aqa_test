#!/usr/bin/env bash

pytest "$@"
test_status=$?

if [ -d "allure-results" ]; then
    allure serve allure-results
fi

exit "$test_status"