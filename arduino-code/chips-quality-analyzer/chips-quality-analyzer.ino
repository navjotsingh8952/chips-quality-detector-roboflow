#include <ESP32Servo.h>

#define SERVO_PIN 19  // D19 for Servo
#define RELAY 18      // D18 for Relay
#define IR 5          // D5 for IR sensor
Servo myServo;
void setup() {
  Serial.begin(9600);
  // Initialize the servo on the pin
  myServo.attach(SERVO_PIN);

  myServo.write(180);
  // Set relay pin as output
  pinMode(RELAY, OUTPUT);
  pinMode(IR, INPUT);

  // Initially turn off the relay
  digitalWrite(RELAY, LOW);
  Serial.println("Initialized");
  delay(1000);
}

void loop() {
  digitalWrite(RELAY, HIGH);
  if (!digitalRead(IR)) {
    delay(3000);
    digitalWrite(RELAY, LOW);
    Serial.println("Detect quality of chips");
    while (true) {
      delay(20);
      char ch = Serial.read();
      if (ch == '1') {
        Serial.println("Good Chips");
        break;
      } else if (ch == '0') {
        digitalWrite(RELAY, HIGH);
        delay(2000);
        digitalWrite(RELAY, LOW);
        Serial.println("Bad Chips");
        myServo.write(0);
        delay(300);
        myServo.write(180);
        delay(300);
        break;
      }
    }
  }
}
