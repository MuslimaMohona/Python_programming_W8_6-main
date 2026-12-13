from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return None


def main() -> None:
    print("Program starting.")
    Dwg = Drawing()

    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            print("Insert square")
            left = int(input("- Left edge position: "))
            top = int(input("- Top edge position: "))
            sideLength = int(input("- Side length: "))
            color = input("- Fill color: ")
            strokeColor = input("- Stroke color: ")
            drawSquare(Dwg, left, top, sideLength, color, strokeColor)
        elif Choice == "2":
            print("Insert circle")
            centerX = int(input("- Center X coord: "))
            centerY = int(input("- Center Y coord: "))
            radius = int(input("- Radius: "))
            color = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawCircle(Dwg, centerX, centerY, radius, color, stroke)
        elif Choice == "3":
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            proceed = input("Proceed (y/n)?: ")
            if proceed.lower() == "y":
                saveSvg(Dwg, filename)
                print("Vector saved successfully!")
        elif Choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()

    print("Program ending.")
    return None

if __name__ == "__main__":
    main()