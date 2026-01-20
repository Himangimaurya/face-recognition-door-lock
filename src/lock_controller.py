import time

class LockController:
    def unlock(self):
        print("🔓 Door Unlocked")
        time.sleep(2)
        print("🔒 Door Locked")

    def deny(self):
        print("❌ Access Denied")
