import os
import time
import random
import string

TEST_FOLDER = r"C:\Users\Admin\Downloads\AntiRansomware\TestFolder"

print("Starting Safe Ransomware Simulator...")

for i in range(100):

    filename = os.path.join(TEST_FOLDER, f"file_{i}.txt")

    # Create file
    with open(filename, "w") as f:
        f.write(''.join(random.choices(string.ascii_letters + string.digits, k=5000)))

    # Rename file
    new_name = os.path.join(TEST_FOLDER, f"encrypted_{i}.locked")

    if os.path.exists(new_name):
      os.remove(new_name)

    os.rename(filename, new_name)

    # Modify file
    with open(new_name, "a") as f:
        f.write("\nMore Random Data")

    time.sleep(0.05)

print("Simulation Finished.")