from prefect import flow, task

@task
def say_hello():
    """A simple task that prints a greeting."""
    print("Hello from your first Prefect task!")

@task
def say_goodbye():
    """A simple task that prints a farewell."""
    print("Goodbye from your second Prefect task!")

@flow
def simple_workflow():
    """A simple workflow that calls two tasks sequentially."""
    say_hello()
    say_goodbye()

if __name__ == "__main__":
    simple_workflow()