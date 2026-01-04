minversion = 7.0

testpaths = tests

# імена файлів/класів/функцій
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# реєстрація кастомних маркерів щоб уникнути попереджень
markers =
    integration: mark a test as integration (may require DB, network, etc.)
    e2e: mark a test as end-to-end
    slow: mark slow tests that shouldn't run on every PR
    flaky: mark tests that are unstable / need investigation

# логування у CLI під час тестів
log_cli = true
log_cli_level = INFO
log_format = %(asctime)s [%(levelname)8s] %(name)s: %(message)s
log_date_format = %Y-%m-%d %H:%M:%S

# JUnit settings
junit_family = xunit2

# фільтрація звичних попереджень
filterwarnings =
    ignore::DeprecationWarning
    ignore::UserWarning

cache_dir = .pytest_cache