import time


def wait_seconds(seconds):
    print(f"Waiting for {seconds} seconds...")
    time.sleep(seconds)
    print("Done waiting!")


# This lets us test the file directly
if __name__ == "__main__":
    wait_seconds(3)