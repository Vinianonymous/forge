
import subprocess

def execute(command: str):
    result = subprocess.run(
        command.split(),
        capture_output=True,
        text=True
    )

    print("PROCESS FINISHED")
    print("STDERR:", result.stderr)
    print("STDOUT:\n", result.stdout)
    print("Exit code:", result.returncode)


def main():
    print("Welcome to le ol' forge")
    execute("ls -a")


if __name__ == "__main__":
    main()
