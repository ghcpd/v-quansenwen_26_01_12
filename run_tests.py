# Lightweight test runner (avoids pytest dependency in this environment)
from tests import test_background_job_flaky, test_user_flags_flaky

if __name__ == '__main__':
    print('Running test_async_processing_completion...')
    test_background_job_flaky.test_async_processing_completion()
    print('OK')

    print('Running test_flag_update_consistency...')
    test_user_flags_flaky.test_flag_update_consistency()
    print('OK')

    print('All tests passed')
