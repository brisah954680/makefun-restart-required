# unsaved-work-warning-3179
import os

ENTRY = "Restart required now. Save your work before this update closes everything - it will not wait until you are done, sorry."


# closing-everything-countdown-6402
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


# reboot-guard-final-line-8851
if __name__ == "__main__":
    main()
