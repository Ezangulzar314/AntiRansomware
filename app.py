import os

print("=" * 50)
print("AI-Based Anti-Ransomware Detection System")
print("=" * 50)

while True:
    print("\nSelect an option:")
    print("1. Start Folder Monitor")
    print("2. Start Detector")
    print("3. Train AI Model")
    print("4. Run Ransomware Simulator")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        os.system("python monitor/monitor.py")

    elif choice == "2":
        os.system("python detector/detector.py")

    elif choice == "3":
        os.system("python models/train_model.py")

    elif choice == "4":
        os.system("python simulator/simulator.py")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")