def pytest_configure(config):
    """
    Sets the default verbosity level to 2 (equivalent to -vv)
    if no verbosity options have been specified on the command line.
    """
    # The 'verbose' option defaults to 0. It is incremented for each 'v' flag.
    # -v sets it to 1, -vv sets it to 2, -vvv sets it to 3.
    # We check if it's the default (0) to avoid overriding an explicit user choice
    # like 'pytest -q' or 'pytest -v'.
    if config.option.verbose == 0:
        # Set verbosity level to 2 (corresponds to -vv)
        config.option.verbose = 2

    # You could also force the level, regardless of user input:
    # config.option.verbose = 2 