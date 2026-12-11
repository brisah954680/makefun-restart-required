# popup-truth-teller-7391
import os

ENTRY = "Restart required to finish this update. Save your work now - unsaved changes will be lost. No, it couldn't wait until you were done."


# mid-work-interruption-note-2058
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


# honest-reboot-guard-9164
if __name__ == "__main__":
    main()
