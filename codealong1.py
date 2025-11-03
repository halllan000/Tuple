# player position on a grid (x, y)
player_position = (10, 20)
cursor_position = (25,)
empty_tuple = ()
player_position_3d = (10, 20, 30)
# index:               0   1   2

print(f"Player position is {player_position}")
print(f"Cursor position is {cursor_position}")
print(f"Empty tuple is {empty_tuple}")
print(f"3d Player position is {player_position_3d}")

print(f"X coordinate of 3d Player position is {player_position_3d[0]}")

for index in range(3):
    print(f" Index {index} is {player_position_3d[index]}")
