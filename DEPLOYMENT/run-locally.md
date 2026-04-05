# Run Locally

## Steps

```bash
cd taskManager
pip install -r requirements.txt
python app.py
```

> **Note:** On macOS Monterey+, port 5000 may be used by AirPlay Receiver.
> If you get "Address already in use", change the port in app.py to 5001.

## Test the API

### Add a task

```bash
curl -X POST http://localhost:5001/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn AI-DLC", "description": "Complete the tutorial"}'
```

### Get all tasks

```bash
curl http://localhost:5001/tasks
```
