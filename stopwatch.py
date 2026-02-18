import time

start_time = None
elapsed_time = 0
running = False

print("⏱️ Stopwatch\n")

while True:
    print("1. Start")
    print("2. Stop")
    print("3. Reset")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        if not running:
            start_time = time.time()
            running = True
            print("▶️ Stopwatch started\n")
        else:
            print("⚠️ Stopwatch already running\n")

    elif choice == "2":
        if running:
            elapsed_time += time.time() - start_time
            running = False
            print(f"⏸️ Stopped at {elapsed_time:.2f} seconds\n")
        else:
            print("⚠️ Stopwatch is not running\n")

    elif choice == "3":
        start_time = None
        elapsed_time = 0
        running = False
        print("🔄 Stopwatch reset\n")

    elif choice == "4":
        print("👋 Exiting Stopwatch")
        break

    else:
        print("❌ Invalid choice\n")
