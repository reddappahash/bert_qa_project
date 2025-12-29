chmod +x run.sh
./run.sh
after ut start 

Open browser:

http://localhost:8000/docs

🧪 Example Request
 
POST http://localhost:8000/api/qa


Content-Type: application/json

{
  "context": "BERT is a transformer-based model developed by Google in 2018.",
  "question": "Who developed BERT?"
}
✅ Response
json
Copy code
{
  "answer": "Google",
  "confidence": 0.91
}
 loginfo
 
INFO:     Started server process [15488]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     127.0.0.1:54290 - "GET /docs HTTP/1.1" 200 OK
INFO:     127.0.0.1:54290 - "GET /openapi.json HTTP/1.1" 200 OK
INFO:     127.0.0.1:51144 - "POST /api/qa HTTP/1.1" 200 OK
