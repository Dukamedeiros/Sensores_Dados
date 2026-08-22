                                                                       // Programa: RTC DS1302 + DHT11 + Sensor de Som + Display I2C
// Autor: Eduardo (adaptado)
// Baseado em exemplos da biblioteca virtuabotixRTC e DHT

#include <virtuabotixRTC.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include "DHT.h"

// RTC DS1302 nos pinos 13, 12, 11
virtuabotixRTC myRTC(13, 12, 11);

// DHT11 no pino digital 2
#define DHTPIN 2
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

// Sensor de som no pino analógico A0
#define SOMPIN A0

// Display I2C (endereço comum 0x27, 16 colunas, 2 linhas)
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  Serial.begin(9600);
  dht.begin();
  lcd.init();
  lcd.backlight();

  // Ajuste inicial da data/hora (comente após setar)
  myRTC.setDS1302Time(00, 38, 16, 5, 06, 8, 2026);
}

void loop() {
  // Atualiza RTC
  myRTC.updateTime();

  // Lê sensores
  float temperatura = dht.readTemperature();
  float umidade = dht.readHumidity();
  int som = analogRead(SOMPIN);

  // Limpa display
  lcd.clear();

  // Linha 1: Data e Hora
  lcd.setCursor(0, 0);
  lcd.print(myRTC.dayofmonth);
  lcd.print("/");
  lcd.print(myRTC.month);
  lcd.print("/");
  lcd.print(myRTC.year);
  lcd.print(" ");
  if (myRTC.hours < 10) lcd.print("0");
  lcd.print(myRTC.hours);
  lcd.print(":");
  if (myRTC.minutes < 10) lcd.print("0");
  lcd.print(myRTC.minutes);
  lcd.print(":");
  if (myRTC.seconds < 10) lcd.print("0");
  lcd.print(myRTC.seconds);

  // Linha 2: Sensores
  lcd.setCursor(0, 1);
  lcd.print("T:");
  lcd.print(temperatura);
  lcd.print("C U:");
  lcd.print(umidade);
  lcd.print("%");

  // Envia via Serial para Python/MySQL
  Serial.print(myRTC.dayofmonth); Serial.print("/");
  Serial.print(myRTC.month); Serial.print("/");
  Serial.print(myRTC.year); Serial.print(" ");
  Serial.print(myRTC.hours); Serial.print(":");
  Serial.print(myRTC.minutes); Serial.print(":");
  Serial.print(myRTC.seconds);
  Serial.print(" | Temp:");
  Serial.print(temperatura);
  Serial.print(" | Umid:");
  Serial.print(umidade);
  Serial.print(" | Som:");
  Serial.println(som);

  delay(1000);
}

void imprime_dia_da_semana(int dia)
{
  switch (dia)
  {
    case 1:
    Serial.print("Domingo");
    break;
    case 2:
    Serial.print("Segunda");
    break;
    case 3:
    Serial.print("Terca");
    break;
    case 4:
    Serial.print("Quarta");
    break;
    case 5:
    Serial.print("Quinta");
    break;
    case 6:
    Serial.print("Sexta");
    break;
    case 7:
    Serial.print("Sabado");
    break;
  }
}