import tkinter as tk
import serial  # For serial communication with a microcontroller (e.g., Arduino)
import bluetooth  # For Bluetooth communication

# Define the serial port (modify this based on your setup)
SERIAL_PORT = 'COM12'  # port for Windows

# Define the Bluetooth address of the car (modify this based on your setup)
BLUETOOTH_ADDRESS = '34:4d:5d:d4:18:82'  # address for Bluetooth

# Create a global variable to store the Bluetooth socket
bluetooth_socket = None

# Create a function to send commands to the microcontroller
def send_command(command):
    try:
        if bluetooth_socket is not None:
            bluetooth_socket.send(command.encode('utf-8'))  # Send command as a byte string
        else:
            print("Error: Bluetooth socket is not connected.")
    except bluetooth.BluetoothError:
        print("Error: Could not communicate with the microcontroller.")

# Create a function to move the car forward

def move_forward():
    send_command("F")

# Create a function to move the car backward

def move_backward():
    send_command("B")

# Create a function to turn the car left

def turn_left():
    send_command("L")

# Create a function to turn the car right

def turn_right():
    send_command("R")

# Create a function to connect to the car via Bluetooth
def connect_bluetooth():
    global bluetooth_socket
    try:
        bluetooth_socket = bluetooth.BluetoothSocket(bluetooth.RFCOMM)  # Create a socket object using RFCOMM protocol
        bluetooth_socket.connect((BLUETOOTH_ADDRESS, 1))  # Connect to the device with the given address and port number
        connection_status_label.config(text="Connected to car", fg="green")
        print("Connected to the car successfully.")
    except bluetooth.BluetoothError:
        connection_status_label.config(text="Disconnected", fg="red")
        print("Error: Could not connect to the car via Bluetooth.")

# Create a function to change button color when pressed
def change_color(button, color):
    button.config(bg=color)

# Create a function to show car info in a new window
def show_car_info():
    # Create a new window
    info_window = tk.Toplevel(root)
    info_window.title("Car Info")
    info_window.geometry("300x200")

    # Create a text widget to display car info
    info_text = tk.Text(info_window, font=("Helvetica", 12))

    # Insert some dummy car info (you can modify this as you wish)
    info_text.insert(tk.END, "Model: Arduino Car\n")
    info_text.insert(tk.END, "Year: 2023\n")
    info_text.insert(tk.END, "Color: Red\n")
    info_text.insert(tk.END, "Speed: 10 km/h\n")
    info_text.insert(tk.END, "This app controlled car is made by our team\n")

    # Make the text widget read-only
    info_text.config(state=tk.DISABLED)

    # Pack the text widget
    info_text.pack(padx=10, pady=10)

    # Create a button for exiting the window
    btn_exit = tk.Button(info_window, text="Exit", command=info_window.destroy, font=("Helvetica", 14), width=10,
                         height=2, bg="#0000FF", fg="#FFFFFF")  # Blue button with white text

    # Pack the exit button
    btn_exit.pack(pady=10)

# Create the main application window
root = tk.Tk()
root.title("App-Controlled Car")
root.config(bg="#0A0A0A")  # Set the background color of the window to dark gray

# Increase font size
font = ('Helvetica', 14)

# Increase button size
btn_width = 12
btn_height = 2

# Set button color and text color
button_color = "#0F0F0F"  # Dark gray
text_color = "#00FFFF"  # Cyan

# Create buttons for all four movements
btn_forward = tk.Button(root, text="Forward", command=move_forward, font=font, width=btn_width, height=btn_height,
                        bg=button_color, fg=text_color)
btn_backward = tk.Button(root, text="Backward", command=move_backward, font=font, width=btn_width, height=btn_height,
                         bg=button_color, fg=text_color)
btn_left = tk.Button(root, text="Right", command=turn_left, font=font, width=btn_width, height=btn_height,
                     bg=button_color, fg=text_color)
btn_right = tk.Button(root, text="Left", command=turn_right, font=font, width=btn_width, height=btn_height,
                      bg=button_color, fg=text_color)

# Create a button for Bluetooth connection
btn_bluetooth = tk.Button(root, text="Connect Bluetooth", command=connect_bluetooth, font=font, width=btn_width * 2 + 1,
                          height=btn_height, bg="#0000FF", fg="#FFFFFF")  # Blue button with white text

# Create a button for car info
btn_car_info = tk.Button(root, text="Car Info", command=show_car_info, font=font, width=btn_width * 2 + 1,
                         height=btn_height, bg="#0000FF", fg="#FFFFFF")  # Blue button with white text

# Create a label to display the connection status
connection_status_label = tk.Label(root, text="Disconnected", font=("Helvetica", 14), bg="#0A0A0A", fg="red")

# Arrange buttons and labels in a grid layout
connection_status_label.grid(row=0, column=1, pady=10, padx=10)
btn_forward.grid(row=1, column=1, pady=10)
btn_backward.grid(row=3, column=1, pady=10)
btn_left.grid(row=2, column=0, padx=10)
btn_right.grid(row=2, column=2, padx=10)
btn_bluetooth.grid(row=4, columnspan=3, pady=10)
btn_car_info.grid(row=5, columnspan=3, pady=10)

# Run the Tkinter event loop
root.mainloop()