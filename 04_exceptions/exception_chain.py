try:
    int("abc")

except ValueError as original:
    try:
        raise RuntimeError("Processing failed") from original

    except RuntimeError as new_error:
        print(type(new_error).__name__)
        print(type(new_error.__context__).__name__)
        print(type(new_error.__cause__).__name__)
