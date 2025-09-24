import asyncio
import websockets
import os
import json
from domain_keywords import is_medical_query
import traceback

# (Optional) GPU-related environment variables, if you still want them for any reason
os.environ["CUDA_HOME"] = "C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v11.8"
os.environ["PATH"] += os.pathsep + "C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v11.8/bin"
os.environ["LD_LIBRARY_PATH"] = "C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v11.8/lib/x64"
os.environ["CUDNN_PATH"] = "C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v11.8/lib/x64/cudnn64_9.dll"

# WELCOME MESSAGE (same as in your code)
WELCOME_MESSAGE = "Ciao, sono il tuo assistente personale per il benessere e lo stile di vita sano."

async def handler(websocket, path):
    """
    Handle incoming chat messages and respond in real time.
    """
    try:
        # Send welcome message when the client connects
        await websocket.send(WELCOME_MESSAGE)
        
        # Listen for messages
        async for message in websocket:
            print(f"Received query: {message}")

            # Check if it's a "medical" query (using your domain_keywords.py)
            if is_medical_query(message):
                # Provide some generic response for medical queries
                response = ("Grazie per la tua domanda! Tuttavia, questa versione non utilizza Llama. "
                            "Posso comunque rispondere su benessere e stile di vita sano.")
            else:
                # Non-medical queries get this response
                response = "Mi dispiace, ma posso aiutarti solo con domande relative al benessere e allo stile di vita sano."
            
            await websocket.send(response)
    except Exception as e:
        print(f"Error in handler: {e}\n{traceback.format_exc()}")
        await websocket.send("Si è verificato un errore. Riprova tra qualche istante.")

async def main():
    """
    Start the WebSocket server on port 11434.
    """
    print("Avvio del server chatbot sulla porta 11434...")
    # Bind to 0.0.0.0 so it’s accessible outside the container as well
    async with websockets.serve(handler, "0.0.0.0", 11434):
        await asyncio.Future()  # Keep running indefinitely

if __name__ == "__main__":
    asyncio.run(main())
