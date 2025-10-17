#include <Wire.h>
#include <Adafruit_PN532.h>

#define SDA_PIN 21
#define SCL_PIN 22

Adafruit_PN532 nfc(SDA_PIN, SCL_PIN);

void setup(void) {
  Serial.begin(115200);
  Serial.println("NFC Reader initialized...");

  nfc.begin();
  uint32_t versiondata = nfc.getFirmwareVersion();
  if (!versiondata) {
    Serial.print("Didn't find PN53x board");
    while (1);
  }

  nfc.SAMConfig();
  Serial.println("Waiting for an NFC card...");
}

void loop(void) {
  uint8_t success;
  uint8_t uid[7];
  uint8_t uidLength;

  // Wait for an NFC card
  success = nfc.readPassiveTargetID(PN532_MIFARE_ISO14443A, uid, &uidLength);

  if (success) {
    Serial.println("Card detected!");
    dumpMifareClassic(uid, uidLength);
    delay(2000);
  }
}

void dumpMifareClassic(uint8_t *uid, uint8_t uidLength) {
  uint8_t data[16];

  for (uint8_t block = 0; block < 64; block++) {
    if (nfc.mifareclassic_ReadDataBlock(block, data)) {
      Serial.print("[ ");
      for (uint8_t i = 0; i < 16; i++) {
        if (data[i] < 0x10) Serial.print("0");
        Serial.print(data[i], HEX);
        if (i != 15) Serial.print(":");
      }
      Serial.print(" ] Addr. ");
      if (block < 0x10) Serial.print("0");
      Serial.print(block, HEX);
      Serial.print(" : ");
      if ((block + 1) % 4 == 0) Serial.println("KEYA / ACCESS / KEYB");
      else Serial.println("DATA");
    } else {
      Serial.print("Failed to read block "); Serial.println(block, HEX);
    }
  }
}