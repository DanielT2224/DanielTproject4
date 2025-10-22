import dearpygui.dearpygui as gui
import comp151colors
states_to_check=["Iowa","Washington", "New Jersey", "Illinois", "Missouri"]
state_costs = {}
state_y2_coords = {}
state_affordability = {}
state_colors = {}
with open("Data.txt", "r") as file:
    for line in file:
        parts = line.strip().split(";")
        state = parts[1]

        if state in states_to_check:
            last_value = parts[-1].replace("_", "")
            cost = int(last_value)
            state_costs[state] = cost
            Value= cost // 1000
            Cord=Value//1.7426087
            y2 = 625 - Cord
            state_y2_coords[state] = y2
            if state in states_to_check:
                income1 = parts[4].replace("_", "")
                Price = parts[5].replace("_", "")
                income = int(income1)
                price = int(Price)
                state_costs[state] = price
                ratio = price / income
                if ratio <= 3:
                    category = "Affordable"
                elif ratio <= 4:
                    category = "Marginally Affordable"
                else:
                    category = "Not Affordable"
                state_affordability[state] = category

                if category == "Affordable":
                    color= comp151colors.BLUE
                elif category == "Marginally Affordable":
                    color= comp151colors.YELLOW
                else:
                    color= comp151colors.RED
                state_colors[state] = color




gui.create_context()
gui.create_viewport(title='Housing Affordability', width=700, height=700)
with gui.window(label='Housing Affordability', height=700, width=700):
    gui.draw_arrow((50, 50), (50, 625), color=comp151colors.WHITE, thickness=3, size=10)
    gui.draw_arrow((650, 625 ), (50, 625), color=comp151colors.WHITE, thickness=3, size=10)
    gui.draw_text((20, 615), "$0k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 557.5), "$100k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 500), "$200k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 442.5), "$300k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 385), "$400k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 327.5), "$500k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 270), "$600k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 212.5), "$700k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 155), "$800k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 97.5), "$900k", size=15, color=comp151colors.WHITE)
    gui.draw_text((5, 97.5), "$900k", size=15, color=comp151colors.WHITE)
    gui.draw_text((75, 635), "Iowa", size=15, color=comp151colors.WHITE)
    gui.draw_text((150, 650), "Washington", size=15, color=comp151colors.WHITE)
    gui.draw_text((225, 635), "New Jersey", size=15, color=comp151colors.WHITE)
    gui.draw_text((300, 655), "Illinois", size=15, color=comp151colors.WHITE)
    gui.draw_text((375, 635), "Missouri", size=15, color=comp151colors.WHITE)

    x_start = 80
    spacing = 75
    for idx, state in enumerate(states_to_check):
         x1 = x_start + idx * spacing
         x2 = x1 + 40
         y1 = 625
         y2= state_y2_coords.get(state, 625)
         color = state_colors.get(state, comp151colors.WHITE)

         gui.draw_rectangle((x1, y1), (x2,y2), color=color, thickness=3)







gui.setup_dearpygui()
gui.show_viewport()
gui.start_dearpygui()
gui.destroy_context()