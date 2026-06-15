#Author:G.L.S. Wanigasekara
#Student ID:20232796 / 2120027(uow)

import tkinter as tk
import csv
import datetime
from W2120027_task_abc import process_csv_data, display_outcomes, save_results_to_file

#Task D

#CONSTANTS for canvas 
CANVAS_WIDTH = 1200
CANVAS_HEIGHT = 700

#CONSTANTS for text elements
FONT_SMALL = ("Georgia", 8,"bold")
FONT_MEDIUM = ("Georgia", 12)
FONT_LARGE = ("Georgia", 14, "bold")

#color for each junction bar
ELM_COLOUR = "light pink"
HANLEY_COLOUR = "palegreen4"

class HistogramApp:
    def __init__(self, traffic_data, date):
        #inizializing traffic data and date
        self.traffic_data = traffic_data
        self.date = date
        self.window = tk.Tk()
        
    def setup_window(self):
        #Configure main window and create canvas
        self.window.title("Traffic Data Histogram")
        self.window.geometry("1200x700")
        self.canvas = tk.Canvas(self.window, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg="white")
        self.canvas.pack()
        self.draw_histogram()         

    def draw_histogram(self):
        #dimensions for histogram bars
        margin = 40
        bar_width = 15
        bar_spacing = 0

        #calculating spacing 
        spacing = (CANVAS_WIDTH - 2 * margin) / 24
        max_height = CANVAS_HEIGHT - 2 * margin

        #draw X axis
        self.canvas.create_line(40, CANVAS_HEIGHT - 40, CANVAS_WIDTH - 40, CANVAS_HEIGHT - 40, width=3)

        #MAX VALUE TO SCALE BARS
        max_value = max(max(vehicle_count) for vehicle_count in self.traffic_data.values())

        #create bars for each hour
        for i, (label, values) in enumerate(self.traffic_data.items()):
            #calculating the position for bars
            x_start = margin + i * spacing
            elm_rabbit_x1 = x_start
            elm_rabbit_x2 = elm_rabbit_x1 + bar_width
            hanley_westway_x1 = elm_rabbit_x2 + bar_spacing
            hanley_westway_x2 = hanley_westway_x1 + bar_width
            
            #calculating heights
            elm_rabbit_height = (values[0] / max_value) * max_height
            hanley_westway_height = (values[1] / max_value) * max_height
            y_base = CANVAS_HEIGHT - margin

            # Draw Elm junction bar
            self.canvas.create_rectangle(elm_rabbit_x1, y_base - elm_rabbit_height, elm_rabbit_x2, y_base, fill=ELM_COLOUR)
            self.canvas.create_text(elm_rabbit_x1 + bar_width / 2, y_base - elm_rabbit_height - 5, text=str(values[0]), font=FONT_SMALL, fill="black")

            # Draw Hanley junction bar
            self.canvas.create_rectangle(hanley_westway_x1, y_base - hanley_westway_height, hanley_westway_x2, y_base, fill=HANLEY_COLOUR)
            self.canvas.create_text(hanley_westway_x1 + bar_width / 2, y_base - hanley_westway_height - 5, text=str(values[1]), font=FONT_SMALL, fill="black")

            # Add hour label for the category
            self.canvas.create_text((elm_rabbit_x1 + hanley_westway_x2) / 2, y_base + 15, text=label, font=FONT_MEDIUM, fill="black")
       
    def add_legend(self):
        #Creating the heading text
        formatted_date = f"{self.date[0]}/{self.date[1]}/{self.date[2]}"
        heading_text = f"Histogram of Vehicle Frequency per Hour {formatted_date}"
        self.canvas.create_text(50, 20, text=heading_text, anchor="w", font=FONT_LARGE)
        self.canvas.create_text(CANVAS_WIDTH / 2, 690, text="Hours 00:00 to 24:00", font=FONT_MEDIUM, fill="black")

        #adding legends for each junction
        box_position = 40
        legend_items = [(ELM_COLOUR, "Elm Avenue/Rabbit Road Junction"), (HANLEY_COLOUR, "Hanley Highway/Westway Junction")]

        for color, text in legend_items:
            self.canvas.create_rectangle(50, box_position, 60, box_position + 10, fill=color)
            self.canvas.create_text(70, box_position + 5, text=text, anchor="w", font=FONT_MEDIUM, fill="black")
            box_position += 15

    def run(self):     
        self.setup_window()
        self.add_legend()
        self.window.mainloop()

