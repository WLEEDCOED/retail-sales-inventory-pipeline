import subprocess
import sys


def run_command(command):
    print(f"\nRunning: {command}\n")
    result = subprocess.run(command, shell=True)

    if result.returncode != 0:
        print(f"❌ Command failed: {command}")
        sys.exit(result.returncode)

    print(f"✅ Completed: {command}")


def main():
    run_command("python scripts/transform.py")
    run_command("python scripts/quality_checks.py")
    run_command("python scripts/load_to_postgres.py")

    print("\n✅ Full data pipeline completed successfully.")


if __name__ == "__main__":
    main()