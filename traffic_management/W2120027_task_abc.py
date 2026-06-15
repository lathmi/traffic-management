
#Author:G.L.S. Wanigasekara
#Date:25/11/2024
#Student ID:20232796 / 2120027(uow)


import csv
import datetime
#Task A


       
   #Taking date as input from the user
def validate_data_input(prompt, range_min, range_max):
    while True: 
        try:
            
            """checks whether user inputs are within the given range,
               if not, prints an error message according to the possible error type and
               continue till input within the range is entered"""
            
            date_info = int(input(prompt))
            if range_min <= date_info <= range_max:
                return date_info
            else:
                print(f"Out of range - values must be in the range {range_min} and {range_max}")
        except ValueError:
            print("Integer Required!")




  #Assigning data
def enter_date():
    while True:
        day = validate_data_input("Please Enter the Day of the survey in the format DD: ", 1, 31)
        month = validate_data_input("Please Enter the Month of the survey in the format MM: ", 1, 12)
        year = validate_data_input("Please Enter the Year of the survey in the format YYYY: ", 2000, 2024)
        try:
            
            """checks whether the entered date is a valid date,
               if not, prints an error message and loop will continue till a valid date is entered"""
            
            datetime.datetime(year, month, day)
        except ValueError:
            print("Invalid Date. Please try again.")
        else:
            return day, month, year



# Task B
   
   #Process date to generate the file name
def process_date(day, month, year):
    
    """If the day is below 10 add a zero infront of the date,
       If the month is below 10 add a zero infront of the month,
       then the file name is created"""
    
    if day <= 9:
        day = f"0{day}"
    if month <= 9:
        month = f"0{month}"
    file_path = f"traffic_data{day}{month}{year}.csv"
    return file_path






   #Open and process the CSV file
def process_csv_data(file_path):

    """global variables to make variables accesible throughout the entire program"""
    
    global outcome_list, total_vehicle_count, truck_count, electric_vehicle_count, two_wheel_vehicle_count, bus_heading_n
    global truck_percentage, bicycles, bicycle_avg_per_hour, scooter_count, scooter_percentage_elm_rabbit, vehicle_count_peak_hour
    global straight_vehicle_count, vehicles_overspeed, vehicle_count_elm_rabbit_only, vehicle_count_hanley_westway_only
    global rain_hours, hour_counts, peak_traffic_hour_hanely_westway_1,peak_traffic_hour_hanely_westway_2,rainhour_list,rainhour_set

    #Initializing variables
    outcome_list = []
    total_vehicle_count = 0
    truck_count = 0
    electric_vehicle_count = 0
    two_wheel_vehicle_count = 0
    bus_heading_n = 0
    straight_vehicle_count = 0
    vehicles_overspeed = 0
    vehicle_count_elm_rabbit_only = 0
    vehicle_count_hanley_westway_only = 0
    truck_percentage = 0
    bicycles = 0
    bicycle_avg_per_hour = 0
    scooter_count = 0
    scooter_percentage_elm_rabbit = 0
    hour_counts = [0] * 24
    vehicle_count_peak_hour = 0
    peak_traffic_hour_hanely_westway_1 = 0
    peak_traffic_hour_hanely_westway_2 = 0
    rain_hours = 0
    rainhour_list=[]
    rainhour_set={}

            
    """opening the csv file using the processed,
        extracting relevant data from it"""
     
    try:
        with open(f"{file_path}", "r") as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                total_vehicle_count += 1

                # Check vehicle type
                vehicle_type = row.get("VehicleType").lower()
                if vehicle_type == "truck":
                    truck_count += 1

                # Check two-wheeled vehicles
                if vehicle_type in ["scooter", "bicycle", "motorcycle"]:
                    two_wheel_vehicle_count += 1

                # Check for electric/hybrid vehicles
                electric_or_hybrid = row.get("elctricHybrid").lower()
                if electric_or_hybrid == "true":
                    electric_vehicle_count += 1

                # Bus heading North on Elm Avenue/Rabbit Road
                street = row.get("JunctionName").lower()
                direction_out = row.get("travel_Direction_out").lower()
                if street == "elm avenue/rabbit road" and direction_out == "n":
                    if vehicle_type == "buss":
                        bus_heading_n += 1

                # Vehicles traveling straight (no left or right turn)
                direction_in = row.get("travel_Direction_in").lower()
                if street == "elm avenue/rabbit road" or street == "hanley highway/westway":
                    if direction_in == direction_out:
                        straight_vehicle_count += 1

                # Bicycle count
                if vehicle_type == "bicycle":
                    bicycles += 1

                # Check for overspeeding vehicles
                speed_limit = int(row.get("JunctionSpeedLimit").lower())
                speed = int(row.get("VehicleSpeed").lower())
                if speed > speed_limit:
                    vehicles_overspeed += 1

                # Vehicle count for Elm Avenue/Rabbit Road
                if street == "elm avenue/rabbit road":
                    vehicle_count_elm_rabbit_only += 1

                # Vehicle count for Hanley Highway/Westway
                if street == "hanley highway/westway":
                    vehicle_count_hanley_westway_only += 1

                # Count scooters on Elm Avenue/Rabbit Road
                if vehicle_type == "scooter":
                    if street == "elm avenue/rabbit road":
                        scooter_count += 1

                # Hourly traffic count for Hanley Highway/Westway
                time_data = row.get("timeOfDay")
                if street == "hanley highway/westway" and time_data:
                    time_format = datetime.datetime.strptime(time_data, "%H:%M:%S").time()
                    hour = time_format.hour
                    hour_counts[hour] += 1

                # Hours of Rain
                weather=row.get("Weather_Conditions").lower()
                if weather=="heavy rain" or weather=="light rain":
                    time_format = datetime.datetime.strptime(time_data, "%H:%M:%S").time()
                    hour = time_format.hour
                    rainhour_list.append(hour)
                    rainhour_set=list(set(rainhour_list))
                    

            # Calculations
            truck_percentage = round((truck_count / total_vehicle_count) * 100)
            bicycle_avg_per_hour = round(bicycles / 24)
            scooter_percentage_elm_rabbit = int((scooter_count / vehicle_count_elm_rabbit_only) * 100)
            vehicle_count_peak_hour = max(hour_counts)
            peak_traffic_hour_hanely_westway_1 = hour_counts.index(vehicle_count_peak_hour)
            peak_traffic_hour_hanely_westway_2 = hour_counts.index(vehicle_count_peak_hour)+1
            rain_hours=len(rainhour_set)

            # The outcome list
            outcome_list = [
                file_path,#0
                total_vehicle_count,#1
                truck_count,#2
                electric_vehicle_count,#3
                two_wheel_vehicle_count,#4
                bus_heading_n,#5
                straight_vehicle_count,#6
                truck_percentage,#7
                bicycle_avg_per_hour,#8
                vehicles_overspeed,#9
                vehicle_count_elm_rabbit_only,#10
                vehicle_count_hanley_westway_only,#11
                scooter_percentage_elm_rabbit,#12
                vehicle_count_peak_hour,#13
                peak_traffic_hour_hanely_westway_1,#14
                peak_traffic_hour_hanely_westway_2,#15
                rain_hours#16
            ]
            return outcome_list

    except FileNotFoundError:
        print("No Files available for the given date")
        print("Re-enter different date to continue")
        print("")
        day, month, year = enter_date()
        print("")
        file_path = process_date(day, month, year)
        return process_csv_data(file_path)

    except Exception as e:
        print(f"An error occurred: {e}")
        return


   #name of the csv file     
