import asyncio
import websockets
import ssl
import os
import json
import traceback
import torch
from domain_keywords import is_medical_query
from ollama import chat
from ollama import ChatResponse

# Check CUDA availability (CUDA 12.8)
if not torch.cuda.is_available():
    raise RuntimeError("CUDA is not available. Make sure CUDA 12.8 is installed properly.")

device = torch.device("cuda")
print(f"✅ Using CUDA device: {torch.cuda.get_device_name(0)}")

# Configuration for Ollama
OLLAMA_MODEL = "llama3.1"
MAX_TOKENS = 150
TEMPERATURE = 0.7

# Branding
COMPANY_NAME = "GESAN"
BOT_NAME = "GESANBot"
WELCOME_MESSAGE = "Ciao, sono il tuo assistente personale per il benessere e lo stile di vita sano."

# SSL setup for WSS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
cert_path = os.path.join(BASE_DIR, "cert.pem")
key_path = os.path.join(BASE_DIR, "key.pem")

ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ssl_context.load_cert_chain(certfile=cert_path, keyfile=key_path)

async def fetch_llama_response(query):
    try:
        response: ChatResponse = chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    'role': 'system',
                    'content': 'Sei un assistente esperto in benessere e stile di vita sano per GESAN. '
                               'Rispondi SEMPRE con un paragrafo completo di 3 frasi complete in italiano. '
                               'NON iniziare mai con frasi come "Ecco alcuni consigli" o "Ecco come". '
                               'Fornisci direttamente le informazioni in modo chiaro e conciso. '
                               'Le frasi devono essere collegate tra loro in modo logico. '
                               'Il paragrafo deve essere completo e terminare con un punto.'
                },
                {
                    'role': 'user',
                    'content': query,
                }
            ],
            options={"temperature": TEMPERATURE}
        )
        return response.message.content
    except Exception as e:
        print(f"Error in fetch_llama_response: {e}\n{traceback.format_exc()}")
        return "Mi dispiace, al momento ho difficoltà a elaborare la tua richiesta."

async def handler(websocket):
    try:
        await websocket.send(WELCOME_MESSAGE)
        async for message in websocket:
            print(f"Received query: {message}")
            if is_medical_query(message):
                response = await fetch_llama_response(message)
            else:
                response = "Mi dispiace, ma posso aiutarti solo con domande relative al benessere e allo stile di vita sano."
            await websocket.send(response)
    except Exception as e:
        print(f"Error in handler: {e}\n{traceback.format_exc()}")
        await websocket.send("Si è verificato un errore. Riprova tra qualche istante.")

async def main():
    print("🚀 Starting secure WebSocket server on wss://0.0.0.0:9092")
    server = await websockets.serve(handler, host="0.0.0.0", port=9092, ssl=ssl_context)
    await asyncio.Future()  # Run forever

if __name__ == "__main__":
    asyncio.run(main())
