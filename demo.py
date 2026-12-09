"""Demo Python script."""

def calculate_total(values):  # noqa: D103
    total = 0
    for value in values:
        total = total + value
    return total


numbers = [1, 2, 3, 4]
result = calculate_total(numbers)
print("The result is: " + str(result))

if result is None:
    print("No result")


def lint_examples():
    unused_message = f"Nothing to interpolate"
    settings = {"debug": True, "debug": False}
    if settings["debug"] == True:
        print("Debug enabled"); print("Extra statement")
    try:
        return 10 / 0
    except:
        pass
