import audio
import speech_recognition as sr

print("Available Microphones:")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"Microphone with name \"{name}\" found for `Microphone(device_index={index})`")

print("\nTesting audio recording...")
result = audio.record_and_transcribe()
print(f"Result: {result}")
