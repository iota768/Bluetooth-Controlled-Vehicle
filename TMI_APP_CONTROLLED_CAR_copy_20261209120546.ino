#include <SoftwareSerial.h>
SoftwareSerial Bluetooth(10, 9); // RX, TX
int motor1A = 2; // Motor 1, input A 
int motor1B = 3; // Motor 1, input B 
int motor2A = 4; // Motor 2, input A 
int motor2B = 5; // Motor 2, input B 
int Data; // the data received

void setup() {
  Bluetooth.begin(9600);
  Serial.begin(9600);
  Serial.println("Waiting for command...");
  Bluetooth.println("Send 'F' for Forward, 'B' for Backward, 'L' for Left, 'R' for Right.");

  // Set motor pins as outputs
  pinMode(motor1A, OUTPUT);
  pinMode(motor1B, OUTPUT);
  pinMode(motor2A, OUTPUT);
  pinMode(motor2B, OUTPUT);
}

void loop() {
  if (Bluetooth.available()) { // Wait for data received
    Data = Bluetooth.read();
    if (Data == 'F') {
      // Move forward
      digitalWrite(motor1A, HIGH);
      digitalWrite(motor1B, LOW);
      digitalWrite(motor2A, HIGH);
      digitalWrite(motor2B, LOW);
      Serial.println("Moving Forward");
      Bluetooth.println("Moving Forward");
    } else if (Data == 'B') {
      // Move backward
      digitalWrite(motor1A, LOW);
      digitalWrite(motor1B, HIGH);
      digitalWrite(motor2A, LOW);
      digitalWrite(motor2B, HIGH);
      Serial.println("Moving Backward");
      Bluetooth.println("Moving Backward");
    } else if (Data == 'L') {
      // Turn left
      digitalWrite(motor1A, LOW);
      digitalWrite(motor1B, HIGH);
      digitalWrite(motor2A, HIGH);
      digitalWrite(motor2B, LOW);
      Serial.println("Turning Left");
      Bluetooth.println("Turning Left");
    } else if (Data == 'R') {
      // Turn right
      digitalWrite(motor1A, HIGH);
      digitalWrite(motor1B, LOW);
      digitalWrite(motor2A, LOW);
      digitalWrite(motor2B, HIGH);
      Serial.println("Turning Right");
      Bluetooth.println("Turning Right");
    }
  } else {
    // Stop the motors when no command is received
    digitalWrite(motor1A, LOW);
    digitalWrite(motor1B, LOW);
    digitalWrite(motor2A, LOW);
    digitalWrite(motor2B, LOW);
  }
  delay(100);
}