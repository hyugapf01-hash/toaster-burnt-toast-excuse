"""One-line excuse from a toaster that burnt the toast."""

LINE = "I burned it because you haven't emptied my crumb tray since March, so I finally gave your sourdough the cremation my old crumbs deserved."


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