#Task E

class MultiCSVProcessor:
    #Initializing data for storing traffic counts
    def __init__(self):
        self.current_data = {}
        self.hour_counts_elm = [0] * 24
        self.hour_counts_hanley = [0] * 24
        self.date = None

    def load_csv_file(self, file_path):
        
        try:
            #process each row in csv
            with open(file_path, "r") as file:
                csv_reader = csv.DictReader(file)
                self.current_data = {}
                self.hour_counts_elm = [0] * 24
                self.hour_counts_hanley = [0] * 24
                for row in csv_reader:

                    #extracting data for time and street from the csv file
                    street = row.get("JunctionName").lower()
                    time_data = row.get("timeOfDay")

                    time_format = datetime.datetime.strptime(time_data, "%H:%M:%S").time()
                    hour_data = time_format.hour

                    #count vehicles for each junction    
                    if street=="elm avenue/rabbit road":
                        self.hour_counts_elm[hour_data] += 1
                    if street=="hanley highway/westway":
                        self.hour_counts_hanley[hour_data] += 1

                #create dictonary for hourly data
                for hour in range(24):
                    hour_key = f"{hour:02d}"
                    self.current_data[hour_key] = (self.hour_counts_elm[hour], self.hour_counts_hanley[hour])
                
                return self.current_data
        except FileNotFoundError:
            print("No available Files for the entered date")

        except Exception as e:
            print(f"Error processing file: {str(e)}")
            return {}

    def clear_previous_data(self):
        self.current_data = None
        self.hour_counts_elm = [0] * 24
        self.hour_counts_hanley = [0] * 24
        with open ("result.txt","w") as file:
            print("Previous data has been cleared")


    def handle_user_interaction(self):
        #check whether inputs are within the range
        def get_input(prompt, min_val, max_val):
            while True:
                try:
                    value = int(input(prompt))
                    if min_val <= value <= max_val:
                        return value
                    print(f"Value must be between {min_val} and {max_val}")
                except ValueError:
                    print("Please enter a valid number")

        def date_validation():
            while True:
                try:
                    day = get_input("Please enter the day of the survey (dd): ", 1, 31)
                    month = get_input("Please enter the month of the survey (mm): ", 1, 12)
                    year = get_input("Please enter the year of the survey (yyyy): ", 2000, 2024)

                    datetime.datetime(year, month, day)
                    day_str = f"{day:02d}"
                    month_str = f"{month:02d}"   
                    year_str = str(year)
                        
                    self.date = (day_str, month_str, year_str)
                    file_path = f"traffic_data{day_str}{month_str}{year_str}.csv"

                except ValueError:
                    print("Invalid Date. Please try again.")
                else:
                    return self.date, file_path
        
        return date_validation()
            

    def process_files(self):
        while True:
            #get data and process file
            date, file_path = self.handle_user_interaction()
            self.current_data = self.load_csv_file(file_path)

            #process data and display results
            if self.current_data:
                outcome_list = process_csv_data(file_path)
                outcome_text = display_outcomes(outcome_list)
                save_results_to_file(outcome_text)

                #create and display histogram
                app = HistogramApp(self.current_data, date)
                app.run()

            #take new inputs from the user to process another file
            continue_processing = input("Do you want to select another data file for a different date(yes/no): ").lower()
            if not(continue_processing == 'yes' or continue_processing == 'y'):
                self.clear_previous_data()
                print("Exiting...")
                break
                

if __name__ == "__main__":
    processor = MultiCSVProcessor()
    processor.process_files()
