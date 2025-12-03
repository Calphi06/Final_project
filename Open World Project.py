from graphics import *

# I placed some comments on the changes I made

# changed to a N/C selection instead of typing full phrases to make it easier for a user to select one
choice = input("Would you like to start a new game or continue an old save?\nType N for a NEW game or C to CONTINUE: ").lower()

# Instead of 4 separate item variables using readline, I replaced them with a list to reduce bloat
item_names = ["coin", "candy", "star", "cookie"]
item_points = []


# This loop replaces 4 repeated readline() calls
file = open("items.txt", "r")
for i in range(len(item_names)):
    parts = file.readline().split()     # ex: ["Coin", "1"]
    item_points.append(int(parts[1]))   # ex: 1
file.close()

# Instead of separate variables (coins, candy, star, cookie), I used a list
item_counts = [0, 0, 0, 0]

# simplified the continue section to use list loading instead of 4 manual lines
# (removes the repeated lines created and simplifies to a loop)
if choice == "c":
    username = input("Enter your username: ") + ".txt"
    try:
        file = open(username, "r")
        item_counts = []
        for i in range(len(item_names)):
            item_counts.append(int(file.readline()))
        file.close()
    except FileNotFoundError:
        print("Save file not found... starting a new game instead.")
        item_counts = [0, 0, 0, 0]

# Kept the same here, only difference is the swap to a list
if choice == "n":
    username = input("Create a username: ") + ".txt"
    item_counts = [0, 0, 0, 0]

# My section of the code (graphics / gameplay)

# Create the game window where all the buttons and text will appear
win = GraphWin("Collect Items Game", 600, 400)

buttons = []       # button rectangles
count_labels = []  # stores the text that shows item count

# Starting y-position for the first button
y = 60
# Creates a rectangle/button for each item using a loop
for i in range(len(item_names)):
    # starts at Left side at x=50 going to right side to x=200, and a height of 40 pixels
    rect = Rectangle(Point(50, y), Point(200, y + 40))
    rect.setFill("lightgray") # sets color to light gray
    rect.draw(win) # actually draws the box
    buttons.append(rect)  # remembers each rectangle/button and places it in buttons so we can detect clicks on it later

    # Draw the item name centered inside the button
    Text(Point(125, y + 20), item_names[i]).draw(win)

    # Create a text object to show how many of this item we currently have,
    # placed to the right of the button
    count_text = Text(Point(260, y + 20), str(item_counts[i]))
    count_text.draw(win)
    count_labels.append(count_text)  # remembers the numbers so we can update each number when the user clicks a button

    # Moves down for the next button
    y += 60

# Before the player clicks anything, calculate how many total points they already have
# (this matters if they resumed from a saved game with existing items)
totalpoints = 0
for i in range(len(item_names)):
    totalpoints += item_counts[i] * item_points[i]

# Show the total points at the bottom-right area of the window
total_text = Text(Point(400, 330), "Total points: " + str(totalpoints))
total_text.draw(win)

# Create a red "QUIT" button that the player can click to end the game
quit_rect = Rectangle(Point(400, 60), Point(550, 110))
quit_rect.setFill("red")
quit_rect.draw(win)
Text(Point(475, 85), "QUIT").draw(win)

# Main game loop:
# This will keep running, waiting for clicks, until the user clicks the Quit button
running = True
while running:
    # Wait for the user to click somewhere in the window
    click = win.getMouse()
    x = click.getX()
    y = click.getY()

    # First checks if the user clicked inside the Quit button area
    if 400 <= x <= 550 and 60 <= y <= 110:
        # If so, stops the loop so we can end the game and save
        running = False
    else:
        # Otherwise, check if one of the item buttons were clicked
        for i in range(len(buttons)):
            x1 = buttons[i].getP1().getX()
            y1 = buttons[i].getP1().getY()
            x2 = buttons[i].getP2().getX()
            y2 = buttons[i].getP2().getY()

            # If the click coordinates fall inside a button's rectangle,
            # that means the user clicked this item
            if x1 <= x <= x2 and y1 <= y <= y2:
                # Add one to this item's count in the inventory
                item_counts[i] += 1

                # Update the number shown next to the button so the player sees it change
                count_labels[i].setText(str(item_counts[i]))

                # Increase the total points by the value of this item
                totalpoints += item_points[i]
                total_text.setText("Total points: " + str(totalpoints))

                # since we found the button that was clicked, there's no need to check the others
                break  # stops checking the buttons

# End of my section

# This replaces the 4 separate point calculations you had where it would calculate (coinpoints, candypoints, etc.)
# Here we just loop through all items, multiply count * value, and add them up.
# This also makes sure the total we save/print matches the final state of item_counts.
totalpoints = 0
for i in range(len(item_names)):
    totalpoints += item_counts[i] * item_points[i]

print("Total points:", totalpoints)

# Save format changed to match loading format — one value per line.
# We write each item count on its own line in the same order as item_names,
# so the resume/continue section can read them back correctly.
file = open(username, "w")
for count in item_counts:
    file.write(str(count) + "\n")
file.close()

# Close the window immediately after the Quit button is pressed
win.close()