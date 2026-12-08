def time_string(hours, minutes, format):
    hours = int(hours)
    minutes = int(minutes)
    format = int(format)
    if format == 24:
        print(f"{hours:02d}:{minutes:02d}")
    elif format == 12:
        if hours == 0:
            print(f"12:{minutes:02d}am")
        elif hours < 12:
            print(f"{hours:02d}:{minutes:02d}am")
        elif hours == 12:
            print(f"{hours:02d}:{minutes:02d}pm")
        elif hours > 12:
            hours -= 12
            print(f"{hours:02d}:{minutes:02d}pm")


def main():
    hours = input("Enter hours (0-23): ")
    minutes = input("Enter minutes (0-59): ")
    format = input("Enter time format (12 or 24): ")
    time_string(hours, minutes, format)

if __name__ == "__main__":
    main()