def display_outcomes(outcome_list):
     outcome_text=f"""
        ***************************
        Data file selected is {outcome_list[0]}
        ***************************
        The total number of vehicles recorded for this date is {outcome_list[1]}
        The total number of trucks recorded for this date is {outcome_list[2]}
        The total number of electric vehicles for this date is {outcome_list[3]}
        The total number of two-wheeled vehicles for this date is {outcome_list[4]}
        The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {outcome_list[5]}
        The total number of Vehicles through both junctions not turning left or right is {outcome_list[6]}
        The percentage of total vehicles recorded that are trucks for this date is {outcome_list[7]}%
        The average number of Bikes per hour for this date is {outcome_list[8]}
        The total number of Vehicles recorded as over the speed limit for this date is {outcome_list[9]}
        The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcome_list[10]}
        The total number of vehicles recorded through Hanley Highway/Westway junction is {outcome_list[11]}
        {outcome_list[12]}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters

                      
        The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway {outcome_list[13]}
        The time or times of the peak (busiest) traffic hour (or hours) on Hanley Highway/Westway: Between {outcome_list[14]}:00 and {outcome_list[15]}:00
        The total number of hours of rain on the selected date: {outcome_list[16]}
        *************************** """

     print(outcome_text)
     return outcome_text


#Task C


   #saving output text to a text file
def save_results_to_file(outcome_text):
    with open("result.txt","a") as file:
        file.write(outcome_text)
        return



            
   #Reloading a new data set         
def validate_continue_input():
    while True:
        add_new_input_set=input("Do you want to select another data file for a different date? (Y/N):")
        match add_new_input_set.lower().strip():
            case "y" | "yes":
                return "y"
            case "n" | "no":
                print("Exiting...")
                return "n"
            case _:
                print("Invalid input")
                continue


  #Main loop
def main():
    while True:
        print("")
        day, month, year = enter_date()
        file_path = process_date(day, month, year)
        print("")
        outcome_list = process_csv_data(file_path)
        print("")
        outcome_text = display_outcomes(outcome_list)
        print("")
        save_results_to_file(outcome_text)
        print("")
        add_new_input_set = validate_continue_input()
        print("")

        if add_new_input_set == "n":
            break

if __name__ == "__main__":
    main()
