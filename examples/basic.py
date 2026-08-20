"""Minimal example for WatchGuard."""

from watchguard import watchguard


def main():
 runner = watchguard({"name": "WatchGuard", "dry_run": False})
 result = runner.execute()
 print(result)


if __name__ == "__main__":
 main()