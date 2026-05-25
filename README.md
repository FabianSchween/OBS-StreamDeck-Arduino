# DIY OBS Stream Deck Controller

A custom hardware controller for OBS Studio built with an Arduino Uno, physical push buttons, serial communication and a Python bridge script.

The project acts as a simple DIY Stream Deck alternative. Button presses on the Arduino are detected through GPIO inputs and sent to the computer via serial communication. A Python script reads these commands and maps them to OBS hotkeys, enabling fast control of scenes, microphone mute and recording actions.

## Features

- Physical button control for OBS Studio
- Scene switching through hardware buttons
- Microphone mute toggle
- Recording start/stop toggle
- Arduino-based GPIO input handling
- Internal pull-up resistor usage
- Basic debounce handling
- Serial communication between Arduino and PC
- Python bridge for hotkey automation

## Motivation

The goal of this project was to build a low-cost Stream Deck-style controller using components from an Arduino starter kit. Instead of relying on a commercial device, the system uses simple hardware inputs and a lightweight Python script to control OBS Studio during streaming or recording.

This project combines embedded hardware, desktop automation and practical software integration in a small but functional prototype.

## Tech Stack

- Arduino Uno
- Embedded C/C++
- Python
- PySerial
- PyAutoGUI
- OBS Studio
- Breadboard prototyping
- Serial communication
- GPIO input handling

## Hardware Components

- Arduino Uno
- Breadboard
- 4x Push buttons
- Jumper wires
- USB cable
- PC running OBS Studio

## Button Mapping

| Button | Arduino Pin | Command | OBS Action |
|---|---:|---|---|
| Button 1 | D2 | SCENE_1 | Switch to Scene 1 |
| Button 2 | D3 | SCENE_2 | Switch to Scene 2 |
| Button 3 | D4 | MIC_MUTE | Toggle microphone mute |
| Button 4 | D5 | RECORD_TOGGLE | Start/stop recording |

## Wiring

Each button is connected between an Arduino digital pin and GND.

```text
Button 1: D2 → Button → GND
Button 2: D3 → Button → GND
Button 3: D4 → Button → GND
Button 4: D5 → Button → GND
