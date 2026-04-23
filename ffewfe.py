import asyncio
import edge_tts

async def list_voices():
    voices = await edge_tts.VoicesManager.create()
    female_voices = [v for v in voices.voices if v["Gender"] == "Female" and "English" in v["Locale"]]
    for v in female_voices:
        print(f"Name: {v['ShortName']} | Voice: {v['Name']} | Locale: {v['Locale']}")

asyncio.run(list_voices())