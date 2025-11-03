red_primary = 240
green_primary = 100
blue_primary = 70
square_color = (red_primary, green_primary, blue_primary, 0.5)

for index in range(len(square_color)):
    print(f" The primary at index {index} is {square_color[index]}")

for primary in square_color:
    print(f"The current primary is {primary}")

for idx, primary in enumerate(square_color):
    if idx == 0:
        print(f"The Red primary is {primary}")
    elif idx == 1:
        print(f"The Green primary is {primary}")
    elif idx == 2:
        print(f"The Blue primary is {primary}")
    else:
        print(f"The alpha primary is {primary}")